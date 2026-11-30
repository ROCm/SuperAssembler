# Copyright Advanced Micro Devices, Inc.
# SPDX-License-Identifier: MIT

"""GEMM kernel with WMMA for gfx11 in wave32: C[m][n] fp32 = A[m][k] f16 @ B[k][n] f16.

The kernel uses the CDNA3 API for the instructions that gfx11 also has, and v_wmma_f32_16x16x16_f16 and buffer_store_dword of this file.
samples/gemm_tile.py launches the kernel and checks C.
"""

from typing import Sequence

from superasm.amdhsa import CodeObjectV3, KernelMetadataMapV3
from superasm.analysis.gfx9_func_finalize import _gfx9_finalize_func
from superasm.encoding.cdna3 import to_offen_mod, to_offset12u_mod
from superasm.experimental.kernel_tracker import KernelTracker, LDSConfig, VMemConfig
from superasm.gen.cdna3_isa import CDNA3, DbgOptions, Function, SGprWorkGroupID, VGprWorkItemID, kernel, lgkmcnt, lgkmcnt_sat, vmcnt_sat
from superasm.instruction import Instruction
from superasm.operands import Mod
from superasm.regs import SReg, SRegs, VReg, VRegs, to_opr
from superasm.std.gpr_allocator import SGprAllocator, VGprAllocator, sgpr_alloc, vgpr_alloc
from superasm.std.lds_allocator import Lds, LdsAllocator

def v_wmma_f32_16x16x16_f16(func: Function, vdst: Sequence[VReg], vsrc0: Sequence[VReg], vsrc1: Sequence[VReg], src2: Sequence[VReg]) -> None:
    """[ENC_VOP3P] vdst = vsrc0 x vsrc1 + src2 for 16 x 16 matrices in wave32. Every operand has 8 registers.
    A[i][j] is the f16 j % 2 of vsrc0[j // 2] in the lanes i and i + 16. The instruction takes the even rows from the lanes 0-15 and the odd rows from the lanes 16-31.
    B[i][j] is the f16 i % 2 of vsrc1[i // 2] in the lanes j and j + 16.
    C[i][j] is src2[i // 2] and vdst[i // 2] in lane j + 16 * (i % 2), in fp32."""
    assert len(vdst) == 8 and len(vsrc0) == 8 and len(vsrc1) == 8 and len(src2) == 8
    func.add_inst("v_wmma_f32_16x16x16_f16", to_opr(vdst), to_opr(vsrc0), to_opr(vsrc1), to_opr(src2))

def buffer_store_dword(func: Function, vdata: VReg, vaddr: VReg, srsrc: Sequence[SReg], soffset: SReg, offen: int | None = None, offset12: int | None = None, glc: int | None = None, slc: int | None = None, dlc: int | None = None) -> None:
    """[ENC_MUBUF] Store 32 bits of vdata into a buffer. glc, slc and dlc are the cache policy modifiers of gfx11."""
    assert len(srsrc) == 4
    func.add_inst("buffer_store_dword", to_opr(vdata), to_opr(vaddr), to_opr(srsrc), to_opr(soffset), to_offen_mod(offen), to_offset12u_mod(offset12), Mod("glc") if glc == 1 else None, Mod("slc") if slc == 1 else None, Mod("dlc") if dlc == 1 else None)

def gfx11_finalize(instructions: list[Instruction], metadata: KernelMetadataMapV3, codeobject: CodeObjectV3) -> None:
    """Sets the register counts of the kernel. The assembler accepts .amdhsa_accum_offset only for gfx90a+."""
    _gfx9_finalize_func(instructions, metadata, codeobject)
    del codeobject["amdhsa_kernel"]["amdhsa_accum_offset"]

@kernel(enable_tid=VGprWorkItemID.X, enable_bid=SGprWorkGroupID.X | SGprWorkGroupID.Y | SGprWorkGroupID.Z, dbg_options=DbgOptions.EmitDwarfDebugLineInfo, on_finalize=gfx11_finalize)
def gemm_tile_wmma_gfx11(func: Function, n: int, k: int, tile_m: int, tile_n: int, waves_m: int, waves_n: int, k_chunk: int, grid_x: int, lds_config: LDSConfig, trace_path: str | None) -> None:
    """C[m][n] fp32 = A[m][k] f16 @ B[k][n] f16 with WMMA. The kernel argument bt is B transposed: row j of bt is column j of B.

    A workgroup has waves_m x waves_n waves. A wave computes tile_m x tile_n elements of C.
    A tile: the rows of A, or the columns of B, that the workgroup needs.
    A chunk: k_chunk consecutive elements of every row of the A tile and of every column of the B tile. LDS holds one chunk.
    A step: one WMMA for every 16 x 16 block of the wave tile. A WMMA takes 16 elements of 16 rows of A and of 16 columns of B. A chunk has k_chunk / 16 steps.
    The threads load a chunk from memory to VGPRs and write these VGPRs to LDS. Then all waves pass an s_barrier and read their blocks from LDS.
    After this s_barrier a wave requests from LDS only the blocks of its first two WMMA. The ds_read of another block of step 0 follows the WMMA that is two before the first WMMA of the block. That spreads the ds_read of the waves over step 0.
    The ds_read of a block for the next step follows the last WMMA that takes the block in this step.
    The buffer loads of the next chunk are between the WMMA of step 0. Before the last step all waves pass an s_barrier: every wave has its blocks of the last step in registers. The ds_write of the next chunk are between the WMMA of the last step.
    The last chunk loads nothing from memory. The store of a block of C follows the last WMMA of the block.
    Launch with grid (grid_x, m / (waves_m * tile_m), n / (waves_n * tile_n) / grid_x). Workgroup (x, y, z) computes the columns from (z * grid_x + x) * waves_n * tile_n on. The workgroups of one z load grid_x * waves_n * tile_n columns of B."""
    wave_size: int = 32
    threads: int = waves_m * waves_n * wave_size # of a workgroup
    blocks_m: int = tile_m // 16 # blocks of 16 rows in the wave tile
    blocks_n: int = tile_n // 16 # blocks of 16 columns in the wave tile
    wmmas: int = blocks_m * blocks_n # of a step
    wg_m: int = waves_m * tile_m # rows of the A tile
    wg_n: int = waves_n * tile_n # columns of the B tile
    A_row_threads: int = threads // wg_m # threads that stage a row of the A tile
    B_row_threads: int = threads // wg_n # threads that stage a column of the B tile
    A_stage_bytes: int = k_chunk * 2 // A_row_threads # bytes of a row that a thread stages per chunk. An element has two bytes
    B_stage_bytes: int = k_chunk * 2 // B_row_threads # bytes of a column that a thread stages per chunk
    half_bytes: int = (wg_m + wg_n) * 16 # LDS bytes of a half: 8 elements of every row of the A tile and of every column of the B tile
    slot_bytes: int = half_bytes * 2 # LDS bytes of a step: 2 halves
    steps: int = k_chunk // 16 # of a chunk
    last: int = steps - 1 # last step of a chunk
    assert tile_m % 16 == 0 and tile_n % 16 == 0 and k_chunk % 16 == 0 and k % k_chunk == 0
    assert steps >= 2, "the requests follow the WMMA of step 0, the ds_write follow the WMMA of the last step"
    assert waves_n & (waves_n - 1) == 0 and waves_n > 1
    assert A_row_threads * wg_m == threads and wg_m & (wg_m - 1) == 0 and (A_stage_bytes == 16 or A_stage_bytes % 32 == 0), "a thread stages 8 elements of a row, or a multiple of 16 elements"
    assert B_row_threads * wg_n == threads and wg_n & (wg_n - 1) == 0 and (B_stage_bytes == 16 or B_stage_bytes % 32 == 0)
    func.set_workgroup_size(threads)
    I: CDNA3 = CDNA3(func)
    s: SGprAllocator = sgpr_alloc()
    v: VGprAllocator = vgpr_alloc()
    lds: LdsAllocator = LdsAllocator(size=lds_config.size, banks=lds_config.banks)

    tracker: KernelTracker = KernelTracker(kernel_tag=func.get_name(), lds_config=lds_config, vmem_config=VMemConfig.cdna3(), publish_to_viewer=False, jsonl_trace_path=trace_path, diff_trace=False)
    tracker.register_gpr_allocator(s)
    tracker.register_gpr_allocator(v)
    tracker.register_lds_allocator(lds)

    # the ABI sets these registers
    kargptr: SRegs = s.alloc(2, align=2, name="kargptr")
    s_bid_x: SReg = s.alloc(name="s_bid_x")
    s_bid_y: SReg = s.alloc(name="s_bid_y")
    s_bid_z: SReg = s.alloc(name="s_bid_z")
    v_tid: VReg = v.alloc(name="v_tid")

    s_A_buf: SRegs = s.alloc(4, align=4, name="s_A_buf")
    s_B_buf: SRegs = s.alloc(4, align=4, name="s_B_buf")
    s_C_buf: SRegs = s.alloc(4, align=4, name="s_C_buf")
    func.ld_srsrc("a", s_A_buf, kargptr)
    func.ld_srsrc("bt", s_B_buf, kargptr)
    func.ld_srsrc("c", s_C_buf, kargptr)

    # the address of a buffer_load is soffset (an SGPR) plus vaddr (a VGPR)
    s_A_offset: SReg = s.alloc(name="s_A_offset") # (row0 * k + chunk) * 2 of the next request
    s_B_offset: SReg = s.alloc(name="s_B_offset") # (col0 * k + chunk) * 2
    s_C_row: SRegs = s.alloc(8, name="s_C_row") # s_C_row[i] is row * n * 4 of the row that register i of a block of C has in the lanes 0-15
    s_wave: SReg = s.alloc(name="s_wave") # wave in the workgroup
    v_A_addr: VReg = v.alloc(name="v_A_addr") # byte offset in the A tile of the A_stage_bytes that this thread stages
    v_B_addr: VReg = v.alloc(name="v_B_addr")
    v_A_lds_wr_addr: VReg = v.alloc(name="v_A_lds_wr_addr") # LDS offset in a chunk of the first 8 elements that this thread stages
    v_B_lds_wr_addr: VReg = v.alloc(name="v_B_lds_wr_addr")
    v_A_lds_row: VReg = v.alloc(name="v_A_lds_row") # LDS offset in a half of the row of A that this lane reads for block 0
    v_B_lds_col: VReg = v.alloc(name="v_B_lds_col") # the same for the column of B
    v_C_addr: VRegs = v.alloc(blocks_m, array=True, name="v_C_addr") # v_C_addr[mb] is the byte offset of C[mb * 16 + lane // 16][col0 + lane % 16]

    def stage_addr(vdst_addr: VReg, vdst_lds_wr_addr: VReg, vsrc_tid: VReg, rows: int, stage_bytes: int, lds_row0: int) -> None:
        """Thread tid stages stage_bytes of row tid % rows of a tile, from byte tid // rows * stage_bytes of the chunk on. LDS has the row at lds_row0 + row.
        Lane i of a wave stages row (r + i) % rows, where r is the row of lane 0. So the ds_write_b128 of the lanes have no bank conflict."""
        with v.alloc(name="v_row") as v_row, v.alloc(name="v_byte") as v_byte:
            I.v_and_b32(v_row, rows - 1, vsrc_tid)
            I.v_lshrrev_b32(v_byte, rows.bit_length() - 1, vsrc_tid)
            I.v_mul_u32_u24(v_byte, stage_bytes, v_byte)
            I.v_mul_u32_u24(vdst_addr, k * 2, v_row)
            I.v_add_u32(vdst_addr, vdst_addr, v_byte)
            I.v_add_u32(v_row, lds_row0, v_row)
            I.v_lshlrev_b32(v_row, 4, v_row)
            I.v_lshrrev_b32(v_byte, 4, v_byte)
            I.v_mul_u32_u24(vdst_lds_wr_addr, half_bytes, v_byte)
            I.v_add_u32(vdst_lds_wr_addr, vdst_lds_wr_addr, v_row)

    I.s_waitcnt(lgkmcnt(0)) # s_A_buf, s_B_buf and s_C_buf are loaded
    kargptr.free()
    del kargptr
    # what this thread stages: A is at row 0 of the LDS layout, B is at row wg_m
    stage_addr(v_A_addr, v_A_lds_wr_addr, v_tid, wg_m, A_stage_bytes, 0)
    stage_addr(v_B_addr, v_B_lds_wr_addr, v_tid, wg_n, B_stage_bytes, wg_m)
    with s.alloc(name="s_wave_m") as s_wave_m, s.alloc(name="s_wave_n") as s_wave_n, v.alloc(name="v_lane16") as v_lane16:
        # where the wave tile is in the workgroup tile
        I.v_readfirstlane_b32(s_wave, v_tid)
        I.s_lshr_b32(s_wave, s_wave, 5)
        I.s_lshr_b32(s_wave_m, s_wave, waves_n.bit_length() - 1)
        I.s_and_b32(s_wave_n, s_wave, waves_n - 1)
        I.s_mul_i32(s_wave_m, s_wave_m, tile_m) # first row of this wave in the workgroup
        I.s_mul_i32(s_wave_n, s_wave_n, tile_n) # first column
        # rows: buffer offsets of A and C
        I.s_mul_i32(s_A_offset, s_bid_y, wg_m) # row0
        I.s_add_u32(s_C_row[0], s_A_offset, s_wave_m)
        I.s_mul_i32(s_C_row[0], s_C_row[0], n * 4)
        for i in range(1, 8):
            I.s_add_u32(s_C_row[i], s_C_row[i - 1], 2 * n * 4)
        I.s_mul_i32(s_A_offset, s_A_offset, k * 2)
        # columns: buffer offsets of B and C
        I.s_mul_i32(s_B_offset, s_bid_z, grid_x)
        I.s_add_u32(s_B_offset, s_B_offset, s_bid_x)
        I.s_mul_i32(s_B_offset, s_B_offset, wg_n) # col0
        I.v_and_b32(v_lane16, 15, v_tid)
        I.v_lshrrev_b32(v_C_addr[0], 4, v_tid)
        I.v_and_b32(v_C_addr[0], 1, v_C_addr[0]) # lane // 16
        I.v_mul_u32_u24(v_C_addr[0], n, v_C_addr[0])
        I.v_add_u32(v_C_addr[0], v_C_addr[0], v_lane16)
        I.v_add_u32(v_C_addr[0], s_B_offset, v_C_addr[0])
        I.v_add_u32(v_C_addr[0], s_wave_n, v_C_addr[0])
        I.v_lshlrev_b32(v_C_addr[0], 2, v_C_addr[0])
        with s.alloc(name="s_16_rows") as s_16_rows:
            I.s_mov_b32(s_16_rows, 16 * n * 4)
            for mb in range(1, blocks_m):
                I.v_add_u32(v_C_addr[mb], s_16_rows, v_C_addr[mb - 1])
        I.s_mul_i32(s_B_offset, s_B_offset, k * 2)
        # LDS: lane i reads row i % 16 of a block of A and column i % 16 of a block of B
        I.v_add_u32(v_A_lds_row, s_wave_m, v_lane16)
        I.v_lshlrev_b32(v_A_lds_row, 4, v_A_lds_row)
        I.s_add_u32(s_wave_n, s_wave_n, wg_m)
        I.v_add_u32(v_B_lds_col, s_wave_n, v_lane16)
        I.v_lshlrev_b32(v_B_lds_col, 4, v_B_lds_col)
    s_bid_x.free()
    s_bid_y.free()
    s_bid_z.free()
    v_tid.free()
    del s_bid_x, s_bid_y, s_bid_z, v_tid # no use after free

    v_C: VRegs = v.alloc(blocks_m * blocks_n * 8, align=4, name="v_C") # v_C[(mb * blocks_n + nb) * 8:][:8] is the block C[row0 + mb * 16:][col0 + nb * 16:] of this wave

    # Half i of a chunk is at lds_L + i * half_bytes. It has the elements i * 8 to i * 8 + 7 of the rows of the A tile, then of the columns of the B tile
    lds_L: Lds = lds.alloc(element_size=steps * slot_bytes, elements=1, name="lds_L") # one chunk
    v_A_stage: VRegs = v.alloc(A_stage_bytes // 4, align=4, name="v_A_stage") # the next chunk of this thread, between memory and LDS
    v_B_stage: VRegs = v.alloc(B_stage_bytes // 4, align=4, name="v_B_stage")
    v_A: list[VRegs] = [v.alloc(8, align=4, name=f"v_A[{mb}]") for mb in range(blocks_m)] # the 16 x 16 blocks of the step
    v_B: list[VRegs] = [v.alloc(8, align=4, name=f"v_B[{nb}]") for nb in range(blocks_n)]
    s_chunk_cnt: SReg = s.alloc(name="s_chunk_cnt") # chunks to go

    # what a thread stages with one buffer_load_dwordx4 and one ds_write_b128: (registers, LDS address, buffer address, buffer, buffer offset, number of the 16 bytes)
    stages: list[tuple[Sequence[VReg], VReg, VReg, SRegs, SReg, int]] = [(v_A_stage[i * 4:i * 4 + 4], v_A_lds_wr_addr, v_A_addr, s_A_buf, s_A_offset, i) for i in range(A_stage_bytes // 16)]
    stages += [(v_B_stage[i * 4:i * 4 + 4], v_B_lds_wr_addr, v_B_addr, s_B_buf, s_B_offset, i) for i in range(B_stage_bytes // 16)]
    per_wmma: int = -(-len(stages) // wmmas) # stages that follow a WMMA

    # DS instructions return in order. So lgkmcnt(N) waits for all but the last N
    ds_cnt: int = 0 # DS instructions since the last s_barrier
    pending: list[tuple[VRegs, int]] = [] # the blocks that the wave did not wait for, with ds_cnt after their ds_read

    def request(i: int) -> None:
        """Requests stages[i] of the next chunk from memory."""
        v_stage, _, v_addr, s_buf, s_offset, part = stages[i]
        I.buffer_load_dwordx4(v_stage, v_addr, s_buf, s_offset, offen=1, offset12=part * 16)
        if i == len(stages) - 1: # the requests after this one are for the chunk after it
            I.s_add_u32(s_A_offset, s_A_offset, k_chunk * 2)
            I.s_add_u32(s_B_offset, s_B_offset, k_chunk * 2)

    def write(i: int) -> None:
        """Writes stages[i] of the requested chunk to LDS."""
        nonlocal ds_cnt
        v_stage, v_lds_wr_addr, _, _, _, part = stages[i]
        I.s_waitcnt(vmcnt_sat(len(stages) - 1 - i)) # buffer loads return in order
        I.ds_write_b128(v_lds_wr_addr, v_stage, lds_L.start + part * half_bytes)
        ds_cnt += 1

    def barrier() -> None:
        """All waves pass an s_barrier after their DS instructions."""
        nonlocal ds_cnt
        I.s_waitcnt(lgkmcnt(0))
        pending.clear()
        I.s_barrier()
        ds_cnt = 0

    def read(v_block: VRegs, v_lds_addr: VReg, step: int, block: int) -> None:
        """Requests a 16 x 16 block of A or B for a step from LDS."""
        nonlocal ds_cnt
        offset: int = lds_L.start + step * slot_bytes + block * 16 * 16
        I.ds_read_b128(v_block[0:4], v_lds_addr, offset) # elements 0 to 7 of the step
        I.ds_read_b128(v_block[4:8], v_lds_addr, offset + half_bytes) # elements 8 to 15
        ds_cnt += 2
        pending.append((v_block, ds_cnt))

    def first_reads(j: int) -> None:
        """Requests from LDS the blocks of step 0 that WMMA j of the step is the first to take."""
        if j < blocks_m:
            read(v_A[j], v_A_lds_row, 0, j)
        if j < wmmas and j % blocks_m == 0:
            read(v_B[j // blocks_m], v_B_lds_col, 0, j // blocks_m)

    def wmma(mb: int, nb: int) -> None:
        """Block (mb, nb) of C += block mb of A x block nb of B. Waits for the blocks that the wave did not wait for."""
        ends: list[int] = [end for v_block, end in pending if v_block is v_A[mb] or v_block is v_B[nb]]
        if ends:
            pending[:] = [(v_block, end) for v_block, end in pending if end > max(ends)] # the wait is also for every older ds_read
            I.s_waitcnt(lgkmcnt_sat(ds_cnt - max(ends)))
        v_c: Sequence[VReg] = v_C[(mb * blocks_n + nb) * 8:(mb * blocks_n + nb) * 8 + 8]
        v_wmma_f32_16x16x16_f16(func, v_c, v_A[mb], v_B[nb], v_c)

    def reads(step: int, mb: int, nb: int) -> None:
        """The ds_read that follow WMMA (mb, nb) of a step."""
        if step == 0: # the blocks of this step for the WMMA that is two after this one
            first_reads(nb * blocks_m + mb + 2)
        if step != last: # the blocks of the next step that no later WMMA of this step takes
            if mb == blocks_m - 1:
                read(v_B[nb], v_B_lds_col, step + 1, nb)
            if nb == blocks_n - 1:
                read(v_A[mb], v_A_lds_row, step + 1, mb)

    def store(mb: int, nb: int) -> None:
        """Stores block (mb, nb) of C. Register i of a block has row i * 2 in the lanes 0-15 and row i * 2 + 1 in the lanes 16-31.
        glc slc dlc is the cache policy of a nontemporal store: the kernel does not read C."""
        for i in range(8):
            buffer_store_dword(func, v_C[(mb * blocks_n + nb) * 8 + i], v_C_addr[mb], s_C_buf, s_C_row[i], offen=1, offset12=nb * 64, glc=1, slc=1, dlc=1)

    # Chunk 0 goes from memory to LDS. C = 0 while the wave waits for the loads
    for i in range(len(stages)):
        request(i)
    for i in range(wmmas * 8):
        I.v_mov_b32(v_C[i], 0.0)
    for i in range(len(stages)):
        write(i)
    barrier()
    first_reads(0)
    first_reads(1)

    # A chunk that has a next chunk. The WMMA of a step run column by column of the wave tile: a block of B takes blocks_m WMMA in a row
    chunks: int = k // k_chunk
    if chunks > 1:
        I.s_mov_b32(s_chunk_cnt, chunks - 1)
        at_loop: tuple[list[tuple[VRegs, int]], int] = (list(pending), ds_cnt)
        I.label("loop")
        for step in range(steps):
            if step == last:
                barrier() # every wave has the blocks of its last step in registers. The waves can write to LDS
            for nb in range(blocks_n):
                for mb in range(blocks_m):
                    wmma(mb, nb)
                    reads(step, mb, nb)
                    j: int = nb * blocks_m + mb # WMMA of the step
                    for i in range(j * per_wmma, min((j + 1) * per_wmma, len(stages))): # the stages that follow this WMMA
                        if step == 0:
                            request(i) # the next chunk
                        if step == last:
                            write(i)
        barrier() # the next chunk is in LDS
        first_reads(0)
        first_reads(1)
        assert (pending, ds_cnt) == at_loop, "the s_waitcnt after the label are for the state at the label"
        I.s_sub_u32(s_chunk_cnt, s_chunk_cnt, 1)
        I.s_cmp_eq_u32(s_chunk_cnt, 0)
        I.s_cbranch_scc0("loop")

    # The last chunk. It requests nothing from memory. The store of a block of C follows its last WMMA
    for step in range(steps):
        for nb in range(blocks_n):
            for mb in range(blocks_m):
                wmma(mb, nb)
                reads(step, mb, nb)
                if step == last:
                    store(mb, nb)

    func.set_lds_size(lds.max_allocated)
    I.s_endpgm()
    tracker.stop()

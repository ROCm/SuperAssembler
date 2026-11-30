# Copyright Advanced Micro Devices, Inc.
# SPDX-License-Identifier: MIT

"""GEMM kernel with MFMA for CDNA4 (gfx950): C[m][n] BF16 = A[m][k] FP8 @ B[k][n] FP8. FP8 is E4M3 (CDNA4 spec 7.3).

gemm_tile_mfma_cdna4   a workgroup of several waves keeps a tile of A and a tile of B in LDS. A buffer_load with lds=1 copies the tiles to LDS. A ds_read_b64_tr_b8 transposes B. The memory instructions are between the MFMA

The kernel demonstrates the GPR allocators and the LDS allocator of ROCm Super Assembler. It shows how to use ROCm Super Assembler features and might not be optimal for performance.

samples/gemm_tile.py launches the kernel and checks C.
"""

from typing import Sequence

from superasm.experimental.kernel_tracker import KernelTracker, LDSConfig, VMemConfig
from superasm.gen.cdna4_isa import CDNA4, DbgOptions, Function, MatrixFormat, SGprWorkGroupID, VGprWorkItemID, kernel, lgkmcnt, vmcnt
from superasm.gen.cdna4_regs import m0
from superasm.regs import AccReg, AccRegs, SReg, SRegs, VReg, VRegs
from superasm.std.gpr_allocator import AccGprAllocator, SGprAllocator, VGprAllocator, accgpr_alloc, sgpr_alloc, vgpr_alloc
from superasm.std.lds_allocator import Lds, LdsAllocator

@kernel(enable_tid=VGprWorkItemID.X, enable_bid=SGprWorkGroupID.X | SGprWorkGroupID.Y | SGprWorkGroupID.Z, dbg_options=DbgOptions.EmitDwarfDebugLineInfo)
def gemm_tile_mfma_cdna4(func: Function, n: int, k: int, tile_m: int, tile_n: int, waves_m: int, waves_n: int, k_chunk: int, A_blocks: int, grid_x: int, lds_config: LDSConfig, trace_path: str | None) -> None:
    """C[m][n] BF16 = A[m][k] FP8 @ B[k][n] FP8 with v_mfma_f32_16x16x128_f8f6f4. A, B and C are row major.

    A workgroup has waves_m x waves_n waves. A wave computes tile_m x tile_n elements of C in AccVGPRs.
    A chunk: k_chunk bytes of every row of A and of every column of B that the workgroup needs. LDS holds 2 chunks.
    A step: one MFMA for every 16 x 16 block of the wave tile, for 128 bytes of the chunk.
    A band: the MFMA of a step that take the same 16 rows of A.

    Memory to LDS: buffer_load with lds=1. All waves pass an s_barrier before they read a chunk from LDS. Then they load the chunk after it over the chunk before it.
    LDS to registers: ds_read_b128 for A, ds_read_b64_tr_b8 for B. It transposes B: a lane gets consecutive bytes of a column.
    A wave has registers for A_blocks blocks of 16 rows of A and for the blocks of B of one step. The ds_read to a block follow one MFMA after the last MFMA that takes its old bytes.
    The s_waitcnt before an MFMA waits only for the ds_read of its two blocks.
    Last step: a block of C is final after its MFMA. The wave converts it to BF16 with v_cvt_pk_bf16_f32 and stores it, between the later MFMA or after the last one.

    Launch with grid (grid_x, m / (waves_m * tile_m), n / (waves_n * tile_n) / grid_x). Workgroup (x, y, z) computes the rows from y * waves_m * tile_m on and the columns from (z * grid_x + x) * waves_n * tile_n on.
    trace_path: JSONL trace of the KernelTracker."""
    wave_size: int = 64
    waves: int = waves_m * waves_n # of a workgroup
    threads: int = waves * wave_size
    blocks_m: int = tile_m // 16 # blocks of 16 rows in the wave tile
    blocks_n: int = tile_n // 16 # blocks of 16 columns in the wave tile
    mfmas: int = blocks_m * blocks_n # of a step
    wg_m: int = waves_m * tile_m # rows of the A tile
    wg_n: int = waves_n * tile_n # columns of the B tile
    A_parts: int = k_chunk // 16 # a part: 16 bytes of every row of a tile. The A tile has wg_m rows of k_chunk bytes
    B_parts: int = wg_n // 16 # the B tile has k_chunk rows of wg_n bytes
    A_part_bytes: int = wg_m * 16 # LDS bytes of a part
    B_part_bytes: int = k_chunk * 16
    A_lds_bytes: int = k_chunk * wg_m # LDS bytes of a chunk of A
    B_lds_bytes: int = k_chunk * wg_n
    # A load: a buffer_load_dwordx4 with lds=1 of a wave. It writes the 16 bytes of lane i to LDS at M0 + i * 16. So it loads a part of a group of 64 rows: lane i loads row group * 64 + i.
    # The loads of a tile have the numbers group * parts + part. Wave w has the numbers w, w + waves, ...: the groups and the parts of wave 0, plus w // parts and w % parts
    A_loads: list[tuple[int, int]] = [divmod(i * waves, A_parts) for i in range(wg_m // 64 * A_parts // waves)] # (group, part) of the loads of wave 0
    B_loads: list[tuple[int, int]] = [divmod(i * waves, B_parts) for i in range(k_chunk // 64 * B_parts // waves)]
    A_groups: list[int] = sorted({group for group, _ in A_loads}) # of wave 0
    B_groups: list[int] = sorted({group for group, _ in B_loads})
    steps: int = k_chunk // 128 # of a chunk
    last: int = steps - 1 # last step of a chunk
    chunks: int = k // k_chunk
    last_t: int = chunks * steps - 1 # last step of the kernel. t counts the steps from chunk 0 on
    next_band: int = blocks_m - A_blocks + 1 # first band of a step with a ds_read for the next step. In the last step of a chunk the s_barrier is before it
    barrier_mfma: int = (last * blocks_m + next_band) * blocks_n # MFMA of a chunk that follows the s_barrier
    cvt_wait: int = 12 # wait states between an MFMA with 8 passes and a VALU that reads its result (CDNA4 Table 38, the count for gfx950 is in LLVM GCNHazardRecognizer.cpp)
    assert tile_m % 32 == 0 and tile_n % 32 == 0 and k_chunk % 128 == 0 and k % k_chunk == 0, "a step has two bands or more. A store of C takes two blocks of 16 columns"
    assert 2 <= A_blocks <= blocks_m and 2 * steps * blocks_m % A_blocks == 0, "the loop has 2 * steps * blocks_m bands. A band takes the same registers of A in every iteration"
    assert waves_n & (waves_n - 1) == 0 and waves_n > 1 and k_chunk * max(wg_m, tile_n) <= 2**16, "the offset of a DS instruction has 16 bits"
    assert wg_m % wave_size == 0 and k_chunk % wave_size == 0 and wg_m // 64 * A_parts % waves == 0 and k_chunk // 64 * B_parts % waves == 0, "a load is for a group of 64 rows. Every wave has the same number of loads"
    assert waves & (waves - 1) == 0 and (A_parts % waves == 0 or waves % A_parts == 0) and (B_parts % waves == 0 or waves % B_parts == 0), "the group and the part of a load of wave w are those of wave 0 plus w // parts and w % parts"
    func.set_workgroup_size(threads)
    I: CDNA4 = CDNA4(func)
    s: SGprAllocator = sgpr_alloc()
    v: VGprAllocator = vgpr_alloc()
    a: AccGprAllocator = accgpr_alloc()
    lds: LdsAllocator = LdsAllocator(size=lds_config.size, banks=lds_config.banks)

    tracker: KernelTracker = KernelTracker(kernel_tag=func.get_name(), lds_config=lds_config, vmem_config=VMemConfig.cdna4(), publish_to_viewer=False, jsonl_trace_path=trace_path, diff_trace=False)
    tracker.register_gpr_allocator(s)
    tracker.register_gpr_allocator(v)
    tracker.register_gpr_allocator(a)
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
    func.ld_srsrc("b", s_B_buf, kargptr)
    func.ld_srsrc("c", s_C_buf, kargptr)

    # A chunk is at lds_L[chunk % 2]: the parts of A, then the parts of B. Part i has the bytes i * 16 to i * 16 + 15 of every row of the tile.
    # The rows of the B tile are the k_chunk rows of B of the chunk. Their bytes are the columns of the B tile.
    # The 8 registers of a block have 32 bytes per lane: lane i has the bytes from i // 16 * 32 on of row i % 16 of A, or of column i % 16 of B (CDNA4 spec 7.1.4.1).
    # A: two ds_read_b128 read them.
    # B: four ds_read_b64_tr_b8 read them. Number p reads for the 16 lanes from 16 * g on the rows from g * 32 + p * 8 on of the step:
    # lane i reads the 8 bytes from i % 16 * 8 on of these 8 rows. Then lane i has the 8 bytes of column i % 16 of these rows.
    # LDS row r of a part of B has the row of the chunk with bit 3 and bit 5 of r swapped. So the 8 rows are in LDS from row g // 2 * 64 + p % 2 * 32 + p // 2 * 16 + g % 2 * 8 of the step on.
    # The lanes of an odd g read 128 bytes after those of an even g, modulo 256. So a ds_read_b64_tr_b8 of a wave reads every LDS bank twice: LDS has 64 banks of 4 bytes (CDNA4 spec 11)
    lds_L: Lds = lds.alloc(element_size=A_lds_bytes + B_lds_bytes, elements=2, name="lds_L")

    # the address of a buffer_load is soffset (an SGPR) plus vaddr (a VGPR)
    # row0 and col0: the first row and the first column of C of the workgroup
    s_A_offset: SRegs = s.alloc(len(A_groups), array=True, name="s_A_offset") # [j]: byte offset in A of the next chunk to load of the first row of group j of this wave, plus the bytes of its first part
    s_B_offset: SRegs = s.alloc(len(B_groups), array=True, name="s_B_offset") # the same in B
    s_C_offset: SReg = s.alloc(name="s_C_offset") # byte offset of C[row0][col0]
    s_wave: SReg = s.alloc(name="s_wave") # wave in the workgroup
    s_A_lds: SReg = s.alloc(name="s_A_lds") # LDS offset of a load of A of this wave from the same load of wave 0
    s_B_lds: SReg = s.alloc(name="s_B_lds") # the same for B
    v_A_addr: VReg = v.alloc(name="v_A_addr") # byte offset in A of the row that this lane loads from the first row of its group
    v_B_addr: VReg = v.alloc(name="v_B_addr") # the same in B
    # the offset of a DS instruction has 16 bits. So there is one LDS address for every chunk
    v_A_lds_row: VRegs = v.alloc(2, name="v_A_lds_row") # [chunk % 2]: LDS address of the first 16 bytes that this lane reads for block 0 of A
    v_B_lds: VRegs = v.alloc(2, name="v_B_lds") # [chunk % 2]: LDS address of the first 8 bytes that this lane reads for block 0 of B
    v_C_addr: VReg = v.alloc(name="v_C_addr") # byte offset from C[row0][col0] of the 8 elements that this lane stores for the blocks (0, 0) and (0, 1) of the wave tile

    def load_addr(sdst_lds: SReg, sdst_offset: Sequence[SReg], ssrc_wave: SReg, groups: list[int], parts: int, part_bytes: int, row_bytes: int) -> None:
        """Sets the registers of this wave for its loads from a tile. A row of the tile has parts parts, a part has part_bytes in LDS, the rows are row_bytes apart in memory.
        sdst_lds: LDS offset of the group and the part of wave // parts and wave % parts.
        sdst_offset[j]: byte offset in the tile of the first row of group groups[j] + wave // parts, plus the bytes of wave % parts parts."""
        with s.alloc(name="s_group") as s_group, s.alloc(name="s_part") as s_part:
            if waves > parts: # parts is a power of two
                I.s_lshr_b32(s_group, ssrc_wave, parts.bit_length() - 1)
                I.s_and_b32(s_part, ssrc_wave, parts - 1)
            else:
                I.s_mov_b32(s_group, 0)
                I.s_mov_b32(s_part, ssrc_wave)
            I.s_mul_i32(sdst_lds, s_part, part_bytes)
            I.s_lshl_b32(s_part, s_part, 4)
            for j, group in enumerate(groups):
                I.s_add_u32(sdst_offset[j], s_group, group)
                I.s_mul_i32(sdst_offset[j], sdst_offset[j], 64 * row_bytes)
                I.s_add_u32(sdst_offset[j], sdst_offset[j], s_part)
            I.s_lshl_b32(s_group, s_group, 10) # a group has 64 rows of 16 bytes in a part
            I.s_add_u32(sdst_lds, sdst_lds, s_group)

    I.s_waitcnt(lgkmcnt(0)) # s_A_buf, s_B_buf and s_C_buf are loaded
    kargptr.free()
    del kargptr
    I.v_readfirstlane_b32(s_wave, v_tid)
    I.s_lshr_b32(s_wave, s_wave, 6)
    # what this wave loads
    load_addr(s_A_lds, s_A_offset, s_wave, A_groups, A_parts, A_part_bytes, k)
    load_addr(s_B_lds, s_B_offset, s_wave, B_groups, B_parts, B_part_bytes, n)
    with v.alloc(name="v_lane") as v_lane, v.alloc(name="v_bit3") as v_bit3, v.alloc(name="v_bit5") as v_bit5:
        I.v_and_b32(v_lane, 63, v_tid)
        I.v_mul_u32_u24(v_A_addr, k, v_lane)
        I.v_mul_u32_u24(v_B_addr, n, v_lane)
        # B: LDS row r has the row of the chunk with bit 3 and bit 5 of r swapped. That is row r + 24 * (bit 3 - bit 5)
        I.v_bfe_u32(v_bit3, v_tid, 3, 1)
        I.v_bfe_u32(v_bit5, v_tid, 5, 1)
        I.v_sub_u32(v_bit3, v_bit3, v_bit5)
        I.v_mul_i32_i24(v_bit3, 24 * n, v_bit3)
        I.v_add_u32(v_B_addr, v_B_addr, v_bit3)
    # the workgroup: the buffer offsets of row0 and col0
    with s.alloc(name="s_row0") as s_row0, s.alloc(name="s_col0") as s_col0:
        I.s_mul_i32(s_col0, s_bid_z, grid_x)
        I.s_add_u32(s_col0, s_col0, s_bid_x)
        I.s_mul_i32(s_col0, s_col0, wg_n)
        I.s_mul_i32(s_row0, s_bid_y, wg_m * k) # row0 * k
        for s_offset in s_A_offset:
            I.s_add_u32(s_offset, s_offset, s_row0)
        for s_offset in s_B_offset:
            I.s_add_u32(s_offset, s_offset, s_col0)
        I.s_mul_i32(s_C_offset, s_bid_y, wg_m * n) # row0 * n
        I.s_add_u32(s_C_offset, s_C_offset, s_col0)
        I.s_lshl_b32(s_C_offset, s_C_offset, 1)
    # the thread: tid = (wave_m * waves_n + wave_n) * 64 + lane. The wave tile starts at row wave_m * tile_m and at column wave_n * tile_n of the workgroup tile
    with v.alloc(name="v_row") as v_row, v.alloc(name="v_col") as v_col, v.alloc(name="v_lane") as v_lane, v.alloc(name="v_bit") as v_bit:
        I.v_lshrrev_b32(v_row, 6 + waves_n.bit_length() - 1, v_tid) # wave_m
        I.v_mul_u32_u24(v_row, tile_m, v_row) # first row of the wave tile
        I.v_lshrrev_b32(v_col, 6, v_tid)
        I.v_and_b32(v_col, waves_n - 1, v_col) # wave_n
        I.v_mul_u32_u24(v_col, tile_n, v_col) # first column of the wave tile
        I.v_and_b32(v_lane, 15, v_tid) # lane % 16
        I.v_add_u32(v_row, v_row, v_lane)
        # C: lane i stores the 8 columns from i // 16 % 2 * 16 + i // 32 * 8 on of row i % 16 of two blocks
        I.v_mul_u32_u24(v_C_addr, n, v_row)
        I.v_add_u32(v_C_addr, v_C_addr, v_col)
        I.v_bfe_u32(v_bit, v_tid, 4, 1)
        I.v_mad_u32_u24(v_C_addr, v_bit, 16, v_C_addr)
        I.v_bfe_u32(v_bit, v_tid, 5, 1)
        I.v_mad_u32_u24(v_C_addr, v_bit, 8, v_C_addr)
        I.v_lshlrev_b32(v_C_addr, 1, v_C_addr)
        # LDS, A: lane i reads row i % 16 of a block, from part i // 16 * 2 on
        I.v_bfe_u32(v_bit, v_tid, 4, 2)
        I.v_mul_u32_u24(v_bit, A_part_bytes * 2, v_bit)
        I.v_mad_u32_u24(v_row, v_row, 16, v_bit)
        # LDS, B: lane i reads 8 bytes of LDS row i // 32 * 64 + i // 16 % 2 * 8 + i % 16 // 2, from byte i % 2 * 8 on. A row has 16 bytes in a part. Column c is in part c / 16
        I.v_mul_u32_u24(v_col, B_part_bytes // 16, v_col)
        I.v_and_b32(v_lane, 31, v_tid)
        I.v_and_b32(v_bit, 32, v_tid)
        I.v_mad_u32_u24(v_lane, v_bit, 4, v_lane)
        I.v_mad_u32_u24(v_col, v_lane, 8, v_col)
        for i in range(2):
            I.v_add_u32(v_A_lds_row[i], lds_L[i], v_row)
            I.v_add_u32(v_B_lds[i], lds_L[i] + A_lds_bytes, v_col)
    s_bid_x.free()
    s_bid_y.free()
    s_bid_z.free()
    v_tid.free()
    del s_bid_x, s_bid_y, s_bid_z, v_tid # no use after free

    # MFMA w of a step computes block (mb, nb) = divmod(w, blocks_n) of C: the rows from mb * 16 on and the columns from nb * 16 on of the wave tile
    a_C: AccRegs = a.alloc(mfmas * 4, align=4, name="a_C") # a_C[w * 4:][:4] is the block of MFMA w
    # b counts the bands from step 0 on: band mb of step t is b = t * blocks_m + mb. v_A[b % A_blocks] is the block of A of band b. v_B[nb] is block nb of B
    v_A: list[VRegs] = [v.alloc(8, align=4, name=f"v_A[{i}]") for i in range(A_blocks)]
    v_B: list[VRegs] = [v.alloc(8, align=4, name=f"v_B[{nb}]") for nb in range(blocks_n)]
    s_loop_cnt: SReg = s.alloc(name="s_loop_cnt") # iterations of the loop to go

    # the buffer_load_dwordx4 of a wave for a chunk: (LDS offset of the wave, LDS offset in a chunk of the load of wave 0, vaddr, buffer resource, soffset, offset12)
    loads: list[tuple[SReg, int, VReg, SRegs, SReg, int]] = [(s_A_lds, group * 1024 + part * A_part_bytes, v_A_addr, s_A_buf, s_A_offset[A_groups.index(group)], part * 16) for group, part in A_loads]
    loads += [(s_B_lds, A_lds_bytes + group * 1024 + part * B_part_bytes, v_B_addr, s_B_buf, s_B_offset[B_groups.index(group)], part * 16) for group, part in B_loads]
    assert len(loads) <= steps * mfmas

    def set_m0(chunk: int, i: int) -> None:
        """M0 for loads[i] of a chunk."""
        s_lds, lds_offset, _, _, _, offset12 = loads[i]
        I.s_add_u32(m0, s_lds, lds_L[chunk % 2] + lds_offset - offset12) # a load with lds=1 adds its offset12 to the LDS address

    def request(i: int) -> None:
        """Emits loads[i]."""
        _, _, v_addr, s_buf, s_offset, offset12 = loads[i]
        I.buffer_load_dwordx4(None, v_addr, s_buf, s_offset, offen=1, offset12=offset12, lds=1)
        if i == len(loads) - 1: # the requests after this one are for the chunk after it
            for s_offset in s_A_offset:
                I.s_add_u32(s_offset, s_offset, k_chunk)
            for s_offset in s_B_offset:
                I.s_add_u32(s_offset, s_offset, k_chunk * n)

    # The ds_read return in order (CDNA4 spec 4.4). So s_waitcnt(lgkmcnt(N)) waits for all but the last N of them
    ds_count: int = 0 # ds_read that are emitted
    ds_done: int = 0 # the wave has waited for the first ds_done of them
    A_end: list[int] = [0] * A_blocks # [i]: ds_count after the last ds_read to v_A[i]
    B_end: list[int] = [0] * blocks_n # [nb]: the same for v_B[nb]

    def read_A(b: int) -> None:
        """Emits the two ds_read_b128 of the block of A of band b."""
        nonlocal ds_count
        t, mb = divmod(b, blocks_m)
        chunk, step = divmod(t, steps)
        I.ds_read_b128(v_A[b % A_blocks][:4], v_A_lds_row[chunk % 2], step * 8 * A_part_bytes + mb * 16 * 16)
        I.ds_read_b128(v_A[b % A_blocks][4:], v_A_lds_row[chunk % 2], step * 8 * A_part_bytes + mb * 16 * 16 + A_part_bytes)
        ds_count += 2
        A_end[b % A_blocks] = ds_count

    def read_B(t: int, nb: int) -> None:
        """Emits the four ds_read_b64_tr_b8 of block nb of B of step t."""
        nonlocal ds_count
        chunk, step = divmod(t, steps)
        for p in range(4):
            I.ds_read_b64_tr_b8(v_B[nb][p * 2:p * 2 + 2], v_B_lds[chunk % 2], nb * B_part_bytes + (step * 128 + p % 2 * 32 + p // 2 * 16) * 16)
        ds_count += 4
        B_end[nb] = ds_count

    def mfma(t: int, mb: int, nb: int) -> None:
        """The MFMA of step t for block (mb, nb) of C: the rows from mb * 16 on and the columns from nb * 16 on of the wave tile. Step 0 has no C to add.
        Before it the wave waits for the ds_read of its block of A and of its block of B."""
        nonlocal ds_done
        end: int = max(A_end[(t * blocks_m + mb) % A_blocks], B_end[nb])
        if end > ds_done:
            later: int = min(ds_count - end, 14) # ds_read after these blocks. As LLVM SIInsertWaitcnts.cpp: at most the largest LGKM_CNT - 1
            I.s_waitcnt(lgkmcnt(later))
            ds_done = ds_count - later
        a_c: Sequence[AccReg] = a_C[(mb * blocks_n + nb) * 4:(mb * blocks_n + nb) * 4 + 4]
        I.v_mfma_f32_16x16x128_f8f6f4(a_c, v_B[nb], v_A[(t * blocks_m + mb) % A_blocks], 0 if t == 0 else a_c, cbsz=MatrixFormat.FP8_E4M3, blgp=MatrixFormat.FP8_E4M3)

    def reads(t: int, mb: int, nb: int) -> None:
        """The ds_read that follow MFMA (mb, nb) of step t. The MFMA before this one was the last one with the old bytes of their registers."""
        if mb == 0 and nb == 0 and t > 0:
            read_B(t, blocks_n - 1)
        if nb == 0 and t * blocks_m + mb + A_blocks - 1 < (last_t + 1) * blocks_m:
            read_A(t * blocks_m + mb + A_blocks - 1)
        if mb == blocks_m - 1 and nb > 0 and t < last_t:
            read_B(t + 1, nb - 1)

    def compute(c: int) -> None:
        """The steps of chunk c. The last step of the kernel is not one of them. All waves pass an s_barrier before band next_band of the last step of the chunk.
        loads[j] follows MFMA j after the s_barrier."""
        nonlocal ds_done
        for step in range(steps if c + 1 < chunks else last):
            t: int = c * steps + step
            for mb in range(blocks_m):
                if step == last and mb == next_band:
                    I.s_waitcnt(lgkmcnt(0) & vmcnt(0)) # the wave has all it read from chunk c. Its loads of chunk c + 1 are in LDS
                    I.s_barrier()
                    ds_done = ds_count
                for nb in range(blocks_n):
                    w: int = (step * blocks_m + mb) * blocks_n + nb # number of this MFMA in the chunk
                    j: int = (w - barrier_mfma) % (steps * mfmas) # the same, counted from the s_barrier
                    load_chunk: int = c + 2 if w >= barrier_mfma else c + 1 # chunk of loads[j]
                    load: bool = j < len(loads) and load_chunk < chunks
                    if load:
                        set_m0(load_chunk, j)
                    mfma(t, mb, nb)
                    if load:
                        request(j)
                    reads(t, mb, nb)

    def pending() -> list[int]:
        """The ds_read that the wave has not waited for: their number, then how many of them are before the end of the last ds_read to every block of A and B."""
        return [ds_count - ds_done] + [max(end - ds_done, 0) for end in A_end + B_end]

    # Chunk 0 goes from memory to LDS
    for i in range(len(loads)):
        set_m0(0, i)
        request(i)
    I.s_waitcnt(vmcnt(0))
    I.s_barrier()
    # the loads of chunk 1 that have no MFMA to follow, the ds_read of step 0 and the ds_read of A of the first A_blocks - 1 bands
    if chunks > 1:
        for i in range(min(len(loads), steps * mfmas - barrier_mfma)):
            set_m0(1, i)
            request(i)
    read_A(0)
    for nb in range(blocks_n):
        read_B(0, nb)
    for b in range(1, A_blocks - 1):
        read_A(b)

    # Chunk 0 is before the loop: step 0 has no C to add. The loop has two chunks: the LDS addresses repeat after 2 chunks.
    # The last 2 or 3 chunks are after the loop: they have no chunk c + 2 to load
    compute(0)
    tail: int = min(chunks - 1, 3 - chunks % 2)
    if chunks - 1 > tail:
        I.s_mov_b32(s_loop_cnt, (chunks - 1 - tail) // 2)
        I.label("loop")
        loop_pending: list[int] = pending()
        compute(1)
        compute(2)
        assert pending() == loop_pending, "the s_waitcnt of the loop are for the ds_read that are pending at its label"
        I.s_sub_u32(s_loop_cnt, s_loop_cnt, 1)
        I.s_cmp_lg_u32(s_loop_cnt, 0)
        I.s_cbranch_scc1("loop")
    for c in range(chunks - tail, chunks):
        compute(c)

    # The last step. C goes to memory. A buffer_store_dwordx4 takes 8 BF16 of a row per lane.
    # B is the first source of the MFMA. So the 4 registers of a block have the columns lane // 16 * 4 + (0 to 3) of row lane % 16 of the block.
    # A pair: the blocks pair * 2 and pair * 2 + 1 of a step. They are in one band.
    v_f32: VRegs = v.alloc(8, align=4, name="v_f32") # a pair in fp32, then in BF16 in v_f32[:4]

    def convert(pair: int) -> None:
        """v_f32[:4] gets the 4 columns per lane of the two blocks of a pair in BF16: [0:1] of the left block, [2:3] of the right block."""
        for i in range(8):
            I.v_accvgpr_read_b32(v_f32[i], a_C[pair * 8 + i])
        for i in range(4):
            I.v_cvt_pk_bf16_f32(v_f32[i], v_f32[i * 2], v_f32[i * 2 + 1])

    def store(pair: int) -> None:
        """Stores the pair in v_f32[:4]. The two v_permlane16_swap_b32 give the lanes with an even lane // 16 the 8 columns of the left block that they and the next 16 lanes had, and the other lanes those of the right block."""
        nb: int = pair * 2 % blocks_n
        I.v_permlane16_swap_b32(v_f32[0], v_f32[2])
        I.v_permlane16_swap_b32(v_f32[1], v_f32[3])
        I.buffer_store_dwordx4(v_f32[:4], v_C_addr, s_C_buf, s_C_offset, offen=1, offset12=nb * 32, nt=1) # nt=1: the kernel does not read C (CDNA4 spec 9.1.10.2)
        if nb == blocks_n - 2: # last pair of a band
            I.s_add_u32(s_C_offset, s_C_offset, 16 * n * 2)

    # convert(pair) follows cvt_wait MFMA after the MFMA of its first block. store(pair) follows two MFMA later: CDNA4 Table 11, VALU writes vdst, then V_PERMLANE reads vdst
    for w in range(mfmas):
        mb, nb = divmod(w, blocks_n)
        mfma(last_t, mb, nb)
        reads(last_t, mb, nb)
        if w >= cvt_wait and w % 2 == 0:
            if w > cvt_wait:
                store((w - cvt_wait) // 2 - 1)
            convert((w - cvt_wait) // 2)
    # the pairs that are left
    pairs: int = len(range(cvt_wait, mfmas, 2)) # pairs with a convert
    if pairs == 0:
        I.s_nop(cvt_wait - mfmas) # with the MFMA after the first one: cvt_wait wait states
    for pair in range(pairs, mfmas // 2):
        if pair > pairs:
            I.s_nop(0) # with the last v_cvt_pk_bf16_f32: 2 wait states, CDNA4 Table 11: VALU writes vdst, then V_PERMLANE reads vdst
        if pair > 0:
            store(pair - 1) # of pair pairs - 1: the last MFMA follows its convert
        convert(pair)
    I.s_nop(0) # as above
    store(mfmas // 2 - 1)

    func.set_lds_size(lds.max_allocated)
    I.s_endpgm()
    tracker.stop()

# Copyright Advanced Micro Devices, Inc.
# SPDX-License-Identifier: MIT

"""GEMM kernels in fp32 that keep a tile of A in LDS. They only use instructions that CDNA3, CDNA4 and gfx11 share.

gemm_tile_lds        one column of accumulators per thread. All k columns of the A tile are in LDS
gemm_tile_prefetch   tile_m x tile_n accumulators per thread. LDS holds the A tile in chunks. The operands of later products load between the fma

samples/gemm_tile.py launches the kernels and checks C.
"""

from superasm.experimental.kernel_tracker import KernelTracker, LDSConfig, VMemConfig
from superasm.gen.cdna3_isa import CDNA3, DbgOptions, Function, SGprWorkGroupID, VGprWorkItemID, kernel, lgkmcnt, lgkmcnt_sat, vmcnt, vmcnt_sat
from superasm.regs import SReg, SRegs, VReg, VRegs
from superasm.std.gpr_allocator import SGprAllocator, VGprAllocator, sgpr_alloc, vgpr_alloc
from superasm.std.lds_allocator import Lds, LdsAllocator

@kernel(enable_tid=VGprWorkItemID.X, enable_bid=SGprWorkGroupID.X | SGprWorkGroupID.Y, dbg_options=DbgOptions.EmitDwarfDebugLineInfo)
def gemm_tile_lds(func: Function, n: int, k: int, workgroup_size: int, tile_m: int, row_padding: int, lds_config: LDSConfig, trace_path: str | None) -> None:
    """C[m][n] = A[m][k] @ B[k][n] in fp32, row major.

    A workgroup computes a tile of tile_m rows x workgroup_size columns of C. Block id y selects the rows, block id x the columns.
    The workgroup copies its tile_m rows of A to LDS. Then every thread computes one column of the tile:
    C[row][col] is the sum of A[row][i] * B[i][col] for i from 0 to k - 1. For every i the thread loads B[i][col] and reads the tile_m elements of column i of the A tile from LDS.
    Launch with grid (n / workgroup_size, m / tile_m, 1) and the pointers a, b and c."""
    assert k % workgroup_size == 0, "every thread stages k / workgroup_size elements per row of A"
    func.set_workgroup_size(workgroup_size)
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
    bid_x: SReg = s.alloc(name="bid_x")
    bid_y: SReg = s.alloc(name="bid_y")
    tid: VReg = v.alloc(name="tid")

    ptr_a: SRegs = s.alloc(2, align=2, name="ptr_a")
    ptr_b: SRegs = s.alloc(2, align=2, name="ptr_b")
    ptr_c: SRegs = s.alloc(2, align=2, name="ptr_c")
    func.ld_ptr64_const("a", ptr_a, kargptr)
    func.ld_ptr64_const("b", ptr_b, kargptr)
    func.ld_ptr64("c", ptr_c, kargptr)
    I.s_waitcnt(lgkmcnt(0))

    s_tmp: SReg = s.alloc(name="s_tmp")
    row0: SReg = s.alloc(name="row0") # first row of the tile
    tid4: VReg = v.alloc(name="tid4") # tid * 4
    col4: VReg = v.alloc(name="col4") # column of this thread * 4
    I.s_mul_i32(row0, bid_y, tile_m)
    I.v_lshlrev_b32(tid4, 2, tid)
    I.s_mul_i32(s_tmp, bid_x, workgroup_size * 4)
    I.v_add_u32(col4, s_tmp, tid4)

    acc: list[VReg] = []
    for r in range(tile_m):
        acc.append(v.alloc(name=f"acc_{r}"))
        I.v_mov_b32(acc[r], 0.0)

    # stage the A tile: lds[a_rows[r] + i * 4] = A[row0 + r][i] for i from 0 to k - 1. Thread tid copies i = j * workgroup_size + tid. row_padding bytes are between two rows
    a_rows: list[Lds] = lds.alloc_with_padding(num_allocs=tile_m, element_size=4, elements=k, padding_size=row_padding, name="a_row")
    staged: list[VReg] = []
    for r in range(tile_m):
        for j in range(k // workgroup_size):
            stage_off: VReg = v.alloc(name=f"stage_off_{r}_{j}")
            stage_val: VReg = v.alloc(name=f"stage_val_{r}_{j}")
            staged += [stage_off, stage_val]
            I.s_add_u32(s_tmp, row0, r)
            I.s_mul_i32(s_tmp, s_tmp, k * 4)
            I.s_add_u32(s_tmp, s_tmp, j * workgroup_size * 4)
            I.v_add_u32(stage_off, s_tmp, tid4)
            I.global_load_dword(stage_val, stage_off, ptr_a)
            I.s_waitcnt(vmcnt(0))
            I.ds_write_b32(tid4, stage_val, a_rows[r].start + j * workgroup_size * 4)
    I.s_waitcnt(lgkmcnt(0))
    I.s_barrier() # the other waves of the workgroup wrote their part of the tile
    for reg in staged:
        v.free(reg)

    # acc[r] += A[row0 + r][i] * B[i][col] for i from 0 to k - 1
    k4: SReg = s.alloc(name="k4") # i * 4
    lds_k: VReg = v.alloc(name="lds_k")
    b_off: VReg = v.alloc(name="b_off")
    b_val: VReg = v.alloc(name="b_val")
    a_val: list[VReg] = []
    for r in range(tile_m):
        a_val.append(v.alloc(name=f"a_val_{r}"))
    I.s_mov_b32(k4, 0)
    I.label("k_loop")
    I.s_mul_i32(s_tmp, k4, n)
    I.v_add_u32(b_off, s_tmp, col4)
    I.global_load_dword(b_val, b_off, ptr_b)
    I.s_waitcnt(vmcnt(0))
    I.v_mov_b32(lds_k, k4)
    for r in range(tile_m):
        I.ds_read_b32(a_val[r], lds_k, a_rows[r].start)
        I.s_waitcnt(lgkmcnt(0))
        I.v_fma_f32(acc[r], a_val[r], b_val, acc[r])
    I.s_add_u32(k4, k4, 4)
    I.s_cmp_lt_u32(k4, k * 4)
    I.s_cbranch_scc1("k_loop")

    # C[row0 + r][col] = acc[r]
    c_off: VReg = v.alloc(name="c_off")
    for r in range(tile_m):
        I.s_add_u32(s_tmp, row0, r)
        I.s_mul_i32(s_tmp, s_tmp, n * 4)
        I.v_add_u32(c_off, s_tmp, col4)
        I.global_store_dword(c_off, acc[r], ptr_c)

    func.set_lds_size(lds.max_allocated)
    I.s_endpgm()
    tracker.stop()

@kernel(enable_tid=VGprWorkItemID.X, enable_bid=SGprWorkGroupID.X | SGprWorkGroupID.Y, dbg_options=DbgOptions.EmitDwarfDebugLineInfo)
def gemm_tile_prefetch(func: Function, n: int, k: int, workgroup_size: int, tile_m: int, tile_n: int, k_chunk: int, A_bufs: int, B_bufs: int, lds_config: LDSConfig, trace_path: str | None) -> None:
    """gemm_tile_lds with tile_n columns per thread, the A tile in chunks, and loads between the fma.

    A workgroup computes tile_m rows x workgroup_size * tile_n columns of C. A thread keeps tile_m x tile_n accumulators.
    LDS holds k_chunk columns of the A tile at a time. So LDS does not limit k.
    C[row][col] is the sum of A[row][i] * B[i][col] for i from 0 to k - 1. For every i a thread reads the tile_m elements of column i of the A tile from LDS and loads tile_n elements of row i of B. Then it runs tile_m * tile_n fma.
    The requests are ahead of the fma: A_bufs columns for the A tile, B_bufs rows for B.
    The fma take the oldest request. The next request goes to its registers.
    Launch with grid (n / (workgroup_size * tile_n), m / tile_m, 1) and the buffer resources of a, b and c."""
    assert tile_m % 4 == 0 and tile_n % 4 == 0 and k % k_chunk == 0 and k_chunk % workgroup_size == 0
    stage_cols: int = k_chunk // workgroup_size # columns of the tile a thread stages per chunk
    assert stage_cols <= 4, "offset12 of the stage loads"
    func.set_workgroup_size(workgroup_size)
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
    v_tid: VReg = v.alloc(name="v_tid")

    s_A_buf: SRegs = s.alloc(4, align=4, name="s_A_buf")
    s_B_buf: SRegs = s.alloc(4, align=4, name="s_B_buf")
    s_C_buf: SRegs = s.alloc(4, align=4, name="s_C_buf")
    func.ld_srsrc("a", s_A_buf, kargptr)
    func.ld_srsrc("b", s_B_buf, kargptr)
    func.ld_srsrc("c", s_C_buf, kargptr)

    # the address of a buffer_load is soffset (an SGPR) for the row plus vaddr (a VGPR) for the column. B and C use the same vaddr
    s_A_offset: SReg = s.alloc(name="s_A_offset") # (row * k + chunk) * 4 of the next stage load
    s_B_offset: SReg = s.alloc(name="s_B_offset") # byte offset of the next row of B to load
    s_C_offset: SReg = s.alloc(name="s_C_offset") # row * n * 4
    v_A_addr: VReg = v.alloc(name="v_A_addr") # tid * 4
    v_A_lds_wr_addr: VReg = v.alloc(name="v_A_lds_wr_addr") # LDS offset of the first column that this thread stages
    v_col_addr: VReg = v.alloc(name="v_col_addr") # col0 * 4, for B and C
    # row0 = bid_y * tile_m, col0 = (bid_x * workgroup_size + tid) * tile_n
    I.s_mul_i32(s_A_offset, s_bid_y, tile_m * k * 4)
    I.s_mov_b32(s_B_offset, 0)
    I.s_mul_i32(s_C_offset, s_bid_y, tile_m * n * 4)
    I.v_lshlrev_b32(v_A_addr, 2, v_tid)
    I.v_mul_u32_u24(v_A_lds_wr_addr, tile_m * 4, v_tid)
    I.s_mul_i32(s_bid_x, s_bid_x, workgroup_size * tile_n * 4)
    I.v_mul_u32_u24(v_col_addr, tile_n * 4, v_tid)
    I.v_add_u32(v_col_addr, s_bid_x, v_col_addr)
    s_bid_y.free()
    s_bid_x.free()
    v_tid.free()
    del s_bid_y, s_bid_x, v_tid # no use after free

    v_C: VRegs = v.alloc(tile_m * tile_n, align=4, name="v_C") # v_C[r * tile_n + c] is C[row0 + r][col0 + c]
    for i in range(tile_m * tile_n):
        I.v_mov_b32(v_C[i], 0.0)

    I.s_waitcnt(lgkmcnt(0)) # s_A_buf, s_B_buf and s_C_buf are loaded
    kargptr.free()
    del kargptr

    lds_A: Lds = lds.alloc(element_size=tile_m * 4, elements=k_chunk + A_bufs, name="lds_A") # lds_A[i] is column i of the chunk, the last A_bufs columns are padding
    v_A_stage: VRegs = v.alloc(stage_cols * tile_m, align=4, name="v_A_stage") # the columns that this thread stages, between memory and LDS
    v_A_lds_rd_addr: VReg = v.alloc(name="v_A_lds_rd_addr") # LDS offset of the column that the k_loop is at
    s_chunk_cnt: SReg = s.alloc(name="s_chunk_cnt") # chunks to go
    s_k_cnt: SReg = s.alloc(name="s_k_cnt") # columns to go in this chunk

    # the registers of the operands that the kernel requests ahead
    v_A: list[VRegs] = [v.alloc(4, align=4, name=f"v_A[{i}]") for i in range(A_bufs * tile_m // 4)] # 4 rows of a column each, one ds_read_b128
    v_B: list[VRegs] = [v.alloc(tile_n, align=4, name=f"v_B[{i}]") for i in range(B_bufs)] # a row of B each, tile_n // 4 buffer_load_dwordx4
    # the requests that the wave did not wait for, the oldest first.
    # DS instructions and buffer loads return in order. So a wait for the oldest request has the number of the younger requests as its count
    pending_A: list[VRegs] = []
    pending_B: list[VRegs] = []
    A_rd_pos: int = 0 # LDS offset of the next read, relative to v_A_lds_rd_addr

    def A_stage_load() -> None:
        """v_A_stage[j * tile_m + r] = A[row0 + r][chunk + j * workgroup_size + tid], then s_A_offset is at the next chunk"""
        for r in range(tile_m):
            for j in range(stage_cols):
                I.buffer_load_dword(v_A_stage[j * tile_m + r], v_A_addr, s_A_buf, s_A_offset, offen=1, offset12=j * workgroup_size * 4)
            I.s_add_u32(s_A_offset, s_A_offset, k * 4) # the next row
        I.s_sub_u32(s_A_offset, s_A_offset, (tile_m * k - k_chunk) * 4)

    def push_A(v_a: VRegs) -> None:
        """Reads the next 4 rows of the tile from LDS to v_a, in the order of the fma: all rows of a column, then the next column."""
        nonlocal A_rd_pos
        pending_A.append(v_a)
        I.ds_read_b128(v_a, v_A_lds_rd_addr, lds_A.start + A_rd_pos)
        func.instructions[-1].comment(f"lgkm: {len(pending_A)}")
        A_rd_pos += 16

    def push_B(v_b: VRegs) -> None:
        """Loads the next row of B, row i: v_b[c] = B[i][col0 + c]"""
        pending_B.append(v_b)
        for c in range(0, tile_n, 4):
            I.buffer_load_dwordx4(v_b[c:c + 4], v_col_addr, s_B_buf, s_B_offset, offen=1, offset12=c * 4)
        func.instructions[-1].comment(f"vm: {len(pending_B) * tile_n // 4}")
        I.s_add_u32(s_B_offset, s_B_offset, n * 4)
        I.s_min_u32(s_B_offset, s_B_offset, (k - 1) * n * 4) # push_B also runs when B has no row left. Then s_B_offset stays at the last row and the load reads this row again. Without the limit the load reads memory behind B: buffer_load does not check soffset (CDNA3 spec 9.1.5.1 Range Checking)

    # Chunk 0 of the A tile and the first B_bufs rows of B load from memory
    A_stage_load()
    for v_b in v_B:
        push_B(v_b)
    I.s_mov_b32(s_chunk_cnt, k // k_chunk)

    I.label("chunk_loop")
    # The chunk goes from v_A_stage to LDS
    I.s_waitcnt(vmcnt_sat(len(pending_B) * tile_n // 4)) # waits for v_A_stage. The requests for the rows of B came after it
    for j in range(stage_cols):
        for r in range(0, tile_m, 4):
            I.ds_write_b128(v_A_lds_wr_addr, v_A_stage[j * tile_m + r:j * tile_m + r + 4], lds_A[j * workgroup_size] + r * 4)
    I.s_waitcnt(lgkmcnt(0))
    I.s_cmp_eq_u32(s_chunk_cnt, 1)
    I.s_cbranch_scc1("last_chunk") # no stage load after the last chunk, its soffset would be past the end of A
    A_stage_load() # the next chunk. It loads while the wave waits at the barrier and computes this chunk
    I.label("last_chunk")
    I.s_barrier() # the other waves of the workgroup wrote their columns

    # The first A_bufs columns of the chunk load from LDS
    I.v_mov_b32(v_A_lds_rd_addr, 0)
    for v_a in v_A:
        push_A(v_a)
    I.s_mov_b32(s_k_cnt, k_chunk)

    I.label("k_loop")
    # One column of the chunk: the fma of a column of the A tile with its row of B, 4 rows of the tile at a time.
    # The registers of a column repeat after A_bufs columns for A and after B_bufs columns for B.
    # The Python loop emits columns until pending_A and pending_B are the same as at the label. Then the s_waitcnt are right for every iteration
    at_k_loop: tuple[list[VRegs], list[VRegs]] = (list(pending_A), list(pending_B))
    k_loop_A_rd_pos: int = A_rd_pos
    k_loop_steps: int = 0 # columns of the chunk per iteration
    while k_loop_steps == 0 or (pending_A, pending_B) != at_k_loop:
        v_b: VRegs = pending_B.pop(0)
        vm: int = len(pending_B) * tile_n // 4 # buffer loads after the ones of v_b
        for r in range(0, tile_m, 4):
            v_a: VRegs = pending_A.pop(0)
            lgkm: int = len(pending_A) # ds_read after the one of v_a
            I.s_waitcnt(lgkmcnt_sat(lgkm) & vmcnt_sat(vm) if r == 0 else lgkmcnt_sat(lgkm))
            func.instructions[-1].comment(f"{v_a} ready" + (f", {v_b} ready" if r == 0 else ""))
            for i in range(4):
                for c in range(tile_n):
                    I.v_fma_f32(v_C[(r + i) * tile_n + c], v_a[i], v_b[c], v_C[(r + i) * tile_n + c])
            push_A(v_a) # no later fma reads v_a
        push_B(v_b)
        k_loop_steps += 1
    assert k_chunk % k_loop_steps == 0
    I.v_add_u32(v_A_lds_rd_addr, A_rd_pos - k_loop_A_rd_pos, v_A_lds_rd_addr)
    A_rd_pos = k_loop_A_rd_pos
    I.s_sub_u32(s_k_cnt, s_k_cnt, k_loop_steps)
    I.s_cmp_lg_u32(s_k_cnt, 0)
    I.s_cbranch_scc1("k_loop")

    # The end of the chunk
    I.s_waitcnt(lgkmcnt(0)) # waits for the reads past the chunk. Nothing uses them
    pending_A.clear()
    A_rd_pos = 0
    I.s_barrier() # all waves have read the tile. The next chunk can overwrite it
    I.s_sub_u32(s_chunk_cnt, s_chunk_cnt, 1)
    I.s_cmp_lg_u32(s_chunk_cnt, 0)
    I.s_cbranch_scc1("chunk_loop")

    # C goes to memory, one row of the tile after the other
    I.s_waitcnt(vmcnt(0)) # waits for the rows of B that the kernel requested ahead of the last column. Nothing uses them
    for r in range(tile_m):
        for c in range(0, tile_n, 4):
            I.buffer_store_dwordx4(v_C[r * tile_n + c:r * tile_n + c + 4], v_col_addr, s_C_buf, s_C_offset, offen=1, offset12=c * 4)
        I.s_add_u32(s_C_offset, s_C_offset, n * 4)

    func.set_lds_size(lds.max_allocated)
    I.s_endpgm()
    tracker.stop()

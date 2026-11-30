# Copyright Advanced Micro Devices, Inc.
# SPDX-License-Identifier: MIT

"""GEMM kernel with MFMA for CDNA4 (gfx950): C[m][n] BF16 = A[m][k] FP8 @ B[k][n] FP8. FP8 is E4M3 (CDNA4 spec 7.3).

gemm_fp8_4w   a workgroup of 4 waves computes 256 x 256 elements of C. LDS holds two steps of 128 bytes of its rows of A and of its columns of B. Takes B transposed

samples/gemm_tile.py launches the kernel and checks C.
"""

from typing import Sequence

from superasm.experimental.kernel_tracker import LDSConfig
from superasm.gen.cdna4_isa import CDNA4, DbgOptions, Function, MatrixFormat, SGprWorkGroupID, VGprWorkItemID, kernel, lgkmcnt, vmcnt
from superasm.gen.cdna4_regs import m0
from superasm.regs import AccReg, AccRegs, SReg, SRegs, VReg, VRegs
from superasm.std.gpr_allocator import AccGprAllocator, SGprAllocator, VGprAllocator, accgpr_alloc, sgpr_alloc, vgpr_alloc
from superasm.std.lds_allocator import Lds, LdsAllocator

type HalfTile = tuple[int, int, int] # (0 for a or 1 for b, LDS buffer, half)

@kernel(workgroup_size=256, enable_tid=VGprWorkItemID.X, enable_bid=SGprWorkGroupID.X, dbg_options=DbgOptions.EmitDwarfDebugLineInfo)
def gemm_fp8_4w(func: Function, m: int, n: int, k: int) -> None:
    """C[m][n] BF16 = a[m][k] FP8 @ b[n][k]^T FP8 with v_mfma_f32_16x16x128_f8f6f4. a, b and C are row major.

    A workgroup has 2 x 2 waves and computes 256 x 256 elements of C. Wave (wave_m, wave_n) computes 4 tiles of 64 x 64 in AccVGPRs: tile (i, j) has the rows from i * 128 + wave_m * 64 on and the columns from j * 128 + wave_n * 64 on.
    A step: 128 bytes of the 256 rows of a and of the 256 rows of b of the workgroup. A half tile: 128 of these rows. LDS has 2 buffers, each holds the 4 half tiles of a step.
    A cluster: the 16 MFMA of a step for a tile of C. Between them the wave loads its part of a half tile for the step after the next one, and reads its 64 rows of a half tile from LDS to registers.

    Memory to LDS: buffer_load with lds=1. 8 lanes load the 128 bytes of a row.
    LDS to registers: ds_read_b128.
    C to memory: buffer_store_short_d16_hi stores the upper 16 bits of an fp32.

    Launch with grid (m / 256 * (n / 256), 1, 1)."""
    A: int = 0
    B: int = 1
    steps: int = k // 128
    tiles_m: int = m // 256 # workgroup tiles in a column of C
    tiles_n: int = n // 256 # in a row
    assert m % 1024 == 0 and n >= 512 and n & (n - 1) == 0 and k % 128 == 0 and steps >= 2
    I: CDNA4 = CDNA4(func)
    s: SGprAllocator = sgpr_alloc()
    v: VGprAllocator = vgpr_alloc()
    a: AccGprAllocator = accgpr_alloc()
    lds_config: LDSConfig = LDSConfig.cdna4()
    lds: LdsAllocator = LdsAllocator(size=lds_config.size, banks=lds_config.banks)

    # the ABI sets these registers
    kargptr: SRegs = s.alloc(2, align=2, name="kargptr")
    s_bid_x: SReg = s.alloc(name="s_bid_x")
    v_tid: VReg = v.alloc(name="v_tid")

    s_A_buf: SRegs = s.alloc(4, align=4, name="s_A_buf")
    s_B_buf: SRegs = s.alloc(4, align=4, name="s_B_buf")
    s_C_buf: SRegs = s.alloc(4, align=4, name="s_C_buf")
    func.ld_srsrc("a", s_A_buf, kargptr)
    func.ld_srsrc("b", s_B_buf, kargptr)
    func.ld_srsrc("c", s_C_buf, kargptr)

    # A half tile in LDS has 128 rows of 128 bytes. A part: 16 bytes of a row. LDS row r has the 8 parts of its row in the order part ^ (r % 16 // 2).
    # Then the 64 lanes of a ds_read_b128 read every LDS bank 4 times: LDS has 64 banks of 4 bytes (CDNA4 spec 11)
    lds_A: Lds = lds.alloc(element_size=128 * 128, elements=4, name="lds_A") # [buffer * 2 + half]
    lds_B: Lds = lds.alloc(element_size=128 * 128, elements=4, name="lds_B")

    s_A_offset: SRegs = s.alloc(2, name="s_A_offset") # [half]: byte offset in a of the next step to load of the first row of the half tile
    s_B_offset: SRegs = s.alloc(2, name="s_B_offset") # the same in b
    s_C_offset: SReg = s.alloc(name="s_C_offset") # byte offset in C of the first element of the workgroup
    s_wave_lds: SReg = s.alloc(name="s_wave_lds") # LDS offset of a load of this wave from the same load of wave 0
    # Load i of a half tile: lane l of wave w loads 16 bytes to LDS at M0 + l * 16, M0 is the half tile + i * 4096 + w * 1024. So thread tid loads part tid % 8 of LDS row i * 32 + tid // 8
    v_load: VRegs = v.alloc(4, name="v_load") # [i]: byte offset of these 16 bytes from the first row of the half tile. The rows of a and of b have k bytes
    # The 8 registers of a block of 16 rows: lane l has the parts l // 16 and l // 16 + 4 of row l % 16. A ds_read_b128 reads a part. a and b have the same order of the bytes in a lane
    v_A_lds: VRegs = v.alloc(2, name="v_A_lds") # [0]: LDS offset in a half tile of part l // 16 of row l % 16 of block 0 of this wave. [1]: the same for part l // 16 + 4
    v_B_lds: VRegs = v.alloc(2, name="v_B_lds") # the same, plus lds_B[0]: the offset of a DS instruction has 16 bits
    v_C_addr: VReg = v.alloc(name="v_C_addr") # byte offset in the workgroup tile of C of the element that this lane stores from register 0 of block (0, 0) of tile (0, 0)

    I.s_waitcnt(lgkmcnt(0)) # s_A_buf, s_B_buf and s_C_buf are loaded
    kargptr.free()
    del kargptr
    I.v_readfirstlane_b32(s_wave_lds, v_tid)
    I.s_lshr_b32(s_wave_lds, s_wave_lds, 6)
    I.s_lshl_b32(s_wave_lds, s_wave_lds, 10) # a load of a wave has 64 * 16 bytes
    # The workgroup. wg = bid_x % 8 * (workgroups / 8) + bid_x / 8: the workgroups with the same bid_x % 8 have consecutive wg.
    # 4 * tiles_n consecutive wg compute 4 row tiles of C: wg % 4 is the row tile of the 4, wg / 4 % tiles_n is the column tile
    with s.alloc(name="s_wg") as s_wg, s.alloc(name="s_tile_m") as s_tile_m, s.alloc(name="s_tile_n") as s_tile_n:
        I.s_and_b32(s_tile_m, s_bid_x, 7)
        I.s_mul_i32(s_tile_m, s_tile_m, tiles_m * tiles_n // 8)
        I.s_lshr_b32(s_wg, s_bid_x, 3)
        I.s_add_u32(s_wg, s_wg, s_tile_m)
        I.s_lshr_b32(s_tile_m, s_wg, (4 * tiles_n).bit_length() - 1) # tiles_n is a power of two
        I.s_lshl_b32(s_tile_m, s_tile_m, 2)
        I.s_and_b32(s_tile_n, s_wg, 3)
        I.s_or_b32(s_tile_m, s_tile_m, s_tile_n)
        I.s_lshr_b32(s_tile_n, s_wg, 2)
        I.s_and_b32(s_tile_n, s_tile_n, tiles_n - 1)
        I.s_mul_i32(s_A_offset[0], s_tile_m, 256 * k)
        I.s_add_u32(s_A_offset[1], s_A_offset[0], 128 * k)
        I.s_mul_i32(s_B_offset[0], s_tile_n, 256 * k)
        I.s_add_u32(s_B_offset[1], s_B_offset[0], 128 * k)
        I.s_mul_i32(s_C_offset, s_tile_m, 256 * n)
        I.s_lshl_b32(s_tile_n, s_tile_n, 8)
        I.s_add_u32(s_C_offset, s_C_offset, s_tile_n)
        I.s_lshl_b32(s_C_offset, s_C_offset, 1)
    # the thread: tid = (wave_m * 2 + wave_n) * 64 + lane
    with v.alloc(name="v_row") as v_row, v.alloc(name="v_part") as v_part, v.alloc(name="v_bits") as v_bits:
        # loads: LDS row tid // 8 gets its part tid % 8 from part tid % 8 ^ (tid // 8 % 16 // 2) of the row in memory
        I.v_lshrrev_b32(v_row, 3, v_tid)
        I.v_lshrrev_b32(v_part, 4, v_tid)
        I.v_xor_b32(v_part, v_part, v_tid)
        I.v_and_b32(v_part, 7, v_part)
        I.v_mul_u32_u24(v_load[0], k, v_row)
        I.v_mad_u32_u24(v_load[0], v_part, 16, v_load[0])
        for i in range(1, 4):
            I.v_add_u32(v_load[i], i * 32 * k, v_load[0])
        # LDS: part lane // 16 of row lane % 16 is at part lane // 16 ^ (lane % 16 // 2) of the LDS row. Part lane // 16 + 4 is 64 bytes after or before it
        I.v_and_b32(v_row, 15, v_tid)
        I.v_lshrrev_b32(v_part, 1, v_row)
        I.v_bfe_u32(v_bits, v_tid, 4, 2)
        I.v_xor_b32(v_part, v_part, v_bits)
        I.v_lshlrev_b32(v_row, 7, v_row)
        I.v_mad_u32_u24(v_row, v_part, 16, v_row)
        I.v_bfe_u32(v_bits, v_tid, 7, 1) # wave_m
        I.v_lshlrev_b32(v_bits, 13, v_bits) # the wave has the rows from wave_m * 64 on of a half tile of a
        I.v_add_u32(v_A_lds[0], v_row, v_bits)
        I.v_xor_b32(v_A_lds[1], 64, v_A_lds[0])
        I.v_bfe_u32(v_bits, v_tid, 6, 1) # wave_n
        I.v_lshlrev_b32(v_bits, 13, v_bits) # the rows from wave_n * 64 on of a half tile of b
        I.v_add_u32(v_B_lds[0], v_row, v_bits)
        I.v_add_u32(v_B_lds[0], lds_B[0], v_B_lds[0])
        I.v_xor_b32(v_B_lds[1], 64, v_B_lds[0])
        # C: A is the first source of the MFMA. So register r of a block has row lane // 16 * 4 + r and column lane % 16 of the block
        I.v_bfe_u32(v_row, v_tid, 7, 1)
        I.v_lshlrev_b32(v_row, 4, v_row)
        I.v_bfe_u32(v_bits, v_tid, 4, 2)
        I.v_add_u32(v_row, v_row, v_bits)
        I.v_lshlrev_b32(v_row, 2, v_row) # wave_m * 64 + lane // 16 * 4
        I.v_mul_u32_u24(v_C_addr, n, v_row)
        I.v_and_b32(v_bits, 64 + 15, v_tid) # wave_n * 64 + lane % 16
        I.v_add_u32(v_C_addr, v_C_addr, v_bits)
        I.v_lshlrev_b32(v_C_addr, 1, v_C_addr)
    s_bid_x.free()
    v_tid.free()
    del s_bid_x, v_tid # no use after free

    a_C: list[list[AccRegs]] = [[a.alloc(64, align=4, name=f"a_C[{i}][{j}]") for j in range(2)] for i in range(2)] # [i][j]: tile (i, j) of C. MFMA w of a cluster computes its block divmod(w, 4) in [w * 4:][:4]
    v_A: list[VRegs] = [v.alloc(32, align=4, name=f"v_A[{i}]") for i in range(2)] # [half]: the 64 rows of the wave of a half tile of a. Block i of 16 rows is [i * 8:][:8]
    v_B: list[VRegs] = [v.alloc(32, align=4, name=f"v_B[{j}]") for j in range(2)] # the same of b
    s_loop_cnt: SReg = s.alloc(name="s_loop_cnt") # iterations of the loop to go

    lds_L: list[Lds] = [lds_A, lds_B]
    s_buf: list[SRegs] = [s_A_buf, s_B_buf]
    s_offset: list[SRegs] = [s_A_offset, s_B_offset]
    v_lds: list[VRegs] = [v_A_lds, v_B_lds]
    v_lds_base: list[int] = [0, lds_B[0]] # LDS address that is in v_lds
    v_AB: list[list[VRegs]] = [v_A, v_B]

    def set_m0(tile: HalfTile, i: int) -> None:
        """M0 for load i of a half tile. 1 wait state before the load: SALU writes M0, then a load to LDS reads M0 (LLVM GCNHazardRecognizer.cpp, checkReadM0Hazards)."""
        x, buffer, half = tile
        I.s_add_u32(m0, s_wave_lds, lds_L[x][buffer * 2 + half] + i * 4096)

    def load(tile: HalfTile, i: int) -> None:
        """Emits load i of a half tile. After the last load: the offset of the half tile is that of the next step."""
        x, _, half = tile
        I.buffer_load_dwordx4(None, v_load[i], s_buf[x], s_offset[x][half], offen=1, lds=1)
        if i == 3:
            I.s_add_u32(s_offset[x][half], s_offset[x][half], 128)

    def read(tile: HalfTile, block: int, part: int) -> None:
        """Emits one of the two ds_read_b128 of a block of 16 rows of a half tile."""
        x, buffer, half = tile
        I.ds_read_b128(v_AB[x][half][block * 8 + part * 4:block * 8 + part * 4 + 4], v_lds[x][part], lds_L[x][buffer * 2 + half] - v_lds_base[x] + block * 16 * 128)

    def read_tile(tile: HalfTile) -> None:
        for block in range(4):
            read(tile, block, 0)
            read(tile, block, 1)

    def mfma(i: int, j: int, w: int) -> None:
        """MFMA w of tile (i, j) of C: block (w // 4, w % 4) += block w // 4 of v_A[i] x block w % 4 of v_B[j]."""
        a_c: Sequence[AccReg] = a_C[i][j][w * 4:w * 4 + 4]
        I.v_mfma_f32_16x16x128_f8f6f4(a_c, v_A[i][w // 4 * 8:w // 4 * 8 + 8], v_B[j][w % 4 * 8:w % 4 * 8 + 8], a_c, cbsz=MatrixFormat.FP8_E4M3, blgp=MatrixFormat.FP8_E4M3)

    def cluster(i: int, j: int, to_lds: HalfTile, to_regs: HalfTile) -> None:
        """The 16 MFMA of tile (i, j) of C. Between them: the 4 loads of to_lds and the 8 ds_read_b128 of to_regs. An MFMA is the wait state of set_m0."""
        first_after: tuple[int, ...] = (1, 3, 7, 11) # [b]: load b and the first ds_read_b128 of block b follow this MFMA
        second_after: tuple[int, ...] = (2, 5, 9, 13) # [b]: the second ds_read_b128 of block b follows this MFMA
        for w in range(16):
            if w in first_after:
                set_m0(to_lds, first_after.index(w))
            mfma(i, j, w)
            if w in first_after:
                load(to_lds, first_after.index(w))
                read(to_regs, first_after.index(w), 0)
            if w in second_after:
                read(to_regs, second_after.index(w), 1)

    # The buffer_load return in order (CDNA4 spec 4.4). A wave has 16 of them for a step: 4 for every half tile, in the order (A, 0), (B, 0), (B, 1), (A, 1).
    # A wave has requested the steps up to t + 1 at the start of step t. There s_waitcnt(vmcnt(16)) waits for the loads of step t.
    # A load to a half tile follows an s_barrier that all waves pass after they have read the old bytes of the half tile
    def step(buffer: int) -> None:
        """A step t with its bytes in this LDS buffer. Loads step t + 2 to the same buffer. v_A[0] and v_B[0] have step t. After it they have step t + 1."""
        I.s_waitcnt(lgkmcnt(0) & vmcnt(16))
        I.s_barrier()
        cluster(0, 0, (A, buffer, 0), (B, buffer, 1))
        I.s_waitcnt(lgkmcnt(0))
        cluster(0, 1, (B, buffer, 0), (A, buffer, 1))
        I.s_waitcnt(lgkmcnt(0) & vmcnt(16)) # 8 loads of step t + 2 are requested. The half tiles (A, 0) and (B, 0) of step t + 1 are in LDS
        I.s_barrier()
        cluster(1, 0, (B, buffer, 1), (A, 1 - buffer, 0))
        cluster(1, 1, (A, buffer, 1), (B, 1 - buffer, 0))

    def mfmas(i: int, j: int) -> None:
        for w in range(16):
            mfma(i, j, w)

    def step_without_loads(buffer: int, later: int) -> None:
        """The tiles (0, 0) and (0, 1) of C of a step with its bytes in this LDS buffer. later: loads of the wave after those of this step."""
        I.s_waitcnt(lgkmcnt(0) & vmcnt(later))
        I.s_barrier()
        read_tile((B, buffer, 1))
        mfmas(0, 0)
        I.s_waitcnt(lgkmcnt(0))
        read_tile((A, buffer, 1))
        mfmas(0, 1)

    # the steps 0 and 1 go from memory to LDS
    for buffer in range(2):
        for tile in ((A, buffer, 0), (B, buffer, 0), (B, buffer, 1), (A, buffer, 1)):
            for i in range(4):
                set_m0(tile, i)
                I.s_nop(0) # the wait state of set_m0
                load(tile, i)
        if buffer == 0:
            for tile_C in a_C[0] + a_C[1]:
                for a_c in tile_C:
                    I.v_accvgpr_write_b32(a_c, 0)
    I.s_waitcnt(vmcnt(28)) # (A, 0) of step 0 is in LDS
    I.s_barrier()
    read_tile((A, 0, 0))
    I.s_waitcnt(vmcnt(24)) # (B, 0) of step 0
    I.s_barrier()
    read_tile((B, 0, 0))

    # The loop has two steps: the LDS addresses repeat after 2 steps. The last two steps are after the loop: they have no step to load
    if steps - 2 >= 2:
        I.s_mov_b32(s_loop_cnt, (steps - 2) // 2)
        I.label("loop")
        step(0)
        step(1)
        I.s_sub_u32(s_loop_cnt, s_loop_cnt, 1)
        I.s_cmp_lg_u32(s_loop_cnt, 0)
        I.s_cbranch_scc1("loop")
    if steps % 2 == 1:
        step(0)
    step_without_loads(steps % 2, 16)
    I.s_waitcnt(lgkmcnt(0) & vmcnt(8)) # the half tiles (A, 0) and (B, 0) of the last step are in LDS
    I.s_barrier()
    read_tile((A, 1 - steps % 2, 0))
    mfmas(1, 0)
    read_tile((B, 1 - steps % 2, 0))
    mfmas(1, 1)
    step_without_loads(1 - steps % 2, 0)
    I.s_waitcnt(lgkmcnt(0))
    mfmas(1, 0)
    mfmas(1, 1)

    # C goes to memory. A buffer_store_short_d16_hi of a wave stores 16 columns of 4 rows: one register of a block
    row: int = 0 # row of the workgroup tile at s_C_offset
    for i in range(2):
        for block_m in range(4):
            for r in range(4):
                if i * 128 + block_m * 16 + r > row:
                    I.s_add_u32(s_C_offset, s_C_offset, (i * 128 + block_m * 16 + r - row) * n * 2)
                    row = i * 128 + block_m * 16 + r
                for j in range(2):
                    for block_n in range(4):
                        I.buffer_store_short_d16_hi(a_C[i][j][(block_m * 4 + block_n) * 4 + r], v_C_addr, s_C_buf, s_C_offset, offen=1, offset12=(j * 128 + block_n * 16) * 2)

    func.set_lds_size(lds.max_allocated)
    I.s_endpgm()

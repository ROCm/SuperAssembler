# Copyright Advanced Micro Devices, Inc.
# SPDX-License-Identifier: MIT

"""
FP8 GEMM - 256x256x128, 8 waves, MFMA 16x16x32.
Target: AMD MI300X (CDNA3, gfx942).  ~910 TFLOPS at 8192^3.

C[M,N] = A[M,K] * B_T[N,K],  FP8 (E4M3 FNUZ) -> FP32 accumulate -> BF16 output.
Grid: (N/256, M/256, 1), Block: (512, 1, 1)

Architecture
~~~~~~~~~~~~
8 wavefronts (512 threads) per workgroup, arranged as a 2x4 grid over the
256x256 output tile.  Each wave owns a 128x64 sub-tile and executes
8x4 = 32 MFMA 16x16x32 instructions per K-phase, with 4 K-phases per
BK=128 tile.

Two waves share each SIMD (2 waves/SIMD on 4 SIMDs/CU).  While one wave
stalls on LDS or VMEM, the hardware switches to the other - this "ping-pong"
overlap is the primary latency-hiding mechanism and the reason 8 waves
outperform 4 waves without hand-scheduled ISA.

Memory
~~~~~~
Global loads use buffer_load_dwordx4 via Shader Resource Descriptors (SRDs).
Each pair of threads cooperates to load one 128-byte row (64 bytes each),
giving 4x dwordx4 = 16 VGPRs of load buffer per matrix.

LDS uses an 8-byte XOR swizzle: store address bits are XORed with
(row & 0xF) << 3, spreading consecutive rows across all 32 banks.  Both
store and read addresses are precomputed once in the prologue and reused
across all K-tiles - the main loop has zero VALU for LDS addressing.

Fragment reads use ds_read2st64_b64, which reads two non-contiguous 8-byte
values in a single instruction, halving LDS read traffic compared to
ds_read_b64.

Compute scheduling
~~~~~~~~~~~~~~~~~~
Each K-phase uses double-buffered fragments (CUR/NXT).  While MFMAs execute
on the current fragments, ds_reads prefetch the next phase's data.  The
~20-cycle LDS read latency is hidden behind ~64 cycles of MFMA execution
(4 MFMAs x 16 cycles each at the 16x16x32 throughput).

The interleaving pattern scatters 6 ds_reads across 8 MFMA rows: reads are
placed after rows 0-5, leaving rows 6-7 read-free for the pipeline to drain.

No s_setprio hints - the hardware scheduler performs better without forced
wave priority on CDNA3 (measured: removing s_setprio gained +4 TFLOPS).

Store
~~~~~
FP32->BF16 truncation via global_store_short_d16_hi (stores upper 16 bits of
each FP32 dword).  The output pointer is computed once and advanced
incrementally across all 32 MFMA tiles - no per-tile multiply.
"""

from superasm.gen.cdna3_isa import *

# Tile dimensions
BM: int = 256
BN: int = 256
BK: int = 128
MMA_M: int = 16
MMA_N: int = 16
MMA_K: int = 32
WM: int = 128                             # per-wave M sub-tile
WN: int = 64                              # per-wave N sub-tile (8 waves = 2x4 grid)
TILES_M: int = WM // MMA_M               # 8 MFMA tiles along M per wave
TILES_N: int = WN // MMA_N               # 4 MFMA tiles along N per wave
NUM_MMA_K: int = BK // MMA_K             # 4 K-phases per tile
THREADS: int = 512

# LDS layout: [A tile | B tile], each BM*BK = 32 KB
LDS_A_SIZE: int = BM * BK
LDS_B_OFFSET: int = LDS_A_SIZE
LDS_TOTAL: int = 2 * LDS_A_SIZE
SRD_CONFIG: int = 0x20000

# ds_read2st64 stride units: rows of MMA_M (or MMA_N) * BK bytes, in 512-byte units
LDS_A_ROW_STRIDE: int = (MMA_M * BK) // 512   # 4
LDS_B_ROW_STRIDE: int = (MMA_N * BK) // 512   # 4

@kernel(
    workgroup_size=THREADS,
    lds_size=LDS_TOTAL,
    enable_tid=VGprWorkItemID.X,
    enable_bid=SGprWorkGroupID.X | SGprWorkGroupID.Y,
    dbg_options=DbgOptions.Non
)
def gemm_fp8_8w(func: Function, args: dict | None = None) -> None:
    s: SRegFile = sregs(102)
    v: VRegFile = vregs(256)
    acc: AccRegFile = accregs(256)
    vcc: Vcc = Vcc()

    # --- SGPRs ---
    # s[0:1] = kernarg pointer (hardware), s[2:3] = workgroup IDs (hardware)
    kargprt: SRegs = s[0:1]
    bid_x: SReg = s[2]
    bid_y: SReg = s[3]
    ptr_A: Sequence[SReg] = s[4:5]
    ptr_BT: Sequence[SReg] = s[6:7]
    ptr_C: Sequence[SReg] = s[8:9]
    s_M: SReg = s[10]
    s_K: SReg = s[11]
    s_N: SReg = s[12]
    s_tmp0: SReg = s[13]
    s_tmp1: SReg = s[14]
    s_loop: SReg = s[15]
    s_num_k_tiles: SReg = s[16]
    s_col_rewind: SReg = s[17]      # (TILES_N-1) * MMA_N * 2 bytes, for store loop
    s_k_offset: SReg = s[18]
    srd_A: Sequence[SReg] = s[20:23]
    srd_B: Sequence[SReg] = s[24:27]

    # --- VGPRs ---
    # Thread decomposition
    tid: VReg = v[0]
    v_wave_id: VReg = v[1]          # tid >> 6 (0..7)
    v_lane: VReg = v[2]             # tid & 63
    v_wave_row: VReg = v[3]         # wave_id >> 2 (0..1, selects M half)
    v_wave_col: VReg = v[4]         # wave_id & 3 (0..3, selects N quarter)
    v_lane_row: VReg = v[5]         # lane & 15 (MFMA output row within 16x16)
    v_lane_koff: VReg = v[6]        # (lane >> 4) << 3: K offset within 32-byte chunk
    v_read_xor: VReg = v[7]         # lane_row << 3: XOR mask for bank-conflict-free reads

    # Precomputed LDS store addresses - 8 VGPRs, one per ds_write_b64
    v_lds_store: Sequence[VReg] = v.block(8, 8)   # v[8:15]
    v_gmem_offset: VReg = v[16]     # voffset for buffer_load (row*K + col)
    v_tmp: VReg = v[17]

    # Global load buffers: 4x dwordx4 = 16 VGPRs per matrix
    GBUF_A: int = 18                # v[18:33]
    GBUF_B: int = 34                # v[34:49]

    # Double-buffered LDS read fragments (ping-pong between CUR/NXT)
    FRAG_A_CUR: int = 50            # v[50:65], 8 MFMAs x 2 regs = 16
    FRAG_B_CUR: int = 66            # v[66:73], 4 MFMAs x 2 regs = 8
    FRAG_A_NXT: int = 74            # v[74:89]
    FRAG_B_NXT: int = 90            # v[90:97]

    # Precomputed LDS read base addresses, one per K-phase
    v_lds_rd_a: Sequence[VReg] = v[98:101]
    v_lds_rd_b: Sequence[VReg] = v[102:105]

    v_store_addr: Sequence[VReg] = v[106:107]   # 64-bit C output pointer
    v_tmp0: VReg = v[108]
    v_tmp1: VReg = v[109]
    v_tmp2: VReg = v[110]
    v_tmp3: VReg = v[111]

    # acc[0:127] - 32 MFMA outputs x 4 FP32 regs each

    # =====================================================================
    # Emit helpers
    # =====================================================================

    def emit_global_load() -> None:
        """Load one BK-wide strip of A and B_T via buffer SRDs."""
        for i in range(4):
            buffer_load_dwordx4(v[GBUF_A + i*4 : GBUF_A + i*4 + 3],
                               v_gmem_offset, srd_A, s_k_offset,
                               offen=1, offset12=i*16)
        for i in range(4):
            buffer_load_dwordx4(v[GBUF_B + i*4 : GBUF_B + i*4 + 3],
                               v_gmem_offset, srd_B, s_k_offset,
                               offen=1, offset12=i*16)

    def emit_lds_store() -> None:
        """Store loaded data to LDS using precomputed addresses (zero VALU)."""
        for j in range(8):
            ds_write_b64(v_lds_store[j],
                        v[GBUF_A + j*2 : GBUF_A + j*2 + 1])
        for j in range(8):
            ds_write_b64(v_lds_store[j],
                        v[GBUF_B + j*2 : GBUF_B + j*2 + 1],
                        offset16=LDS_B_OFFSET)

    def emit_lds_reads_a(frag_base: int, k_phase: int) -> None:
        """Read A fragments for all TILES_M rows at given K-phase."""
        for pair in range(TILES_M // 2):
            o0: int = pair * 2 * LDS_A_ROW_STRIDE
            o1: int = o0 + LDS_A_ROW_STRIDE
            ds_read2st64_b64(v[frag_base + pair*4 : frag_base + pair*4 + 3],
                            v_lds_rd_a[k_phase], offset0=o0, offset1=o1)

    def emit_lds_reads_b(frag_base: int, k_phase: int) -> None:
        """Read B fragments for all TILES_N columns at given K-phase."""
        for pair in range(TILES_N // 2):
            o0: int = pair * 2 * LDS_B_ROW_STRIDE
            o1: int = o0 + LDS_B_ROW_STRIDE
            ds_read2st64_b64(v[frag_base + pair*4 : frag_base + pair*4 + 3],
                            v_lds_rd_b[k_phase], offset0=o0, offset1=o1)

    def emit_mfma_all(a_base: int, b_base: int) -> None:
        """Emit all 8x4 = 32 MFMAs for one K-phase (no interleaving)."""
        for i in range(TILES_M):
            for j in range(TILES_N):
                acc_idx: int = (i * TILES_N + j) * 4
                v_mfma_f32_16x16x32_fp8_fp8(
                    acc[acc_idx : acc_idx + 3],
                    v[a_base + i*2 : a_base + i*2 + 1],
                    v[b_base + j*2 : b_base + j*2 + 1],
                    acc[acc_idx : acc_idx + 3]
                )

    def emit_mfma_row(a_base: int, b_base: int, row: int) -> None:
        """Emit TILES_N MFMAs for a single A-row against all B columns."""
        for j in range(TILES_N):
            acc_idx: int = (row * TILES_N + j) * 4
            v_mfma_f32_16x16x32_fp8_fp8(
                acc[acc_idx : acc_idx + 3],
                v[a_base + row*2 : a_base + row*2 + 1],
                v[b_base + j*2 : b_base + j*2 + 1],
                acc[acc_idx : acc_idx + 3]
            )

    def emit_read_a_pair(frag_base: int, k_phase: int, pair: int) -> None:
        o0: int = pair * 2 * LDS_A_ROW_STRIDE
        o1: int = o0 + LDS_A_ROW_STRIDE
        ds_read2st64_b64(v[frag_base + pair*4 : frag_base + pair*4 + 3],
                        v_lds_rd_a[k_phase], offset0=o0, offset1=o1)

    def emit_read_b_pair(frag_base: int, k_phase: int, pair: int) -> None:
        o0: int = pair * 2 * LDS_B_ROW_STRIDE
        o1: int = o0 + LDS_B_ROW_STRIDE
        ds_read2st64_b64(v[frag_base + pair*4 : frag_base + pair*4 + 3],
                        v_lds_rd_b[k_phase], offset0=o0, offset1=o1)

    def emit_interleaved_phase(a_cur: int, b_cur: int,
                               a_nxt: int, b_nxt: int,
                               nxt_k_phase: int) -> None:
        """Execute MFMAs for current phase while prefetching next phase's fragments.
        ds_read latency (~20 cycles) is hidden behind MFMA execution (~64 cycles/4 MFMAs)."""
        emit_mfma_row(a_cur, b_cur, 0)
        emit_read_a_pair(a_nxt, nxt_k_phase, 0)

        emit_mfma_row(a_cur, b_cur, 1)
        emit_read_a_pair(a_nxt, nxt_k_phase, 1)

        emit_mfma_row(a_cur, b_cur, 2)
        emit_read_b_pair(b_nxt, nxt_k_phase, 0)

        emit_mfma_row(a_cur, b_cur, 3)
        emit_read_a_pair(a_nxt, nxt_k_phase, 2)

        emit_mfma_row(a_cur, b_cur, 4)
        emit_read_a_pair(a_nxt, nxt_k_phase, 3)

        emit_mfma_row(a_cur, b_cur, 5)
        emit_read_b_pair(b_nxt, nxt_k_phase, 1)

        emit_mfma_row(a_cur, b_cur, 6)
        emit_mfma_row(a_cur, b_cur, 7)

    def emit_pipelined_compute() -> None:
        """Execute all 4 K-phases with double-buffered fragment prefetch."""
        emit_lds_reads_a(FRAG_A_CUR, 0)
        emit_lds_reads_b(FRAG_B_CUR, 0)
        s_waitcnt(lgkmcnt(0))

        emit_interleaved_phase(FRAG_A_CUR, FRAG_B_CUR,
                               FRAG_A_NXT, FRAG_B_NXT, 1)
        s_waitcnt(lgkmcnt(0))

        emit_interleaved_phase(FRAG_A_NXT, FRAG_B_NXT,
                               FRAG_A_CUR, FRAG_B_CUR, 2)
        s_waitcnt(lgkmcnt(0))

        emit_interleaved_phase(FRAG_A_CUR, FRAG_B_CUR,
                               FRAG_A_NXT, FRAG_B_NXT, 3)
        s_waitcnt(lgkmcnt(0))

        # Last phase: no more reads to prefetch
        emit_mfma_all(FRAG_A_NXT, FRAG_B_NXT)

    # =====================================================================
    # Kernel body
    # =====================================================================

    # Declare and load kernel arguments
    func.ld_ptr64_const("A",     ptr_A,     kargprt)
    func.ld_ptr64_const("B_T",   ptr_BT,    kargprt)
    func.ld_ptr64("C",           ptr_C,     kargprt)
    func.ld_int32("dim_M",       s_M,       kargprt)
    func.ld_int32("dim_K",       s_K,       kargprt)
    func.ld_int32("dim_N",       s_N,       kargprt)
    s_waitcnt(lgkmcnt(0))

    # Decompose thread ID into wave/lane coordinates
    v_lshrrev_b32(v_wave_id, 6, tid)
    v_and_b32(v_lane, 63, tid)
    v_lshrrev_b32(v_wave_row, 2, v_wave_id)    # 2x4 wave grid: row = wave_id / 4
    v_and_b32(v_wave_col, 3, v_wave_id)         # col = wave_id % 4
    v_and_b32(v_lane_row, 15, v_lane)            # MFMA 16x16: row = lane % 16
    v_lshrrev_b32(v_lane_koff, 4, v_lane)        # K group = lane / 16
    v_lshlrev_b32(v_lane_koff, 3, v_lane_koff)   # * 8 bytes per FP8 group
    v_lshlrev_b32(v_read_xor, 3, v_lane_row)     # XOR mask for conflict-free LDS reads

    # Build buffer SRDs: base = matrix_ptr + tile_offset
    s_mul_i32(s_tmp0, bid_y, BM)
    s_mul_i32(s_tmp0, s_tmp0, s_K)
    s_add_u32(srd_A[0], ptr_A[0], s_tmp0)
    s_addc_u32(srd_A[1], ptr_A[1], 0)
    s_mov_b32(srd_A[2], 0xFFFFFFFF)
    s_mov_b32(srd_A[3], SRD_CONFIG)

    s_mul_i32(s_tmp0, bid_x, BN)
    s_mul_i32(s_tmp0, s_tmp0, s_K)
    s_add_u32(srd_B[0], ptr_BT[0], s_tmp0)
    s_addc_u32(srd_B[1], ptr_BT[1], 0)
    s_mov_b32(srd_B[2], 0xFFFFFFFF)
    s_mov_b32(srd_B[3], SRD_CONFIG)

    # Compute voffset for buffer_load: row * K + col_half
    # 2 threads share a row, each loading 64 bytes (half of BK=128)
    v_lshrrev_b32(v_tmp0, 1, tid)
    v_mul_lo_u32(v_gmem_offset, v_tmp0, s_K)
    v_and_b32(v_tmp0, 1, tid)
    v_lshlrev_b32(v_tmp0, 6, v_tmp0)
    v_add_u32_e64(v_gmem_offset, v_gmem_offset, v_tmp0)

    # Precompute LDS store addresses (constant across all K-tiles)
    # 8-byte XOR swizzle: addr = aRow*BK + (aHalf + j*8) ^ ((aRow & 0xF) << 3)
    # The XOR spreads consecutive rows across different 32-bank groups
    v_lshrrev_b32(v_tmp0, 1, tid)                 # aRow = tid / 2
    v_lshlrev_b32(v_tmp1, 7, v_tmp0)              # aRow * BK (BK=128)
    v_and_b32(v_tmp0, 0xF, v_tmp0)
    v_lshlrev_b32(v_tmp0, 3, v_tmp0)              # store_xor = (aRow & 0xF) << 3
    v_and_b32(v_tmp2, 1, tid)
    v_lshlrev_b32(v_tmp2, 6, v_tmp2)              # col_half = (tid & 1) * 64
    for j in range(8):
        v_add_u32(v_lds_store[j], j * 8, v_tmp2)
        v_xor_b32(v_lds_store[j], v_lds_store[j], v_tmp0)
        v_add_u32_e64(v_lds_store[j], v_tmp1, v_lds_store[j])

    s_lshr_b32(s_num_k_tiles, s_K, 7)             # K / BK

    # Zero accumulators
    v_mov_b32(v_tmp0, 0)
    for i in range(128):
        v_accvgpr_write_b32(acc[i], v_tmp0)

    # Precompute LDS read base addresses (constant across all K-tiles)
    # Each K-phase has its own base = wave_offset + lane_k_offset ^ read_xor
    v_lshlrev_b32(v_tmp0, 7, v_wave_row)           # wave_row * WM (=128)
    v_add_u32_e64(v_tmp0, v_tmp0, v_lane_row)
    v_lshlrev_b32(v_tmp0, 7, v_tmp0)               # * BK for A base
    v_lshlrev_b32(v_tmp1, 6, v_wave_col)            # wave_col * WN (=64)
    v_add_u32_e64(v_tmp1, v_tmp1, v_lane_row)
    v_lshlrev_b32(v_tmp1, 7, v_tmp1)               # * BK for B base
    v_add_u32(v_tmp1, LDS_B_OFFSET, v_tmp1)

    for k_phase in range(NUM_MMA_K):
        k_off: int = k_phase * MMA_K
        if k_off == 0:
            v_xor_b32(v_tmp2, v_lane_koff, v_read_xor)
        else:
            v_add_u32(v_tmp2, k_off, v_lane_koff)
            v_xor_b32(v_tmp2, v_tmp2, v_read_xor)
        v_add_u32_e64(v_lds_rd_a[k_phase], v_tmp0, v_tmp2)
        v_add_u32_e64(v_lds_rd_b[k_phase], v_tmp1, v_tmp2)

    # === Prologue: load first K-tile ===
    s_mov_b32(s_k_offset, 0)
    emit_global_load()
    s_waitcnt(vmcnt(0))
    emit_lds_store()
    s_waitcnt(lgkmcnt(0))
    s_barrier()

    s_cmp_le_u32(s_num_k_tiles, 1)
    s_cbranch_scc1("epilogue")

    # === Main loop: load next tile while computing current ===
    s_mov_b32(s_loop, 1)
    main_loop: Label = label("main_loop")

    s_add_u32(s_k_offset, s_k_offset, BK)
    emit_global_load()

    emit_pipelined_compute()

    s_waitcnt(vmcnt(0))
    s_barrier()
    emit_lds_store()
    s_waitcnt(lgkmcnt(0))
    s_barrier()

    s_add_u32(s_loop, s_loop, 1)
    s_cmp_lt_u32(s_loop, s_num_k_tiles)
    s_cbranch_scc1(main_loop)

    # === Epilogue: compute final tile ===
    label("epilogue")
    emit_pipelined_compute()

    # === Store results as BF16 ===
    # global_store_short_d16_hi stores upper 16 bits = FP32->BF16 truncation.
    # Address computed once, then advanced incrementally (no per-tile multiply).
    s_lshl_b32(s_tmp1, s_N, 1)                     # s_row_bytes = N * 2

    # base_row = bid_y*BM + wave_row*128 + (lane/16)*4
    s_mul_i32(s_tmp0, bid_y, BM)
    v_lshlrev_b32(v_tmp0, 7, v_wave_row)
    v_add_u32(v_tmp0, s_tmp0, v_tmp0)
    v_lshrrev_b32(v_tmp2, 4, v_lane)
    v_lshlrev_b32(v_tmp2, 2, v_tmp2)
    v_add_u32_e64(v_tmp0, v_tmp0, v_tmp2)

    # base_col = bid_x*BN + wave_col*64 + lane_row
    s_mul_i32(s_tmp0, bid_x, BN)
    v_lshlrev_b32(v_tmp1, 6, v_wave_col)
    v_add_u32(v_tmp1, s_tmp0, v_tmp1)
    v_add_u32_e64(v_tmp1, v_tmp1, v_lane_row)

    # First tile byte offset: (base_row * N + base_col) * 2
    v_mul_lo_u32(v_tmp3, v_tmp0, s_N)
    v_add_u32_e64(v_tmp3, v_tmp3, v_tmp1)
    v_lshlrev_b32(v_tmp3, 1, v_tmp3)

    v_mov_b32(v_store_addr[0], ptr_C[0])
    v_mov_b32(v_store_addr[1], ptr_C[1])
    v_add_co_u32(v_store_addr[0], vcc, v_store_addr[0], v_tmp3)
    v_addc_co_u32(v_store_addr[1], vcc, 0, v_store_addr[1], vcc)

    # Precompute stride SGPRs (all in bytes)
    s_mul_i32(s_tmp0, MMA_M, s_N)
    s_lshl_b32(s_tmp0, s_tmp0, 1)                  # s_mma_row_stride = MMA_M * N * 2
    s_mov_b32(s_col_rewind, (TILES_N - 1) * MMA_N * 2)
    # s_tmp1 = N * 2 (already set above, intra-tile row stride)

    for mma_row in range(TILES_M):
        for mma_col in range(TILES_N):
            acc_idx: int = (mma_row * TILES_N + mma_col) * 4

            for elem in range(4):
                v_accvgpr_read_b32(v_tmp3, acc[acc_idx + elem])
                global_store_short_d16_hi(v_store_addr, v_tmp3, OFF)
                if elem < 3:
                    v_add_co_u32(v_store_addr[0], vcc, s_tmp1, v_store_addr[0])
                    v_addc_co_u32(v_store_addr[1], vcc, 0, v_store_addr[1], vcc)

            # Advance pointer to next tile using subrev (vsrc1=VGPR, src0=SGPR)
            if mma_col < TILES_N - 1:
                # Next col tile: rewind 3 rows, advance MMA_N columns
                v_subrev_co_u32(v_store_addr[0], vcc, s_tmp1, v_store_addr[0])
                v_subb_co_u32_e64(v_store_addr[1], vcc, v_store_addr[1], 0, vcc)
                v_subrev_co_u32(v_store_addr[0], vcc, s_tmp1, v_store_addr[0])
                v_subb_co_u32_e64(v_store_addr[1], vcc, v_store_addr[1], 0, vcc)
                v_subrev_co_u32(v_store_addr[0], vcc, s_tmp1, v_store_addr[0])
                v_subb_co_u32_e64(v_store_addr[1], vcc, v_store_addr[1], 0, vcc)
                v_add_co_u32(v_store_addr[0], vcc, MMA_N * 2, v_store_addr[0])
                v_addc_co_u32(v_store_addr[1], vcc, 0, v_store_addr[1], vcc)
            elif mma_row < TILES_M - 1:
                # Next row tile: rewind 3 rows + all col offset, advance MMA_M rows
                v_subrev_co_u32(v_store_addr[0], vcc, s_tmp1, v_store_addr[0])
                v_subb_co_u32_e64(v_store_addr[1], vcc, v_store_addr[1], 0, vcc)
                v_subrev_co_u32(v_store_addr[0], vcc, s_tmp1, v_store_addr[0])
                v_subb_co_u32_e64(v_store_addr[1], vcc, v_store_addr[1], 0, vcc)
                v_subrev_co_u32(v_store_addr[0], vcc, s_tmp1, v_store_addr[0])
                v_subb_co_u32_e64(v_store_addr[1], vcc, v_store_addr[1], 0, vcc)
                v_subrev_co_u32(v_store_addr[0], vcc, s_col_rewind,
                               v_store_addr[0])
                v_subb_co_u32_e64(v_store_addr[1], vcc, v_store_addr[1], 0, vcc)
                v_add_co_u32(v_store_addr[0], vcc, s_tmp0, v_store_addr[0])
                v_addc_co_u32(v_store_addr[1], vcc, 0, v_store_addr[1], vcc)

    s_endpgm()

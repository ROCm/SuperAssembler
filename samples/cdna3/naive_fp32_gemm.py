# Copyright Advanced Micro Devices, Inc.
# SPDX-License-Identifier: MIT

from superasm.gen.cdna3_isa import *

@kernel(
    enable_tid=VGprWorkItemID.XY,  # v[0]=packed: bits[9:0]=tx, bits[19:10]=ty
    enable_bid=SGprWorkGroupID.X | SGprWorkGroupID.Y, # s[2]=blockID.x, s[3]=blockID.y (only amdhsa_user_sgpr_kernarg_segment_ptr enabled)
    dbg_options=DbgOptions.Non,
)
def naive_fp32_gemm(func: Function, BLOCK_X: int = 8, BLOCK_Y: int = 8) -> None:
    func.set_workgroup_size(BLOCK_X*BLOCK_Y)
    # Step 1: Load the kernel arguments into registers

    # Create an instruction context for CDNA4. You should change that if targeting a different architecture
    I = CDNA3(func)
    # Create alias for the registers
    # 64-bit kernel argument initialized since amdhsa_user_sgpr_kernarg_segment_ptr is enabled
    # register layout set by kernel descriptor: enable_tid/enable_bid in @kernel above
    s = sregs(102)
    v = vregs(256)
    kernelarg_ptr = s[0:1]
    block_id_x = s[2]
    block_id_y = s[3]
    thread_id_packed = v[0]  # hardware: bits[9:0]=tx, bits[19:10]=ty
    thread_id_x = v[1]      # computed: packed & (BLOCK_X-1)
    thread_id_y = v[2]      # computed: packed >> 10
    # Create alias for registers to hold kernel args
    A = s[4:7]
    B = s[8:11]
    C = s[12:15]
    M = s[16]
    N = s[17]
    K = s[18]
    func.ld_srsrc("a_src", A, kernelarg_ptr)
    func.ld_srsrc("b_src", B, kernelarg_ptr)
    func.ld_srsrc("c_src", C, kernelarg_ptr)
    func.ld_int32("M_dim", M, kernelarg_ptr)
    func.ld_int32("N_dim", N, kernelarg_ptr)
    func.ld_int32("K_dim", K, kernelarg_ptr)
    # Wait for the load transfers to finish
    I.s_waitcnt(lgkmcnt(0))

    # Step 2: Unpack tx, ty from packed v0
    I.v_bfe_u32(thread_id_x, thread_id_packed, 0, 10)   # tx = bits[9:0]
    I.v_bfe_u32(thread_id_y, thread_id_packed, 10, 10)  # ty = bits[19:10]

    # Step 3: Calculate row and col of each thread

    col = v[3]
    row = v[4]
    s_tmp = s[19]
    # col = block_id_x * BLOCK_X + thread_id_x
    I.s_mul_i32(s_tmp, block_id_x, BLOCK_X)
    I.v_add_u32(col, s_tmp, thread_id_x)
    # row = block_id_y * BLOCK_Y + thread_id_y
    I.s_mul_i32(s_tmp, block_id_y, BLOCK_Y)
    I.v_add_u32(row, s_tmp, thread_id_y)

    # Step 4: Compute the output

    # Select the threads that are within bounds
    exec = Exec()
    vcc = Vcc()
    I.v_cmpx_lt_u32_e64(vcc, row, M)  # keep threads where row < M
    I.s_cbranch_execz("gemm_exit")
    I.v_cmpx_lt_u32_e64(vcc, col, N)
    I.s_cbranch_execz("gemm_exit")
    # Initialize acc
    acc = v[5]
    a_val = v[6]
    b_val = v[7]
    v_a_off = v[8]  # byte offset for A
    v_b_off = v[9]  # byte offset for B
    s_k = s[20]  # Loop cnt

    I.v_mov_b32(acc, 0.0)
    I.s_mov_b32(s_k, 0)

    loop = func.label("loop")
    # A[row][k] byte offset = (row * K + k) * 4
    I.v_mul_lo_u32(v_a_off, K, row)
    I.v_add_u32(v_a_off, s_k, v_a_off)
    I.v_lshlrev_b32(v_a_off, 2, v_a_off)
    # B[k][col] byte offset = (k * N + col) * 4
    s_kN = s[21]
    I.s_mul_i32(s_kN, s_k, N)
    I.v_add_u32(v_b_off, s_kN, col)
    I.v_lshlrev_b32(v_b_off, 2, v_b_off)

    I.buffer_load_dword(a_val, v_a_off, A, soffset=0, offen=1)
    I.buffer_load_dword(b_val, v_b_off, B, soffset=0, offen=1)
    I.s_waitcnt(vmcnt(0))

    I.v_fma_f32(acc, a_val, b_val, acc)  # acc += a * b

    I.s_add_i32(s_k, s_k, 1)
    I.s_cmp_lt_i32(s_k, K)
    I.s_cbranch_scc1(loop)

    v_c_off = v[10]
    I.v_mul_lo_u32(v_c_off, N, row)
    I.v_add_u32(v_c_off, v_c_off, col)
    I.v_lshlrev_b32(v_c_off, 2, v_c_off)
    I.buffer_store_dword(acc, v_c_off, C, soffset=0, offen=1)

    func.label("gemm_exit")
    I.s_endpgm()

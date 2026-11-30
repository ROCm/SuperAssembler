# Copyright Advanced Micro Devices, Inc.
# SPDX-License-Identifier: MIT

from superasm.gen.cdna4_isa import *
from superasm.encoding.cdna4 import matrix_format_to_vreg_requirement
from superasm.std.gpr_allocator import vgpr_alloc

@kernel()
def f8f6f4_format_test(func: Function):
    I = CDNA4(func)
    v = vgpr_alloc()

    def num_vregs(m: int, n: int, bits_per_element: int, wave_width: int = 64):
        return (m*n*bits_per_element)//(32*wave_width)

    # V_MFMA_F32_16X16X128_F8F6F4
    # V_MFMA_F32_32X32X64_F8F6F4
    # V_MFMA_SCALE_F32_16X16X128_F8F6F4
    # V_MFMA_SCALE_F32_32X32X64_F8F6F4

    for fmt_a in MatrixFormat:
        for fmt_b in MatrixFormat:
            # test all _f8f6f4 inst with all blgp and cbsz sizes
            size_A:int = matrix_format_to_vreg_requirement(16, 128, fmt_a)
            size_B:int = matrix_format_to_vreg_requirement(16, 128, fmt_b)
            size_C:int = num_vregs(16, 16, 32)

            with v.alloc([size_A, size_B, size_C, 1, 1]) as (A, B, C, scaleA, scaleB): # 16x128 x 128x16, 4, 8, 8, 4
                I.v_mfma_f32_16x16x128_f8f6f4(C, A, B, C, cbsz=fmt_a, blgp=fmt_b) 
                I.v_mfma_scale_f32_16x16x128_f8f6f4(C, A, B, C, scale_src0=scaleA[0], scale_src1=scaleB[0], cbsz=fmt_a, blgp=fmt_b)

            size_A = matrix_format_to_vreg_requirement(32, 64, fmt_a)
            size_B = matrix_format_to_vreg_requirement(32, 64, fmt_b)
            size_C = num_vregs(32, 32, 32)
            with v.alloc([size_A, size_B, size_C, 1, 1]) as (A, B, C, scaleA, scaleB):
                I.v_mfma_f32_32x32x64_f8f6f4(C, A, B, C, cbsz=fmt_a, blgp=fmt_b)
                I.v_mfma_scale_f32_32x32x64_f8f6f4(C, A, B, src2=4, scale_src0=scaleA[0], scale_src1=scaleB[0], cbsz=fmt_a, blgp=fmt_b)

    I.s_endpgm()
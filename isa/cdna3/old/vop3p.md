<!-- Copyright Advanced Micro Devices, Inc. -->
<!-- SPDX-License-Identifier: MIT -->

# VDST SRC0
v_accvgpr_write_b32            vdst,        src

# VDST VSRC0
v_accvgpr_read_b32             vdst,        vsrc

# VDST SRC0 SRC1 
v_pk_add_f32                   vdst,        src0,         src1                       op_sel op_sel_hi
v_pk_max_i16                   vdst,        src0,         src1                       op_sel op_sel_hi
v_pk_max_u16                   vdst,        src0,         src1                       op_sel op_sel_hi
v_pk_min_i16                   vdst,        src0,         src1                       op_sel op_sel_hi
v_pk_min_u16                   vdst,        src0,         src1                       op_sel op_sel_hi
v_pk_mov_b32                   vdst,        src0,         src1                       op_sel op_sel_hi
v_pk_mul_f32                   vdst,        src0,         src1                       op_sel op_sel_hi
v_pk_mul_lo_u16                vdst,        src0,         src1                       op_sel op_sel_hi

v_pk_ashrrev_i16               vdst,        src0:u16x2,   src1                       op_sel op_sel_hi
v_pk_lshlrev_b16               vdst,        src0:u16x2,   src1                       op_sel op_sel_hi
v_pk_lshrrev_b16               vdst,        src0:u16x2,   src1                       op_sel op_sel_hi

v_pk_add_i16                   vdst,        src0,         src1                       op_sel op_sel_hi clamp
v_pk_add_u16                   vdst,        src0,         src1                       op_sel op_sel_hi clamp
v_pk_sub_i16                   vdst,        src0,         src1                       op_sel op_sel_hi clamp
v_pk_sub_u16                   vdst,        src0,         src1                       op_sel op_sel_hi clamp

v_pk_add_f16                   vdst,        src0,         src1                       op_sel op_sel_hi neg_lo neg_hi clamp
v_pk_max_f16                   vdst,        src0,         src1                       op_sel op_sel_hi neg_lo neg_hi clamp
v_pk_min_f16                   vdst,        src0,         src1                       op_sel op_sel_hi neg_lo neg_hi clamp
v_pk_mul_f16                   vdst,        src0,         src1                       op_sel op_sel_hi neg_lo neg_hi clamp

# VDST SRC0 SRC1 SRC2
v_dot2_i32_i16                 vdst,        src0:i16x2,   src1:i16x2,   src2:i32     clamp

v_dot8_i32_i4                  vdst,        src0:i4x8,    src1:i4x8,    src2:i32     clamp

v_dot4_i32_i8                  vdst,        src0:i8x4,    src1:i8x4,    src2:i32     clamp

v_dot2_u32_u16                 vdst,        src0:u16x2,   src1:u16x2,   src2:u32     clamp

v_dot8_u32_u4                  vdst,        src0:u4x8,    src1:u4x8,    src2:u32     clamp

v_dot4_u32_u8                  vdst,        src0:u8x4,    src1:u8x4,    src2:u32     clamp

v_pk_fma_f32                   vdst,        src0,         src1,         src2         op_sel op_sel_hi

v_pk_mad_i16                   vdst,        src0,         src1,         src2         op_sel op_sel_hi clamp
v_pk_mad_u16                   vdst,        src0,         src1,         src2         op_sel op_sel_hi clamp

v_dot2_f32_f16                 vdst,        src0:f16x2,   src1:f16x2,   src2:f32     neg_lo neg_hi clamp

v_pk_fma_f16                   vdst,        src0,         src1,         src2         op_sel op_sel_hi neg_lo neg_hi clamp

# https://github.com/llvm/llvm-project/blob/main/llvm/docs/AMDGPU/AMDGPUAsmGFX900.rst
v_mad_mix_f32                  vdst,        src0:m:fx,    src1:m:fx,    src2:m:fx    m_op_sel m_op_sel_hi clamp
v_mad_mixhi_f16                vdst,        src0:m:fx,    src1:m:fx,    src2:m:fx    m_op_sel m_op_sel_hi clamp
v_mad_mixlo_f16                vdst,        src0:m:fx,    src1:m:fx,    src2:m:fx    m_op_sel m_op_sel_hi clamp

# NOT IN GFX9, not sure why listed under https://llvm.org/docs/AMDGPU/AMDGPUAsmGFX940.html#vop3p
v_fma_mix_f32                  vdst,        src0:m:fx,    src1:m:fx,    src2:m:fx    m_op_sel m_op_sel_hi clamp
v_fma_mixhi_f16                vdst,        src0:m:fx,    src1:m:fx,    src2:m:fx    m_op_sel m_op_sel_hi clamp
v_fma_mixlo_f16                vdst,        src0:m:fx,    src1:m:fx,    src2:m:fx    m_op_sel m_op_sel_hi clamp
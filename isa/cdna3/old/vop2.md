<!-- Copyright Advanced Micro Devices, Inc. -->
<!-- SPDX-License-Identifier: MIT -->

# VDST SRC0 SRC1
v_and_b32_sdwa         vdst,      src0:m,        src1:m                dst_sel dst_unused src0_sel src1_sel
v_max_i16_sdwa         vdst,      src0:m,        src1:m                dst_sel dst_unused src0_sel src1_sel
v_max_i32_sdwa         vdst,      src0:m,        src1:m                dst_sel dst_unused src0_sel src1_sel
v_max_u16_sdwa         vdst,      src0:m,        src1:m                dst_sel dst_unused src0_sel src1_sel
v_max_u32_sdwa         vdst,      src0:m,        src1:m                dst_sel dst_unused src0_sel src1_sel
v_min_i16_sdwa         vdst,      src0:m,        src1:m                dst_sel dst_unused src0_sel src1_sel
v_min_i32_sdwa         vdst,      src0:m,        src1:m                dst_sel dst_unused src0_sel src1_sel
v_min_u16_sdwa         vdst,      src0:m,        src1:m                dst_sel dst_unused src0_sel src1_sel
v_min_u32_sdwa         vdst,      src0:m,        src1:m                dst_sel dst_unused src0_sel src1_sel
v_mul_hi_i32_i24_sdwa  vdst,      src0:m,        src1:m                dst_sel dst_unused src0_sel src1_sel
v_mul_hi_u32_u24_sdwa  vdst,      src0:m,        src1:m                dst_sel dst_unused src0_sel src1_sel
v_mul_lo_u16_sdwa      vdst,      src0:m,        src1:m                dst_sel dst_unused src0_sel src1_sel
v_or_b32_sdwa          vdst,      src0:m,        src1:m                dst_sel dst_unused src0_sel src1_sel
v_xnor_b32_sdwa        vdst,      src0:m,        src1:m                dst_sel dst_unused src0_sel src1_sel
v_xor_b32_sdwa         vdst,      src0:m,        src1:m                dst_sel dst_unused src0_sel src1_sel

v_ashrrev_i16_sdwa     vdst,      src0:m:u16,    src1:m                dst_sel dst_unused src0_sel src1_sel
v_lshlrev_b16_sdwa     vdst,      src0:m:u16,    src1:m                dst_sel dst_unused src0_sel src1_sel
v_lshrrev_b16_sdwa     vdst,      src0:m:u16,    src1:m                dst_sel dst_unused src0_sel src1_sel

v_ashrrev_i32_sdwa     vdst,      src0:m:u32,    src1:m                dst_sel dst_unused src0_sel src1_sel
v_lshlrev_b32_sdwa     vdst,      src0:m:u32,    src1:m                dst_sel dst_unused src0_sel src1_sel
v_lshrrev_b32_sdwa     vdst,      src0:m:u32,    src1:m                dst_sel dst_unused src0_sel src1_sel

v_add_u16_sdwa         vdst,      src0:m,        src1:m                clamp dst_sel dst_unused src0_sel src1_sel
v_add_u32_sdwa         vdst,      src0:m,        src1:m                clamp dst_sel dst_unused src0_sel src1_sel
v_mul_i32_i24_sdwa     vdst,      src0:m,        src1:m                clamp dst_sel dst_unused src0_sel src1_sel
v_mul_u32_u24_sdwa     vdst,      src0:m,        src1:m                clamp dst_sel dst_unused src0_sel src1_sel
v_sub_u16_sdwa         vdst,      src0:m,        src1:m                clamp dst_sel dst_unused src0_sel src1_sel
v_sub_u32_sdwa         vdst,      src0:m,        src1:m                clamp dst_sel dst_unused src0_sel src1_sel
v_subrev_u16_sdwa      vdst,      src0:m,        src1:m                clamp dst_sel dst_unused src0_sel src1_sel
v_subrev_u32_sdwa      vdst,      src0:m,        src1:m                clamp dst_sel dst_unused src0_sel src1_sel

v_add_f16_sdwa         vdst,      src0:m,        src1:m                clamp omod dst_sel dst_unused src0_sel src1_sel
v_add_f32_sdwa         vdst,      src0:m,        src1:m                clamp omod dst_sel dst_unused src0_sel src1_sel
v_max_f16_sdwa         vdst,      src0:m,        src1:m                clamp omod dst_sel dst_unused src0_sel src1_sel
v_max_f32_sdwa         vdst,      src0:m,        src1:m                clamp omod dst_sel dst_unused src0_sel src1_sel
v_min_f16_sdwa         vdst,      src0:m,        src1:m                clamp omod dst_sel dst_unused src0_sel src1_sel
v_min_f32_sdwa         vdst,      src0:m,        src1:m                clamp omod dst_sel dst_unused src0_sel src1_sel
v_mul_f16_sdwa         vdst,      src0:m,        src1:m                clamp omod dst_sel dst_unused src0_sel src1_sel
v_mul_f32_sdwa         vdst,      src0:m,        src1:m                clamp omod dst_sel dst_unused src0_sel src1_sel
v_sub_f16_sdwa         vdst,      src0:m,        src1:m                clamp omod dst_sel dst_unused src0_sel src1_sel
v_sub_f32_sdwa         vdst,      src0:m,        src1:m                clamp omod dst_sel dst_unused src0_sel src1_sel
v_subrev_f16_sdwa      vdst,      src0:m,        src1:m                clamp omod dst_sel dst_unused src0_sel src1_sel
v_subrev_f32_sdwa      vdst,      src0:m,        src1:m                clamp omod dst_sel dst_unused src0_sel src1_sel

v_ldexp_f16_sdwa       vdst,      src0:m,        src1:m:i16            clamp omod dst_sel dst_unused src0_sel src1_sel

# VDST SRC0 SRC1 VCC
v_cndmask_b32_sdwa     vdst,      src0:m,        src1:m,       vcc     dst_sel dst_unused src0_sel src1_sel

# VDST VCC SRC0 SRC1
v_add_co_u32_sdwa      vdst, vcc, src0:m,        src1:m                clamp dst_sel dst_unused src0_sel src1_sel
v_sub_co_u32_sdwa      vdst, vcc, src0:m,        src1:m                clamp dst_sel dst_unused src0_sel src1_sel
v_subrev_co_u32_sdwa   vdst, vcc, src0:m,        src1:m                clamp dst_sel dst_unused src0_sel src1_sel

# VDST VCC SRC0 SRC1 VCC
v_addc_co_u32_sdwa     vdst, vcc, src0:m,        src1:m,       vcc     clamp dst_sel dst_unused src0_sel src1_sel
v_subb_co_u32_sdwa     vdst, vcc, src0:m,        src1:m,       vcc     clamp dst_sel dst_unused src0_sel src1_sel
v_subbrev_co_u32_sdwa  vdst, vcc, src0:m,        src1:m,       vcc     clamp dst_sel dst_unused src0_sel src1_sel

# VDST SRC0 VSRC1
v_add_f16              vdst,      src0,          vsrc1
v_add_f32              vdst,      src0,          vsrc1
v_add_u16              vdst,      src0,          vsrc1
v_add_u32              vdst,      src0,          vsrc1
v_and_b32              vdst,      src0,          vsrc1
v_fmac_f32             vdst,      src0,          vsrc1
v_fmac_f64             vdst,      src0,          vsrc1
v_mac_f16              vdst,      src0,          vsrc1
v_max_f16              vdst,      src0,          vsrc1
v_max_f32              vdst,      src0,          vsrc1
v_max_i16              vdst,      src0,          vsrc1
v_max_i32              vdst,      src0,          vsrc1
v_max_u16              vdst,      src0,          vsrc1
v_max_u32              vdst,      src0,          vsrc1
v_min_f16              vdst,      src0,          vsrc1
v_min_f32              vdst,      src0,          vsrc1
v_min_i16              vdst,      src0,          vsrc1
v_min_i32              vdst,      src0,          vsrc1
v_min_u16              vdst,      src0,          vsrc1
v_min_u32              vdst,      src0,          vsrc1
v_mul_f16              vdst,      src0,          vsrc1
v_mul_f32              vdst,      src0,          vsrc1
v_mul_hi_i32_i24       vdst,      src0,          vsrc1
v_mul_hi_u32_u24       vdst,      src0,          vsrc1
v_mul_i32_i24          vdst,      src0,          vsrc1
v_mul_lo_u16           vdst,      src0,          vsrc1
v_mul_u32_u24          vdst,      src0,          vsrc1
v_or_b32               vdst,      src0,          vsrc1
v_pk_fmac_f16          vdst,      src0,          vsrc1
v_sub_f16              vdst,      src0,          vsrc1
v_sub_f32              vdst,      src0,          vsrc1
v_sub_u16              vdst,      src0,          vsrc1
v_sub_u32              vdst,      src0,          vsrc1
v_subrev_f16           vdst,      src0,          vsrc1
v_subrev_f32           vdst,      src0,          vsrc1
v_subrev_u16           vdst,      src0,          vsrc1
v_subrev_u32           vdst,      src0,          vsrc1
v_xnor_b32             vdst,      src0,          vsrc1
v_xor_b32              vdst,      src0,          vsrc1

v_ashrrev_i16          vdst,      src0:u16,      vsrc1
v_lshlrev_b16          vdst,      src0:u16,      vsrc1
v_lshrrev_b16          vdst,      src0:u16,      vsrc1

v_ashrrev_i32          vdst,      src0:u32,      vsrc1
v_lshlrev_b32          vdst,      src0:u32,      vsrc1
v_lshrrev_b32          vdst,      src0:u32,      vsrc1

v_ldexp_f16            vdst,      src0,          vsrc1:i16

v_dot4c_i32_i8         vdst,      src0:i8x4,     vsrc1:i8x4

v_dot8c_i32_i4         vdst,      src0:i4x8,     vsrc1:i4x8

v_dot2c_f32_f16        vdst,      src0:f16x2,    vsrc1:f16x2

v_dot2c_i32_i16        vdst,      src0:i16x2,    vsrc1:i16x2

# VDST VCC SRC0 VSRC1
v_add_co_u32           vdst, vcc, src0,          vsrc1
v_sub_co_u32           vdst, vcc, src0,          vsrc1
v_subrev_co_u32        vdst, vcc, src0,          vsrc1

# VDST VCC SRC0 VSRC1 VCC
v_addc_co_u32          vdst, vcc, src0,          vsrc1,        vcc
v_subb_co_u32          vdst, vcc, src0,          vsrc1,        vcc
v_subbrev_co_u32       vdst, vcc, src0,          vsrc1,        vcc

# VDST SRC0 VSRC1 VCC
v_cndmask_b32          vdst,      src0,          vsrc1,        vcc

# VDST SRC0 VSRC1 SIMM32
v_fmaak_f32            vdst,      src0,          vsrc1,        simm32
v_madak_f16            vdst,      src0,          vsrc1,        simm32

# VDST SRC0 SIMM32 VSRC2
v_fmamk_f32            vdst,      src0,          simm32,       vsrc2
v_madmk_f16            vdst,      src0,          simm32,       vsrc2

# VDST VSRC0 VSRC1
v_add_u16_dpp          vdst,      vsrc0,         vsrc1                 dpp32_ctrl row_mask bank_mask bound_ctrl
v_add_u32_dpp          vdst,      vsrc0,         vsrc1                 dpp32_ctrl row_mask bank_mask bound_ctrl
v_and_b32_dpp          vdst,      vsrc0,         vsrc1                 dpp32_ctrl row_mask bank_mask bound_ctrl
v_max_i16_dpp          vdst,      vsrc0,         vsrc1                 dpp32_ctrl row_mask bank_mask bound_ctrl
v_max_i32_dpp          vdst,      vsrc0,         vsrc1                 dpp32_ctrl row_mask bank_mask bound_ctrl
v_max_u16_dpp          vdst,      vsrc0,         vsrc1                 dpp32_ctrl row_mask bank_mask bound_ctrl
v_max_u32_dpp          vdst,      vsrc0,         vsrc1                 dpp32_ctrl row_mask bank_mask bound_ctrl
v_min_i16_dpp          vdst,      vsrc0,         vsrc1                 dpp32_ctrl row_mask bank_mask bound_ctrl
v_min_i32_dpp          vdst,      vsrc0,         vsrc1                 dpp32_ctrl row_mask bank_mask bound_ctrl
v_min_u16_dpp          vdst,      vsrc0,         vsrc1                 dpp32_ctrl row_mask bank_mask bound_ctrl
v_min_u32_dpp          vdst,      vsrc0,         vsrc1                 dpp32_ctrl row_mask bank_mask bound_ctrl
v_mul_hi_i32_i24_dpp   vdst,      vsrc0,         vsrc1                 dpp32_ctrl row_mask bank_mask bound_ctrl
v_mul_hi_u32_u24_dpp   vdst,      vsrc0,         vsrc1                 dpp32_ctrl row_mask bank_mask bound_ctrl
v_mul_i32_i24_dpp      vdst,      vsrc0,         vsrc1                 dpp32_ctrl row_mask bank_mask bound_ctrl
v_mul_lo_u16_dpp       vdst,      vsrc0,         vsrc1                 dpp32_ctrl row_mask bank_mask bound_ctrl
v_mul_u32_u24_dpp      vdst,      vsrc0,         vsrc1                 dpp32_ctrl row_mask bank_mask bound_ctrl
v_or_b32_dpp           vdst,      vsrc0,         vsrc1                 dpp32_ctrl row_mask bank_mask bound_ctrl
v_sub_u16_dpp          vdst,      vsrc0,         vsrc1                 dpp32_ctrl row_mask bank_mask bound_ctrl
v_sub_u32_dpp          vdst,      vsrc0,         vsrc1                 dpp32_ctrl row_mask bank_mask bound_ctrl
v_subrev_u16_dpp       vdst,      vsrc0,         vsrc1                 dpp32_ctrl row_mask bank_mask bound_ctrl
v_subrev_u32_dpp       vdst,      vsrc0,         vsrc1                 dpp32_ctrl row_mask bank_mask bound_ctrl
v_xnor_b32_dpp         vdst,      vsrc0,         vsrc1                 dpp32_ctrl row_mask bank_mask bound_ctrl
v_xor_b32_dpp          vdst,      vsrc0,         vsrc1                 dpp32_ctrl row_mask bank_mask bound_ctrl

v_add_f16_dpp          vdst,      vsrc0:m,       vsrc1:m               dpp32_ctrl row_mask bank_mask bound_ctrl
v_add_f32_dpp          vdst,      vsrc0:m,       vsrc1:m               dpp32_ctrl row_mask bank_mask bound_ctrl
v_fmac_f32_dpp         vdst,      vsrc0:m,       vsrc1:m               dpp32_ctrl row_mask bank_mask bound_ctrl
v_mac_f16_dpp          vdst,      vsrc0:m,       vsrc1:m               dpp32_ctrl row_mask bank_mask bound_ctrl
v_max_f16_dpp          vdst,      vsrc0:m,       vsrc1:m               dpp32_ctrl row_mask bank_mask bound_ctrl
v_max_f32_dpp          vdst,      vsrc0:m,       vsrc1:m               dpp32_ctrl row_mask bank_mask bound_ctrl
v_min_f16_dpp          vdst,      vsrc0:m,       vsrc1:m               dpp32_ctrl row_mask bank_mask bound_ctrl
v_min_f32_dpp          vdst,      vsrc0:m,       vsrc1:m               dpp32_ctrl row_mask bank_mask bound_ctrl
v_mul_f16_dpp          vdst,      vsrc0:m,       vsrc1:m               dpp32_ctrl row_mask bank_mask bound_ctrl
v_mul_f32_dpp          vdst,      vsrc0:m,       vsrc1:m               dpp32_ctrl row_mask bank_mask bound_ctrl
v_sub_f16_dpp          vdst,      vsrc0:m,       vsrc1:m               dpp32_ctrl row_mask bank_mask bound_ctrl
v_sub_f32_dpp          vdst,      vsrc0:m,       vsrc1:m               dpp32_ctrl row_mask bank_mask bound_ctrl
v_subrev_f16_dpp       vdst,      vsrc0:m,       vsrc1:m               dpp32_ctrl row_mask bank_mask bound_ctrl
v_subrev_f32_dpp       vdst,      vsrc0:m,       vsrc1:m               dpp32_ctrl row_mask bank_mask bound_ctrl

v_ashrrev_i16_dpp      vdst,      vsrc0:u16,     vsrc1                 dpp32_ctrl row_mask bank_mask bound_ctrl
v_lshlrev_b16_dpp      vdst,      vsrc0:u16,     vsrc1                 dpp32_ctrl row_mask bank_mask bound_ctrl
v_lshrrev_b16_dpp      vdst,      vsrc0:u16,     vsrc1                 dpp32_ctrl row_mask bank_mask bound_ctrl

v_ashrrev_i32_dpp      vdst,      vsrc0:u32,     vsrc1                 dpp32_ctrl row_mask bank_mask bound_ctrl
v_lshlrev_b32_dpp      vdst,      vsrc0:u32,     vsrc1                 dpp32_ctrl row_mask bank_mask bound_ctrl
v_lshrrev_b32_dpp      vdst,      vsrc0:u32,     vsrc1                 dpp32_ctrl row_mask bank_mask bound_ctrl

v_fmac_f64_dpp         vdst,      vsrc0:m,       vsrc1:m               dpp64_ctrl row_mask bank_mask bound_ctrl

v_ldexp_f16_dpp        vdst,      vsrc0:m,       vsrc1:i16             dpp32_ctrl row_mask bank_mask bound_ctrl

v_dot4c_i32_i8_dpp     vdst,      vsrc0:i8x4,    vsrc1:i8x4            dpp32_ctrl row_mask bank_mask bound_ctrl

v_dot8c_i32_i4_dpp     vdst,      vsrc0:i4x8,    vsrc1:i4x8            dpp32_ctrl row_mask bank_mask bound_ctrl

v_dot2c_i32_i16_dpp    vdst,      vsrc0:i16x2,   vsrc1:i16x2           dpp32_ctrl row_mask bank_mask bound_ctrl

v_dot2c_f32_f16_dpp    vdst,      vsrc0:m:f16x2, vsrc1:m:f16x2         dpp32_ctrl row_mask bank_mask bound_ctrl

# VDST VSRC0 VSRC1 VCC
v_cndmask_b32_dpp      vdst,      vsrc0:m,       vsrc1:m,      vcc     dpp32_ctrl row_mask bank_mask bound_ctrl

# VDST VCC VSRC0 VSRC1
v_add_co_u32_dpp       vdst, vcc, vsrc0,         vsrc1                 dpp32_ctrl row_mask bank_mask bound_ctrl
v_sub_co_u32_dpp       vdst, vcc, vsrc0,         vsrc1                 dpp32_ctrl row_mask bank_mask bound_ctrl
v_subrev_co_u32_dpp    vdst, vcc, vsrc0,         vsrc1                 dpp32_ctrl row_mask bank_mask bound_ctrl

# VDST VCC VSRC0 VSRC1 VCC
v_addc_co_u32_dpp      vdst, vcc, vsrc0,         vsrc1,        vcc     dpp32_ctrl row_mask bank_mask bound_ctrl
v_subb_co_u32_dpp      vdst, vcc, vsrc0,         vsrc1,        vcc     dpp32_ctrl row_mask bank_mask bound_ctrl
v_subbrev_co_u32_dpp   vdst, vcc, vsrc0,         vsrc1,        vcc     dpp32_ctrl row_mask bank_mask bound_ctrl
<!-- Copyright Advanced Micro Devices, Inc. -->
<!-- SPDX-License-Identifier: MIT -->

# NONE
v_clrexcp
v_nop

# SDST VSRC
v_readfirstlane_b32                 sdst,      vsrc

# VDST(acc) VSRC
v_accvgpr_mov_b32                   vdst,      vsrc

# VDST SRC
v_bfrev_b32                         vdst,      src
v_ceil_f16                          vdst,      src
v_ceil_f32                          vdst,      src
v_ceil_f64                          vdst,      src
v_cos_f16                           vdst,      src
v_cos_f32                           vdst,      src
v_cvt_f16_f32                       vdst,      src
v_cvt_f16_i16                       vdst,      src
v_cvt_f16_u16                       vdst,      src
v_cvt_f32_f16                       vdst,      src
v_cvt_f32_f64                       vdst,      src
v_cvt_f32_i32                       vdst,      src
v_cvt_f32_u32                       vdst,      src
v_cvt_f32_ubyte0                    vdst,      src
v_cvt_f32_ubyte1                    vdst,      src
v_cvt_f32_ubyte2                    vdst,      src
v_cvt_f32_ubyte3                    vdst,      src
v_cvt_f64_f32                       vdst,      src
v_cvt_f64_i32                       vdst,      src
v_cvt_f64_u32                       vdst,      src
v_cvt_flr_i32_f32                   vdst,      src
v_cvt_i16_f16                       vdst,      src
v_cvt_i32_f32                       vdst,      src
v_cvt_i32_f64                       vdst,      src
v_cvt_norm_i16_f16                  vdst,      src
v_cvt_norm_u16_f16                  vdst,      src
v_cvt_off_f32_i4                    vdst,      src
v_cvt_rpi_i32_f32                   vdst,      src
v_cvt_u16_f16                       vdst,      src
v_cvt_u32_f32                       vdst,      src
v_cvt_u32_f64                       vdst,      src
v_exp_f16                           vdst,      src
v_exp_f32                           vdst,      src
v_exp_legacy_f32                    vdst,      src
v_ffbh_i32                          vdst,      src
v_ffbh_u32                          vdst,      src
v_ffbl_b32                          vdst,      src
v_floor_f16                         vdst,      src
v_floor_f32                         vdst,      src
v_floor_f64                         vdst,      src
v_fract_f16                         vdst,      src
v_fract_f32                         vdst,      src
v_fract_f64                         vdst,      src
v_frexp_exp_i16_f16                 vdst,      src
v_frexp_exp_i32_f32                 vdst,      src
v_frexp_exp_i32_f64                 vdst,      src
v_frexp_mant_f16                    vdst,      src
v_frexp_mant_f32                    vdst,      src
v_frexp_mant_f64                    vdst,      src
v_log_f16                           vdst,      src
v_log_f32                           vdst,      src
v_log_legacy_f32                    vdst,      src
v_mov_b32                           vdst,      src
v_mov_b64                           vdst,      src
v_not_b32                           vdst,      src
v_rcp_f16                           vdst,      src
v_rcp_f32                           vdst,      src
v_rcp_f64                           vdst,      src
v_rcp_iflag_f32                     vdst,      src
v_rndne_f16                         vdst,      src
v_rndne_f32                         vdst,      src
v_rndne_f64                         vdst,      src
v_rsq_f16                           vdst,      src
v_rsq_f32                           vdst,      src
v_rsq_f64                           vdst,      src
v_screen_partition_4se_b32          vdst,      src
v_sin_f16                           vdst,      src
v_sin_f32                           vdst,      src
v_sqrt_f16                          vdst,      src
v_sqrt_f32                          vdst,      src
v_sqrt_f64                          vdst,      src
v_trunc_f16                         vdst,      src
v_trunc_f32                         vdst,      src
v_trunc_f64                         vdst,      src

v_cvt_f32_fp8                       vdst,      src:f8x4
v_cvt_pk_f32_fp8                    vdst,      src:f8x4

v_sat_pk_u8_i16                     vdst:u8x4, src

v_cvt_f32_bf8                       vdst,      src:bf8x4
v_cvt_pk_f32_bf8                    vdst,      src:bf8x4

v_cvt_f32_fp8_sdwa                  vdst,      src:f8x4        clamp omod src0_sel
v_cvt_pk_f32_fp8_sdwa               vdst,      src:f8x4        clamp omod src0_sel

v_cvt_f32_bf8_sdwa                  vdst,      src:bf8x4       clamp omod src0_sel
v_cvt_pk_f32_bf8_sdwa               vdst,      src:bf8x4       clamp omod src0_sel

v_mov_b32_sdwa                      vdst,      src             dst_sel dst_unused src0_sel

v_bfrev_b32_sdwa                    vdst,      src:m           dst_sel dst_unused src0_sel
v_cvt_flr_i32_f32_sdwa              vdst,      src:m           dst_sel dst_unused src0_sel
v_cvt_rpi_i32_f32_sdwa              vdst,      src:m           dst_sel dst_unused src0_sel
v_ffbh_i32_sdwa                     vdst,      src:m           dst_sel dst_unused src0_sel
v_ffbh_u32_sdwa                     vdst,      src:m           dst_sel dst_unused src0_sel
v_ffbl_b32_sdwa                     vdst,      src:m           dst_sel dst_unused src0_sel
v_frexp_exp_i16_f16_sdwa            vdst,      src:m           dst_sel dst_unused src0_sel
v_frexp_exp_i32_f32_sdwa            vdst,      src:m           dst_sel dst_unused src0_sel
v_not_b32_sdwa                      vdst,      src:m           dst_sel dst_unused src0_sel
v_screen_partition_4se_b32_sdwa     vdst,      src:m           dst_sel dst_unused src0_sel

v_sat_pk_u8_i16_sdwa                vdst:u8x4, src:m           dst_sel dst_unused src0_sel

v_cvt_i16_f16_sdwa                  vdst,      src:m           clamp dst_sel dst_unused src0_sel
v_cvt_i32_f32_sdwa                  vdst,      src:m           clamp dst_sel dst_unused src0_sel
v_cvt_norm_i16_f16_sdwa             vdst,      src:m           clamp dst_sel dst_unused src0_sel
v_cvt_norm_u16_f16_sdwa             vdst,      src:m           clamp dst_sel dst_unused src0_sel
v_cvt_u16_f16_sdwa                  vdst,      src:m           clamp dst_sel dst_unused src0_sel
v_cvt_u32_f32_sdwa                  vdst,      src:m           clamp dst_sel dst_unused src0_sel

v_cvt_off_f32_i4_sdwa               vdst,      src             clamp omod dst_sel dst_unused src0_sel

v_ceil_f16_sdwa                     vdst,      src:m           clamp omod dst_sel dst_unused src0_sel
v_ceil_f32_sdwa                     vdst,      src:m           clamp omod dst_sel dst_unused src0_sel
v_cos_f16_sdwa                      vdst,      src:m           clamp omod dst_sel dst_unused src0_sel
v_cos_f32_sdwa                      vdst,      src:m           clamp omod dst_sel dst_unused src0_sel
v_cvt_f16_f32_sdwa                  vdst,      src:m           clamp omod dst_sel dst_unused src0_sel
v_cvt_f16_i16_sdwa                  vdst,      src:m           clamp omod dst_sel dst_unused src0_sel
v_cvt_f16_u16_sdwa                  vdst,      src:m           clamp omod dst_sel dst_unused src0_sel
v_cvt_f32_f16_sdwa                  vdst,      src:m           clamp omod dst_sel dst_unused src0_sel
v_cvt_f32_i32_sdwa                  vdst,      src:m           clamp omod dst_sel dst_unused src0_sel
v_cvt_f32_u32_sdwa                  vdst,      src:m           clamp omod dst_sel dst_unused src0_sel
v_cvt_f32_ubyte0_sdwa               vdst,      src:m           clamp omod dst_sel dst_unused src0_sel
v_cvt_f32_ubyte1_sdwa               vdst,      src:m           clamp omod dst_sel dst_unused src0_sel
v_cvt_f32_ubyte2_sdwa               vdst,      src:m           clamp omod dst_sel dst_unused src0_sel
v_cvt_f32_ubyte3_sdwa               vdst,      src:m           clamp omod dst_sel dst_unused src0_sel
v_exp_f16_sdwa                      vdst,      src:m           clamp omod dst_sel dst_unused src0_sel
v_exp_f32_sdwa                      vdst,      src:m           clamp omod dst_sel dst_unused src0_sel
v_exp_legacy_f32_sdwa               vdst,      src:m           clamp omod dst_sel dst_unused src0_sel
v_floor_f16_sdwa                    vdst,      src:m           clamp omod dst_sel dst_unused src0_sel
v_floor_f32_sdwa                    vdst,      src:m           clamp omod dst_sel dst_unused src0_sel
v_fract_f16_sdwa                    vdst,      src:m           clamp omod dst_sel dst_unused src0_sel
v_fract_f32_sdwa                    vdst,      src:m           clamp omod dst_sel dst_unused src0_sel
v_frexp_mant_f16_sdwa               vdst,      src:m           clamp omod dst_sel dst_unused src0_sel
v_frexp_mant_f32_sdwa               vdst,      src:m           clamp omod dst_sel dst_unused src0_sel
v_log_f16_sdwa                      vdst,      src:m           clamp omod dst_sel dst_unused src0_sel
v_log_f32_sdwa                      vdst,      src:m           clamp omod dst_sel dst_unused src0_sel
v_log_legacy_f32_sdwa               vdst,      src:m           clamp omod dst_sel dst_unused src0_sel
v_rcp_f16_sdwa                      vdst,      src:m           clamp omod dst_sel dst_unused src0_sel
v_rcp_f32_sdwa                      vdst,      src:m           clamp omod dst_sel dst_unused src0_sel
v_rcp_iflag_f32_sdwa                vdst,      src:m           clamp omod dst_sel dst_unused src0_sel
v_rndne_f16_sdwa                    vdst,      src:m           clamp omod dst_sel dst_unused src0_sel
v_rndne_f32_sdwa                    vdst,      src:m           clamp omod dst_sel dst_unused src0_sel
v_rsq_f16_sdwa                      vdst,      src:m           clamp omod dst_sel dst_unused src0_sel
v_rsq_f32_sdwa                      vdst,      src:m           clamp omod dst_sel dst_unused src0_sel
v_sin_f16_sdwa                      vdst,      src:m           clamp omod dst_sel dst_unused src0_sel
v_sin_f32_sdwa                      vdst,      src:m           clamp omod dst_sel dst_unused src0_sel
v_sqrt_f16_sdwa                     vdst,      src:m           clamp omod dst_sel dst_unused src0_sel
v_sqrt_f32_sdwa                     vdst,      src:m           clamp omod dst_sel dst_unused src0_sel
v_trunc_f16_sdwa                    vdst,      src:m           clamp omod dst_sel dst_unused src0_sel
v_trunc_f32_sdwa                    vdst,      src:m           clamp omod dst_sel dst_unused src0_sel

# VDST VSRC
v_swap_b32                          vdst,      vsrc
v_bfrev_b32_dpp                     vdst,      vsrc            dpp32_ctrl row_mask bank_mask bound_ctrl
v_cvt_f16_i16_dpp                   vdst,      vsrc            dpp32_ctrl row_mask bank_mask bound_ctrl
v_cvt_f16_u16_dpp                   vdst,      vsrc            dpp32_ctrl row_mask bank_mask bound_ctrl
v_cvt_f32_i32_dpp                   vdst,      vsrc            dpp32_ctrl row_mask bank_mask bound_ctrl
v_cvt_f32_u32_dpp                   vdst,      vsrc            dpp32_ctrl row_mask bank_mask bound_ctrl
v_cvt_f32_ubyte0_dpp                vdst,      vsrc            dpp32_ctrl row_mask bank_mask bound_ctrl
v_cvt_f32_ubyte1_dpp                vdst,      vsrc            dpp32_ctrl row_mask bank_mask bound_ctrl
v_cvt_f32_ubyte2_dpp                vdst,      vsrc            dpp32_ctrl row_mask bank_mask bound_ctrl
v_cvt_f32_ubyte3_dpp                vdst,      vsrc            dpp32_ctrl row_mask bank_mask bound_ctrl
v_cvt_off_f32_i4_dpp                vdst,      vsrc            dpp32_ctrl row_mask bank_mask bound_ctrl
v_ffbh_i32_dpp                      vdst,      vsrc            dpp32_ctrl row_mask bank_mask bound_ctrl
v_ffbh_u32_dpp                      vdst,      vsrc            dpp32_ctrl row_mask bank_mask bound_ctrl
v_ffbl_b32_dpp                      vdst,      vsrc            dpp32_ctrl row_mask bank_mask bound_ctrl
v_mov_b32_dpp                       vdst,      vsrc            dpp32_ctrl row_mask bank_mask bound_ctrl
v_not_b32_dpp                       vdst,      vsrc            dpp32_ctrl row_mask bank_mask bound_ctrl
v_screen_partition_4se_b32_dpp      vdst,      vsrc            dpp32_ctrl row_mask bank_mask bound_ctrl

v_mov_b64_dpp                       vdst,      vsrc            dpp64_ctrl row_mask bank_mask bound_ctrl

v_ceil_f16_dpp                      vdst,      vsrc:m          dpp32_ctrl row_mask bank_mask bound_ctrl
v_ceil_f32_dpp                      vdst,      vsrc:m          dpp32_ctrl row_mask bank_mask bound_ctrl
v_cos_f16_dpp                       vdst,      vsrc:m          dpp32_ctrl row_mask bank_mask bound_ctrl
v_cos_f32_dpp                       vdst,      vsrc:m          dpp32_ctrl row_mask bank_mask bound_ctrl
v_cvt_f16_f32_dpp                   vdst,      vsrc:m          dpp32_ctrl row_mask bank_mask bound_ctrl
v_cvt_f32_f16_dpp                   vdst,      vsrc:m          dpp32_ctrl row_mask bank_mask bound_ctrl
v_cvt_flr_i32_f32_dpp               vdst,      vsrc:m          dpp32_ctrl row_mask bank_mask bound_ctrl
v_cvt_i16_f16_dpp                   vdst,      vsrc:m          dpp32_ctrl row_mask bank_mask bound_ctrl
v_cvt_i32_f32_dpp                   vdst,      vsrc:m          dpp32_ctrl row_mask bank_mask bound_ctrl
v_cvt_norm_i16_f16_dpp              vdst,      vsrc:m          dpp32_ctrl row_mask bank_mask bound_ctrl
v_cvt_norm_u16_f16_dpp              vdst,      vsrc:m          dpp32_ctrl row_mask bank_mask bound_ctrl
v_cvt_rpi_i32_f32_dpp               vdst,      vsrc:m          dpp32_ctrl row_mask bank_mask bound_ctrl
v_cvt_u16_f16_dpp                   vdst,      vsrc:m          dpp32_ctrl row_mask bank_mask bound_ctrl
v_cvt_u32_f32_dpp                   vdst,      vsrc:m          dpp32_ctrl row_mask bank_mask bound_ctrl
v_exp_f16_dpp                       vdst,      vsrc:m          dpp32_ctrl row_mask bank_mask bound_ctrl
v_exp_f32_dpp                       vdst,      vsrc:m          dpp32_ctrl row_mask bank_mask bound_ctrl
v_exp_legacy_f32_dpp                vdst,      vsrc:m          dpp32_ctrl row_mask bank_mask bound_ctrl
v_floor_f16_dpp                     vdst,      vsrc:m          dpp32_ctrl row_mask bank_mask bound_ctrl
v_floor_f32_dpp                     vdst,      vsrc:m          dpp32_ctrl row_mask bank_mask bound_ctrl
v_fract_f16_dpp                     vdst,      vsrc:m          dpp32_ctrl row_mask bank_mask bound_ctrl
v_fract_f32_dpp                     vdst,      vsrc:m          dpp32_ctrl row_mask bank_mask bound_ctrl
v_frexp_exp_i16_f16_dpp             vdst,      vsrc:m          dpp32_ctrl row_mask bank_mask bound_ctrl
v_frexp_exp_i32_f32_dpp             vdst,      vsrc:m          dpp32_ctrl row_mask bank_mask bound_ctrl
v_frexp_mant_f16_dpp                vdst,      vsrc:m          dpp32_ctrl row_mask bank_mask bound_ctrl
v_frexp_mant_f32_dpp                vdst,      vsrc:m          dpp32_ctrl row_mask bank_mask bound_ctrl
v_log_f16_dpp                       vdst,      vsrc:m          dpp32_ctrl row_mask bank_mask bound_ctrl
v_log_f32_dpp                       vdst,      vsrc:m          dpp32_ctrl row_mask bank_mask bound_ctrl
v_log_legacy_f32_dpp                vdst,      vsrc:m          dpp32_ctrl row_mask bank_mask bound_ctrl
v_rcp_f16_dpp                       vdst,      vsrc:m          dpp32_ctrl row_mask bank_mask bound_ctrl
v_rcp_f32_dpp                       vdst,      vsrc:m          dpp32_ctrl row_mask bank_mask bound_ctrl
v_rcp_iflag_f32_dpp                 vdst,      vsrc:m          dpp32_ctrl row_mask bank_mask bound_ctrl
v_rndne_f16_dpp                     vdst,      vsrc:m          dpp32_ctrl row_mask bank_mask bound_ctrl
v_rndne_f32_dpp                     vdst,      vsrc:m          dpp32_ctrl row_mask bank_mask bound_ctrl
v_rsq_f16_dpp                       vdst,      vsrc:m          dpp32_ctrl row_mask bank_mask bound_ctrl
v_rsq_f32_dpp                       vdst,      vsrc:m          dpp32_ctrl row_mask bank_mask bound_ctrl
v_sin_f16_dpp                       vdst,      vsrc:m          dpp32_ctrl row_mask bank_mask bound_ctrl
v_sin_f32_dpp                       vdst,      vsrc:m          dpp32_ctrl row_mask bank_mask bound_ctrl
v_sqrt_f16_dpp                      vdst,      vsrc:m          dpp32_ctrl row_mask bank_mask bound_ctrl
v_sqrt_f32_dpp                      vdst,      vsrc:m          dpp32_ctrl row_mask bank_mask bound_ctrl
v_trunc_f16_dpp                     vdst,      vsrc:m          dpp32_ctrl row_mask bank_mask bound_ctrl
v_trunc_f32_dpp                     vdst,      vsrc:m          dpp32_ctrl row_mask bank_mask bound_ctrl

v_ceil_f64_dpp                      vdst,      vsrc:m          dpp64_ctrl row_mask bank_mask bound_ctrl
v_cvt_f32_f64_dpp                   vdst,      vsrc:m          dpp64_ctrl row_mask bank_mask bound_ctrl
v_cvt_i32_f64_dpp                   vdst,      vsrc:m          dpp64_ctrl row_mask bank_mask bound_ctrl
v_cvt_u32_f64_dpp                   vdst,      vsrc:m          dpp64_ctrl row_mask bank_mask bound_ctrl
v_floor_f64_dpp                     vdst,      vsrc:m          dpp64_ctrl row_mask bank_mask bound_ctrl
v_fract_f64_dpp                     vdst,      vsrc:m          dpp64_ctrl row_mask bank_mask bound_ctrl
v_frexp_exp_i32_f64_dpp             vdst,      vsrc:m          dpp64_ctrl row_mask bank_mask bound_ctrl
v_frexp_mant_f64_dpp                vdst,      vsrc:m          dpp64_ctrl row_mask bank_mask bound_ctrl
v_trunc_f64_dpp                     vdst,      vsrc:m          dpp64_ctrl row_mask bank_mask bound_ctrl

v_cvt_f32_fp8_dpp                   vdst,      vsrc:f8x4       dpp32_ctrl row_mask bank_mask bound_ctrl
v_cvt_pk_f32_fp8_dpp                vdst,      vsrc:f8x4       dpp32_ctrl row_mask bank_mask bound_ctrl

v_sat_pk_u8_i16_dpp                 vdst:u8x4, vsrc            dpp32_ctrl row_mask bank_mask bound_ctrl

v_cvt_f32_bf8_dpp                   vdst,      vsrc:bf8x4      dpp32_ctrl row_mask bank_mask bound_ctrl
v_cvt_pk_f32_bf8_dpp                vdst,      vsrc:bf8x4      dpp32_ctrl row_mask bank_mask bound_ctrl
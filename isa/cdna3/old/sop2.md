<!-- Copyright Advanced Micro Devices, Inc. -->
<!-- SPDX-License-Identifier: MIT -->

# SSRC0 SSRC1
s_cbranch_g_fork                         ssrc0,     ssrc1

s_rfe_restore_b64                        ssrc0,     ssrc1:b32

# SDST SSRC0 SSRC1
s_absdiff_i32                  sdst,     ssrc0,     ssrc1
s_add_i32                      sdst,     ssrc0,     ssrc1
s_add_u32                      sdst,     ssrc0,     ssrc1
s_addc_u32                     sdst,     ssrc0,     ssrc1
s_and_b32                      sdst,     ssrc0,     ssrc1
s_and_b64                      sdst,     ssrc0,     ssrc1
s_andn2_b32                    sdst,     ssrc0,     ssrc1
s_andn2_b64                    sdst,     ssrc0,     ssrc1
s_bfe_u32                      sdst,     ssrc0,     ssrc1
s_bfm_b32                      sdst,     ssrc0,     ssrc1
s_cselect_b32                  sdst,     ssrc0,     ssrc1
s_cselect_b64                  sdst,     ssrc0,     ssrc1
s_lshl1_add_u32                sdst,     ssrc0,     ssrc1
s_lshl2_add_u32                sdst,     ssrc0,     ssrc1
s_lshl3_add_u32                sdst,     ssrc0,     ssrc1
s_lshl4_add_u32                sdst,     ssrc0,     ssrc1
s_max_i32                      sdst,     ssrc0,     ssrc1
s_max_u32                      sdst,     ssrc0,     ssrc1
s_min_i32                      sdst,     ssrc0,     ssrc1
s_min_u32                      sdst,     ssrc0,     ssrc1
s_mul_hi_i32                   sdst,     ssrc0,     ssrc1
s_mul_hi_u32                   sdst,     ssrc0,     ssrc1
s_mul_i32                      sdst,     ssrc0,     ssrc1
s_nand_b32                     sdst,     ssrc0,     ssrc1
s_nand_b64                     sdst,     ssrc0,     ssrc1
s_nor_b32                      sdst,     ssrc0,     ssrc1
s_nor_b64                      sdst,     ssrc0,     ssrc1
s_or_b32                       sdst,     ssrc0,     ssrc1
s_or_b64                       sdst,     ssrc0,     ssrc1
s_orn2_b32                     sdst,     ssrc0,     ssrc1
s_orn2_b64                     sdst,     ssrc0,     ssrc1
s_pack_ll_b32_b16              sdst,     ssrc0,     ssrc1
s_sub_i32                      sdst,     ssrc0,     ssrc1
s_sub_u32                      sdst,     ssrc0,     ssrc1
s_subb_u32                     sdst,     ssrc0,     ssrc1
s_xnor_b32                     sdst,     ssrc0,     ssrc1
s_xnor_b64                     sdst,     ssrc0,     ssrc1
s_xor_b32                      sdst,     ssrc0,     ssrc1
s_xor_b64                      sdst,     ssrc0,     ssrc1

s_ashr_i32                     sdst,     ssrc0,     ssrc1:u32
s_ashr_i64                     sdst,     ssrc0,     ssrc1:u32
s_bfe_i32                      sdst,     ssrc0,     ssrc1:u32
s_bfe_i64                      sdst,     ssrc0,     ssrc1:u32
s_bfe_u64                      sdst,     ssrc0,     ssrc1:u32
s_lshl_b32                     sdst,     ssrc0,     ssrc1:u32
s_lshl_b64                     sdst,     ssrc0,     ssrc1:u32
s_lshr_b32                     sdst,     ssrc0,     ssrc1:u32
s_lshr_b64                     sdst,     ssrc0,     ssrc1:u32

s_pack_lh_b32_b16              sdst,     ssrc0,     ssrc1:b32

s_bfm_b64                      sdst,     ssrc0:b32, ssrc1:b32
s_pack_hh_b32_b16              sdst,     ssrc0:b32, ssrc1:b32
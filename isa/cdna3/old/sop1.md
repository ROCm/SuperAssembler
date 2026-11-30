<!-- Copyright Advanced Micro Devices, Inc. -->
<!-- SPDX-License-Identifier: MIT -->

# SSRC
s_cbranch_join                           ssrc
s_rfe_b64                                ssrc
s_set_gpr_idx_idx                        ssrc
s_setpc_b64                              ssrc

# SDST
s_getpc_b64                    sdst

# SDST SSRC
s_abs_i32                      sdst,     ssrc
s_and_saveexec_b64             sdst,     ssrc
s_andn1_saveexec_b64           sdst,     ssrc
s_andn1_wrexec_b64             sdst,     ssrc
s_andn2_saveexec_b64           sdst,     ssrc
s_andn2_wrexec_b64             sdst,     ssrc
s_bcnt0_i32_b32                sdst,     ssrc
s_bcnt0_i32_b64                sdst,     ssrc
s_bcnt1_i32_b32                sdst,     ssrc
s_bcnt1_i32_b64                sdst,     ssrc
s_bitreplicate_b64_b32         sdst,     ssrc
s_bitset0_b32                  sdst,     ssrc
s_bitset1_b32                  sdst,     ssrc
s_brev_b32                     sdst,     ssrc
s_brev_b64                     sdst,     ssrc
s_cmov_b32                     sdst,     ssrc
s_cmov_b64                     sdst,     ssrc
s_ff0_i32_b32                  sdst,     ssrc
s_ff0_i32_b64                  sdst,     ssrc
s_ff1_i32_b32                  sdst,     ssrc
s_ff1_i32_b64                  sdst,     ssrc
s_flbit_i32                    sdst,     ssrc
s_flbit_i32_b32                sdst,     ssrc
s_flbit_i32_b64                sdst,     ssrc
s_flbit_i32_i64                sdst,     ssrc
s_mov_b32                      sdst,     ssrc
s_mov_b64                      sdst,     ssrc
s_movreld_b32                  sdst,     ssrc
s_movreld_b64                  sdst,     ssrc
s_movrels_b32                  sdst,     ssrc
s_movrels_b64                  sdst,     ssrc
s_nand_saveexec_b64            sdst,     ssrc
s_nor_saveexec_b64             sdst,     ssrc
s_not_b32                      sdst,     ssrc
s_not_b64                      sdst,     ssrc
s_or_saveexec_b64              sdst,     ssrc
s_orn1_saveexec_b64            sdst,     ssrc
s_orn2_saveexec_b64            sdst,     ssrc
s_quadmask_b32                 sdst,     ssrc
s_quadmask_b64                 sdst,     ssrc
s_sext_i32_i16                 sdst,     ssrc
s_sext_i32_i8                  sdst,     ssrc
s_swappc_b64                   sdst,     ssrc
s_wqm_b32                      sdst,     ssrc
s_wqm_b64                      sdst,     ssrc
s_xnor_saveexec_b64            sdst,     ssrc
s_xor_saveexec_b64             sdst,     ssrc

s_bitset0_b64                  sdst,     ssrc:b32
s_bitset1_b64                  sdst,     ssrc:b32
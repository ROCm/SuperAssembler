<!-- Copyright Advanced Micro Devices, Inc. -->
<!-- SPDX-License-Identifier: MIT -->

# SDST IMM16
s_addk_i32                     sdst,     imm16
s_cmovk_i32                    sdst,     imm16
s_movk_i32                     sdst,     imm16
s_mulk_i32                     sdst,     imm16

# SDST LABEL
s_call_b64                     sdst,     label

# SSRC LABEL
s_cbranch_i_fork                         ssrc,     label

# SSRC IMM16
s_cmpk_eq_i32                            ssrc,     imm16
s_cmpk_eq_u32                            ssrc,     imm16
s_cmpk_ge_i32                            ssrc,     imm16
s_cmpk_ge_u32                            ssrc,     imm16
s_cmpk_gt_i32                            ssrc,     imm16
s_cmpk_gt_u32                            ssrc,     imm16
s_cmpk_le_i32                            ssrc,     imm16
s_cmpk_le_u32                            ssrc,     imm16
s_cmpk_lg_i32                            ssrc,     imm16
s_cmpk_lg_u32                            ssrc,     imm16
s_cmpk_lt_i32                            ssrc,     imm16
s_cmpk_lt_u32                            ssrc,     imm16

# SDST HWREG
s_getreg_b32                   sdst,     hwreg

# HWREG SSRC
s_setreg_b32                   hwreg,    ssrc

# HWREG SIMM32
s_setreg_imm32_b32             hwreg,    simm32
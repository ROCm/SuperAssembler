<!-- Copyright Advanced Micro Devices, Inc. -->
<!-- SPDX-License-Identifier: MIT -->

# NONE
s_barrier
s_endpgm
s_endpgm_ordered_ps_done
s_endpgm_saved
s_icache_inv
s_set_gpr_idx_off
s_ttracedata
s_wakeup

# MSG
s_sendmsg                      msg
s_sendmsghalt                  msg

# LABEL
s_branch                       label
s_cbranch_cdbgsys              label
s_cbranch_cdbgsys_and_user     label
s_cbranch_cdbgsys_or_user      label
s_cbranch_cdbguser             label
s_cbranch_execnz               label
s_cbranch_execz                label
s_cbranch_scc0                 label
s_cbranch_scc1                 label
s_cbranch_vccnz                label
s_cbranch_vccz                 label

# IMM16
s_decperflevel                 imm16
s_incperflevel                 imm16
s_nop                          imm16
s_sethalt                      imm16
s_setkill                      imm16
s_setprio                      imm16
s_sleep                        imm16
s_trap                         imm16

# IMASK
s_set_gpr_idx_mode             imask

# WAITCNT
s_waitcnt                      waitcnt
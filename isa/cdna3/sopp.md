<!-- Copyright Advanced Micro Devices, Inc. -->
<!-- SPDX-License-Identifier: MIT -->

# 5 Operand Types:
```
imm16:0533c2: Modifier: integer_number, absolute_expression
imask: Modifier:        integer_number, absolute_expression
waitcnt: Modifier:      integer_number, absolute_expression, integer number, absolute expression
msg: Modifier:  integer_number, absolute_expression, integer numbers, absolute expressions
label: Modifier:        integer_number, absolute_expression, symbol
```
# 6 Operand Groups:
##  (8 Instructions)
```
s_barrier
s_endpgm
s_endpgm_ordered_ps_done
s_endpgm_saved
s_icache_inv
s_set_gpr_idx_off
s_ttracedata
s_wakeup
```

## label:[None](https://llvm.org/docs/AMDGPU/gfx940_label.html) (11 Instructions)
* label: `Modifier:     integer_number, absolute_expression, symbol`
```
s_branch        label
s_cbranch_cdbgsys       label
s_cbranch_cdbgsys_and_user      label
s_cbranch_cdbgsys_or_user       label
s_cbranch_cdbguser      label
s_cbranch_execnz        label
s_cbranch_execz label
s_cbranch_scc0  label
s_cbranch_scc1  label
s_cbranch_vccnz label
s_cbranch_vccz  label
```

## imm16:[0533c2](https://llvm.org/docs/AMDGPU/gfx940_imm16_0533c2.html) (8 Instructions)
* imm16: `Modifier:     integer_number, absolute_expression`
```
s_decperflevel  imm16:0533c2
s_incperflevel  imm16:0533c2
s_nop   imm16:0533c2
s_sethalt       imm16:0533c2
s_setkill       imm16:0533c2
s_setprio       imm16:0533c2
s_sleep imm16:0533c2
s_trap  imm16:0533c2
```

## msg:[None](https://llvm.org/docs/AMDGPU/gfx940_msg.html) (2 Instructions)
* msg: `Modifier:       integer_number, absolute_expression, integer numbers, absolute expressions`
```
s_sendmsg       msg
s_sendmsghalt   msg
```

## imask:[None](https://llvm.org/docs/AMDGPU/gfx940_imask.html) (1 Instructions)
* imask: `Modifier:     integer_number, absolute_expression`
```
s_set_gpr_idx_mode      imask
```

## waitcnt:[None](https://llvm.org/docs/AMDGPU/gfx940_waitcnt.html) (1 Instructions)
* waitcnt: `Modifier:   integer_number, absolute_expression, integer number, absolute expression`
```
s_waitcnt       waitcnt
```
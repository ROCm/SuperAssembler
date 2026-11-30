<!-- Copyright Advanced Micro Devices, Inc. -->
<!-- SPDX-License-Identifier: MIT -->

# 9 Operand Types:
```
imm16:0533c2: Modifier: integer_number, absolute_expression
imm16:169952: Modifier: integer_number, absolute_expression
simm32:a3e80c: Modifier:        integer_number, absolute_expression
hwreg: Modifier:        integer_number, absolute_expression, integer numbers, absolute expressions
label: Modifier:        integer_number, absolute_expression, symbol
sdst:06b266: Size: 1 dword:     s, flat_scratch, xnack_mask, vcc, ttmp, m0, exec
ssrc:c8a322: Size: 1 dword:     s, flat_scratch, xnack_mask, vcc, ttmp, m0, exec
sdst:a319e6: Size: 2 dwords:    s, flat_scratch, xnack_mask, vcc, ttmp, exec
ssrc:65f041: Size: 2 dwords:    s, flat_scratch, xnack_mask, vcc, ttmp, exec
```
# 8 Operand Groups:
## sdst:[06b266](https://llvm.org/docs/AMDGPU/gfx940_sdst_06b266.html), imm16:[0533c2](https://llvm.org/docs/AMDGPU/gfx940_imm16_0533c2.html) (4 Instructions)
* sdst: `Size: 1 dword: s, flat_scratch, xnack_mask, vcc, ttmp, m0, exec`
* imm16: `Modifier:     integer_number, absolute_expression`
```
s_addk_i32      sdst:06b266, imm16:0533c2
s_cmovk_i32     sdst:06b266, imm16:0533c2
s_movk_i32      sdst:06b266, imm16:0533c2
s_mulk_i32      sdst:06b266, imm16:0533c2
```

## sdst:[a319e6](https://llvm.org/docs/AMDGPU/gfx940_sdst_a319e6.html), label:[None](https://llvm.org/docs/AMDGPU/gfx940_label.html) (1 Instructions)
* sdst: `Size: 2 dwords:        s, flat_scratch, xnack_mask, vcc, ttmp, exec`
* label: `Modifier:     integer_number, absolute_expression, symbol`
```
s_call_b64      sdst:a319e6, label
```

## ssrc:[65f041](https://llvm.org/docs/AMDGPU/gfx940_ssrc_65f041.html), label:[None](https://llvm.org/docs/AMDGPU/gfx940_label.html) (1 Instructions)
* ssrc: `Size: 2 dwords:        s, flat_scratch, xnack_mask, vcc, ttmp, exec`
* label: `Modifier:     integer_number, absolute_expression, symbol`
```
s_cbranch_i_fork        ssrc:65f041, label
```

## ssrc:[c8a322](https://llvm.org/docs/AMDGPU/gfx940_ssrc_c8a322.html), imm16:[0533c2](https://llvm.org/docs/AMDGPU/gfx940_imm16_0533c2.html) (6 Instructions)
* ssrc: `Size: 1 dword: s, flat_scratch, xnack_mask, vcc, ttmp, m0, exec`
* imm16: `Modifier:     integer_number, absolute_expression`
```
s_cmpk_eq_i32   ssrc:c8a322, imm16:0533c2
s_cmpk_ge_i32   ssrc:c8a322, imm16:0533c2
s_cmpk_gt_i32   ssrc:c8a322, imm16:0533c2
s_cmpk_le_i32   ssrc:c8a322, imm16:0533c2
s_cmpk_lg_i32   ssrc:c8a322, imm16:0533c2
s_cmpk_lt_i32   ssrc:c8a322, imm16:0533c2
```

## ssrc:[c8a322](https://llvm.org/docs/AMDGPU/gfx940_ssrc_c8a322.html), imm16:[169952](https://llvm.org/docs/AMDGPU/gfx940_imm16_169952.html) (6 Instructions)
* ssrc: `Size: 1 dword: s, flat_scratch, xnack_mask, vcc, ttmp, m0, exec`
* imm16: `Modifier:     integer_number, absolute_expression`
```
s_cmpk_eq_u32   ssrc:c8a322, imm16:169952
s_cmpk_ge_u32   ssrc:c8a322, imm16:169952
s_cmpk_gt_u32   ssrc:c8a322, imm16:169952
s_cmpk_le_u32   ssrc:c8a322, imm16:169952
s_cmpk_lg_u32   ssrc:c8a322, imm16:169952
s_cmpk_lt_u32   ssrc:c8a322, imm16:169952
```

## sdst:[06b266](https://llvm.org/docs/AMDGPU/gfx940_sdst_06b266.html), hwreg:[None](https://llvm.org/docs/AMDGPU/gfx940_hwreg.html) (1 Instructions)
* sdst: `Size: 1 dword: s, flat_scratch, xnack_mask, vcc, ttmp, m0, exec`
* hwreg: `Modifier:     integer_number, absolute_expression, integer numbers, absolute expressions`
```
s_getreg_b32    sdst:06b266, hwreg
```

## hwreg:[None](https://llvm.org/docs/AMDGPU/gfx940_hwreg.html), ssrc:[c8a322](https://llvm.org/docs/AMDGPU/gfx940_ssrc_c8a322.html) (1 Instructions)
* hwreg: `Modifier:     integer_number, absolute_expression, integer numbers, absolute expressions`
* ssrc: `Size: 1 dword: s, flat_scratch, xnack_mask, vcc, ttmp, m0, exec`
```
s_setreg_b32    hwreg, ssrc:c8a322
```

## hwreg:[None](https://llvm.org/docs/AMDGPU/gfx940_hwreg.html), simm32:[a3e80c](https://llvm.org/docs/AMDGPU/gfx940_simm32_a3e80c.html) (1 Instructions)
* hwreg: `Modifier:     integer_number, absolute_expression, integer numbers, absolute expressions`
* simm32: `Modifier:    integer_number, absolute_expression`
```
s_setreg_imm32_b32      hwreg, simm32:a3e80c
```
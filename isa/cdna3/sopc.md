<!-- Copyright Advanced Micro Devices, Inc. -->
<!-- SPDX-License-Identifier: MIT -->

# 6 Operand Types:
```
imask: Modifier:        integer_number, absolute_expression
ssrc0:c5d631: Size: 1 dword:    s, flat_scratch, xnack_mask, vcc, ttmp, m0, exec, vccz, execz, scc, constant, literal
ssrc1:c5d631: Size: 1 dword:    s, flat_scratch, xnack_mask, vcc, ttmp, m0, exec, vccz, execz, scc, constant, literal
ssrc:c5d631: Size: 1 dword:     s, flat_scratch, xnack_mask, vcc, ttmp, m0, exec, vccz, execz, scc, constant, literal
ssrc0:aee59c: Size: 2 dwords:   s, flat_scratch, xnack_mask, vcc, ttmp, exec, vccz, execz, scc, constant, literal
ssrc1:aee59c: Size: 2 dwords:   s, flat_scratch, xnack_mask, vcc, ttmp, exec, vccz, execz, scc, constant, literal
```
# 4 Operand Groups:
## ssrc0:[c5d631](https://llvm.org/docs/AMDGPU/gfx940_ssrc_c5d631.html), ssrc1:[c5d631](https://llvm.org/docs/AMDGPU/gfx940_ssrc_c5d631.html) (15 Instructions)
* ssrc0: `Size: 1 dword:        s, flat_scratch, xnack_mask, vcc, ttmp, m0, exec, vccz, execz, scc, constant, literal`
* ssrc1: `Size: 1 dword:        s, flat_scratch, xnack_mask, vcc, ttmp, m0, exec, vccz, execz, scc, constant, literal`
```
s_bitcmp0_b32   ssrc0:c5d631, ssrc1:c5d631
s_bitcmp1_b32   ssrc0:c5d631, ssrc1:c5d631
s_cmp_eq_i32    ssrc0:c5d631, ssrc1:c5d631
s_cmp_eq_u32    ssrc0:c5d631, ssrc1:c5d631
s_cmp_ge_i32    ssrc0:c5d631, ssrc1:c5d631
s_cmp_ge_u32    ssrc0:c5d631, ssrc1:c5d631
s_cmp_gt_i32    ssrc0:c5d631, ssrc1:c5d631
s_cmp_gt_u32    ssrc0:c5d631, ssrc1:c5d631
s_cmp_le_i32    ssrc0:c5d631, ssrc1:c5d631
s_cmp_le_u32    ssrc0:c5d631, ssrc1:c5d631
s_cmp_lg_i32    ssrc0:c5d631, ssrc1:c5d631
s_cmp_lg_u32    ssrc0:c5d631, ssrc1:c5d631
s_cmp_lt_i32    ssrc0:c5d631, ssrc1:c5d631
s_cmp_lt_u32    ssrc0:c5d631, ssrc1:c5d631
s_setvskip      ssrc0:c5d631, ssrc1:c5d631
```

## ssrc0:[aee59c](https://llvm.org/docs/AMDGPU/gfx940_ssrc_aee59c.html), ssrc1:[c5d631:u32](https://llvm.org/docs/AMDGPU/gfx940_ssrc_c5d631.html) (2 Instructions)
* ssrc0: `Size: 2 dwords:       s, flat_scratch, xnack_mask, vcc, ttmp, exec, vccz, execz, scc, constant, literal`
* ssrc1: `Size: 1 dword:        s, flat_scratch, xnack_mask, vcc, ttmp, m0, exec, vccz, execz, scc, constant, literal`
```
s_bitcmp0_b64   ssrc0:aee59c, ssrc1:c5d631:u32
s_bitcmp1_b64   ssrc0:aee59c, ssrc1:c5d631:u32
```

## ssrc0:[aee59c](https://llvm.org/docs/AMDGPU/gfx940_ssrc_aee59c.html), ssrc1:[aee59c](https://llvm.org/docs/AMDGPU/gfx940_ssrc_aee59c.html) (2 Instructions)
* ssrc0: `Size: 2 dwords:       s, flat_scratch, xnack_mask, vcc, ttmp, exec, vccz, execz, scc, constant, literal`
* ssrc1: `Size: 2 dwords:       s, flat_scratch, xnack_mask, vcc, ttmp, exec, vccz, execz, scc, constant, literal`
```
s_cmp_eq_u64    ssrc0:aee59c, ssrc1:aee59c
s_cmp_lg_u64    ssrc0:aee59c, ssrc1:aee59c
```

## ssrc:[c5d631](https://llvm.org/docs/AMDGPU/gfx940_ssrc_c5d631.html), imask:[None](https://llvm.org/docs/AMDGPU/gfx940_imask.html) (1 Instructions)
* ssrc: `Size: 1 dword: s, flat_scratch, xnack_mask, vcc, ttmp, m0, exec, vccz, execz, scc, constant, literal`
* imask: `Modifier:     integer_number, absolute_expression`
```
s_set_gpr_idx_on        ssrc:c5d631, imask
```
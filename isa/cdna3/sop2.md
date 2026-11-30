<!-- Copyright Advanced Micro Devices, Inc. -->
<!-- SPDX-License-Identifier: MIT -->

# 8 Operand Types:
```
sdst:06b266: Size: 1 dword:     s, flat_scratch, xnack_mask, vcc, ttmp, m0, exec
ssrc0:c5d631: Size: 1 dword:    s, flat_scratch, xnack_mask, vcc, ttmp, m0, exec, vccz, execz, scc, constant, literal
ssrc1:c5d631: Size: 1 dword:    s, flat_scratch, xnack_mask, vcc, ttmp, m0, exec, vccz, execz, scc, constant, literal
sdst:a319e6: Size: 2 dwords:    s, flat_scratch, xnack_mask, vcc, ttmp, exec
ssrc0:c31902: Size: 2 dwords:   s, flat_scratch, xnack_mask, vcc, ttmp, exec, vccz, execz, scc, constant
ssrc1:c31902: Size: 2 dwords:   s, flat_scratch, xnack_mask, vcc, ttmp, exec, vccz, execz, scc, constant
ssrc0:aee59c: Size: 2 dwords:   s, flat_scratch, xnack_mask, vcc, ttmp, exec, vccz, execz, scc, constant, literal
ssrc1:aee59c: Size: 2 dwords:   s, flat_scratch, xnack_mask, vcc, ttmp, exec, vccz, execz, scc, constant, literal
```
# 9 Operand Groups:
## ssrc0:[c31902](https://llvm.org/docs/AMDGPU/gfx940_ssrc_c31902.html), ssrc1:[c31902](https://llvm.org/docs/AMDGPU/gfx940_ssrc_c31902.html) (1 Instructions)
* ssrc0: `Size: 2 dwords:       s, flat_scratch, xnack_mask, vcc, ttmp, exec, vccz, execz, scc, constant`
* ssrc1: `Size: 2 dwords:       s, flat_scratch, xnack_mask, vcc, ttmp, exec, vccz, execz, scc, constant`
```
s_cbranch_g_fork        ssrc0:c31902, ssrc1:c31902
```

## ssrc0:[aee59c](https://llvm.org/docs/AMDGPU/gfx940_ssrc_aee59c.html), ssrc1:[c5d631:b32](https://llvm.org/docs/AMDGPU/gfx940_ssrc_c5d631.html) (1 Instructions)
* ssrc0: `Size: 2 dwords:       s, flat_scratch, xnack_mask, vcc, ttmp, exec, vccz, execz, scc, constant, literal`
* ssrc1: `Size: 1 dword:        s, flat_scratch, xnack_mask, vcc, ttmp, m0, exec, vccz, execz, scc, constant, literal`
```
s_rfe_restore_b64       ssrc0:aee59c, ssrc1:c5d631:b32
```

## sdst:[06b266](https://llvm.org/docs/AMDGPU/gfx940_sdst_06b266.html), ssrc0:[c5d631](https://llvm.org/docs/AMDGPU/gfx940_ssrc_c5d631.html), ssrc1:[c5d631](https://llvm.org/docs/AMDGPU/gfx940_ssrc_c5d631.html) (30 Instructions)
* sdst: `Size: 1 dword: s, flat_scratch, xnack_mask, vcc, ttmp, m0, exec`
* ssrc0: `Size: 1 dword:        s, flat_scratch, xnack_mask, vcc, ttmp, m0, exec, vccz, execz, scc, constant, literal`
* ssrc1: `Size: 1 dword:        s, flat_scratch, xnack_mask, vcc, ttmp, m0, exec, vccz, execz, scc, constant, literal`
```
s_absdiff_i32   sdst:06b266, ssrc0:c5d631, ssrc1:c5d631
s_add_i32       sdst:06b266, ssrc0:c5d631, ssrc1:c5d631
s_add_u32       sdst:06b266, ssrc0:c5d631, ssrc1:c5d631
s_addc_u32      sdst:06b266, ssrc0:c5d631, ssrc1:c5d631
s_and_b32       sdst:06b266, ssrc0:c5d631, ssrc1:c5d631
s_andn2_b32     sdst:06b266, ssrc0:c5d631, ssrc1:c5d631
s_bfe_u32       sdst:06b266, ssrc0:c5d631, ssrc1:c5d631
s_bfm_b32       sdst:06b266, ssrc0:c5d631, ssrc1:c5d631
s_cselect_b32   sdst:06b266, ssrc0:c5d631, ssrc1:c5d631
s_lshl1_add_u32 sdst:06b266, ssrc0:c5d631, ssrc1:c5d631
s_lshl2_add_u32 sdst:06b266, ssrc0:c5d631, ssrc1:c5d631
s_lshl3_add_u32 sdst:06b266, ssrc0:c5d631, ssrc1:c5d631
s_lshl4_add_u32 sdst:06b266, ssrc0:c5d631, ssrc1:c5d631
s_max_i32       sdst:06b266, ssrc0:c5d631, ssrc1:c5d631
s_max_u32       sdst:06b266, ssrc0:c5d631, ssrc1:c5d631
s_min_i32       sdst:06b266, ssrc0:c5d631, ssrc1:c5d631
s_min_u32       sdst:06b266, ssrc0:c5d631, ssrc1:c5d631
s_mul_hi_i32    sdst:06b266, ssrc0:c5d631, ssrc1:c5d631
s_mul_hi_u32    sdst:06b266, ssrc0:c5d631, ssrc1:c5d631
s_mul_i32       sdst:06b266, ssrc0:c5d631, ssrc1:c5d631
s_nand_b32      sdst:06b266, ssrc0:c5d631, ssrc1:c5d631
s_nor_b32       sdst:06b266, ssrc0:c5d631, ssrc1:c5d631
s_or_b32        sdst:06b266, ssrc0:c5d631, ssrc1:c5d631
s_orn2_b32      sdst:06b266, ssrc0:c5d631, ssrc1:c5d631
s_pack_ll_b32_b16       sdst:06b266, ssrc0:c5d631, ssrc1:c5d631
s_sub_i32       sdst:06b266, ssrc0:c5d631, ssrc1:c5d631
s_sub_u32       sdst:06b266, ssrc0:c5d631, ssrc1:c5d631
s_subb_u32      sdst:06b266, ssrc0:c5d631, ssrc1:c5d631
s_xnor_b32      sdst:06b266, ssrc0:c5d631, ssrc1:c5d631
s_xor_b32       sdst:06b266, ssrc0:c5d631, ssrc1:c5d631
```

## sdst:[a319e6](https://llvm.org/docs/AMDGPU/gfx940_sdst_a319e6.html), ssrc0:[aee59c](https://llvm.org/docs/AMDGPU/gfx940_ssrc_aee59c.html), ssrc1:[aee59c](https://llvm.org/docs/AMDGPU/gfx940_ssrc_aee59c.html) (9 Instructions)
* sdst: `Size: 2 dwords:        s, flat_scratch, xnack_mask, vcc, ttmp, exec`
* ssrc0: `Size: 2 dwords:       s, flat_scratch, xnack_mask, vcc, ttmp, exec, vccz, execz, scc, constant, literal`
* ssrc1: `Size: 2 dwords:       s, flat_scratch, xnack_mask, vcc, ttmp, exec, vccz, execz, scc, constant, literal`
```
s_and_b64       sdst:a319e6, ssrc0:aee59c, ssrc1:aee59c
s_andn2_b64     sdst:a319e6, ssrc0:aee59c, ssrc1:aee59c
s_cselect_b64   sdst:a319e6, ssrc0:aee59c, ssrc1:aee59c
s_nand_b64      sdst:a319e6, ssrc0:aee59c, ssrc1:aee59c
s_nor_b64       sdst:a319e6, ssrc0:aee59c, ssrc1:aee59c
s_or_b64        sdst:a319e6, ssrc0:aee59c, ssrc1:aee59c
s_orn2_b64      sdst:a319e6, ssrc0:aee59c, ssrc1:aee59c
s_xnor_b64      sdst:a319e6, ssrc0:aee59c, ssrc1:aee59c
s_xor_b64       sdst:a319e6, ssrc0:aee59c, ssrc1:aee59c
```

## sdst:[06b266](https://llvm.org/docs/AMDGPU/gfx940_sdst_06b266.html), ssrc0:[c5d631](https://llvm.org/docs/AMDGPU/gfx940_ssrc_c5d631.html), ssrc1:[c5d631:u32](https://llvm.org/docs/AMDGPU/gfx940_ssrc_c5d631.html) (4 Instructions)
* sdst: `Size: 1 dword: s, flat_scratch, xnack_mask, vcc, ttmp, m0, exec`
* ssrc0: `Size: 1 dword:        s, flat_scratch, xnack_mask, vcc, ttmp, m0, exec, vccz, execz, scc, constant, literal`
* ssrc1: `Size: 1 dword:        s, flat_scratch, xnack_mask, vcc, ttmp, m0, exec, vccz, execz, scc, constant, literal`
```
s_ashr_i32      sdst:06b266, ssrc0:c5d631, ssrc1:c5d631:u32
s_bfe_i32       sdst:06b266, ssrc0:c5d631, ssrc1:c5d631:u32
s_lshl_b32      sdst:06b266, ssrc0:c5d631, ssrc1:c5d631:u32
s_lshr_b32      sdst:06b266, ssrc0:c5d631, ssrc1:c5d631:u32
```

## sdst:[a319e6](https://llvm.org/docs/AMDGPU/gfx940_sdst_a319e6.html), ssrc0:[aee59c](https://llvm.org/docs/AMDGPU/gfx940_ssrc_aee59c.html), ssrc1:[c5d631:u32](https://llvm.org/docs/AMDGPU/gfx940_ssrc_c5d631.html) (5 Instructions)
* sdst: `Size: 2 dwords:        s, flat_scratch, xnack_mask, vcc, ttmp, exec`
* ssrc0: `Size: 2 dwords:       s, flat_scratch, xnack_mask, vcc, ttmp, exec, vccz, execz, scc, constant, literal`
* ssrc1: `Size: 1 dword:        s, flat_scratch, xnack_mask, vcc, ttmp, m0, exec, vccz, execz, scc, constant, literal`
```
s_ashr_i64      sdst:a319e6, ssrc0:aee59c, ssrc1:c5d631:u32
s_bfe_i64       sdst:a319e6, ssrc0:aee59c, ssrc1:c5d631:u32
s_bfe_u64       sdst:a319e6, ssrc0:aee59c, ssrc1:c5d631:u32
s_lshl_b64      sdst:a319e6, ssrc0:aee59c, ssrc1:c5d631:u32
s_lshr_b64      sdst:a319e6, ssrc0:aee59c, ssrc1:c5d631:u32
```

## sdst:[a319e6](https://llvm.org/docs/AMDGPU/gfx940_sdst_a319e6.html), ssrc0:[c5d631:b32](https://llvm.org/docs/AMDGPU/gfx940_ssrc_c5d631.html), ssrc1:[c5d631:b32](https://llvm.org/docs/AMDGPU/gfx940_ssrc_c5d631.html) (1 Instructions)
* sdst: `Size: 2 dwords:        s, flat_scratch, xnack_mask, vcc, ttmp, exec`
* ssrc0: `Size: 1 dword:        s, flat_scratch, xnack_mask, vcc, ttmp, m0, exec, vccz, execz, scc, constant, literal`
* ssrc1: `Size: 1 dword:        s, flat_scratch, xnack_mask, vcc, ttmp, m0, exec, vccz, execz, scc, constant, literal`
```
s_bfm_b64       sdst:a319e6, ssrc0:c5d631:b32, ssrc1:c5d631:b32
```

## sdst:[06b266](https://llvm.org/docs/AMDGPU/gfx940_sdst_06b266.html), ssrc0:[c5d631:b32](https://llvm.org/docs/AMDGPU/gfx940_ssrc_c5d631.html), ssrc1:[c5d631:b32](https://llvm.org/docs/AMDGPU/gfx940_ssrc_c5d631.html) (1 Instructions)
* sdst: `Size: 1 dword: s, flat_scratch, xnack_mask, vcc, ttmp, m0, exec`
* ssrc0: `Size: 1 dword:        s, flat_scratch, xnack_mask, vcc, ttmp, m0, exec, vccz, execz, scc, constant, literal`
* ssrc1: `Size: 1 dword:        s, flat_scratch, xnack_mask, vcc, ttmp, m0, exec, vccz, execz, scc, constant, literal`
```
s_pack_hh_b32_b16       sdst:06b266, ssrc0:c5d631:b32, ssrc1:c5d631:b32
```

## sdst:[06b266](https://llvm.org/docs/AMDGPU/gfx940_sdst_06b266.html), ssrc0:[c5d631](https://llvm.org/docs/AMDGPU/gfx940_ssrc_c5d631.html), ssrc1:[c5d631:b32](https://llvm.org/docs/AMDGPU/gfx940_ssrc_c5d631.html) (1 Instructions)
* sdst: `Size: 1 dword: s, flat_scratch, xnack_mask, vcc, ttmp, m0, exec`
* ssrc0: `Size: 1 dword:        s, flat_scratch, xnack_mask, vcc, ttmp, m0, exec, vccz, execz, scc, constant, literal`
* ssrc1: `Size: 1 dword:        s, flat_scratch, xnack_mask, vcc, ttmp, m0, exec, vccz, execz, scc, constant, literal`
```
s_pack_lh_b32_b16       sdst:06b266, ssrc0:c5d631, ssrc1:c5d631:b32
```
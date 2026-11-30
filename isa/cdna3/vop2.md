<!-- Copyright Advanced Micro Devices, Inc. -->
<!-- SPDX-License-Identifier: MIT -->

# 17 Operand Types:
```
simm32:6f0844: Other:   floating-point_number, integer_number, absolute_expression, here
simm32:be0c1c: Other:   floating-point_number, integer_number, absolute_expression, here
vdst:89680f: Size: 1 dword:     v
vsrc1:6802ce: Size: 1 dword:    v
vsrc0:6802ce: Size: 1 dword:    v
vsrc2:6802ce: Size: 1 dword:    v
src0:d578c4: Size: 1 dword:     v, s, flat_scratch, xnack_mask, vcc, ttmp, m0, exec, vccz, execz, scc, constant
src1:d578c4: Size: 1 dword:     v, s, flat_scratch, xnack_mask, vcc, ttmp, m0, exec, vccz, execz, scc, constant
src0:e1561c: Size: 1 dword:     v, s, flat_scratch, xnack_mask, vcc, ttmp, m0, exec, vccz, execz, scc, constant, literal
src0:d95796: Size: 1 dword:     v, s, flat_scratch, xnack_mask, vcc, ttmp, m0, exec, vccz, execz, scc, iconst, ival
src1:d95796: Size: 1 dword:     v, s, flat_scratch, xnack_mask, vcc, ttmp, m0, exec, vccz, execz, scc, iconst, ival
src0:4de5c6: Size: 1 dword:     v, s, flat_scratch, xnack_mask, vcc, ttmp, m0, exec, vccz, execz, scc, iconst, ival, literal
vdst:bdb32f: Size: 2 dwords:    v
vsrc1:fd235e: Size: 2 dwords:   v
vsrc0:fd235e: Size: 2 dwords:   v
src0:56ed80: Size: 2 dwords:    v, s, flat_scratch, xnack_mask, vcc, ttmp, exec, vccz, execz, scc, constant, literal
vcc: Size: 2 dwords:    vcc
```
# 40 Operand Groups:
## vdst:[89680f](https://llvm.org/docs/AMDGPU/gfx940_vdst_89680f.html), src0:[e1561c](https://llvm.org/docs/AMDGPU/gfx940_src_e1561c.html), vsrc1:[6802ce](https://llvm.org/docs/AMDGPU/gfx940_vsrc_6802ce.html)  (30 Instructions)
* vdst: `Size: 1 dword: v`
* src0: `Size: 1 dword: v, s, flat_scratch, xnack_mask, vcc, ttmp, m0, exec, vccz, execz, scc, constant, literal`
* vsrc1: `Size: 1 dword:        v`
```
v_add_f16       vdst:89680f, src0:e1561c, vsrc1:6802ce
v_add_f32       vdst:89680f, src0:e1561c, vsrc1:6802ce
v_add_u32       vdst:89680f, src0:e1561c, vsrc1:6802ce
v_and_b32       vdst:89680f, src0:e1561c, vsrc1:6802ce
v_fmac_f32      vdst:89680f, src0:e1561c, vsrc1:6802ce
v_mac_f16       vdst:89680f, src0:e1561c, vsrc1:6802ce
v_max_f16       vdst:89680f, src0:e1561c, vsrc1:6802ce
v_max_f32       vdst:89680f, src0:e1561c, vsrc1:6802ce
v_max_i32       vdst:89680f, src0:e1561c, vsrc1:6802ce
v_max_u32       vdst:89680f, src0:e1561c, vsrc1:6802ce
v_min_f16       vdst:89680f, src0:e1561c, vsrc1:6802ce
v_min_f32       vdst:89680f, src0:e1561c, vsrc1:6802ce
v_min_i32       vdst:89680f, src0:e1561c, vsrc1:6802ce
v_min_u32       vdst:89680f, src0:e1561c, vsrc1:6802ce
v_mul_f16       vdst:89680f, src0:e1561c, vsrc1:6802ce
v_mul_f32       vdst:89680f, src0:e1561c, vsrc1:6802ce
v_mul_hi_i32_i24        vdst:89680f, src0:e1561c, vsrc1:6802ce
v_mul_hi_u32_u24        vdst:89680f, src0:e1561c, vsrc1:6802ce
v_mul_i32_i24   vdst:89680f, src0:e1561c, vsrc1:6802ce
v_mul_u32_u24   vdst:89680f, src0:e1561c, vsrc1:6802ce
v_or_b32        vdst:89680f, src0:e1561c, vsrc1:6802ce
v_pk_fmac_f16   vdst:89680f, src0:e1561c, vsrc1:6802ce
v_sub_f16       vdst:89680f, src0:e1561c, vsrc1:6802ce
v_sub_f32       vdst:89680f, src0:e1561c, vsrc1:6802ce
v_sub_u32       vdst:89680f, src0:e1561c, vsrc1:6802ce
v_subrev_f16    vdst:89680f, src0:e1561c, vsrc1:6802ce
v_subrev_f32    vdst:89680f, src0:e1561c, vsrc1:6802ce
v_subrev_u32    vdst:89680f, src0:e1561c, vsrc1:6802ce
v_xnor_b32      vdst:89680f, src0:e1561c, vsrc1:6802ce
v_xor_b32       vdst:89680f, src0:e1561c, vsrc1:6802ce
```

## vdst:[89680f](https://llvm.org/docs/AMDGPU/gfx940_vdst_89680f.html), vsrc0:[6802ce](https://llvm.org/docs/AMDGPU/gfx940_vsrc_6802ce.html), vsrc1:[6802ce](https://llvm.org/docs/AMDGPU/gfx940_vsrc_6802ce.html) [dpp32_ctrl](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-dpp32-ctrl), [row_mask](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-row-mask), [bank_mask](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-bank-mask), [bound_ctrl](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-bound-ctrl) (37 Instructions)
* vdst: `Size: 1 dword: v`
* vsrc0: `Size: 1 dword:        v`
* vsrc1: `Size: 1 dword:        v`
```
v_add_f16_dpp   vdst:89680f, vsrc0:6802ce, vsrc1:6802ce dpp32_ctrl row_mask bank_mask bound_ctrl
v_add_f32_dpp   vdst:89680f, vsrc0:6802ce, vsrc1:6802ce dpp32_ctrl row_mask bank_mask bound_ctrl
v_add_u16_dpp   vdst:89680f, vsrc0:6802ce, vsrc1:6802ce dpp32_ctrl row_mask bank_mask bound_ctrl
v_add_u32_dpp   vdst:89680f, vsrc0:6802ce, vsrc1:6802ce dpp32_ctrl row_mask bank_mask bound_ctrl
v_and_b32_dpp   vdst:89680f, vsrc0:6802ce, vsrc1:6802ce dpp32_ctrl row_mask bank_mask bound_ctrl
v_fmac_f32_dpp  vdst:89680f, vsrc0:6802ce, vsrc1:6802ce dpp32_ctrl row_mask bank_mask bound_ctrl
v_mac_f16_dpp   vdst:89680f, vsrc0:6802ce, vsrc1:6802ce dpp32_ctrl row_mask bank_mask bound_ctrl
v_max_f16_dpp   vdst:89680f, vsrc0:6802ce, vsrc1:6802ce dpp32_ctrl row_mask bank_mask bound_ctrl
v_max_f32_dpp   vdst:89680f, vsrc0:6802ce, vsrc1:6802ce dpp32_ctrl row_mask bank_mask bound_ctrl
v_max_i16_dpp   vdst:89680f, vsrc0:6802ce, vsrc1:6802ce dpp32_ctrl row_mask bank_mask bound_ctrl
v_max_i32_dpp   vdst:89680f, vsrc0:6802ce, vsrc1:6802ce dpp32_ctrl row_mask bank_mask bound_ctrl
v_max_u16_dpp   vdst:89680f, vsrc0:6802ce, vsrc1:6802ce dpp32_ctrl row_mask bank_mask bound_ctrl
v_max_u32_dpp   vdst:89680f, vsrc0:6802ce, vsrc1:6802ce dpp32_ctrl row_mask bank_mask bound_ctrl
v_min_f16_dpp   vdst:89680f, vsrc0:6802ce, vsrc1:6802ce dpp32_ctrl row_mask bank_mask bound_ctrl
v_min_f32_dpp   vdst:89680f, vsrc0:6802ce, vsrc1:6802ce dpp32_ctrl row_mask bank_mask bound_ctrl
v_min_i16_dpp   vdst:89680f, vsrc0:6802ce, vsrc1:6802ce dpp32_ctrl row_mask bank_mask bound_ctrl
v_min_i32_dpp   vdst:89680f, vsrc0:6802ce, vsrc1:6802ce dpp32_ctrl row_mask bank_mask bound_ctrl
v_min_u16_dpp   vdst:89680f, vsrc0:6802ce, vsrc1:6802ce dpp32_ctrl row_mask bank_mask bound_ctrl
v_min_u32_dpp   vdst:89680f, vsrc0:6802ce, vsrc1:6802ce dpp32_ctrl row_mask bank_mask bound_ctrl
v_mul_f16_dpp   vdst:89680f, vsrc0:6802ce, vsrc1:6802ce dpp32_ctrl row_mask bank_mask bound_ctrl
v_mul_f32_dpp   vdst:89680f, vsrc0:6802ce, vsrc1:6802ce dpp32_ctrl row_mask bank_mask bound_ctrl
v_mul_hi_i32_i24_dpp    vdst:89680f, vsrc0:6802ce, vsrc1:6802ce dpp32_ctrl row_mask bank_mask bound_ctrl
v_mul_hi_u32_u24_dpp    vdst:89680f, vsrc0:6802ce, vsrc1:6802ce dpp32_ctrl row_mask bank_mask bound_ctrl
v_mul_i32_i24_dpp       vdst:89680f, vsrc0:6802ce, vsrc1:6802ce dpp32_ctrl row_mask bank_mask bound_ctrl
v_mul_lo_u16_dpp        vdst:89680f, vsrc0:6802ce, vsrc1:6802ce dpp32_ctrl row_mask bank_mask bound_ctrl
v_mul_u32_u24_dpp       vdst:89680f, vsrc0:6802ce, vsrc1:6802ce dpp32_ctrl row_mask bank_mask bound_ctrl
v_or_b32_dpp    vdst:89680f, vsrc0:6802ce, vsrc1:6802ce dpp32_ctrl row_mask bank_mask bound_ctrl
v_sub_f16_dpp   vdst:89680f, vsrc0:6802ce, vsrc1:6802ce dpp32_ctrl row_mask bank_mask bound_ctrl
v_sub_f32_dpp   vdst:89680f, vsrc0:6802ce, vsrc1:6802ce dpp32_ctrl row_mask bank_mask bound_ctrl
v_sub_u16_dpp   vdst:89680f, vsrc0:6802ce, vsrc1:6802ce dpp32_ctrl row_mask bank_mask bound_ctrl
v_sub_u32_dpp   vdst:89680f, vsrc0:6802ce, vsrc1:6802ce dpp32_ctrl row_mask bank_mask bound_ctrl
v_subrev_f16_dpp        vdst:89680f, vsrc0:6802ce, vsrc1:6802ce dpp32_ctrl row_mask bank_mask bound_ctrl
v_subrev_f32_dpp        vdst:89680f, vsrc0:6802ce, vsrc1:6802ce dpp32_ctrl row_mask bank_mask bound_ctrl
v_subrev_u16_dpp        vdst:89680f, vsrc0:6802ce, vsrc1:6802ce dpp32_ctrl row_mask bank_mask bound_ctrl
v_subrev_u32_dpp        vdst:89680f, vsrc0:6802ce, vsrc1:6802ce dpp32_ctrl row_mask bank_mask bound_ctrl
v_xnor_b32_dpp  vdst:89680f, vsrc0:6802ce, vsrc1:6802ce dpp32_ctrl row_mask bank_mask bound_ctrl
v_xor_b32_dpp   vdst:89680f, vsrc0:6802ce, vsrc1:6802ce dpp32_ctrl row_mask bank_mask bound_ctrl
```

## vdst:[89680f](https://llvm.org/docs/AMDGPU/gfx940_vdst_89680f.html), src0:[d578c4](https://llvm.org/docs/AMDGPU/gfx940_src_d578c4.html), src1:[d578c4](https://llvm.org/docs/AMDGPU/gfx940_src_d578c4.html) [clamp](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-clamp), [omod](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-omod), [dst_sel](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-dst-sel), [dst_unused](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-dst-unused), [src0_sel](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-src0-sel), [src1_sel](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-src1-sel) (12 Instructions)
* vdst: `Size: 1 dword: v`
* src0: `Size: 1 dword: v, s, flat_scratch, xnack_mask, vcc, ttmp, m0, exec, vccz, execz, scc, constant`
* src1: `Size: 1 dword: v, s, flat_scratch, xnack_mask, vcc, ttmp, m0, exec, vccz, execz, scc, constant`
```
v_add_f16_sdwa  vdst:89680f, src0:d578c4, src1:d578c4 clamp omod dst_sel dst_unused src0_sel src1_sel
v_add_f32_sdwa  vdst:89680f, src0:d578c4, src1:d578c4 clamp omod dst_sel dst_unused src0_sel src1_sel
v_max_f16_sdwa  vdst:89680f, src0:d578c4, src1:d578c4 clamp omod dst_sel dst_unused src0_sel src1_sel
v_max_f32_sdwa  vdst:89680f, src0:d578c4, src1:d578c4 clamp omod dst_sel dst_unused src0_sel src1_sel
v_min_f16_sdwa  vdst:89680f, src0:d578c4, src1:d578c4 clamp omod dst_sel dst_unused src0_sel src1_sel
v_min_f32_sdwa  vdst:89680f, src0:d578c4, src1:d578c4 clamp omod dst_sel dst_unused src0_sel src1_sel
v_mul_f16_sdwa  vdst:89680f, src0:d578c4, src1:d578c4 clamp omod dst_sel dst_unused src0_sel src1_sel
v_mul_f32_sdwa  vdst:89680f, src0:d578c4, src1:d578c4 clamp omod dst_sel dst_unused src0_sel src1_sel
v_sub_f16_sdwa  vdst:89680f, src0:d578c4, src1:d578c4 clamp omod dst_sel dst_unused src0_sel src1_sel
v_sub_f32_sdwa  vdst:89680f, src0:d578c4, src1:d578c4 clamp omod dst_sel dst_unused src0_sel src1_sel
v_subrev_f16_sdwa       vdst:89680f, src0:d578c4, src1:d578c4 clamp omod dst_sel dst_unused src0_sel src1_sel
v_subrev_f32_sdwa       vdst:89680f, src0:d578c4, src1:d578c4 clamp omod dst_sel dst_unused src0_sel src1_sel
```

## vdst:[89680f](https://llvm.org/docs/AMDGPU/gfx940_vdst_89680f.html), src0:[4de5c6](https://llvm.org/docs/AMDGPU/gfx940_src_4de5c6.html), vsrc1:[6802ce](https://llvm.org/docs/AMDGPU/gfx940_vsrc_6802ce.html)  (8 Instructions)
* vdst: `Size: 1 dword: v`
* src0: `Size: 1 dword: v, s, flat_scratch, xnack_mask, vcc, ttmp, m0, exec, vccz, execz, scc, iconst, ival, literal`
* vsrc1: `Size: 1 dword:        v`
```
v_add_u16       vdst:89680f, src0:4de5c6, vsrc1:6802ce
v_max_i16       vdst:89680f, src0:4de5c6, vsrc1:6802ce
v_max_u16       vdst:89680f, src0:4de5c6, vsrc1:6802ce
v_min_i16       vdst:89680f, src0:4de5c6, vsrc1:6802ce
v_min_u16       vdst:89680f, src0:4de5c6, vsrc1:6802ce
v_mul_lo_u16    vdst:89680f, src0:4de5c6, vsrc1:6802ce
v_sub_u16       vdst:89680f, src0:4de5c6, vsrc1:6802ce
v_subrev_u16    vdst:89680f, src0:4de5c6, vsrc1:6802ce
```

## vdst:[89680f](https://llvm.org/docs/AMDGPU/gfx940_vdst_89680f.html), src0:[d95796](https://llvm.org/docs/AMDGPU/gfx940_src_d95796.html), src1:[d95796](https://llvm.org/docs/AMDGPU/gfx940_src_d95796.html) [clamp](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-clamp), [dst_sel](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-dst-sel), [dst_unused](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-dst-unused), [src0_sel](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-src0-sel), [src1_sel](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-src1-sel) (3 Instructions)
* vdst: `Size: 1 dword: v`
* src0: `Size: 1 dword: v, s, flat_scratch, xnack_mask, vcc, ttmp, m0, exec, vccz, execz, scc, iconst, ival`
* src1: `Size: 1 dword: v, s, flat_scratch, xnack_mask, vcc, ttmp, m0, exec, vccz, execz, scc, iconst, ival`
```
v_add_u16_sdwa  vdst:89680f, src0:d95796, src1:d95796 clamp dst_sel dst_unused src0_sel src1_sel
v_sub_u16_sdwa  vdst:89680f, src0:d95796, src1:d95796 clamp dst_sel dst_unused src0_sel src1_sel
v_subrev_u16_sdwa       vdst:89680f, src0:d95796, src1:d95796 clamp dst_sel dst_unused src0_sel src1_sel
```

## vdst:[89680f](https://llvm.org/docs/AMDGPU/gfx940_vdst_89680f.html), src0:[d578c4](https://llvm.org/docs/AMDGPU/gfx940_src_d578c4.html), src1:[d578c4](https://llvm.org/docs/AMDGPU/gfx940_src_d578c4.html) [clamp](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-clamp), [dst_sel](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-dst-sel), [dst_unused](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-dst-unused), [src0_sel](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-src0-sel), [src1_sel](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-src1-sel) (5 Instructions)
* vdst: `Size: 1 dword: v`
* src0: `Size: 1 dword: v, s, flat_scratch, xnack_mask, vcc, ttmp, m0, exec, vccz, execz, scc, constant`
* src1: `Size: 1 dword: v, s, flat_scratch, xnack_mask, vcc, ttmp, m0, exec, vccz, execz, scc, constant`
```
v_add_u32_sdwa  vdst:89680f, src0:d578c4, src1:d578c4 clamp dst_sel dst_unused src0_sel src1_sel
v_mul_i32_i24_sdwa      vdst:89680f, src0:d578c4, src1:d578c4 clamp dst_sel dst_unused src0_sel src1_sel
v_mul_u32_u24_sdwa      vdst:89680f, src0:d578c4, src1:d578c4 clamp dst_sel dst_unused src0_sel src1_sel
v_sub_u32_sdwa  vdst:89680f, src0:d578c4, src1:d578c4 clamp dst_sel dst_unused src0_sel src1_sel
v_subrev_u32_sdwa       vdst:89680f, src0:d578c4, src1:d578c4 clamp dst_sel dst_unused src0_sel src1_sel
```

## vdst:[89680f](https://llvm.org/docs/AMDGPU/gfx940_vdst_89680f.html), src0:[d578c4](https://llvm.org/docs/AMDGPU/gfx940_src_d578c4.html), src1:[d578c4](https://llvm.org/docs/AMDGPU/gfx940_src_d578c4.html) [dst_sel](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-dst-sel), [dst_unused](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-dst-unused), [src0_sel](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-src0-sel), [src1_sel](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-src1-sel) (10 Instructions)
* vdst: `Size: 1 dword: v`
* src0: `Size: 1 dword: v, s, flat_scratch, xnack_mask, vcc, ttmp, m0, exec, vccz, execz, scc, constant`
* src1: `Size: 1 dword: v, s, flat_scratch, xnack_mask, vcc, ttmp, m0, exec, vccz, execz, scc, constant`
```
v_and_b32_sdwa  vdst:89680f, src0:d578c4, src1:d578c4 dst_sel dst_unused src0_sel src1_sel
v_max_i32_sdwa  vdst:89680f, src0:d578c4, src1:d578c4 dst_sel dst_unused src0_sel src1_sel
v_max_u32_sdwa  vdst:89680f, src0:d578c4, src1:d578c4 dst_sel dst_unused src0_sel src1_sel
v_min_i32_sdwa  vdst:89680f, src0:d578c4, src1:d578c4 dst_sel dst_unused src0_sel src1_sel
v_min_u32_sdwa  vdst:89680f, src0:d578c4, src1:d578c4 dst_sel dst_unused src0_sel src1_sel
v_mul_hi_i32_i24_sdwa   vdst:89680f, src0:d578c4, src1:d578c4 dst_sel dst_unused src0_sel src1_sel
v_mul_hi_u32_u24_sdwa   vdst:89680f, src0:d578c4, src1:d578c4 dst_sel dst_unused src0_sel src1_sel
v_or_b32_sdwa   vdst:89680f, src0:d578c4, src1:d578c4 dst_sel dst_unused src0_sel src1_sel
v_xnor_b32_sdwa vdst:89680f, src0:d578c4, src1:d578c4 dst_sel dst_unused src0_sel src1_sel
v_xor_b32_sdwa  vdst:89680f, src0:d578c4, src1:d578c4 dst_sel dst_unused src0_sel src1_sel
```

## vdst:[89680f](https://llvm.org/docs/AMDGPU/gfx940_vdst_89680f.html), src0:[4de5c6:u16](https://llvm.org/docs/AMDGPU/gfx940_src_4de5c6.html), vsrc1:[6802ce](https://llvm.org/docs/AMDGPU/gfx940_vsrc_6802ce.html)  (3 Instructions)
* vdst: `Size: 1 dword: v`
* src0: `Size: 1 dword: v, s, flat_scratch, xnack_mask, vcc, ttmp, m0, exec, vccz, execz, scc, iconst, ival, literal`
* vsrc1: `Size: 1 dword:        v`
```
v_ashrrev_i16   vdst:89680f, src0:4de5c6:u16, vsrc1:6802ce
v_lshlrev_b16   vdst:89680f, src0:4de5c6:u16, vsrc1:6802ce
v_lshrrev_b16   vdst:89680f, src0:4de5c6:u16, vsrc1:6802ce
```

## vdst:[89680f](https://llvm.org/docs/AMDGPU/gfx940_vdst_89680f.html), vsrc0:[6802ce:u16](https://llvm.org/docs/AMDGPU/gfx940_vsrc_6802ce.html), vsrc1:[6802ce](https://llvm.org/docs/AMDGPU/gfx940_vsrc_6802ce.html) [dpp32_ctrl](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-dpp32-ctrl), [row_mask](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-row-mask), [bank_mask](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-bank-mask), [bound_ctrl](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-bound-ctrl) (3 Instructions)
* vdst: `Size: 1 dword: v`
* vsrc0: `Size: 1 dword:        v`
* vsrc1: `Size: 1 dword:        v`
```
v_ashrrev_i16_dpp       vdst:89680f, vsrc0:6802ce:u16, vsrc1:6802ce dpp32_ctrl row_mask bank_mask bound_ctrl
v_lshlrev_b16_dpp       vdst:89680f, vsrc0:6802ce:u16, vsrc1:6802ce dpp32_ctrl row_mask bank_mask bound_ctrl
v_lshrrev_b16_dpp       vdst:89680f, vsrc0:6802ce:u16, vsrc1:6802ce dpp32_ctrl row_mask bank_mask bound_ctrl
```

## vdst:[89680f](https://llvm.org/docs/AMDGPU/gfx940_vdst_89680f.html), src0:[d95796:m](https://llvm.org/docs/AMDGPU/gfx940_src_d95796.html), src1:[d95796](https://llvm.org/docs/AMDGPU/gfx940_src_d95796.html) [dst_sel](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-dst-sel), [dst_unused](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-dst-unused), [src0_sel](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-src0-sel), [src1_sel](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-src1-sel) (3 Instructions)
* vdst: `Size: 1 dword: v`
* src0: `Size: 1 dword: v, s, flat_scratch, xnack_mask, vcc, ttmp, m0, exec, vccz, execz, scc, iconst, ival`
* src1: `Size: 1 dword: v, s, flat_scratch, xnack_mask, vcc, ttmp, m0, exec, vccz, execz, scc, iconst, ival`
```
v_ashrrev_i16_sdwa      vdst:89680f, src0:d95796:m, src1:d95796 dst_sel dst_unused src0_sel src1_sel
v_lshlrev_b16_sdwa      vdst:89680f, src0:d95796:m, src1:d95796 dst_sel dst_unused src0_sel src1_sel
v_lshrrev_b16_sdwa      vdst:89680f, src0:d95796:m, src1:d95796 dst_sel dst_unused src0_sel src1_sel
```

## vdst:[89680f](https://llvm.org/docs/AMDGPU/gfx940_vdst_89680f.html), src0:[e1561c:u32](https://llvm.org/docs/AMDGPU/gfx940_src_e1561c.html), vsrc1:[6802ce](https://llvm.org/docs/AMDGPU/gfx940_vsrc_6802ce.html)  (3 Instructions)
* vdst: `Size: 1 dword: v`
* src0: `Size: 1 dword: v, s, flat_scratch, xnack_mask, vcc, ttmp, m0, exec, vccz, execz, scc, constant, literal`
* vsrc1: `Size: 1 dword:        v`
```
v_ashrrev_i32   vdst:89680f, src0:e1561c:u32, vsrc1:6802ce
v_lshlrev_b32   vdst:89680f, src0:e1561c:u32, vsrc1:6802ce
v_lshrrev_b32   vdst:89680f, src0:e1561c:u32, vsrc1:6802ce
```

## vdst:[89680f](https://llvm.org/docs/AMDGPU/gfx940_vdst_89680f.html), vsrc0:[6802ce:u32](https://llvm.org/docs/AMDGPU/gfx940_vsrc_6802ce.html), vsrc1:[6802ce](https://llvm.org/docs/AMDGPU/gfx940_vsrc_6802ce.html) [dpp32_ctrl](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-dpp32-ctrl), [row_mask](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-row-mask), [bank_mask](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-bank-mask), [bound_ctrl](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-bound-ctrl) (3 Instructions)
* vdst: `Size: 1 dword: v`
* vsrc0: `Size: 1 dword:        v`
* vsrc1: `Size: 1 dword:        v`
```
v_ashrrev_i32_dpp       vdst:89680f, vsrc0:6802ce:u32, vsrc1:6802ce dpp32_ctrl row_mask bank_mask bound_ctrl
v_lshlrev_b32_dpp       vdst:89680f, vsrc0:6802ce:u32, vsrc1:6802ce dpp32_ctrl row_mask bank_mask bound_ctrl
v_lshrrev_b32_dpp       vdst:89680f, vsrc0:6802ce:u32, vsrc1:6802ce dpp32_ctrl row_mask bank_mask bound_ctrl
```

## vdst:[89680f](https://llvm.org/docs/AMDGPU/gfx940_vdst_89680f.html), src0:[d578c4:m](https://llvm.org/docs/AMDGPU/gfx940_src_d578c4.html), src1:[d578c4](https://llvm.org/docs/AMDGPU/gfx940_src_d578c4.html) [dst_sel](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-dst-sel), [dst_unused](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-dst-unused), [src0_sel](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-src0-sel), [src1_sel](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-src1-sel) (3 Instructions)
* vdst: `Size: 1 dword: v`
* src0: `Size: 1 dword: v, s, flat_scratch, xnack_mask, vcc, ttmp, m0, exec, vccz, execz, scc, constant`
* src1: `Size: 1 dword: v, s, flat_scratch, xnack_mask, vcc, ttmp, m0, exec, vccz, execz, scc, constant`
```
v_ashrrev_i32_sdwa      vdst:89680f, src0:d578c4:m, src1:d578c4 dst_sel dst_unused src0_sel src1_sel
v_lshlrev_b32_sdwa      vdst:89680f, src0:d578c4:m, src1:d578c4 dst_sel dst_unused src0_sel src1_sel
v_lshrrev_b32_sdwa      vdst:89680f, src0:d578c4:m, src1:d578c4 dst_sel dst_unused src0_sel src1_sel
```

## vdst:[89680f](https://llvm.org/docs/AMDGPU/gfx940_vdst_89680f.html), src0:[e1561c:f16x2](https://llvm.org/docs/AMDGPU/gfx940_src_e1561c.html), vsrc1:[6802ce:f16x2](https://llvm.org/docs/AMDGPU/gfx940_vsrc_6802ce.html)  (1 Instructions)
* vdst: `Size: 1 dword: v`
* src0: `Size: 1 dword: v, s, flat_scratch, xnack_mask, vcc, ttmp, m0, exec, vccz, execz, scc, constant, literal`
* vsrc1: `Size: 1 dword:        v`
```
v_dot2c_f32_f16 vdst:89680f, src0:e1561c:f16x2, vsrc1:6802ce:f16x2
```

## vdst:[89680f](https://llvm.org/docs/AMDGPU/gfx940_vdst_89680f.html), vsrc0:[6802ce:m](https://llvm.org/docs/AMDGPU/gfx940_vsrc_6802ce.html), vsrc1:[6802ce:m](https://llvm.org/docs/AMDGPU/gfx940_vsrc_6802ce.html) [dpp32_ctrl](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-dpp32-ctrl), [row_mask](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-row-mask), [bank_mask](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-bank-mask), [bound_ctrl](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-bound-ctrl) (1 Instructions)
* vdst: `Size: 1 dword: v`
* vsrc0: `Size: 1 dword:        v`
* vsrc1: `Size: 1 dword:        v`
```
v_dot2c_f32_f16_dpp     vdst:89680f, vsrc0:6802ce:m, vsrc1:6802ce:m dpp32_ctrl row_mask bank_mask bound_ctrl
```

## vdst:[89680f](https://llvm.org/docs/AMDGPU/gfx940_vdst_89680f.html), src0:[e1561c:i16x2](https://llvm.org/docs/AMDGPU/gfx940_src_e1561c.html), vsrc1:[6802ce:i16x2](https://llvm.org/docs/AMDGPU/gfx940_vsrc_6802ce.html)  (1 Instructions)
* vdst: `Size: 1 dword: v`
* src0: `Size: 1 dword: v, s, flat_scratch, xnack_mask, vcc, ttmp, m0, exec, vccz, execz, scc, constant, literal`
* vsrc1: `Size: 1 dword:        v`
```
v_dot2c_i32_i16 vdst:89680f, src0:e1561c:i16x2, vsrc1:6802ce:i16x2
```

## vdst:[89680f](https://llvm.org/docs/AMDGPU/gfx940_vdst_89680f.html), vsrc0:[6802ce:i16x2](https://llvm.org/docs/AMDGPU/gfx940_vsrc_6802ce.html), vsrc1:[6802ce:i16x2](https://llvm.org/docs/AMDGPU/gfx940_vsrc_6802ce.html) [dpp32_ctrl](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-dpp32-ctrl), [row_mask](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-row-mask), [bank_mask](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-bank-mask), [bound_ctrl](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-bound-ctrl) (1 Instructions)
* vdst: `Size: 1 dword: v`
* vsrc0: `Size: 1 dword:        v`
* vsrc1: `Size: 1 dword:        v`
```
v_dot2c_i32_i16_dpp     vdst:89680f, vsrc0:6802ce:i16x2, vsrc1:6802ce:i16x2 dpp32_ctrl row_mask bank_mask bound_ctrl
```

## vdst:[89680f](https://llvm.org/docs/AMDGPU/gfx940_vdst_89680f.html), src0:[e1561c:i8x4](https://llvm.org/docs/AMDGPU/gfx940_src_e1561c.html), vsrc1:[6802ce:i8x4](https://llvm.org/docs/AMDGPU/gfx940_vsrc_6802ce.html)  (1 Instructions)
* vdst: `Size: 1 dword: v`
* src0: `Size: 1 dword: v, s, flat_scratch, xnack_mask, vcc, ttmp, m0, exec, vccz, execz, scc, constant, literal`
* vsrc1: `Size: 1 dword:        v`
```
v_dot4c_i32_i8  vdst:89680f, src0:e1561c:i8x4, vsrc1:6802ce:i8x4
```

## vdst:[89680f](https://llvm.org/docs/AMDGPU/gfx940_vdst_89680f.html), vsrc0:[6802ce:i8x4](https://llvm.org/docs/AMDGPU/gfx940_vsrc_6802ce.html), vsrc1:[6802ce:i8x4](https://llvm.org/docs/AMDGPU/gfx940_vsrc_6802ce.html) [dpp32_ctrl](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-dpp32-ctrl), [row_mask](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-row-mask), [bank_mask](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-bank-mask), [bound_ctrl](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-bound-ctrl) (1 Instructions)
* vdst: `Size: 1 dword: v`
* vsrc0: `Size: 1 dword:        v`
* vsrc1: `Size: 1 dword:        v`
```
v_dot4c_i32_i8_dpp      vdst:89680f, vsrc0:6802ce:i8x4, vsrc1:6802ce:i8x4 dpp32_ctrl row_mask bank_mask bound_ctrl
```

## vdst:[89680f](https://llvm.org/docs/AMDGPU/gfx940_vdst_89680f.html), src0:[e1561c:i4x8](https://llvm.org/docs/AMDGPU/gfx940_src_e1561c.html), vsrc1:[6802ce:i4x8](https://llvm.org/docs/AMDGPU/gfx940_vsrc_6802ce.html)  (1 Instructions)
* vdst: `Size: 1 dword: v`
* src0: `Size: 1 dword: v, s, flat_scratch, xnack_mask, vcc, ttmp, m0, exec, vccz, execz, scc, constant, literal`
* vsrc1: `Size: 1 dword:        v`
```
v_dot8c_i32_i4  vdst:89680f, src0:e1561c:i4x8, vsrc1:6802ce:i4x8
```

## vdst:[89680f](https://llvm.org/docs/AMDGPU/gfx940_vdst_89680f.html), vsrc0:[6802ce:i4x8](https://llvm.org/docs/AMDGPU/gfx940_vsrc_6802ce.html), vsrc1:[6802ce:i4x8](https://llvm.org/docs/AMDGPU/gfx940_vsrc_6802ce.html) [dpp32_ctrl](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-dpp32-ctrl), [row_mask](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-row-mask), [bank_mask](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-bank-mask), [bound_ctrl](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-bound-ctrl) (1 Instructions)
* vdst: `Size: 1 dword: v`
* vsrc0: `Size: 1 dword:        v`
* vsrc1: `Size: 1 dword:        v`
```
v_dot8c_i32_i4_dpp      vdst:89680f, vsrc0:6802ce:i4x8, vsrc1:6802ce:i4x8 dpp32_ctrl row_mask bank_mask bound_ctrl
```

## vdst:[bdb32f](https://llvm.org/docs/AMDGPU/gfx940_vdst_bdb32f.html), src0:[56ed80](https://llvm.org/docs/AMDGPU/gfx940_src_56ed80.html), vsrc1:[fd235e](https://llvm.org/docs/AMDGPU/gfx940_vsrc_fd235e.html)  (1 Instructions)
* vdst: `Size: 2 dwords:        v`
* src0: `Size: 2 dwords:        v, s, flat_scratch, xnack_mask, vcc, ttmp, exec, vccz, execz, scc, constant, literal`
* vsrc1: `Size: 2 dwords:       v`
```
v_fmac_f64      vdst:bdb32f, src0:56ed80, vsrc1:fd235e
```

## vdst:[bdb32f](https://llvm.org/docs/AMDGPU/gfx940_vdst_bdb32f.html), vsrc0:[fd235e](https://llvm.org/docs/AMDGPU/gfx940_vsrc_fd235e.html), vsrc1:[fd235e](https://llvm.org/docs/AMDGPU/gfx940_vsrc_fd235e.html) [dpp64_ctrl](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-dpp64-ctrl), [row_mask](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-row-mask), [bank_mask](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-bank-mask), [bound_ctrl](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-bound-ctrl) (1 Instructions)
* vdst: `Size: 2 dwords:        v`
* vsrc0: `Size: 2 dwords:       v`
* vsrc1: `Size: 2 dwords:       v`
```
v_fmac_f64_dpp  vdst:bdb32f, vsrc0:fd235e, vsrc1:fd235e dpp64_ctrl row_mask bank_mask bound_ctrl
```

## vdst:[89680f](https://llvm.org/docs/AMDGPU/gfx940_vdst_89680f.html), src0:[e1561c](https://llvm.org/docs/AMDGPU/gfx940_src_e1561c.html), vsrc1:[6802ce:i16](https://llvm.org/docs/AMDGPU/gfx940_vsrc_6802ce.html)  (1 Instructions)
* vdst: `Size: 1 dword: v`
* src0: `Size: 1 dword: v, s, flat_scratch, xnack_mask, vcc, ttmp, m0, exec, vccz, execz, scc, constant, literal`
* vsrc1: `Size: 1 dword:        v`
```
v_ldexp_f16     vdst:89680f, src0:e1561c, vsrc1:6802ce:i16
```

## vdst:[89680f](https://llvm.org/docs/AMDGPU/gfx940_vdst_89680f.html), vsrc0:[6802ce](https://llvm.org/docs/AMDGPU/gfx940_vsrc_6802ce.html), vsrc1:[6802ce:i16](https://llvm.org/docs/AMDGPU/gfx940_vsrc_6802ce.html) [dpp32_ctrl](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-dpp32-ctrl), [row_mask](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-row-mask), [bank_mask](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-bank-mask), [bound_ctrl](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-bound-ctrl) (1 Instructions)
* vdst: `Size: 1 dword: v`
* vsrc0: `Size: 1 dword:        v`
* vsrc1: `Size: 1 dword:        v`
```
v_ldexp_f16_dpp vdst:89680f, vsrc0:6802ce, vsrc1:6802ce:i16 dpp32_ctrl row_mask bank_mask bound_ctrl
```

## vdst:[89680f](https://llvm.org/docs/AMDGPU/gfx940_vdst_89680f.html), src0:[d578c4](https://llvm.org/docs/AMDGPU/gfx940_src_d578c4.html), src1:[d578c4:m](https://llvm.org/docs/AMDGPU/gfx940_src_d578c4.html) [clamp](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-clamp), [omod](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-omod), [dst_sel](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-dst-sel), [dst_unused](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-dst-unused), [src0_sel](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-src0-sel), [src1_sel](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-src1-sel) (1 Instructions)
* vdst: `Size: 1 dword: v`
* src0: `Size: 1 dword: v, s, flat_scratch, xnack_mask, vcc, ttmp, m0, exec, vccz, execz, scc, constant`
* src1: `Size: 1 dword: v, s, flat_scratch, xnack_mask, vcc, ttmp, m0, exec, vccz, execz, scc, constant`
```
v_ldexp_f16_sdwa        vdst:89680f, src0:d578c4, src1:d578c4:m clamp omod dst_sel dst_unused src0_sel src1_sel
```

## vdst:[89680f](https://llvm.org/docs/AMDGPU/gfx940_vdst_89680f.html), src0:[d95796](https://llvm.org/docs/AMDGPU/gfx940_src_d95796.html), src1:[d95796](https://llvm.org/docs/AMDGPU/gfx940_src_d95796.html) [dst_sel](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-dst-sel), [dst_unused](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-dst-unused), [src0_sel](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-src0-sel), [src1_sel](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-src1-sel) (5 Instructions)
* vdst: `Size: 1 dword: v`
* src0: `Size: 1 dword: v, s, flat_scratch, xnack_mask, vcc, ttmp, m0, exec, vccz, execz, scc, iconst, ival`
* src1: `Size: 1 dword: v, s, flat_scratch, xnack_mask, vcc, ttmp, m0, exec, vccz, execz, scc, iconst, ival`
```
v_max_i16_sdwa  vdst:89680f, src0:d95796, src1:d95796 dst_sel dst_unused src0_sel src1_sel
v_max_u16_sdwa  vdst:89680f, src0:d95796, src1:d95796 dst_sel dst_unused src0_sel src1_sel
v_min_i16_sdwa  vdst:89680f, src0:d95796, src1:d95796 dst_sel dst_unused src0_sel src1_sel
v_min_u16_sdwa  vdst:89680f, src0:d95796, src1:d95796 dst_sel dst_unused src0_sel src1_sel
v_mul_lo_u16_sdwa       vdst:89680f, src0:d95796, src1:d95796 dst_sel dst_unused src0_sel src1_sel
```

## vdst:[89680f](https://llvm.org/docs/AMDGPU/gfx940_vdst_89680f.html), vcc:[None](https://llvm.org/docs/AMDGPU/gfx940_vcc.html), src0:[e1561c](https://llvm.org/docs/AMDGPU/gfx940_src_e1561c.html), vsrc1:[6802ce](https://llvm.org/docs/AMDGPU/gfx940_vsrc_6802ce.html)  (3 Instructions)
* vdst: `Size: 1 dword: v`
* vcc: `Size: 2 dwords: vcc`
* src0: `Size: 1 dword: v, s, flat_scratch, xnack_mask, vcc, ttmp, m0, exec, vccz, execz, scc, constant, literal`
* vsrc1: `Size: 1 dword:        v`
```
v_add_co_u32    vdst:89680f, vcc, src0:e1561c, vsrc1:6802ce
v_sub_co_u32    vdst:89680f, vcc, src0:e1561c, vsrc1:6802ce
v_subrev_co_u32 vdst:89680f, vcc, src0:e1561c, vsrc1:6802ce
```

## vdst:[89680f](https://llvm.org/docs/AMDGPU/gfx940_vdst_89680f.html), vcc:[None](https://llvm.org/docs/AMDGPU/gfx940_vcc.html), vsrc0:[6802ce](https://llvm.org/docs/AMDGPU/gfx940_vsrc_6802ce.html), vsrc1:[6802ce](https://llvm.org/docs/AMDGPU/gfx940_vsrc_6802ce.html) [dpp32_ctrl](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-dpp32-ctrl), [row_mask](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-row-mask), [bank_mask](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-bank-mask), [bound_ctrl](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-bound-ctrl) (3 Instructions)
* vdst: `Size: 1 dword: v`
* vcc: `Size: 2 dwords: vcc`
* vsrc0: `Size: 1 dword:        v`
* vsrc1: `Size: 1 dword:        v`
```
v_add_co_u32_dpp        vdst:89680f, vcc, vsrc0:6802ce, vsrc1:6802ce dpp32_ctrl row_mask bank_mask bound_ctrl
v_sub_co_u32_dpp        vdst:89680f, vcc, vsrc0:6802ce, vsrc1:6802ce dpp32_ctrl row_mask bank_mask bound_ctrl
v_subrev_co_u32_dpp     vdst:89680f, vcc, vsrc0:6802ce, vsrc1:6802ce dpp32_ctrl row_mask bank_mask bound_ctrl
```

## vdst:[89680f](https://llvm.org/docs/AMDGPU/gfx940_vdst_89680f.html), vcc:[None](https://llvm.org/docs/AMDGPU/gfx940_vcc.html), src0:[d578c4](https://llvm.org/docs/AMDGPU/gfx940_src_d578c4.html), src1:[d578c4](https://llvm.org/docs/AMDGPU/gfx940_src_d578c4.html) [clamp](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-clamp), [dst_sel](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-dst-sel), [dst_unused](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-dst-unused), [src0_sel](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-src0-sel), [src1_sel](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-src1-sel) (3 Instructions)
* vdst: `Size: 1 dword: v`
* vcc: `Size: 2 dwords: vcc`
* src0: `Size: 1 dword: v, s, flat_scratch, xnack_mask, vcc, ttmp, m0, exec, vccz, execz, scc, constant`
* src1: `Size: 1 dword: v, s, flat_scratch, xnack_mask, vcc, ttmp, m0, exec, vccz, execz, scc, constant`
```
v_add_co_u32_sdwa       vdst:89680f, vcc, src0:d578c4, src1:d578c4 clamp dst_sel dst_unused src0_sel src1_sel
v_sub_co_u32_sdwa       vdst:89680f, vcc, src0:d578c4, src1:d578c4 clamp dst_sel dst_unused src0_sel src1_sel
v_subrev_co_u32_sdwa    vdst:89680f, vcc, src0:d578c4, src1:d578c4 clamp dst_sel dst_unused src0_sel src1_sel
```

## vdst:[89680f](https://llvm.org/docs/AMDGPU/gfx940_vdst_89680f.html), src0:[e1561c](https://llvm.org/docs/AMDGPU/gfx940_src_e1561c.html), vsrc1:[6802ce](https://llvm.org/docs/AMDGPU/gfx940_vsrc_6802ce.html), vcc:[None](https://llvm.org/docs/AMDGPU/gfx940_vcc.html)  (1 Instructions)
* vdst: `Size: 1 dword: v`
* src0: `Size: 1 dword: v, s, flat_scratch, xnack_mask, vcc, ttmp, m0, exec, vccz, execz, scc, constant, literal`
* vsrc1: `Size: 1 dword:        v`
* vcc: `Size: 2 dwords: vcc`
```
v_cndmask_b32   vdst:89680f, src0:e1561c, vsrc1:6802ce, vcc
```

## vdst:[89680f](https://llvm.org/docs/AMDGPU/gfx940_vdst_89680f.html), vsrc0:[6802ce](https://llvm.org/docs/AMDGPU/gfx940_vsrc_6802ce.html), vsrc1:[6802ce](https://llvm.org/docs/AMDGPU/gfx940_vsrc_6802ce.html), vcc:[None](https://llvm.org/docs/AMDGPU/gfx940_vcc.html) [dpp32_ctrl](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-dpp32-ctrl), [row_mask](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-row-mask), [bank_mask](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-bank-mask), [bound_ctrl](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-bound-ctrl) (1 Instructions)
* vdst: `Size: 1 dword: v`
* vsrc0: `Size: 1 dword:        v`
* vsrc1: `Size: 1 dword:        v`
* vcc: `Size: 2 dwords: vcc`
```
v_cndmask_b32_dpp       vdst:89680f, vsrc0:6802ce, vsrc1:6802ce, vcc dpp32_ctrl row_mask bank_mask bound_ctrl
```

## vdst:[89680f](https://llvm.org/docs/AMDGPU/gfx940_vdst_89680f.html), src0:[d578c4](https://llvm.org/docs/AMDGPU/gfx940_src_d578c4.html), src1:[d578c4](https://llvm.org/docs/AMDGPU/gfx940_src_d578c4.html), vcc:[None](https://llvm.org/docs/AMDGPU/gfx940_vcc.html) [dst_sel](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-dst-sel), [dst_unused](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-dst-unused), [src0_sel](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-src0-sel), [src1_sel](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-src1-sel) (1 Instructions)
* vdst: `Size: 1 dword: v`
* src0: `Size: 1 dword: v, s, flat_scratch, xnack_mask, vcc, ttmp, m0, exec, vccz, execz, scc, constant`
* src1: `Size: 1 dword: v, s, flat_scratch, xnack_mask, vcc, ttmp, m0, exec, vccz, execz, scc, constant`
* vcc: `Size: 2 dwords: vcc`
```
v_cndmask_b32_sdwa      vdst:89680f, src0:d578c4, src1:d578c4, vcc dst_sel dst_unused src0_sel src1_sel
```

## vdst:[89680f](https://llvm.org/docs/AMDGPU/gfx940_vdst_89680f.html), src0:[e1561c](https://llvm.org/docs/AMDGPU/gfx940_src_e1561c.html), vsrc1:[6802ce](https://llvm.org/docs/AMDGPU/gfx940_vsrc_6802ce.html), simm32:[6f0844](https://llvm.org/docs/AMDGPU/gfx940_simm32_6f0844.html)  (1 Instructions)
* vdst: `Size: 1 dword: v`
* src0: `Size: 1 dword: v, s, flat_scratch, xnack_mask, vcc, ttmp, m0, exec, vccz, execz, scc, constant, literal`
* vsrc1: `Size: 1 dword:        v`
* simm32: `Other:       floating-point_number, integer_number, absolute_expression, here`
```
v_fmaak_f32     vdst:89680f, src0:e1561c, vsrc1:6802ce, simm32:6f0844
```

## vdst:[89680f](https://llvm.org/docs/AMDGPU/gfx940_vdst_89680f.html), src0:[e1561c](https://llvm.org/docs/AMDGPU/gfx940_src_e1561c.html), simm32:[6f0844](https://llvm.org/docs/AMDGPU/gfx940_simm32_6f0844.html), vsrc2:[6802ce](https://llvm.org/docs/AMDGPU/gfx940_vsrc_6802ce.html)  (1 Instructions)
* vdst: `Size: 1 dword: v`
* src0: `Size: 1 dword: v, s, flat_scratch, xnack_mask, vcc, ttmp, m0, exec, vccz, execz, scc, constant, literal`
* simm32: `Other:       floating-point_number, integer_number, absolute_expression, here`
* vsrc2: `Size: 1 dword:        v`
```
v_fmamk_f32     vdst:89680f, src0:e1561c, simm32:6f0844, vsrc2:6802ce
```

## vdst:[89680f](https://llvm.org/docs/AMDGPU/gfx940_vdst_89680f.html), src0:[e1561c](https://llvm.org/docs/AMDGPU/gfx940_src_e1561c.html), vsrc1:[6802ce](https://llvm.org/docs/AMDGPU/gfx940_vsrc_6802ce.html), simm32:[be0c1c](https://llvm.org/docs/AMDGPU/gfx940_simm32_be0c1c.html)  (1 Instructions)
* vdst: `Size: 1 dword: v`
* src0: `Size: 1 dword: v, s, flat_scratch, xnack_mask, vcc, ttmp, m0, exec, vccz, execz, scc, constant, literal`
* vsrc1: `Size: 1 dword:        v`
* simm32: `Other:       floating-point_number, integer_number, absolute_expression, here`
```
v_madak_f16     vdst:89680f, src0:e1561c, vsrc1:6802ce, simm32:be0c1c
```

## vdst:[89680f](https://llvm.org/docs/AMDGPU/gfx940_vdst_89680f.html), src0:[e1561c](https://llvm.org/docs/AMDGPU/gfx940_src_e1561c.html), simm32:[be0c1c](https://llvm.org/docs/AMDGPU/gfx940_simm32_be0c1c.html), vsrc2:[6802ce](https://llvm.org/docs/AMDGPU/gfx940_vsrc_6802ce.html)  (1 Instructions)
* vdst: `Size: 1 dword: v`
* src0: `Size: 1 dword: v, s, flat_scratch, xnack_mask, vcc, ttmp, m0, exec, vccz, execz, scc, constant, literal`
* simm32: `Other:       floating-point_number, integer_number, absolute_expression, here`
* vsrc2: `Size: 1 dword:        v`
```
v_madmk_f16     vdst:89680f, src0:e1561c, simm32:be0c1c, vsrc2:6802ce
```

## vdst:[89680f](https://llvm.org/docs/AMDGPU/gfx940_vdst_89680f.html), vcc:[None](https://llvm.org/docs/AMDGPU/gfx940_vcc.html), src0:[e1561c](https://llvm.org/docs/AMDGPU/gfx940_src_e1561c.html), vsrc1:[6802ce](https://llvm.org/docs/AMDGPU/gfx940_vsrc_6802ce.html), vcc:[None](https://llvm.org/docs/AMDGPU/gfx940_vcc.html)  (3 Instructions)
* vdst: `Size: 1 dword: v`
* vcc: `Size: 2 dwords: vcc`
* src0: `Size: 1 dword: v, s, flat_scratch, xnack_mask, vcc, ttmp, m0, exec, vccz, execz, scc, constant, literal`
* vsrc1: `Size: 1 dword:        v`
* vcc: `Size: 2 dwords: vcc`
```
v_addc_co_u32   vdst:89680f, vcc, src0:e1561c, vsrc1:6802ce, vcc
v_subb_co_u32   vdst:89680f, vcc, src0:e1561c, vsrc1:6802ce, vcc
v_subbrev_co_u32        vdst:89680f, vcc, src0:e1561c, vsrc1:6802ce, vcc
```

## vdst:[89680f](https://llvm.org/docs/AMDGPU/gfx940_vdst_89680f.html), vcc:[None](https://llvm.org/docs/AMDGPU/gfx940_vcc.html), vsrc0:[6802ce](https://llvm.org/docs/AMDGPU/gfx940_vsrc_6802ce.html), vsrc1:[6802ce](https://llvm.org/docs/AMDGPU/gfx940_vsrc_6802ce.html), vcc:[None](https://llvm.org/docs/AMDGPU/gfx940_vcc.html) [dpp32_ctrl](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-dpp32-ctrl), [row_mask](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-row-mask), [bank_mask](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-bank-mask), [bound_ctrl](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-bound-ctrl) (3 Instructions)
* vdst: `Size: 1 dword: v`
* vcc: `Size: 2 dwords: vcc`
* vsrc0: `Size: 1 dword:        v`
* vsrc1: `Size: 1 dword:        v`
* vcc: `Size: 2 dwords: vcc`
```
v_addc_co_u32_dpp       vdst:89680f, vcc, vsrc0:6802ce, vsrc1:6802ce, vcc dpp32_ctrl row_mask bank_mask bound_ctrl
v_subb_co_u32_dpp       vdst:89680f, vcc, vsrc0:6802ce, vsrc1:6802ce, vcc dpp32_ctrl row_mask bank_mask bound_ctrl
v_subbrev_co_u32_dpp    vdst:89680f, vcc, vsrc0:6802ce, vsrc1:6802ce, vcc dpp32_ctrl row_mask bank_mask bound_ctrl
```

## vdst:[89680f](https://llvm.org/docs/AMDGPU/gfx940_vdst_89680f.html), vcc:[None](https://llvm.org/docs/AMDGPU/gfx940_vcc.html), src0:[d578c4](https://llvm.org/docs/AMDGPU/gfx940_src_d578c4.html), src1:[d578c4](https://llvm.org/docs/AMDGPU/gfx940_src_d578c4.html), vcc:[None](https://llvm.org/docs/AMDGPU/gfx940_vcc.html) [clamp](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-clamp), [dst_sel](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-dst-sel), [dst_unused](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-dst-unused), [src0_sel](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-src0-sel), [src1_sel](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-src1-sel) (3 Instructions)    
* vdst: `Size: 1 dword: v`
* vcc: `Size: 2 dwords: vcc`
* src0: `Size: 1 dword: v, s, flat_scratch, xnack_mask, vcc, ttmp, m0, exec, vccz, execz, scc, constant`
* src1: `Size: 1 dword: v, s, flat_scratch, xnack_mask, vcc, ttmp, m0, exec, vccz, execz, scc, constant`
* vcc: `Size: 2 dwords: vcc`
```
v_addc_co_u32_sdwa      vdst:89680f, vcc, src0:d578c4, src1:d578c4, vcc clamp dst_sel dst_unused src0_sel src1_sel
v_subb_co_u32_sdwa      vdst:89680f, vcc, src0:d578c4, src1:d578c4, vcc clamp dst_sel dst_unused src0_sel src1_sel
v_subbrev_co_u32_sdwa   vdst:89680f, vcc, src0:d578c4, src1:d578c4, vcc clamp dst_sel dst_unused src0_sel src1_sel
```
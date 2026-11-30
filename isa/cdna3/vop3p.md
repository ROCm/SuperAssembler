<!-- Copyright Advanced Micro Devices, Inc. -->
<!-- SPDX-License-Identifier: MIT -->

# 30 Operand Types:
```
vsrc:1027ca: Size: 1 dword:     a
vdst:78dd0a: Size: 1 dword:     a
vdst:89680f: Size: 1 dword:     v
vsrc2:6802ce: Size: 1 dword:    v
vsrc0:be4895: Size: 1 dword:    v, a
vsrc1:be4895: Size: 1 dword:    v, a
src:d578c4: Size: 1 dword:      v, s, flat_scratch, xnack_mask, vcc, ttmp, m0, exec, vccz, execz, scc, constant
src0:d578c4: Size: 1 dword:     v, s, flat_scratch, xnack_mask, vcc, ttmp, m0, exec, vccz, execz, scc, constant
src1:d578c4: Size: 1 dword:     v, s, flat_scratch, xnack_mask, vcc, ttmp, m0, exec, vccz, execz, scc, constant
src2:d578c4: Size: 1 dword:     v, s, flat_scratch, xnack_mask, vcc, ttmp, m0, exec, vccz, execz, scc, constant
src0:d95796: Size: 1 dword:     v, s, flat_scratch, xnack_mask, vcc, ttmp, m0, exec, vccz, execz, scc, iconst, ival
src1:d95796: Size: 1 dword:     v, s, flat_scratch, xnack_mask, vcc, ttmp, m0, exec, vccz, execz, scc, iconst, ival
src2:d95796: Size: 1 dword:     v, s, flat_scratch, xnack_mask, vcc, ttmp, m0, exec, vccz, execz, scc, iconst, ival
vdst:d6f4bd: Size: 16 dwords:   v, a
src2:a578ba: Size: 16 dwords:   v, a, iconst, fconst
vdst:bdb32f: Size: 2 dwords:    v
vsrc0:9ad749: Size: 2 dwords:   v, a
vsrc1:9ad749: Size: 2 dwords:   v, a
vdst:0f48d1: Size: 2 dwords:    v, a
src2:64ea89: Size: 2 dwords:    v, a, iconst, fconst
src0:f73668: Size: 2 dwords:    v, s, flat_scratch, xnack_mask, vcc, ttmp, exec, vccz, execz, scc, constant
src1:f73668: Size: 2 dwords:    v, s, flat_scratch, xnack_mask, vcc, ttmp, exec, vccz, execz, scc, constant
src2:f73668: Size: 2 dwords:    v, s, flat_scratch, xnack_mask, vcc, ttmp, exec, vccz, execz, scc, constant
vdst:8c77d4: Size: 32 dwords:   v, a
src2:6cfc4e: Size: 32 dwords:   v, a, iconst, fconst
vdst:180bef: Size: 4 dwords:    v, a
vsrc1:848ff7: Size: 4 dwords:   v, a
src2:af08be: Size: 4 dwords:    v, a, iconst, fconst
vdst:c8d317: Size: 8 dwords:    v, a
src2:e5cc81: Size: 8 dwords:    v, a, iconst, fconst
```
# 58 Operand Groups:
## vdst:[89680f](https://llvm.org/docs/AMDGPU/gfx940_vdst_89680f.html), vsrc:[1027ca](https://llvm.org/docs/AMDGPU/gfx940_vsrc_1027ca.html)  (1 Instructions)
* vdst: `Size: 1 dword: v`
* vsrc: `Size: 1 dword: a`
```
v_accvgpr_read_b32      vdst:89680f, vsrc:1027ca
```

## vdst:[78dd0a](https://llvm.org/docs/AMDGPU/gfx940_vdst_78dd0a.html), src:[d578c4](https://llvm.org/docs/AMDGPU/gfx940_src_d578c4.html)  (1 Instructions)
* vdst: `Size: 1 dword: a`
* src: `Size: 1 dword:  v, s, flat_scratch, xnack_mask, vcc, ttmp, m0, exec, vccz, execz, scc, constant`
```
v_accvgpr_write_b32     vdst:78dd0a, src:d578c4
```

## vdst:[89680f](https://llvm.org/docs/AMDGPU/gfx940_vdst_89680f.html), src0:[d578c4](https://llvm.org/docs/AMDGPU/gfx940_src_d578c4.html), src1:[d578c4](https://llvm.org/docs/AMDGPU/gfx940_src_d578c4.html) [op_sel](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-op-sel), [op_sel_hi](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-op-sel-hi), [neg_lo](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-neg-lo), [neg_hi](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-neg-hi), [clamp](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-clamp) (4 Instructions)
* vdst: `Size: 1 dword: v`
* src0: `Size: 1 dword: v, s, flat_scratch, xnack_mask, vcc, ttmp, m0, exec, vccz, execz, scc, constant`
* src1: `Size: 1 dword: v, s, flat_scratch, xnack_mask, vcc, ttmp, m0, exec, vccz, execz, scc, constant`
```
v_pk_add_f16    vdst:89680f, src0:d578c4, src1:d578c4 op_sel op_sel_hi neg_lo neg_hi clamp
v_pk_max_f16    vdst:89680f, src0:d578c4, src1:d578c4 op_sel op_sel_hi neg_lo neg_hi clamp
v_pk_min_f16    vdst:89680f, src0:d578c4, src1:d578c4 op_sel op_sel_hi neg_lo neg_hi clamp
v_pk_mul_f16    vdst:89680f, src0:d578c4, src1:d578c4 op_sel op_sel_hi neg_lo neg_hi clamp
```

## vdst:[bdb32f](https://llvm.org/docs/AMDGPU/gfx940_vdst_bdb32f.html), src0:[f73668](https://llvm.org/docs/AMDGPU/gfx940_src_f73668.html), src1:[f73668](https://llvm.org/docs/AMDGPU/gfx940_src_f73668.html) [op_sel](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-op-sel), [op_sel_hi](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-op-sel-hi) (3 Instructions)
* vdst: `Size: 2 dwords:        v`
* src0: `Size: 2 dwords:        v, s, flat_scratch, xnack_mask, vcc, ttmp, exec, vccz, execz, scc, constant`
* src1: `Size: 2 dwords:        v, s, flat_scratch, xnack_mask, vcc, ttmp, exec, vccz, execz, scc, constant`
```
v_pk_add_f32    vdst:bdb32f, src0:f73668, src1:f73668 op_sel op_sel_hi
v_pk_mov_b32    vdst:bdb32f, src0:f73668, src1:f73668 op_sel op_sel_hi
v_pk_mul_f32    vdst:bdb32f, src0:f73668, src1:f73668 op_sel op_sel_hi
```

## vdst:[89680f](https://llvm.org/docs/AMDGPU/gfx940_vdst_89680f.html), src0:[d95796](https://llvm.org/docs/AMDGPU/gfx940_src_d95796.html), src1:[d95796](https://llvm.org/docs/AMDGPU/gfx940_src_d95796.html) [op_sel](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-op-sel), [op_sel_hi](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-op-sel-hi), [clamp](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-clamp) (4 Instructions)
* vdst: `Size: 1 dword: v`
* src0: `Size: 1 dword: v, s, flat_scratch, xnack_mask, vcc, ttmp, m0, exec, vccz, execz, scc, iconst, ival`
* src1: `Size: 1 dword: v, s, flat_scratch, xnack_mask, vcc, ttmp, m0, exec, vccz, execz, scc, iconst, ival`
```
v_pk_add_i16    vdst:89680f, src0:d95796, src1:d95796 op_sel op_sel_hi clamp
v_pk_add_u16    vdst:89680f, src0:d95796, src1:d95796 op_sel op_sel_hi clamp
v_pk_sub_i16    vdst:89680f, src0:d95796, src1:d95796 op_sel op_sel_hi clamp
v_pk_sub_u16    vdst:89680f, src0:d95796, src1:d95796 op_sel op_sel_hi clamp
```

## vdst:[89680f](https://llvm.org/docs/AMDGPU/gfx940_vdst_89680f.html), src0:[d95796:u16x2](https://llvm.org/docs/AMDGPU/gfx940_src_d95796.html), src1:[d95796](https://llvm.org/docs/AMDGPU/gfx940_src_d95796.html) [op_sel](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-op-sel), [op_sel_hi](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-op-sel-hi) (3 Instructions)
* vdst: `Size: 1 dword: v`
* src0: `Size: 1 dword: v, s, flat_scratch, xnack_mask, vcc, ttmp, m0, exec, vccz, execz, scc, iconst, ival`
* src1: `Size: 1 dword: v, s, flat_scratch, xnack_mask, vcc, ttmp, m0, exec, vccz, execz, scc, iconst, ival`
```
v_pk_ashrrev_i16        vdst:89680f, src0:d95796:u16x2, src1:d95796 op_sel op_sel_hi
v_pk_lshlrev_b16        vdst:89680f, src0:d95796:u16x2, src1:d95796 op_sel op_sel_hi
v_pk_lshrrev_b16        vdst:89680f, src0:d95796:u16x2, src1:d95796 op_sel op_sel_hi
```

## vdst:[89680f](https://llvm.org/docs/AMDGPU/gfx940_vdst_89680f.html), src0:[d95796](https://llvm.org/docs/AMDGPU/gfx940_src_d95796.html), src1:[d95796](https://llvm.org/docs/AMDGPU/gfx940_src_d95796.html) [op_sel](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-op-sel), [op_sel_hi](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-op-sel-hi) (5 Instructions)
* vdst: `Size: 1 dword: v`
* src0: `Size: 1 dword: v, s, flat_scratch, xnack_mask, vcc, ttmp, m0, exec, vccz, execz, scc, iconst, ival`
* src1: `Size: 1 dword: v, s, flat_scratch, xnack_mask, vcc, ttmp, m0, exec, vccz, execz, scc, iconst, ival`
```
v_pk_max_i16    vdst:89680f, src0:d95796, src1:d95796 op_sel op_sel_hi
v_pk_max_u16    vdst:89680f, src0:d95796, src1:d95796 op_sel op_sel_hi
v_pk_min_i16    vdst:89680f, src0:d95796, src1:d95796 op_sel op_sel_hi
v_pk_min_u16    vdst:89680f, src0:d95796, src1:d95796 op_sel op_sel_hi
v_pk_mul_lo_u16 vdst:89680f, src0:d95796, src1:d95796 op_sel op_sel_hi
```

## vdst:[89680f](https://llvm.org/docs/AMDGPU/gfx940_vdst_89680f.html), src0:[d578c4:f16x2](https://llvm.org/docs/AMDGPU/gfx940_src_d578c4.html), src1:[d578c4:f16x2](https://llvm.org/docs/AMDGPU/gfx940_src_d578c4.html), src2:[d578c4:f32](https://llvm.org/docs/AMDGPU/gfx940_src_d578c4.html) [neg_lo](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-neg-lo), [neg_hi](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-neg-hi), [clamp](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-clamp) (1 Instructions)
* vdst: `Size: 1 dword: v`
* src0: `Size: 1 dword: v, s, flat_scratch, xnack_mask, vcc, ttmp, m0, exec, vccz, execz, scc, constant`
* src1: `Size: 1 dword: v, s, flat_scratch, xnack_mask, vcc, ttmp, m0, exec, vccz, execz, scc, constant`
* src2: `Size: 1 dword: v, s, flat_scratch, xnack_mask, vcc, ttmp, m0, exec, vccz, execz, scc, constant`
```
v_dot2_f32_f16  vdst:89680f, src0:d578c4:f16x2, src1:d578c4:f16x2, src2:d578c4:f32 neg_lo neg_hi clamp
```

## vdst:[89680f](https://llvm.org/docs/AMDGPU/gfx940_vdst_89680f.html), src0:[d95796:i16x2](https://llvm.org/docs/AMDGPU/gfx940_src_d95796.html), src1:[d95796:i16x2](https://llvm.org/docs/AMDGPU/gfx940_src_d95796.html), src2:[d578c4:i32](https://llvm.org/docs/AMDGPU/gfx940_src_d578c4.html) [clamp](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-clamp) (1 Instructions)
* vdst: `Size: 1 dword: v`
* src0: `Size: 1 dword: v, s, flat_scratch, xnack_mask, vcc, ttmp, m0, exec, vccz, execz, scc, iconst, ival`
* src1: `Size: 1 dword: v, s, flat_scratch, xnack_mask, vcc, ttmp, m0, exec, vccz, execz, scc, iconst, ival`
* src2: `Size: 1 dword: v, s, flat_scratch, xnack_mask, vcc, ttmp, m0, exec, vccz, execz, scc, constant`
```
v_dot2_i32_i16  vdst:89680f, src0:d95796:i16x2, src1:d95796:i16x2, src2:d578c4:i32 clamp
```

## vdst:[89680f](https://llvm.org/docs/AMDGPU/gfx940_vdst_89680f.html), src0:[d95796:u16x2](https://llvm.org/docs/AMDGPU/gfx940_src_d95796.html), src1:[d95796:u16x2](https://llvm.org/docs/AMDGPU/gfx940_src_d95796.html), src2:[d578c4:u32](https://llvm.org/docs/AMDGPU/gfx940_src_d578c4.html) [clamp](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-clamp) (1 Instructions)
* vdst: `Size: 1 dword: v`
* src0: `Size: 1 dword: v, s, flat_scratch, xnack_mask, vcc, ttmp, m0, exec, vccz, execz, scc, iconst, ival`
* src1: `Size: 1 dword: v, s, flat_scratch, xnack_mask, vcc, ttmp, m0, exec, vccz, execz, scc, iconst, ival`
* src2: `Size: 1 dword: v, s, flat_scratch, xnack_mask, vcc, ttmp, m0, exec, vccz, execz, scc, constant`
```
v_dot2_u32_u16  vdst:89680f, src0:d95796:u16x2, src1:d95796:u16x2, src2:d578c4:u32 clamp
```

## vdst:[89680f](https://llvm.org/docs/AMDGPU/gfx940_vdst_89680f.html), src0:[d578c4:i8x4](https://llvm.org/docs/AMDGPU/gfx940_src_d578c4.html), src1:[d578c4:i8x4](https://llvm.org/docs/AMDGPU/gfx940_src_d578c4.html), src2:[d578c4:i32](https://llvm.org/docs/AMDGPU/gfx940_src_d578c4.html) [clamp](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-clamp) (1 Instructions)
* vdst: `Size: 1 dword: v`
* src0: `Size: 1 dword: v, s, flat_scratch, xnack_mask, vcc, ttmp, m0, exec, vccz, execz, scc, constant`
* src1: `Size: 1 dword: v, s, flat_scratch, xnack_mask, vcc, ttmp, m0, exec, vccz, execz, scc, constant`
* src2: `Size: 1 dword: v, s, flat_scratch, xnack_mask, vcc, ttmp, m0, exec, vccz, execz, scc, constant`
```
v_dot4_i32_i8   vdst:89680f, src0:d578c4:i8x4, src1:d578c4:i8x4, src2:d578c4:i32 clamp
```

## vdst:[89680f](https://llvm.org/docs/AMDGPU/gfx940_vdst_89680f.html), src0:[d578c4:u8x4](https://llvm.org/docs/AMDGPU/gfx940_src_d578c4.html), src1:[d578c4:u8x4](https://llvm.org/docs/AMDGPU/gfx940_src_d578c4.html), src2:[d578c4:u32](https://llvm.org/docs/AMDGPU/gfx940_src_d578c4.html) [clamp](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-clamp) (1 Instructions)
* vdst: `Size: 1 dword: v`
* src0: `Size: 1 dword: v, s, flat_scratch, xnack_mask, vcc, ttmp, m0, exec, vccz, execz, scc, constant`
* src1: `Size: 1 dword: v, s, flat_scratch, xnack_mask, vcc, ttmp, m0, exec, vccz, execz, scc, constant`
* src2: `Size: 1 dword: v, s, flat_scratch, xnack_mask, vcc, ttmp, m0, exec, vccz, execz, scc, constant`
```
v_dot4_u32_u8   vdst:89680f, src0:d578c4:u8x4, src1:d578c4:u8x4, src2:d578c4:u32 clamp
```

## vdst:[89680f](https://llvm.org/docs/AMDGPU/gfx940_vdst_89680f.html), src0:[d578c4:i4x8](https://llvm.org/docs/AMDGPU/gfx940_src_d578c4.html), src1:[d578c4:i4x8](https://llvm.org/docs/AMDGPU/gfx940_src_d578c4.html), src2:[d578c4:i32](https://llvm.org/docs/AMDGPU/gfx940_src_d578c4.html) [clamp](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-clamp) (1 Instructions)
* vdst: `Size: 1 dword: v`
* src0: `Size: 1 dword: v, s, flat_scratch, xnack_mask, vcc, ttmp, m0, exec, vccz, execz, scc, constant`
* src1: `Size: 1 dword: v, s, flat_scratch, xnack_mask, vcc, ttmp, m0, exec, vccz, execz, scc, constant`
* src2: `Size: 1 dword: v, s, flat_scratch, xnack_mask, vcc, ttmp, m0, exec, vccz, execz, scc, constant`
```
v_dot8_i32_i4   vdst:89680f, src0:d578c4:i4x8, src1:d578c4:i4x8, src2:d578c4:i32 clamp
```

## vdst:[89680f](https://llvm.org/docs/AMDGPU/gfx940_vdst_89680f.html), src0:[d578c4:u4x8](https://llvm.org/docs/AMDGPU/gfx940_src_d578c4.html), src1:[d578c4:u4x8](https://llvm.org/docs/AMDGPU/gfx940_src_d578c4.html), src2:[d578c4:u32](https://llvm.org/docs/AMDGPU/gfx940_src_d578c4.html) [clamp](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-clamp) (1 Instructions)
* vdst: `Size: 1 dword: v`
* src0: `Size: 1 dword: v, s, flat_scratch, xnack_mask, vcc, ttmp, m0, exec, vccz, execz, scc, constant`
* src1: `Size: 1 dword: v, s, flat_scratch, xnack_mask, vcc, ttmp, m0, exec, vccz, execz, scc, constant`
* src2: `Size: 1 dword: v, s, flat_scratch, xnack_mask, vcc, ttmp, m0, exec, vccz, execz, scc, constant`
```
v_dot8_u32_u4   vdst:89680f, src0:d578c4:u4x8, src1:d578c4:u4x8, src2:d578c4:u32 clamp
```

## vdst:[89680f](https://llvm.org/docs/AMDGPU/gfx940_vdst_89680f.html), src0:[d578c4](https://llvm.org/docs/AMDGPU/gfx940_src_d578c4.html), src1:[d578c4](https://llvm.org/docs/AMDGPU/gfx940_src_d578c4.html), src2:[d578c4](https://llvm.org/docs/AMDGPU/gfx940_src_d578c4.html) [m_op_sel](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-mad-mix-op-sel), [m_op_sel_hi](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-mad-mix-op-sel-hi), [clamp](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-clamp) (3 Instructions)
* vdst: `Size: 1 dword: v`
* src0: `Size: 1 dword: v, s, flat_scratch, xnack_mask, vcc, ttmp, m0, exec, vccz, execz, scc, constant`
* src1: `Size: 1 dword: v, s, flat_scratch, xnack_mask, vcc, ttmp, m0, exec, vccz, execz, scc, constant`
* src2: `Size: 1 dword: v, s, flat_scratch, xnack_mask, vcc, ttmp, m0, exec, vccz, execz, scc, constant`
```
v_fma_mix_f32   vdst:89680f, src0:d578c4, src1:d578c4, src2:d578c4 m_op_sel m_op_sel_hi clamp
v_fma_mixhi_f16 vdst:89680f, src0:d578c4, src1:d578c4, src2:d578c4 m_op_sel m_op_sel_hi clamp
v_fma_mixlo_f16 vdst:89680f, src0:d578c4, src1:d578c4, src2:d578c4 m_op_sel m_op_sel_hi clamp
```

## vdst:[180bef:f32x4](https://llvm.org/docs/AMDGPU/gfx940_vdst_180bef.html), vsrc0:[9ad749:bf16x4](https://llvm.org/docs/AMDGPU/gfx940_vsrc_9ad749.html), vsrc1:[9ad749:bf16x4](https://llvm.org/docs/AMDGPU/gfx940_vsrc_9ad749.html), src2:[af08be:f32x4](https://llvm.org/docs/AMDGPU/gfx940_src_af08be.html) [cbsz](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-cbsz), [abid](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-abid), [blgp](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-blgp) (6 Instructions)
* vdst: `Size: 4 dwords:        v, a`
* vsrc0: `Size: 2 dwords:       v, a`
* vsrc1: `Size: 2 dwords:       v, a`
* src2: `Size: 4 dwords:        v, a, iconst, fconst`
```
v_mfma_f32_16x16x16_bf16        vdst:180bef:f32x4, vsrc0:9ad749:bf16x4, vsrc1:9ad749:bf16x4, src2:af08be:f32x4 cbsz abid blgp
v_mfma_f32_16x16x16bf16 vdst:180bef:f32x4, vsrc0:9ad749:bf16x4, vsrc1:9ad749:bf16x4, src2:af08be:f32x4 cbsz abid blgp
v_mfma_f32_16x16x16bf16_1k      vdst:180bef:f32x4, vsrc0:9ad749:bf16x4, vsrc1:9ad749:bf16x4, src2:af08be:f32x4 cbsz abid blgp
v_mfma_f32_4x4x4_16b_bf16       vdst:180bef:f32x4, vsrc0:9ad749:bf16x4, vsrc1:9ad749:bf16x4, src2:af08be:f32x4 cbsz abid blgp
v_mfma_f32_4x4x4bf16    vdst:180bef:f32x4, vsrc0:9ad749:bf16x4, vsrc1:9ad749:bf16x4, src2:af08be:f32x4 cbsz abid blgp
v_mfma_f32_4x4x4bf16_1k vdst:180bef:f32x4, vsrc0:9ad749:bf16x4, vsrc1:9ad749:bf16x4, src2:af08be:f32x4 cbsz abid blgp
```

## vdst:[180bef:f32x4](https://llvm.org/docs/AMDGPU/gfx940_vdst_180bef.html), vsrc0:[9ad749:f16x4](https://llvm.org/docs/AMDGPU/gfx940_vsrc_9ad749.html), vsrc1:[9ad749:f16x4](https://llvm.org/docs/AMDGPU/gfx940_vsrc_9ad749.html), src2:[af08be:f32x4](https://llvm.org/docs/AMDGPU/gfx940_src_af08be.html) [cbsz](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-cbsz), [abid](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-abid), [blgp](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-blgp) (4 Instructions)
* vdst: `Size: 4 dwords:        v, a`
* vsrc0: `Size: 2 dwords:       v, a`
* vsrc1: `Size: 2 dwords:       v, a`
* src2: `Size: 4 dwords:        v, a, iconst, fconst`
```
v_mfma_f32_16x16x16_f16 vdst:180bef:f32x4, vsrc0:9ad749:f16x4, vsrc1:9ad749:f16x4, src2:af08be:f32x4 cbsz abid blgp
v_mfma_f32_16x16x16f16  vdst:180bef:f32x4, vsrc0:9ad749:f16x4, vsrc1:9ad749:f16x4, src2:af08be:f32x4 cbsz abid blgp
v_mfma_f32_4x4x4_16b_f16        vdst:180bef:f32x4, vsrc0:9ad749:f16x4, vsrc1:9ad749:f16x4, src2:af08be:f32x4 cbsz abid blgp
v_mfma_f32_4x4x4f16     vdst:180bef:f32x4, vsrc0:9ad749:f16x4, vsrc1:9ad749:f16x4, src2:af08be:f32x4 cbsz abid blgp
```

## vdst:[d6f4bd:f32x16](https://llvm.org/docs/AMDGPU/gfx940_vdst_d6f4bd.html), vsrc0:[be4895](https://llvm.org/docs/AMDGPU/gfx940_vsrc_be4895.html), vsrc1:[be4895](https://llvm.org/docs/AMDGPU/gfx940_vsrc_be4895.html), src2:[a578ba:f32x16](https://llvm.org/docs/AMDGPU/gfx940_src_a578ba.html) [cbsz](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-cbsz), [abid](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-abid), [blgp](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-blgp) (4 Instructions)
* vdst: `Size: 16 dwords:       v, a`
* vsrc0: `Size: 1 dword:        v, a`
* vsrc1: `Size: 1 dword:        v, a`
* src2: `Size: 16 dwords:       v, a, iconst, fconst`
```
v_mfma_f32_16x16x1_4b_f32       vdst:d6f4bd:f32x16, vsrc0:be4895, vsrc1:be4895, src2:a578ba:f32x16 cbsz abid blgp
v_mfma_f32_16x16x1f32   vdst:d6f4bd:f32x16, vsrc0:be4895, vsrc1:be4895, src2:a578ba:f32x16 cbsz abid blgp
v_mfma_f32_32x32x2_f32  vdst:d6f4bd:f32x16, vsrc0:be4895, vsrc1:be4895, src2:a578ba:f32x16 cbsz abid blgp
v_mfma_f32_32x32x2f32   vdst:d6f4bd:f32x16, vsrc0:be4895, vsrc1:be4895, src2:a578ba:f32x16 cbsz abid blgp
```

## vdst:[180bef:f32x4](https://llvm.org/docs/AMDGPU/gfx940_vdst_180bef.html), vsrc0:[9ad749:bf8x8](https://llvm.org/docs/AMDGPU/gfx940_vsrc_9ad749.html), vsrc1:[9ad749:bf8x8](https://llvm.org/docs/AMDGPU/gfx940_vsrc_9ad749.html), src2:[af08be:f32x4](https://llvm.org/docs/AMDGPU/gfx940_src_af08be.html) [cbsz](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-cbsz), [abid](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-abid), [blgp](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-blgp) (1 Instructions)
* vdst: `Size: 4 dwords:        v, a`
* vsrc0: `Size: 2 dwords:       v, a`
* vsrc1: `Size: 2 dwords:       v, a`
* src2: `Size: 4 dwords:        v, a, iconst, fconst`
```
v_mfma_f32_16x16x32_bf8_bf8     vdst:180bef:f32x4, vsrc0:9ad749:bf8x8, vsrc1:9ad749:bf8x8, src2:af08be:f32x4 cbsz abid blgp
```

## vdst:[180bef:f32x4](https://llvm.org/docs/AMDGPU/gfx940_vdst_180bef.html), vsrc0:[9ad749:bf8x8](https://llvm.org/docs/AMDGPU/gfx940_vsrc_9ad749.html), vsrc1:[9ad749:f8x8](https://llvm.org/docs/AMDGPU/gfx940_vsrc_9ad749.html), src2:[af08be:f32x4](https://llvm.org/docs/AMDGPU/gfx940_src_af08be.html) [cbsz](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-cbsz), [abid](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-abid), [blgp](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-blgp) (1 Instructions)
* vdst: `Size: 4 dwords:        v, a`
* vsrc0: `Size: 2 dwords:       v, a`
* vsrc1: `Size: 2 dwords:       v, a`
* src2: `Size: 4 dwords:        v, a, iconst, fconst`
```
v_mfma_f32_16x16x32_bf8_fp8     vdst:180bef:f32x4, vsrc0:9ad749:bf8x8, vsrc1:9ad749:f8x8, src2:af08be:f32x4 cbsz abid blgp
```

## vdst:[180bef:f32x4](https://llvm.org/docs/AMDGPU/gfx940_vdst_180bef.html), vsrc0:[9ad749:f8x8](https://llvm.org/docs/AMDGPU/gfx940_vsrc_9ad749.html), vsrc1:[9ad749:bf8x8](https://llvm.org/docs/AMDGPU/gfx940_vsrc_9ad749.html), src2:[af08be:f32x4](https://llvm.org/docs/AMDGPU/gfx940_src_af08be.html) [cbsz](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-cbsz), [abid](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-abid), [blgp](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-blgp) (1 Instructions)
* vdst: `Size: 4 dwords:        v, a`
* vsrc0: `Size: 2 dwords:       v, a`
* vsrc1: `Size: 2 dwords:       v, a`
* src2: `Size: 4 dwords:        v, a, iconst, fconst`
```
v_mfma_f32_16x16x32_fp8_bf8     vdst:180bef:f32x4, vsrc0:9ad749:f8x8, vsrc1:9ad749:bf8x8, src2:af08be:f32x4 cbsz abid blgp
```

## vdst:[180bef:f32x4](https://llvm.org/docs/AMDGPU/gfx940_vdst_180bef.html), vsrc0:[9ad749:f8x8](https://llvm.org/docs/AMDGPU/gfx940_vsrc_9ad749.html), vsrc1:[9ad749:f8x8](https://llvm.org/docs/AMDGPU/gfx940_vsrc_9ad749.html), src2:[af08be:f32x4](https://llvm.org/docs/AMDGPU/gfx940_src_af08be.html) [cbsz](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-cbsz), [abid](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-abid), [blgp](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-blgp) (1 Instructions)
* vdst: `Size: 4 dwords:        v, a`
* vsrc0: `Size: 2 dwords:       v, a`
* vsrc1: `Size: 2 dwords:       v, a`
* src2: `Size: 4 dwords:        v, a, iconst, fconst`
```
v_mfma_f32_16x16x32_fp8_fp8     vdst:180bef:f32x4, vsrc0:9ad749:f8x8, vsrc1:9ad749:f8x8, src2:af08be:f32x4 cbsz abid blgp
```

## vdst:[d6f4bd:f32x16](https://llvm.org/docs/AMDGPU/gfx940_vdst_d6f4bd.html), vsrc0:[9ad749:bf16x4](https://llvm.org/docs/AMDGPU/gfx940_vsrc_9ad749.html), vsrc1:[9ad749:bf16x4](https://llvm.org/docs/AMDGPU/gfx940_vsrc_9ad749.html), src2:[a578ba:f32x16](https://llvm.org/docs/AMDGPU/gfx940_src_a578ba.html) [cbsz](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-cbsz), [abid](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-abid), [blgp](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-blgp) (6 Instructions)
* vdst: `Size: 16 dwords:       v, a`
* vsrc0: `Size: 2 dwords:       v, a`
* vsrc1: `Size: 2 dwords:       v, a`
* src2: `Size: 16 dwords:       v, a, iconst, fconst`
```
v_mfma_f32_16x16x4_4b_bf16      vdst:d6f4bd:f32x16, vsrc0:9ad749:bf16x4, vsrc1:9ad749:bf16x4, src2:a578ba:f32x16 cbsz abid blgp
v_mfma_f32_16x16x4bf16  vdst:d6f4bd:f32x16, vsrc0:9ad749:bf16x4, vsrc1:9ad749:bf16x4, src2:a578ba:f32x16 cbsz abid blgp
v_mfma_f32_16x16x4bf16_1k       vdst:d6f4bd:f32x16, vsrc0:9ad749:bf16x4, vsrc1:9ad749:bf16x4, src2:a578ba:f32x16 cbsz abid blgp
v_mfma_f32_32x32x8_bf16 vdst:d6f4bd:f32x16, vsrc0:9ad749:bf16x4, vsrc1:9ad749:bf16x4, src2:a578ba:f32x16 cbsz abid blgp
v_mfma_f32_32x32x8bf16  vdst:d6f4bd:f32x16, vsrc0:9ad749:bf16x4, vsrc1:9ad749:bf16x4, src2:a578ba:f32x16 cbsz abid blgp
v_mfma_f32_32x32x8bf16_1k       vdst:d6f4bd:f32x16, vsrc0:9ad749:bf16x4, vsrc1:9ad749:bf16x4, src2:a578ba:f32x16 cbsz abid blgp
```

## vdst:[d6f4bd:f32x16](https://llvm.org/docs/AMDGPU/gfx940_vdst_d6f4bd.html), vsrc0:[9ad749:f16x4](https://llvm.org/docs/AMDGPU/gfx940_vsrc_9ad749.html), vsrc1:[9ad749:f16x4](https://llvm.org/docs/AMDGPU/gfx940_vsrc_9ad749.html), src2:[a578ba:f32x16](https://llvm.org/docs/AMDGPU/gfx940_src_a578ba.html) [cbsz](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-cbsz), [abid](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-abid), [blgp](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-blgp) (4 Instructions)
* vdst: `Size: 16 dwords:       v, a`
* vsrc0: `Size: 2 dwords:       v, a`
* vsrc1: `Size: 2 dwords:       v, a`
* src2: `Size: 16 dwords:       v, a, iconst, fconst`
```
v_mfma_f32_16x16x4_4b_f16       vdst:d6f4bd:f32x16, vsrc0:9ad749:f16x4, vsrc1:9ad749:f16x4, src2:a578ba:f32x16 cbsz abid blgp
v_mfma_f32_16x16x4f16   vdst:d6f4bd:f32x16, vsrc0:9ad749:f16x4, vsrc1:9ad749:f16x4, src2:a578ba:f32x16 cbsz abid blgp
v_mfma_f32_32x32x8_f16  vdst:d6f4bd:f32x16, vsrc0:9ad749:f16x4, vsrc1:9ad749:f16x4, src2:a578ba:f32x16 cbsz abid blgp
v_mfma_f32_32x32x8f16   vdst:d6f4bd:f32x16, vsrc0:9ad749:f16x4, vsrc1:9ad749:f16x4, src2:a578ba:f32x16 cbsz abid blgp
```

## vdst:[180bef:f32x4](https://llvm.org/docs/AMDGPU/gfx940_vdst_180bef.html), vsrc0:[be4895](https://llvm.org/docs/AMDGPU/gfx940_vsrc_be4895.html), vsrc1:[be4895](https://llvm.org/docs/AMDGPU/gfx940_vsrc_be4895.html), src2:[af08be:f32x4](https://llvm.org/docs/AMDGPU/gfx940_src_af08be.html) [cbsz](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-cbsz), [abid](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-abid), [blgp](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-blgp) (4 Instructions)
* vdst: `Size: 4 dwords:        v, a`
* vsrc0: `Size: 1 dword:        v, a`
* vsrc1: `Size: 1 dword:        v, a`
* src2: `Size: 4 dwords:        v, a, iconst, fconst`
```
v_mfma_f32_16x16x4_f32  vdst:180bef:f32x4, vsrc0:be4895, vsrc1:be4895, src2:af08be:f32x4 cbsz abid blgp
v_mfma_f32_16x16x4f32   vdst:180bef:f32x4, vsrc0:be4895, vsrc1:be4895, src2:af08be:f32x4 cbsz abid blgp
v_mfma_f32_4x4x1_16b_f32        vdst:180bef:f32x4, vsrc0:be4895, vsrc1:be4895, src2:af08be:f32x4 cbsz abid blgp
v_mfma_f32_4x4x1f32     vdst:180bef:f32x4, vsrc0:be4895, vsrc1:be4895, src2:af08be:f32x4 cbsz abid blgp
```

## vdst:[180bef:f32x4](https://llvm.org/docs/AMDGPU/gfx940_vdst_180bef.html), vsrc0:[9ad749:f32x2](https://llvm.org/docs/AMDGPU/gfx940_vsrc_9ad749.html), vsrc1:[9ad749:f32x2](https://llvm.org/docs/AMDGPU/gfx940_vsrc_9ad749.html), src2:[af08be:f32x4](https://llvm.org/docs/AMDGPU/gfx940_src_af08be.html) [cbsz](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-cbsz), [abid](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-abid), [blgp](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-blgp) (2 Instructions)
* vdst: `Size: 4 dwords:        v, a`
* vsrc0: `Size: 2 dwords:       v, a`
* vsrc1: `Size: 2 dwords:       v, a`
* src2: `Size: 4 dwords:        v, a, iconst, fconst`
```
v_mfma_f32_16x16x8_xf32 vdst:180bef:f32x4, vsrc0:9ad749:f32x2, vsrc1:9ad749:f32x2, src2:af08be:f32x4 cbsz abid blgp
v_mfma_f32_16x16x8xf32  vdst:180bef:f32x4, vsrc0:9ad749:f32x2, vsrc1:9ad749:f32x2, src2:af08be:f32x4 cbsz abid blgp
```

## vdst:[d6f4bd:f32x16](https://llvm.org/docs/AMDGPU/gfx940_vdst_d6f4bd.html), vsrc0:[9ad749:bf8x8](https://llvm.org/docs/AMDGPU/gfx940_vsrc_9ad749.html), vsrc1:[9ad749:bf8x8](https://llvm.org/docs/AMDGPU/gfx940_vsrc_9ad749.html), src2:[a578ba:f32x16](https://llvm.org/docs/AMDGPU/gfx940_src_a578ba.html) [cbsz](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-cbsz), [abid](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-abid), [blgp](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-blgp) (1 Instructions)
* vdst: `Size: 16 dwords:       v, a`
* vsrc0: `Size: 2 dwords:       v, a`
* vsrc1: `Size: 2 dwords:       v, a`
* src2: `Size: 16 dwords:       v, a, iconst, fconst`
```
v_mfma_f32_32x32x16_bf8_bf8     vdst:d6f4bd:f32x16, vsrc0:9ad749:bf8x8, vsrc1:9ad749:bf8x8, src2:a578ba:f32x16 cbsz abid blgp
```

## vdst:[d6f4bd:f32x16](https://llvm.org/docs/AMDGPU/gfx940_vdst_d6f4bd.html), vsrc0:[9ad749:bf8x8](https://llvm.org/docs/AMDGPU/gfx940_vsrc_9ad749.html), vsrc1:[9ad749:f8x8](https://llvm.org/docs/AMDGPU/gfx940_vsrc_9ad749.html), src2:[a578ba:f32x16](https://llvm.org/docs/AMDGPU/gfx940_src_a578ba.html) [cbsz](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-cbsz), [abid](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-abid), [blgp](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-blgp) (1 Instructions)
* vdst: `Size: 16 dwords:       v, a`
* vsrc0: `Size: 2 dwords:       v, a`
* vsrc1: `Size: 2 dwords:       v, a`
* src2: `Size: 16 dwords:       v, a, iconst, fconst`
```
v_mfma_f32_32x32x16_bf8_fp8     vdst:d6f4bd:f32x16, vsrc0:9ad749:bf8x8, vsrc1:9ad749:f8x8, src2:a578ba:f32x16 cbsz abid blgp
```

## vdst:[d6f4bd:f32x16](https://llvm.org/docs/AMDGPU/gfx940_vdst_d6f4bd.html), vsrc0:[9ad749:f8x8](https://llvm.org/docs/AMDGPU/gfx940_vsrc_9ad749.html), vsrc1:[9ad749:bf8x8](https://llvm.org/docs/AMDGPU/gfx940_vsrc_9ad749.html), src2:[a578ba:f32x16](https://llvm.org/docs/AMDGPU/gfx940_src_a578ba.html) [cbsz](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-cbsz), [abid](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-abid), [blgp](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-blgp) (1 Instructions)
* vdst: `Size: 16 dwords:       v, a`
* vsrc0: `Size: 2 dwords:       v, a`
* vsrc1: `Size: 2 dwords:       v, a`
* src2: `Size: 16 dwords:       v, a, iconst, fconst`
```
v_mfma_f32_32x32x16_fp8_bf8     vdst:d6f4bd:f32x16, vsrc0:9ad749:f8x8, vsrc1:9ad749:bf8x8, src2:a578ba:f32x16 cbsz abid blgp
```

## vdst:[d6f4bd:f32x16](https://llvm.org/docs/AMDGPU/gfx940_vdst_d6f4bd.html), vsrc0:[9ad749:f8x8](https://llvm.org/docs/AMDGPU/gfx940_vsrc_9ad749.html), vsrc1:[9ad749:f8x8](https://llvm.org/docs/AMDGPU/gfx940_vsrc_9ad749.html), src2:[a578ba:f32x16](https://llvm.org/docs/AMDGPU/gfx940_src_a578ba.html) [cbsz](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-cbsz), [abid](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-abid), [blgp](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-blgp) (1 Instructions)
* vdst: `Size: 16 dwords:       v, a`
* vsrc0: `Size: 2 dwords:       v, a`
* vsrc1: `Size: 2 dwords:       v, a`
* src2: `Size: 16 dwords:       v, a, iconst, fconst`
```
v_mfma_f32_32x32x16_fp8_fp8     vdst:d6f4bd:f32x16, vsrc0:9ad749:f8x8, vsrc1:9ad749:f8x8, src2:a578ba:f32x16 cbsz abid blgp
```

## vdst:[8c77d4:f32x32](https://llvm.org/docs/AMDGPU/gfx940_vdst_8c77d4.html), vsrc0:[be4895](https://llvm.org/docs/AMDGPU/gfx940_vsrc_be4895.html), vsrc1:[be4895](https://llvm.org/docs/AMDGPU/gfx940_vsrc_be4895.html), src2:[6cfc4e:f32x32](https://llvm.org/docs/AMDGPU/gfx940_src_6cfc4e.html) [cbsz](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-cbsz), [abid](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-abid), [blgp](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-blgp) (2 Instructions)
* vdst: `Size: 32 dwords:       v, a`
* vsrc0: `Size: 1 dword:        v, a`
* vsrc1: `Size: 1 dword:        v, a`
* src2: `Size: 32 dwords:       v, a, iconst, fconst`
```
v_mfma_f32_32x32x1_2b_f32       vdst:8c77d4:f32x32, vsrc0:be4895, vsrc1:be4895, src2:6cfc4e:f32x32 cbsz abid blgp
v_mfma_f32_32x32x1f32   vdst:8c77d4:f32x32, vsrc0:be4895, vsrc1:be4895, src2:6cfc4e:f32x32 cbsz abid blgp
```

## vdst:[8c77d4:f32x32](https://llvm.org/docs/AMDGPU/gfx940_vdst_8c77d4.html), vsrc0:[9ad749:bf16x4](https://llvm.org/docs/AMDGPU/gfx940_vsrc_9ad749.html), vsrc1:[9ad749:bf16x4](https://llvm.org/docs/AMDGPU/gfx940_vsrc_9ad749.html), src2:[6cfc4e:f32x32](https://llvm.org/docs/AMDGPU/gfx940_src_6cfc4e.html) [cbsz](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-cbsz), [abid](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-abid), [blgp](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-blgp) (3 Instructions)
* vdst: `Size: 32 dwords:       v, a`
* vsrc0: `Size: 2 dwords:       v, a`
* vsrc1: `Size: 2 dwords:       v, a`
* src2: `Size: 32 dwords:       v, a, iconst, fconst`
```
v_mfma_f32_32x32x4_2b_bf16      vdst:8c77d4:f32x32, vsrc0:9ad749:bf16x4, vsrc1:9ad749:bf16x4, src2:6cfc4e:f32x32 cbsz abid blgp
v_mfma_f32_32x32x4bf16  vdst:8c77d4:f32x32, vsrc0:9ad749:bf16x4, vsrc1:9ad749:bf16x4, src2:6cfc4e:f32x32 cbsz abid blgp
v_mfma_f32_32x32x4bf16_1k       vdst:8c77d4:f32x32, vsrc0:9ad749:bf16x4, vsrc1:9ad749:bf16x4, src2:6cfc4e:f32x32 cbsz abid blgp
```

## vdst:[8c77d4:f32x32](https://llvm.org/docs/AMDGPU/gfx940_vdst_8c77d4.html), vsrc0:[9ad749:f16x4](https://llvm.org/docs/AMDGPU/gfx940_vsrc_9ad749.html), vsrc1:[9ad749:f16x4](https://llvm.org/docs/AMDGPU/gfx940_vsrc_9ad749.html), src2:[6cfc4e:f32x32](https://llvm.org/docs/AMDGPU/gfx940_src_6cfc4e.html) [cbsz](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-cbsz), [abid](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-abid), [blgp](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-blgp) (2 Instructions)
* vdst: `Size: 32 dwords:       v, a`
* vsrc0: `Size: 2 dwords:       v, a`
* vsrc1: `Size: 2 dwords:       v, a`
* src2: `Size: 32 dwords:       v, a, iconst, fconst`
```
v_mfma_f32_32x32x4_2b_f16       vdst:8c77d4:f32x32, vsrc0:9ad749:f16x4, vsrc1:9ad749:f16x4, src2:6cfc4e:f32x32 cbsz abid blgp
v_mfma_f32_32x32x4f16   vdst:8c77d4:f32x32, vsrc0:9ad749:f16x4, vsrc1:9ad749:f16x4, src2:6cfc4e:f32x32 cbsz abid blgp
```

## vdst:[d6f4bd:f32x16](https://llvm.org/docs/AMDGPU/gfx940_vdst_d6f4bd.html), vsrc0:[9ad749:f32x2](https://llvm.org/docs/AMDGPU/gfx940_vsrc_9ad749.html), vsrc1:[9ad749:f32x2](https://llvm.org/docs/AMDGPU/gfx940_vsrc_9ad749.html), src2:[a578ba:f32x16](https://llvm.org/docs/AMDGPU/gfx940_src_a578ba.html) [cbsz](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-cbsz), [abid](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-abid), [blgp](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-blgp) (2 Instructions)
* vdst: `Size: 16 dwords:       v, a`
* vsrc0: `Size: 2 dwords:       v, a`
* vsrc1: `Size: 2 dwords:       v, a`
* src2: `Size: 16 dwords:       v, a, iconst, fconst`
```
v_mfma_f32_32x32x4_xf32 vdst:d6f4bd:f32x16, vsrc0:9ad749:f32x2, vsrc1:9ad749:f32x2, src2:a578ba:f32x16 cbsz abid blgp
v_mfma_f32_32x32x4xf32  vdst:d6f4bd:f32x16, vsrc0:9ad749:f32x2, vsrc1:9ad749:f32x2, src2:a578ba:f32x16 cbsz abid blgp
```

## vdst:[c8d317:f64x4](https://llvm.org/docs/AMDGPU/gfx940_vdst_c8d317.html), vsrc0:[9ad749](https://llvm.org/docs/AMDGPU/gfx940_vsrc_9ad749.html), vsrc1:[9ad749](https://llvm.org/docs/AMDGPU/gfx940_vsrc_9ad749.html), src2:[e5cc81:f64x4](https://llvm.org/docs/AMDGPU/gfx940_src_e5cc81.html) [cbsz](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-cbsz), [abid](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-abid), [neg](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-mfma-neg) (2 Instructions)
* vdst: `Size: 8 dwords:        v, a`
* vsrc0: `Size: 2 dwords:       v, a`
* vsrc1: `Size: 2 dwords:       v, a`
* src2: `Size: 8 dwords:        v, a, iconst, fconst`
```
v_mfma_f64_16x16x4_f64  vdst:c8d317:f64x4, vsrc0:9ad749, vsrc1:9ad749, src2:e5cc81:f64x4 cbsz abid neg
v_mfma_f64_16x16x4f64   vdst:c8d317:f64x4, vsrc0:9ad749, vsrc1:9ad749, src2:e5cc81:f64x4 cbsz abid neg
```

## vdst:[0f48d1](https://llvm.org/docs/AMDGPU/gfx940_vdst_0f48d1.html), vsrc0:[9ad749](https://llvm.org/docs/AMDGPU/gfx940_vsrc_9ad749.html), vsrc1:[9ad749](https://llvm.org/docs/AMDGPU/gfx940_vsrc_9ad749.html), src2:[64ea89](https://llvm.org/docs/AMDGPU/gfx940_src_64ea89.html) [cbsz](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-cbsz), [abid](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-abid), [neg](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-mfma-neg) (2 Instructions)
* vdst: `Size: 2 dwords:        v, a`
* vsrc0: `Size: 2 dwords:       v, a`
* vsrc1: `Size: 2 dwords:       v, a`
* src2: `Size: 2 dwords:        v, a, iconst, fconst`
```
v_mfma_f64_4x4x4_4b_f64 vdst:0f48d1, vsrc0:9ad749, vsrc1:9ad749, src2:64ea89 cbsz abid neg
v_mfma_f64_4x4x4f64     vdst:0f48d1, vsrc0:9ad749, vsrc1:9ad749, src2:64ea89 cbsz abid neg
```

## vdst:[180bef:i32x4](https://llvm.org/docs/AMDGPU/gfx940_vdst_180bef.html), vsrc0:[9ad749:i8x8](https://llvm.org/docs/AMDGPU/gfx940_vsrc_9ad749.html), vsrc1:[9ad749:i8x8](https://llvm.org/docs/AMDGPU/gfx940_vsrc_9ad749.html), src2:[af08be:i32x4](https://llvm.org/docs/AMDGPU/gfx940_src_af08be.html) [cbsz](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-cbsz), [abid](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-abid), [blgp](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-blgp) (2 Instructions)
* vdst: `Size: 4 dwords:        v, a`
* vsrc0: `Size: 2 dwords:       v, a`
* vsrc1: `Size: 2 dwords:       v, a`
* src2: `Size: 4 dwords:        v, a, iconst, fconst`
```
v_mfma_i32_16x16x32_i8  vdst:180bef:i32x4, vsrc0:9ad749:i8x8, vsrc1:9ad749:i8x8, src2:af08be:i32x4 cbsz abid blgp
v_mfma_i32_16x16x32i8   vdst:180bef:i32x4, vsrc0:9ad749:i8x8, vsrc1:9ad749:i8x8, src2:af08be:i32x4 cbsz abid blgp
```

## vdst:[d6f4bd:i32x16](https://llvm.org/docs/AMDGPU/gfx940_vdst_d6f4bd.html), vsrc0:[be4895:i8x4](https://llvm.org/docs/AMDGPU/gfx940_vsrc_be4895.html), vsrc1:[be4895:i8x4](https://llvm.org/docs/AMDGPU/gfx940_vsrc_be4895.html), src2:[a578ba:i32x16](https://llvm.org/docs/AMDGPU/gfx940_src_a578ba.html) [cbsz](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-cbsz), [abid](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-abid), [blgp](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-blgp) (2 Instructions)
* vdst: `Size: 16 dwords:       v, a`
* vsrc0: `Size: 1 dword:        v, a`
* vsrc1: `Size: 1 dword:        v, a`
* src2: `Size: 16 dwords:       v, a, iconst, fconst`
```
v_mfma_i32_16x16x4_4b_i8        vdst:d6f4bd:i32x16, vsrc0:be4895:i8x4, vsrc1:be4895:i8x4, src2:a578ba:i32x16 cbsz abid blgp
v_mfma_i32_16x16x4i8    vdst:d6f4bd:i32x16, vsrc0:be4895:i8x4, vsrc1:be4895:i8x4, src2:a578ba:i32x16 cbsz abid blgp
```

## vdst:[d6f4bd:i32x16](https://llvm.org/docs/AMDGPU/gfx940_vdst_d6f4bd.html), vsrc0:[9ad749:i8x8](https://llvm.org/docs/AMDGPU/gfx940_vsrc_9ad749.html), vsrc1:[9ad749:i8x8](https://llvm.org/docs/AMDGPU/gfx940_vsrc_9ad749.html), src2:[a578ba:i32x16](https://llvm.org/docs/AMDGPU/gfx940_src_a578ba.html) [cbsz](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-cbsz), [abid](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-abid), [blgp](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-blgp) (2 Instructions)
* vdst: `Size: 16 dwords:       v, a`
* vsrc0: `Size: 2 dwords:       v, a`
* vsrc1: `Size: 2 dwords:       v, a`
* src2: `Size: 16 dwords:       v, a, iconst, fconst`
```
v_mfma_i32_32x32x16_i8  vdst:d6f4bd:i32x16, vsrc0:9ad749:i8x8, vsrc1:9ad749:i8x8, src2:a578ba:i32x16 cbsz abid blgp
v_mfma_i32_32x32x16i8   vdst:d6f4bd:i32x16, vsrc0:9ad749:i8x8, vsrc1:9ad749:i8x8, src2:a578ba:i32x16 cbsz abid blgp
```

## vdst:[8c77d4:i32x32](https://llvm.org/docs/AMDGPU/gfx940_vdst_8c77d4.html), vsrc0:[be4895:i8x4](https://llvm.org/docs/AMDGPU/gfx940_vsrc_be4895.html), vsrc1:[be4895:i8x4](https://llvm.org/docs/AMDGPU/gfx940_vsrc_be4895.html), src2:[6cfc4e:i32x32](https://llvm.org/docs/AMDGPU/gfx940_src_6cfc4e.html) [cbsz](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-cbsz), [abid](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-abid), [blgp](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-blgp) (2 Instructions)
* vdst: `Size: 32 dwords:       v, a`
* vsrc0: `Size: 1 dword:        v, a`
* vsrc1: `Size: 1 dword:        v, a`
* src2: `Size: 32 dwords:       v, a, iconst, fconst`
```
v_mfma_i32_32x32x4_2b_i8        vdst:8c77d4:i32x32, vsrc0:be4895:i8x4, vsrc1:be4895:i8x4, src2:6cfc4e:i32x32 cbsz abid blgp
v_mfma_i32_32x32x4i8    vdst:8c77d4:i32x32, vsrc0:be4895:i8x4, vsrc1:be4895:i8x4, src2:6cfc4e:i32x32 cbsz abid blgp
```

## vdst:[180bef:i32x4](https://llvm.org/docs/AMDGPU/gfx940_vdst_180bef.html), vsrc0:[be4895:i8x4](https://llvm.org/docs/AMDGPU/gfx940_vsrc_be4895.html), vsrc1:[be4895:i8x4](https://llvm.org/docs/AMDGPU/gfx940_vsrc_be4895.html), src2:[af08be:i32x4](https://llvm.org/docs/AMDGPU/gfx940_src_af08be.html) [cbsz](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-cbsz), [abid](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-abid), [blgp](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-blgp) (2 Instructions)
* vdst: `Size: 4 dwords:        v, a`
* vsrc0: `Size: 1 dword:        v, a`
* vsrc1: `Size: 1 dword:        v, a`
* src2: `Size: 4 dwords:        v, a, iconst, fconst`
```
v_mfma_i32_4x4x4_16b_i8 vdst:180bef:i32x4, vsrc0:be4895:i8x4, vsrc1:be4895:i8x4, src2:af08be:i32x4 cbsz abid blgp
v_mfma_i32_4x4x4i8      vdst:180bef:i32x4, vsrc0:be4895:i8x4, vsrc1:be4895:i8x4, src2:af08be:i32x4 cbsz abid blgp
```

## vdst:[89680f](https://llvm.org/docs/AMDGPU/gfx940_vdst_89680f.html), src0:[d578c4](https://llvm.org/docs/AMDGPU/gfx940_src_d578c4.html), src1:[d578c4](https://llvm.org/docs/AMDGPU/gfx940_src_d578c4.html), src2:[d578c4](https://llvm.org/docs/AMDGPU/gfx940_src_d578c4.html) [op_sel](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-op-sel), [op_sel_hi](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-op-sel-hi), [neg_lo](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-neg-lo), [neg_hi](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-neg-hi), [clamp](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-clamp) (1 Instructions)
* vdst: `Size: 1 dword: v`
* src0: `Size: 1 dword: v, s, flat_scratch, xnack_mask, vcc, ttmp, m0, exec, vccz, execz, scc, constant`
* src1: `Size: 1 dword: v, s, flat_scratch, xnack_mask, vcc, ttmp, m0, exec, vccz, execz, scc, constant`
* src2: `Size: 1 dword: v, s, flat_scratch, xnack_mask, vcc, ttmp, m0, exec, vccz, execz, scc, constant`
```
v_pk_fma_f16    vdst:89680f, src0:d578c4, src1:d578c4, src2:d578c4 op_sel op_sel_hi neg_lo neg_hi clamp
```

## vdst:[bdb32f](https://llvm.org/docs/AMDGPU/gfx940_vdst_bdb32f.html), src0:[f73668](https://llvm.org/docs/AMDGPU/gfx940_src_f73668.html), src1:[f73668](https://llvm.org/docs/AMDGPU/gfx940_src_f73668.html), src2:[f73668](https://llvm.org/docs/AMDGPU/gfx940_src_f73668.html) [op_sel](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-op-sel), [op_sel_hi](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-op-sel-hi) (1 Instructions)
* vdst: `Size: 2 dwords:        v`
* src0: `Size: 2 dwords:        v, s, flat_scratch, xnack_mask, vcc, ttmp, exec, vccz, execz, scc, constant`
* src1: `Size: 2 dwords:        v, s, flat_scratch, xnack_mask, vcc, ttmp, exec, vccz, execz, scc, constant`
* src2: `Size: 2 dwords:        v, s, flat_scratch, xnack_mask, vcc, ttmp, exec, vccz, execz, scc, constant`
```
v_pk_fma_f32    vdst:bdb32f, src0:f73668, src1:f73668, src2:f73668 op_sel op_sel_hi
```

## vdst:[89680f](https://llvm.org/docs/AMDGPU/gfx940_vdst_89680f.html), src0:[d95796](https://llvm.org/docs/AMDGPU/gfx940_src_d95796.html), src1:[d95796](https://llvm.org/docs/AMDGPU/gfx940_src_d95796.html), src2:[d95796](https://llvm.org/docs/AMDGPU/gfx940_src_d95796.html) [op_sel](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-op-sel), [op_sel_hi](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-op-sel-hi), [clamp](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-clamp) (2 Instructions)
* vdst: `Size: 1 dword: v`
* src0: `Size: 1 dword: v, s, flat_scratch, xnack_mask, vcc, ttmp, m0, exec, vccz, execz, scc, iconst, ival`
* src1: `Size: 1 dword: v, s, flat_scratch, xnack_mask, vcc, ttmp, m0, exec, vccz, execz, scc, iconst, ival`
* src2: `Size: 1 dword: v, s, flat_scratch, xnack_mask, vcc, ttmp, m0, exec, vccz, execz, scc, iconst, ival`
```
v_pk_mad_i16    vdst:89680f, src0:d95796, src1:d95796, src2:d95796 op_sel op_sel_hi clamp
v_pk_mad_u16    vdst:89680f, src0:d95796, src1:d95796, src2:d95796 op_sel op_sel_hi clamp
```

## vdst:[180bef:f32x4](https://llvm.org/docs/AMDGPU/gfx940_vdst_180bef.html), vsrc0:[9ad749:bf16x4](https://llvm.org/docs/AMDGPU/gfx940_vsrc_9ad749.html), vsrc1:[848ff7:bf16x8](https://llvm.org/docs/AMDGPU/gfx940_vsrc_848ff7.html), vsrc2:[6802ce:b32](https://llvm.org/docs/AMDGPU/gfx940_vsrc_6802ce.html) [cbsz](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-cbsz), [abid](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-abid) (2 Instructions)
* vdst: `Size: 4 dwords:        v, a`
* vsrc0: `Size: 2 dwords:       v, a`
* vsrc1: `Size: 4 dwords:       v, a`
* vsrc2: `Size: 1 dword:        v`
```
v_smfmac_f32_16x16x32_bf16      vdst:180bef:f32x4, vsrc0:9ad749:bf16x4, vsrc1:848ff7:bf16x8, vsrc2:6802ce:b32 cbsz abid
v_smfmac_f32_16x16x32bf16       vdst:180bef:f32x4, vsrc0:9ad749:bf16x4, vsrc1:848ff7:bf16x8, vsrc2:6802ce:b32 cbsz abid
```

## vdst:[180bef:f32x4](https://llvm.org/docs/AMDGPU/gfx940_vdst_180bef.html), vsrc0:[9ad749:f16x4](https://llvm.org/docs/AMDGPU/gfx940_vsrc_9ad749.html), vsrc1:[848ff7:f16x8](https://llvm.org/docs/AMDGPU/gfx940_vsrc_848ff7.html), vsrc2:[6802ce:b32](https://llvm.org/docs/AMDGPU/gfx940_vsrc_6802ce.html) [cbsz](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-cbsz), [abid](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-abid) (2 Instructions)
* vdst: `Size: 4 dwords:        v, a`
* vsrc0: `Size: 2 dwords:       v, a`
* vsrc1: `Size: 4 dwords:       v, a`
* vsrc2: `Size: 1 dword:        v`
```
v_smfmac_f32_16x16x32_f16       vdst:180bef:f32x4, vsrc0:9ad749:f16x4, vsrc1:848ff7:f16x8, vsrc2:6802ce:b32 cbsz abid
v_smfmac_f32_16x16x32f16        vdst:180bef:f32x4, vsrc0:9ad749:f16x4, vsrc1:848ff7:f16x8, vsrc2:6802ce:b32 cbsz abid
```

## vdst:[180bef:f32x4](https://llvm.org/docs/AMDGPU/gfx940_vdst_180bef.html), vsrc0:[9ad749:bf8x8](https://llvm.org/docs/AMDGPU/gfx940_vsrc_9ad749.html), vsrc1:[848ff7:bf8x16](https://llvm.org/docs/AMDGPU/gfx940_vsrc_848ff7.html), vsrc2:[6802ce:b32](https://llvm.org/docs/AMDGPU/gfx940_vsrc_6802ce.html) [cbsz](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-cbsz), [abid](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-abid) (2 Instructions)
* vdst: `Size: 4 dwords:        v, a`
* vsrc0: `Size: 2 dwords:       v, a`
* vsrc1: `Size: 4 dwords:       v, a`
* vsrc2: `Size: 1 dword:        v`
```
v_smfmac_f32_16x16x64_bf8_bf8   vdst:180bef:f32x4, vsrc0:9ad749:bf8x8, vsrc1:848ff7:bf8x16, vsrc2:6802ce:b32 cbsz abid
v_smfmac_f32_16x16x64bf8bf8     vdst:180bef:f32x4, vsrc0:9ad749:bf8x8, vsrc1:848ff7:bf8x16, vsrc2:6802ce:b32 cbsz abid
```

## vdst:[180bef:f32x4](https://llvm.org/docs/AMDGPU/gfx940_vdst_180bef.html), vsrc0:[9ad749:bf8x8](https://llvm.org/docs/AMDGPU/gfx940_vsrc_9ad749.html), vsrc1:[848ff7:f8x16](https://llvm.org/docs/AMDGPU/gfx940_vsrc_848ff7.html), vsrc2:[6802ce:b32](https://llvm.org/docs/AMDGPU/gfx940_vsrc_6802ce.html) [cbsz](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-cbsz), [abid](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-abid) (2 Instructions)
* vdst: `Size: 4 dwords:        v, a`
* vsrc0: `Size: 2 dwords:       v, a`
* vsrc1: `Size: 4 dwords:       v, a`
* vsrc2: `Size: 1 dword:        v`
```
v_smfmac_f32_16x16x64_bf8_fp8   vdst:180bef:f32x4, vsrc0:9ad749:bf8x8, vsrc1:848ff7:f8x16, vsrc2:6802ce:b32 cbsz abid
v_smfmac_f32_16x16x64bf8fp8     vdst:180bef:f32x4, vsrc0:9ad749:bf8x8, vsrc1:848ff7:f8x16, vsrc2:6802ce:b32 cbsz abid
```

## vdst:[180bef:f32x4](https://llvm.org/docs/AMDGPU/gfx940_vdst_180bef.html), vsrc0:[9ad749:f8x8](https://llvm.org/docs/AMDGPU/gfx940_vsrc_9ad749.html), vsrc1:[848ff7:bf8x16](https://llvm.org/docs/AMDGPU/gfx940_vsrc_848ff7.html), vsrc2:[6802ce:b32](https://llvm.org/docs/AMDGPU/gfx940_vsrc_6802ce.html) [cbsz](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-cbsz), [abid](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-abid) (2 Instructions)
* vdst: `Size: 4 dwords:        v, a`
* vsrc0: `Size: 2 dwords:       v, a`
* vsrc1: `Size: 4 dwords:       v, a`
* vsrc2: `Size: 1 dword:        v`
```
v_smfmac_f32_16x16x64_fp8_bf8   vdst:180bef:f32x4, vsrc0:9ad749:f8x8, vsrc1:848ff7:bf8x16, vsrc2:6802ce:b32 cbsz abid
v_smfmac_f32_16x16x64fp8bf8     vdst:180bef:f32x4, vsrc0:9ad749:f8x8, vsrc1:848ff7:bf8x16, vsrc2:6802ce:b32 cbsz abid
```

## vdst:[180bef:f32x4](https://llvm.org/docs/AMDGPU/gfx940_vdst_180bef.html), vsrc0:[9ad749:f8x8](https://llvm.org/docs/AMDGPU/gfx940_vsrc_9ad749.html), vsrc1:[848ff7:f8x16](https://llvm.org/docs/AMDGPU/gfx940_vsrc_848ff7.html), vsrc2:[6802ce:b32](https://llvm.org/docs/AMDGPU/gfx940_vsrc_6802ce.html) [cbsz](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-cbsz), [abid](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-abid) (2 Instructions)
* vdst: `Size: 4 dwords:        v, a`
* vsrc0: `Size: 2 dwords:       v, a`
* vsrc1: `Size: 4 dwords:       v, a`
* vsrc2: `Size: 1 dword:        v`
```
v_smfmac_f32_16x16x64_fp8_fp8   vdst:180bef:f32x4, vsrc0:9ad749:f8x8, vsrc1:848ff7:f8x16, vsrc2:6802ce:b32 cbsz abid
v_smfmac_f32_16x16x64fp8fp8     vdst:180bef:f32x4, vsrc0:9ad749:f8x8, vsrc1:848ff7:f8x16, vsrc2:6802ce:b32 cbsz abid
```

## vdst:[d6f4bd:f32x16](https://llvm.org/docs/AMDGPU/gfx940_vdst_d6f4bd.html), vsrc0:[9ad749:bf16x4](https://llvm.org/docs/AMDGPU/gfx940_vsrc_9ad749.html), vsrc1:[848ff7:bf16x8](https://llvm.org/docs/AMDGPU/gfx940_vsrc_848ff7.html), vsrc2:[6802ce:b32](https://llvm.org/docs/AMDGPU/gfx940_vsrc_6802ce.html) [cbsz](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-cbsz), [abid](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-abid) (2 Instructions)
* vdst: `Size: 16 dwords:       v, a`
* vsrc0: `Size: 2 dwords:       v, a`
* vsrc1: `Size: 4 dwords:       v, a`
* vsrc2: `Size: 1 dword:        v`
```
v_smfmac_f32_32x32x16_bf16      vdst:d6f4bd:f32x16, vsrc0:9ad749:bf16x4, vsrc1:848ff7:bf16x8, vsrc2:6802ce:b32 cbsz abid
v_smfmac_f32_32x32x16bf16       vdst:d6f4bd:f32x16, vsrc0:9ad749:bf16x4, vsrc1:848ff7:bf16x8, vsrc2:6802ce:b32 cbsz abid
```

## vdst:[d6f4bd:f32x16](https://llvm.org/docs/AMDGPU/gfx940_vdst_d6f4bd.html), vsrc0:[9ad749:f16x4](https://llvm.org/docs/AMDGPU/gfx940_vsrc_9ad749.html), vsrc1:[848ff7:f16x8](https://llvm.org/docs/AMDGPU/gfx940_vsrc_848ff7.html), vsrc2:[6802ce:b32](https://llvm.org/docs/AMDGPU/gfx940_vsrc_6802ce.html) [cbsz](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-cbsz), [abid](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-abid) (2 Instructions)
* vdst: `Size: 16 dwords:       v, a`
* vsrc0: `Size: 2 dwords:       v, a`
* vsrc1: `Size: 4 dwords:       v, a`
* vsrc2: `Size: 1 dword:        v`
```
v_smfmac_f32_32x32x16_f16       vdst:d6f4bd:f32x16, vsrc0:9ad749:f16x4, vsrc1:848ff7:f16x8, vsrc2:6802ce:b32 cbsz abid
v_smfmac_f32_32x32x16f16        vdst:d6f4bd:f32x16, vsrc0:9ad749:f16x4, vsrc1:848ff7:f16x8, vsrc2:6802ce:b32 cbsz abid
```

## vdst:[d6f4bd:f32x16](https://llvm.org/docs/AMDGPU/gfx940_vdst_d6f4bd.html), vsrc0:[9ad749:bf8x8](https://llvm.org/docs/AMDGPU/gfx940_vsrc_9ad749.html), vsrc1:[848ff7:bf8x16](https://llvm.org/docs/AMDGPU/gfx940_vsrc_848ff7.html), vsrc2:[6802ce:b32](https://llvm.org/docs/AMDGPU/gfx940_vsrc_6802ce.html) [cbsz](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-cbsz), [abid](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-abid) (2 Instructions)
* vdst: `Size: 16 dwords:       v, a`
* vsrc0: `Size: 2 dwords:       v, a`
* vsrc1: `Size: 4 dwords:       v, a`
* vsrc2: `Size: 1 dword:        v`
```
v_smfmac_f32_32x32x32_bf8_bf8   vdst:d6f4bd:f32x16, vsrc0:9ad749:bf8x8, vsrc1:848ff7:bf8x16, vsrc2:6802ce:b32 cbsz abid
v_smfmac_f32_32x32x32bf8bf8     vdst:d6f4bd:f32x16, vsrc0:9ad749:bf8x8, vsrc1:848ff7:bf8x16, vsrc2:6802ce:b32 cbsz abid
```

## vdst:[d6f4bd:f32x16](https://llvm.org/docs/AMDGPU/gfx940_vdst_d6f4bd.html), vsrc0:[9ad749:bf8x8](https://llvm.org/docs/AMDGPU/gfx940_vsrc_9ad749.html), vsrc1:[848ff7:f8x16](https://llvm.org/docs/AMDGPU/gfx940_vsrc_848ff7.html), vsrc2:[6802ce:b32](https://llvm.org/docs/AMDGPU/gfx940_vsrc_6802ce.html) [cbsz](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-cbsz), [abid](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-abid) (2 Instructions)
* vdst: `Size: 16 dwords:       v, a`
* vsrc0: `Size: 2 dwords:       v, a`
* vsrc1: `Size: 4 dwords:       v, a`
* vsrc2: `Size: 1 dword:        v`
```
v_smfmac_f32_32x32x32_bf8_fp8   vdst:d6f4bd:f32x16, vsrc0:9ad749:bf8x8, vsrc1:848ff7:f8x16, vsrc2:6802ce:b32 cbsz abid
v_smfmac_f32_32x32x32bf8fp8     vdst:d6f4bd:f32x16, vsrc0:9ad749:bf8x8, vsrc1:848ff7:f8x16, vsrc2:6802ce:b32 cbsz abid
```

## vdst:[d6f4bd:f32x16](https://llvm.org/docs/AMDGPU/gfx940_vdst_d6f4bd.html), vsrc0:[9ad749:f8x8](https://llvm.org/docs/AMDGPU/gfx940_vsrc_9ad749.html), vsrc1:[848ff7:bf8x16](https://llvm.org/docs/AMDGPU/gfx940_vsrc_848ff7.html), vsrc2:[6802ce:b32](https://llvm.org/docs/AMDGPU/gfx940_vsrc_6802ce.html) [cbsz](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-cbsz), [abid](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-abid) (2 Instructions)
* vdst: `Size: 16 dwords:       v, a`
* vsrc0: `Size: 2 dwords:       v, a`
* vsrc1: `Size: 4 dwords:       v, a`
* vsrc2: `Size: 1 dword:        v`
```
v_smfmac_f32_32x32x32_fp8_bf8   vdst:d6f4bd:f32x16, vsrc0:9ad749:f8x8, vsrc1:848ff7:bf8x16, vsrc2:6802ce:b32 cbsz abid
v_smfmac_f32_32x32x32fp8bf8     vdst:d6f4bd:f32x16, vsrc0:9ad749:f8x8, vsrc1:848ff7:bf8x16, vsrc2:6802ce:b32 cbsz abid
```

## vdst:[d6f4bd:f32x16](https://llvm.org/docs/AMDGPU/gfx940_vdst_d6f4bd.html), vsrc0:[9ad749:f8x8](https://llvm.org/docs/AMDGPU/gfx940_vsrc_9ad749.html), vsrc1:[848ff7:f8x16](https://llvm.org/docs/AMDGPU/gfx940_vsrc_848ff7.html), vsrc2:[6802ce:b32](https://llvm.org/docs/AMDGPU/gfx940_vsrc_6802ce.html) [cbsz](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-cbsz), [abid](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-abid) (2 Instructions)
* vdst: `Size: 16 dwords:       v, a`
* vsrc0: `Size: 2 dwords:       v, a`
* vsrc1: `Size: 4 dwords:       v, a`
* vsrc2: `Size: 1 dword:        v`
```
v_smfmac_f32_32x32x32_fp8_fp8   vdst:d6f4bd:f32x16, vsrc0:9ad749:f8x8, vsrc1:848ff7:f8x16, vsrc2:6802ce:b32 cbsz abid
v_smfmac_f32_32x32x32fp8fp8     vdst:d6f4bd:f32x16, vsrc0:9ad749:f8x8, vsrc1:848ff7:f8x16, vsrc2:6802ce:b32 cbsz abid
```

## vdst:[180bef:i32x4](https://llvm.org/docs/AMDGPU/gfx940_vdst_180bef.html), vsrc0:[9ad749:i8x8](https://llvm.org/docs/AMDGPU/gfx940_vsrc_9ad749.html), vsrc1:[848ff7:i32x4](https://llvm.org/docs/AMDGPU/gfx940_vsrc_848ff7.html), vsrc2:[6802ce:b32](https://llvm.org/docs/AMDGPU/gfx940_vsrc_6802ce.html) [cbsz](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-cbsz), [abid](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-abid) (2 Instructions)
* vdst: `Size: 4 dwords:        v, a`
* vsrc0: `Size: 2 dwords:       v, a`
* vsrc1: `Size: 4 dwords:       v, a`
* vsrc2: `Size: 1 dword:        v`
```
v_smfmac_i32_16x16x64_i8        vdst:180bef:i32x4, vsrc0:9ad749:i8x8, vsrc1:848ff7:i32x4, vsrc2:6802ce:b32 cbsz abid
v_smfmac_i32_16x16x64i8 vdst:180bef:i32x4, vsrc0:9ad749:i8x8, vsrc1:848ff7:i32x4, vsrc2:6802ce:b32 cbsz abid
```

## vdst:[d6f4bd:i32x16](https://llvm.org/docs/AMDGPU/gfx940_vdst_d6f4bd.html), vsrc0:[9ad749:i8x8](https://llvm.org/docs/AMDGPU/gfx940_vsrc_9ad749.html), vsrc1:[848ff7:i32x4](https://llvm.org/docs/AMDGPU/gfx940_vsrc_848ff7.html), vsrc2:[6802ce:b32](https://llvm.org/docs/AMDGPU/gfx940_vsrc_6802ce.html) [cbsz](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-cbsz), [abid](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-abid) (2 Instructions)
* vdst: `Size: 16 dwords:       v, a`
* vsrc0: `Size: 2 dwords:       v, a`
* vsrc1: `Size: 4 dwords:       v, a`
* vsrc2: `Size: 1 dword:        v`
```
v_smfmac_i32_32x32x32_i8        vdst:d6f4bd:i32x16, vsrc0:9ad749:i8x8, vsrc1:848ff7:i32x4, vsrc2:6802ce:b32 cbsz abid
v_smfmac_i32_32x32x32i8 vdst:d6f4bd:i32x16, vsrc0:9ad749:i8x8, vsrc1:848ff7:i32x4, vsrc2:6802ce:b32 cbsz abid
```
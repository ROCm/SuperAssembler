<!-- Copyright Advanced Micro Devices, Inc. -->
<!-- SPDX-License-Identifier: MIT -->

# 30 Operand Types:
```
vdst:78dd0a: Size: 1 dword:     a
vdst:89680f: Size: 1 dword:     v
vdst:d6f4bd: Size: 16 dwords:   v, a
vdst:bdb32f: Size: 2 dwords:    v
vdst:0f48d1: Size: 2 dwords:    v, a
vdst:8c77d4: Size: 32 dwords:   v, a
vdst:180bef: Size: 4 dwords:    v, a
vdst:c8d317: Size: 8 dwords:    v, a
src0:1027ca: UNKOWN
src0:168f33: UNKOWN
src1:14b47a: UNKOWN
src2:14b47a: UNKOWN
src0:ca334d: UNKOWN
src1:ca334d: UNKOWN
src2:ca14ce: UNKOWN
src0:9ad749: UNKOWN
src1:9ad749: UNKOWN
src0:be4895: UNKOWN
src1:be4895: UNKOWN
src2:14f1c8: UNKOWN
src0:848ff7: UNKOWN
src1:848ff7: UNKOWN
src2:a90bd6: UNKOWN
src2:f36021: UNKOWN
src2:1ff383: UNKOWN
src0:e30a18: UNKOWN
src1:e30a18: UNKOWN
src0:14b47a: UNKOWN
src2:e30a18: UNKOWN
src2:6802ce: UNKOWN
```
# 23 Operand Groups:
## vdst:[89680f](https://llvm.org/docs/AMDGPU/gfx950_vdst_89680f.html), src0:[1027ca](https://llvm.org/docs/AMDGPU/gfx950_src0_1027ca.html) [op_sel](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-op-sel), [op_sel_hi](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-op-sel-hi), [neg_lo](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-neg-lo), [neg_hi](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-neg-hi), [clamp](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-clamp), [blgp](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-blgp), [cbsz](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-cbsz), [abid](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-abid) (1 Instructions)
* vdst: `Size: 1 dword: v`
* src0: `UNKOWN`
```
v_accvgpr_read  vdst:89680f, src0:1027ca op_sel op_sel_hi neg_lo neg_hi clamp blgp cbsz abid
```

## vdst:[78dd0a](https://llvm.org/docs/AMDGPU/gfx950_vdst_78dd0a.html), src0:[168f33](https://llvm.org/docs/AMDGPU/gfx950_src0_168f33.html) [op_sel](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-op-sel), [op_sel_hi](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-op-sel-hi), [neg_lo](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-neg-lo), [neg_hi](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-neg-hi), [clamp](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-clamp), [blgp](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-blgp), [cbsz](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-cbsz), [abid](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-abid) (1 Instructions)
* vdst: `Size: 1 dword: a`
* src0: `UNKOWN`
```
v_accvgpr_write vdst:78dd0a, src0:168f33 op_sel op_sel_hi neg_lo neg_hi clamp blgp cbsz abid
```

## vdst:[89680f](https://llvm.org/docs/AMDGPU/gfx950_vdst_89680f.html), src0:[168f33](https://llvm.org/docs/AMDGPU/gfx950_src0_168f33.html), src1:[14b47a](https://llvm.org/docs/AMDGPU/gfx950_src1_14b47a.html) [op_sel](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-op-sel), [op_sel_hi](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-op-sel-hi), [neg_lo](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-neg-lo), [neg_hi](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-neg-hi), [clamp](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-clamp), [blgp](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-blgp), [cbsz](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-cbsz), [abid](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-abid) (13 Instructions)
* vdst: `Size: 1 dword: v`
* src0: `UNKOWN`
* src1: `UNKOWN`
```
v_pk_add_f16    vdst:89680f, src0:168f33, src1:14b47a op_sel op_sel_hi neg_lo neg_hi clamp blgp cbsz abid
v_pk_add_i16    vdst:89680f, src0:168f33, src1:14b47a op_sel op_sel_hi neg_lo neg_hi clamp blgp cbsz abid
v_pk_add_u16    vdst:89680f, src0:168f33, src1:14b47a op_sel op_sel_hi neg_lo neg_hi clamp blgp cbsz abid
v_pk_max_f16    vdst:89680f, src0:168f33, src1:14b47a op_sel op_sel_hi neg_lo neg_hi clamp blgp cbsz abid
v_pk_max_i16    vdst:89680f, src0:168f33, src1:14b47a op_sel op_sel_hi neg_lo neg_hi clamp blgp cbsz abid
v_pk_max_u16    vdst:89680f, src0:168f33, src1:14b47a op_sel op_sel_hi neg_lo neg_hi clamp blgp cbsz abid
v_pk_min_f16    vdst:89680f, src0:168f33, src1:14b47a op_sel op_sel_hi neg_lo neg_hi clamp blgp cbsz abid
v_pk_min_i16    vdst:89680f, src0:168f33, src1:14b47a op_sel op_sel_hi neg_lo neg_hi clamp blgp cbsz abid
v_pk_min_u16    vdst:89680f, src0:168f33, src1:14b47a op_sel op_sel_hi neg_lo neg_hi clamp blgp cbsz abid
v_pk_mul_f16    vdst:89680f, src0:168f33, src1:14b47a op_sel op_sel_hi neg_lo neg_hi clamp blgp cbsz abid
v_pk_mul_lo_u16 vdst:89680f, src0:168f33, src1:14b47a op_sel op_sel_hi neg_lo neg_hi clamp blgp cbsz abid
v_pk_sub_i16    vdst:89680f, src0:168f33, src1:14b47a op_sel op_sel_hi neg_lo neg_hi clamp blgp cbsz abid
v_pk_sub_u16    vdst:89680f, src0:168f33, src1:14b47a op_sel op_sel_hi neg_lo neg_hi clamp blgp cbsz abid
```

## vdst:[bdb32f](https://llvm.org/docs/AMDGPU/gfx950_vdst_bdb32f.html), src0:[e30a18](https://llvm.org/docs/AMDGPU/gfx950_src0_e30a18.html), src1:[e30a18](https://llvm.org/docs/AMDGPU/gfx950_src1_e30a18.html) [op_sel](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-op-sel), [op_sel_hi](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-op-sel-hi), [neg_lo](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-neg-lo), [neg_hi](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-neg-hi), [clamp](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-clamp), [blgp](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-blgp), [cbsz](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-cbsz), [abid](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-abid) (3 Instructions)
* vdst: `Size: 2 dwords:        v`
* src0: `UNKOWN`
* src1: `UNKOWN`
```
v_pk_add_f32    vdst:bdb32f, src0:e30a18, src1:e30a18 op_sel op_sel_hi neg_lo neg_hi clamp blgp cbsz abid
v_pk_mov_b32    vdst:bdb32f, src0:e30a18, src1:e30a18 op_sel op_sel_hi neg_lo neg_hi clamp blgp cbsz abid
v_pk_mul_f32    vdst:bdb32f, src0:e30a18, src1:e30a18 op_sel op_sel_hi neg_lo neg_hi clamp blgp cbsz abid
```

## vdst:[89680f](https://llvm.org/docs/AMDGPU/gfx950_vdst_89680f.html), src0:[14b47a](https://llvm.org/docs/AMDGPU/gfx950_src0_14b47a.html), src1:[14b47a](https://llvm.org/docs/AMDGPU/gfx950_src1_14b47a.html) [op_sel](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-op-sel), [op_sel_hi](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-op-sel-hi), [neg_lo](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-neg-lo), [neg_hi](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-neg-hi), [clamp](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-clamp), [blgp](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-blgp), [cbsz](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-cbsz), [abid](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-abid) (3 Instructions)
* vdst: `Size: 1 dword: v`
* src0: `UNKOWN`
* src1: `UNKOWN`
```
v_pk_ashrrev_i16        vdst:89680f, src0:14b47a, src1:14b47a op_sel op_sel_hi neg_lo neg_hi clamp blgp cbsz abid
v_pk_lshlrev_b16        vdst:89680f, src0:14b47a, src1:14b47a op_sel op_sel_hi neg_lo neg_hi clamp blgp cbsz abid
v_pk_lshrrev_b16        vdst:89680f, src0:14b47a, src1:14b47a op_sel op_sel_hi neg_lo neg_hi clamp blgp cbsz abid
```

## vdst:[89680f](https://llvm.org/docs/AMDGPU/gfx950_vdst_89680f.html), src0:[168f33](https://llvm.org/docs/AMDGPU/gfx950_src0_168f33.html), src1:[14b47a](https://llvm.org/docs/AMDGPU/gfx950_src1_14b47a.html), src2:[14b47a](https://llvm.org/docs/AMDGPU/gfx950_src2_14b47a.html) [op_sel](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-op-sel), [op_sel_hi](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-op-sel-hi), [neg_lo](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-neg-lo), [neg_hi](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-neg-hi), [clamp](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-clamp), [blgp](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-blgp), [cbsz](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-cbsz), [abid](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-abid) (16 Instructions)
* vdst: `Size: 1 dword: v`
* src0: `UNKOWN`
* src1: `UNKOWN`
* src2: `UNKOWN`
```
v_dot2_f32_bf16 vdst:89680f, src0:168f33, src1:14b47a, src2:14b47a op_sel op_sel_hi neg_lo neg_hi clamp blgp cbsz abid
v_dot2_f32_f16  vdst:89680f, src0:168f33, src1:14b47a, src2:14b47a op_sel op_sel_hi neg_lo neg_hi clamp blgp cbsz abid
v_dot2_i32_i16  vdst:89680f, src0:168f33, src1:14b47a, src2:14b47a op_sel op_sel_hi neg_lo neg_hi clamp blgp cbsz abid
v_dot2_u32_u16  vdst:89680f, src0:168f33, src1:14b47a, src2:14b47a op_sel op_sel_hi neg_lo neg_hi clamp blgp cbsz abid
v_dot4_i32_i8   vdst:89680f, src0:168f33, src1:14b47a, src2:14b47a op_sel op_sel_hi neg_lo neg_hi clamp blgp cbsz abid
v_dot4_u32_u8   vdst:89680f, src0:168f33, src1:14b47a, src2:14b47a op_sel op_sel_hi neg_lo neg_hi clamp blgp cbsz abid
v_dot8_i32_i4   vdst:89680f, src0:168f33, src1:14b47a, src2:14b47a op_sel op_sel_hi neg_lo neg_hi clamp blgp cbsz abid
v_dot8_u32_u4   vdst:89680f, src0:168f33, src1:14b47a, src2:14b47a op_sel op_sel_hi neg_lo neg_hi clamp blgp cbsz abid
v_mad_mix_f32   vdst:89680f, src0:168f33, src1:14b47a, src2:14b47a op_sel op_sel_hi neg_lo neg_hi clamp blgp cbsz abid
v_mad_mixhi_f16 vdst:89680f, src0:168f33, src1:14b47a, src2:14b47a op_sel op_sel_hi neg_lo neg_hi clamp blgp cbsz abid
v_mad_mixlo_f16 vdst:89680f, src0:168f33, src1:14b47a, src2:14b47a op_sel op_sel_hi neg_lo neg_hi clamp blgp cbsz abid
v_pk_fma_f16    vdst:89680f, src0:168f33, src1:14b47a, src2:14b47a op_sel op_sel_hi neg_lo neg_hi clamp blgp cbsz abid
v_pk_mad_i16    vdst:89680f, src0:168f33, src1:14b47a, src2:14b47a op_sel op_sel_hi neg_lo neg_hi clamp blgp cbsz abid
v_pk_mad_u16    vdst:89680f, src0:168f33, src1:14b47a, src2:14b47a op_sel op_sel_hi neg_lo neg_hi clamp blgp cbsz abid
v_pk_maximum3_f16       vdst:89680f, src0:168f33, src1:14b47a, src2:14b47a op_sel op_sel_hi neg_lo neg_hi clamp blgp cbsz abid
v_pk_minimum3_f16       vdst:89680f, src0:168f33, src1:14b47a, src2:14b47a op_sel op_sel_hi neg_lo neg_hi clamp blgp cbsz abid
```

## vdst:[180bef](https://llvm.org/docs/AMDGPU/gfx950_vdst_180bef.html), src0:[ca334d](https://llvm.org/docs/AMDGPU/gfx950_src0_ca334d.html), src1:[ca334d](https://llvm.org/docs/AMDGPU/gfx950_src1_ca334d.html), src2:[ca14ce](https://llvm.org/docs/AMDGPU/gfx950_src2_ca14ce.html) [op_sel](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-op-sel), [op_sel_hi](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-op-sel-hi), [neg_lo](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-neg-lo), [neg_hi](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-neg-hi), [clamp](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-clamp), [blgp](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-blgp), [cbsz](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-cbsz), [abid](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-abid) (1 Instructions)
* vdst: `Size: 4 dwords:        v, a`
* src0: `UNKOWN`
* src1: `UNKOWN`
* src2: `UNKOWN`
```
v_mfma_f32_16x16x128_f8f6f4     vdst:180bef, src0:ca334d, src1:ca334d, src2:ca14ce op_sel op_sel_hi neg_lo neg_hi clamp blgp cbsz abid
```

## vdst:[180bef](https://llvm.org/docs/AMDGPU/gfx950_vdst_180bef.html), src0:[9ad749](https://llvm.org/docs/AMDGPU/gfx950_src0_9ad749.html), src1:[9ad749](https://llvm.org/docs/AMDGPU/gfx950_src1_9ad749.html), src2:[ca14ce](https://llvm.org/docs/AMDGPU/gfx950_src2_ca14ce.html) [op_sel](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-op-sel), [op_sel_hi](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-op-sel-hi), [neg_lo](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-neg-lo), [neg_hi](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-neg-hi), [clamp](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-clamp), [blgp](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-blgp), [cbsz](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-cbsz), [abid](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-abid) (9 Instructions)
* vdst: `Size: 4 dwords:        v, a`
* src0: `UNKOWN`
* src1: `UNKOWN`
* src2: `UNKOWN`
```
v_mfma_f32_16x16x16_bf16        vdst:180bef, src0:9ad749, src1:9ad749, src2:ca14ce op_sel op_sel_hi neg_lo neg_hi clamp blgp cbsz abid
v_mfma_f32_16x16x16_f16 vdst:180bef, src0:9ad749, src1:9ad749, src2:ca14ce op_sel op_sel_hi neg_lo neg_hi clamp blgp cbsz abid
v_mfma_f32_16x16x32_bf8_bf8     vdst:180bef, src0:9ad749, src1:9ad749, src2:ca14ce op_sel op_sel_hi neg_lo neg_hi clamp blgp cbsz abid
v_mfma_f32_16x16x32_bf8_fp8     vdst:180bef, src0:9ad749, src1:9ad749, src2:ca14ce op_sel op_sel_hi neg_lo neg_hi clamp blgp cbsz abid
v_mfma_f32_16x16x32_fp8_bf8     vdst:180bef, src0:9ad749, src1:9ad749, src2:ca14ce op_sel op_sel_hi neg_lo neg_hi clamp blgp cbsz abid
v_mfma_f32_16x16x32_fp8_fp8     vdst:180bef, src0:9ad749, src1:9ad749, src2:ca14ce op_sel op_sel_hi neg_lo neg_hi clamp blgp cbsz abid
v_mfma_f32_4x4x4_16b_bf16       vdst:180bef, src0:9ad749, src1:9ad749, src2:ca14ce op_sel op_sel_hi neg_lo neg_hi clamp blgp cbsz abid
v_mfma_f32_4x4x4_16b_f16        vdst:180bef, src0:9ad749, src1:9ad749, src2:ca14ce op_sel op_sel_hi neg_lo neg_hi clamp blgp cbsz abid
v_mfma_i32_16x16x32_i8  vdst:180bef, src0:9ad749, src1:9ad749, src2:ca14ce op_sel op_sel_hi neg_lo neg_hi clamp blgp cbsz abid
```

## vdst:[d6f4bd](https://llvm.org/docs/AMDGPU/gfx950_vdst_d6f4bd.html), src0:[be4895](https://llvm.org/docs/AMDGPU/gfx950_src0_be4895.html), src1:[be4895](https://llvm.org/docs/AMDGPU/gfx950_src1_be4895.html), src2:[14f1c8](https://llvm.org/docs/AMDGPU/gfx950_src2_14f1c8.html) [op_sel](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-op-sel), [op_sel_hi](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-op-sel-hi), [neg_lo](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-neg-lo), [neg_hi](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-neg-hi), [clamp](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-clamp), [blgp](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-blgp), [cbsz](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-cbsz), [abid](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-abid) (3 Instructions)
* vdst: `Size: 16 dwords:       v, a`
* src0: `UNKOWN`
* src1: `UNKOWN`
* src2: `UNKOWN`
```
v_mfma_f32_16x16x1_4b_f32       vdst:d6f4bd, src0:be4895, src1:be4895, src2:14f1c8 op_sel op_sel_hi neg_lo neg_hi clamp blgp cbsz abid
v_mfma_f32_32x32x2_f32  vdst:d6f4bd, src0:be4895, src1:be4895, src2:14f1c8 op_sel op_sel_hi neg_lo neg_hi clamp blgp cbsz abid
v_mfma_i32_16x16x4_4b_i8        vdst:d6f4bd, src0:be4895, src1:be4895, src2:14f1c8 op_sel op_sel_hi neg_lo neg_hi clamp blgp cbsz abid
```

## vdst:[180bef](https://llvm.org/docs/AMDGPU/gfx950_vdst_180bef.html), src0:[848ff7](https://llvm.org/docs/AMDGPU/gfx950_src0_848ff7.html), src1:[848ff7](https://llvm.org/docs/AMDGPU/gfx950_src1_848ff7.html), src2:[ca14ce](https://llvm.org/docs/AMDGPU/gfx950_src2_ca14ce.html) [op_sel](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-op-sel), [op_sel_hi](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-op-sel-hi), [neg_lo](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-neg-lo), [neg_hi](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-neg-hi), [clamp](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-clamp), [blgp](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-blgp), [cbsz](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-cbsz), [abid](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-abid) (3 Instructions)
* vdst: `Size: 4 dwords:        v, a`
* src0: `UNKOWN`
* src1: `UNKOWN`
* src2: `UNKOWN`
```
v_mfma_f32_16x16x32_bf16        vdst:180bef, src0:848ff7, src1:848ff7, src2:ca14ce op_sel op_sel_hi neg_lo neg_hi clamp blgp cbsz abid
v_mfma_f32_16x16x32_f16 vdst:180bef, src0:848ff7, src1:848ff7, src2:ca14ce op_sel op_sel_hi neg_lo neg_hi clamp blgp cbsz abid
v_mfma_i32_16x16x64_i8  vdst:180bef, src0:848ff7, src1:848ff7, src2:ca14ce op_sel op_sel_hi neg_lo neg_hi clamp blgp cbsz abid
```

## vdst:[d6f4bd](https://llvm.org/docs/AMDGPU/gfx950_vdst_d6f4bd.html), src0:[9ad749](https://llvm.org/docs/AMDGPU/gfx950_src0_9ad749.html), src1:[9ad749](https://llvm.org/docs/AMDGPU/gfx950_src1_9ad749.html), src2:[14f1c8](https://llvm.org/docs/AMDGPU/gfx950_src2_14f1c8.html) [op_sel](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-op-sel), [op_sel_hi](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-op-sel-hi), [neg_lo](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-neg-lo), [neg_hi](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-neg-hi), [clamp](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-clamp), [blgp](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-blgp), [cbsz](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-cbsz), [abid](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-abid) (9 Instructions)
* vdst: `Size: 16 dwords:       v, a`
* src0: `UNKOWN`
* src1: `UNKOWN`
* src2: `UNKOWN`
```
v_mfma_f32_16x16x4_4b_bf16      vdst:d6f4bd, src0:9ad749, src1:9ad749, src2:14f1c8 op_sel op_sel_hi neg_lo neg_hi clamp blgp cbsz abid
v_mfma_f32_16x16x4_4b_f16       vdst:d6f4bd, src0:9ad749, src1:9ad749, src2:14f1c8 op_sel op_sel_hi neg_lo neg_hi clamp blgp cbsz abid
v_mfma_f32_32x32x16_bf8_bf8     vdst:d6f4bd, src0:9ad749, src1:9ad749, src2:14f1c8 op_sel op_sel_hi neg_lo neg_hi clamp blgp cbsz abid
v_mfma_f32_32x32x16_bf8_fp8     vdst:d6f4bd, src0:9ad749, src1:9ad749, src2:14f1c8 op_sel op_sel_hi neg_lo neg_hi clamp blgp cbsz abid
v_mfma_f32_32x32x16_fp8_bf8     vdst:d6f4bd, src0:9ad749, src1:9ad749, src2:14f1c8 op_sel op_sel_hi neg_lo neg_hi clamp blgp cbsz abid
v_mfma_f32_32x32x16_fp8_fp8     vdst:d6f4bd, src0:9ad749, src1:9ad749, src2:14f1c8 op_sel op_sel_hi neg_lo neg_hi clamp blgp cbsz abid
v_mfma_f32_32x32x8_bf16 vdst:d6f4bd, src0:9ad749, src1:9ad749, src2:14f1c8 op_sel op_sel_hi neg_lo neg_hi clamp blgp cbsz abid
v_mfma_f32_32x32x8_f16  vdst:d6f4bd, src0:9ad749, src1:9ad749, src2:14f1c8 op_sel op_sel_hi neg_lo neg_hi clamp blgp cbsz abid
v_mfma_i32_32x32x16_i8  vdst:d6f4bd, src0:9ad749, src1:9ad749, src2:14f1c8 op_sel op_sel_hi neg_lo neg_hi clamp blgp cbsz abid
```

## vdst:[180bef](https://llvm.org/docs/AMDGPU/gfx950_vdst_180bef.html), src0:[be4895](https://llvm.org/docs/AMDGPU/gfx950_src0_be4895.html), src1:[be4895](https://llvm.org/docs/AMDGPU/gfx950_src1_be4895.html), src2:[ca14ce](https://llvm.org/docs/AMDGPU/gfx950_src2_ca14ce.html) [op_sel](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-op-sel), [op_sel_hi](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-op-sel-hi), [neg_lo](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-neg-lo), [neg_hi](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-neg-hi), [clamp](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-clamp), [blgp](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-blgp), [cbsz](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-cbsz), [abid](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-abid) (3 Instructions)
* vdst: `Size: 4 dwords:        v, a`
* src0: `UNKOWN`
* src1: `UNKOWN`
* src2: `UNKOWN`
```
v_mfma_f32_16x16x4_f32  vdst:180bef, src0:be4895, src1:be4895, src2:ca14ce op_sel op_sel_hi neg_lo neg_hi clamp blgp cbsz abid
v_mfma_f32_4x4x1_16b_f32        vdst:180bef, src0:be4895, src1:be4895, src2:ca14ce op_sel op_sel_hi neg_lo neg_hi clamp blgp cbsz abid
v_mfma_i32_4x4x4_16b_i8 vdst:180bef, src0:be4895, src1:be4895, src2:ca14ce op_sel op_sel_hi neg_lo neg_hi clamp blgp cbsz abid
```

## vdst:[d6f4bd](https://llvm.org/docs/AMDGPU/gfx950_vdst_d6f4bd.html), src0:[848ff7](https://llvm.org/docs/AMDGPU/gfx950_src0_848ff7.html), src1:[848ff7](https://llvm.org/docs/AMDGPU/gfx950_src1_848ff7.html), src2:[14f1c8](https://llvm.org/docs/AMDGPU/gfx950_src2_14f1c8.html) [op_sel](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-op-sel), [op_sel_hi](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-op-sel-hi), [neg_lo](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-neg-lo), [neg_hi](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-neg-hi), [clamp](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-clamp), [blgp](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-blgp), [cbsz](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-cbsz), [abid](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-abid) (3 Instructions)
* vdst: `Size: 16 dwords:       v, a`
* src0: `UNKOWN`
* src1: `UNKOWN`
* src2: `UNKOWN`
```
v_mfma_f32_32x32x16_bf16        vdst:d6f4bd, src0:848ff7, src1:848ff7, src2:14f1c8 op_sel op_sel_hi neg_lo neg_hi clamp blgp cbsz abid
v_mfma_f32_32x32x16_f16 vdst:d6f4bd, src0:848ff7, src1:848ff7, src2:14f1c8 op_sel op_sel_hi neg_lo neg_hi clamp blgp cbsz abid
v_mfma_i32_32x32x32_i8  vdst:d6f4bd, src0:848ff7, src1:848ff7, src2:14f1c8 op_sel op_sel_hi neg_lo neg_hi clamp blgp cbsz abid
```

## vdst:[8c77d4](https://llvm.org/docs/AMDGPU/gfx950_vdst_8c77d4.html), src0:[be4895](https://llvm.org/docs/AMDGPU/gfx950_src0_be4895.html), src1:[be4895](https://llvm.org/docs/AMDGPU/gfx950_src1_be4895.html), src2:[a90bd6](https://llvm.org/docs/AMDGPU/gfx950_src2_a90bd6.html) [op_sel](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-op-sel), [op_sel_hi](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-op-sel-hi), [neg_lo](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-neg-lo), [neg_hi](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-neg-hi), [clamp](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-clamp), [blgp](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-blgp), [cbsz](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-cbsz), [abid](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-abid) (2 Instructions)
* vdst: `Size: 32 dwords:       v, a`
* src0: `UNKOWN`
* src1: `UNKOWN`
* src2: `UNKOWN`
```
v_mfma_f32_32x32x1_2b_f32       vdst:8c77d4, src0:be4895, src1:be4895, src2:a90bd6 op_sel op_sel_hi neg_lo neg_hi clamp blgp cbsz abid
v_mfma_i32_32x32x4_2b_i8        vdst:8c77d4, src0:be4895, src1:be4895, src2:a90bd6 op_sel op_sel_hi neg_lo neg_hi clamp blgp cbsz abid
```

## vdst:[8c77d4](https://llvm.org/docs/AMDGPU/gfx950_vdst_8c77d4.html), src0:[9ad749](https://llvm.org/docs/AMDGPU/gfx950_src0_9ad749.html), src1:[9ad749](https://llvm.org/docs/AMDGPU/gfx950_src1_9ad749.html), src2:[a90bd6](https://llvm.org/docs/AMDGPU/gfx950_src2_a90bd6.html) [op_sel](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-op-sel), [op_sel_hi](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-op-sel-hi), [neg_lo](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-neg-lo), [neg_hi](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-neg-hi), [clamp](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-clamp), [blgp](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-blgp), [cbsz](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-cbsz), [abid](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-abid) (2 Instructions)
* vdst: `Size: 32 dwords:       v, a`
* src0: `UNKOWN`
* src1: `UNKOWN`
* src2: `UNKOWN`
```
v_mfma_f32_32x32x4_2b_bf16      vdst:8c77d4, src0:9ad749, src1:9ad749, src2:a90bd6 op_sel op_sel_hi neg_lo neg_hi clamp blgp cbsz abid
v_mfma_f32_32x32x4_2b_f16       vdst:8c77d4, src0:9ad749, src1:9ad749, src2:a90bd6 op_sel op_sel_hi neg_lo neg_hi clamp blgp cbsz abid
```

## vdst:[d6f4bd](https://llvm.org/docs/AMDGPU/gfx950_vdst_d6f4bd.html), src0:[ca334d](https://llvm.org/docs/AMDGPU/gfx950_src0_ca334d.html), src1:[ca334d](https://llvm.org/docs/AMDGPU/gfx950_src1_ca334d.html), src2:[14f1c8](https://llvm.org/docs/AMDGPU/gfx950_src2_14f1c8.html) [op_sel](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-op-sel), [op_sel_hi](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-op-sel-hi), [neg_lo](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-neg-lo), [neg_hi](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-neg-hi), [clamp](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-clamp), [blgp](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-blgp), [cbsz](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-cbsz), [abid](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-abid) (1 Instructions)
* vdst: `Size: 16 dwords:       v, a`
* src0: `UNKOWN`
* src1: `UNKOWN`
* src2: `UNKOWN`
```
v_mfma_f32_32x32x64_f8f6f4      vdst:d6f4bd, src0:ca334d, src1:ca334d, src2:14f1c8 op_sel op_sel_hi neg_lo neg_hi clamp blgp cbsz abid
```

## vdst:[c8d317](https://llvm.org/docs/AMDGPU/gfx950_vdst_c8d317.html), src0:[9ad749](https://llvm.org/docs/AMDGPU/gfx950_src0_9ad749.html), src1:[9ad749](https://llvm.org/docs/AMDGPU/gfx950_src1_9ad749.html), src2:[f36021](https://llvm.org/docs/AMDGPU/gfx950_src2_f36021.html) [op_sel](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-op-sel), [op_sel_hi](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-op-sel-hi), [neg_lo](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-neg-lo), [neg_hi](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-neg-hi), [clamp](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-clamp), [blgp](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-blgp), [cbsz](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-cbsz), [abid](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-abid) (1 Instructions)
* vdst: `Size: 8 dwords:        v, a`
* src0: `UNKOWN`
* src1: `UNKOWN`
* src2: `UNKOWN`
```
v_mfma_f64_16x16x4_f64  vdst:c8d317, src0:9ad749, src1:9ad749, src2:f36021 op_sel op_sel_hi neg_lo neg_hi clamp blgp cbsz abid
```

## vdst:[0f48d1](https://llvm.org/docs/AMDGPU/gfx950_vdst_0f48d1.html), src0:[9ad749](https://llvm.org/docs/AMDGPU/gfx950_src0_9ad749.html), src1:[9ad749](https://llvm.org/docs/AMDGPU/gfx950_src1_9ad749.html), src2:[1ff383](https://llvm.org/docs/AMDGPU/gfx950_src2_1ff383.html) [op_sel](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-op-sel), [op_sel_hi](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-op-sel-hi), [neg_lo](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-neg-lo), [neg_hi](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-neg-hi), [clamp](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-clamp), [blgp](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-blgp), [cbsz](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-cbsz), [abid](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-abid) (1 Instructions)
* vdst: `Size: 2 dwords:        v, a`
* src0: `UNKOWN`
* src1: `UNKOWN`
* src2: `UNKOWN`
```
v_mfma_f64_4x4x4_4b_f64 vdst:0f48d1, src0:9ad749, src1:9ad749, src2:1ff383 op_sel op_sel_hi neg_lo neg_hi clamp blgp cbsz abid
```

## vdst:[bdb32f](https://llvm.org/docs/AMDGPU/gfx950_vdst_bdb32f.html), src0:[e30a18](https://llvm.org/docs/AMDGPU/gfx950_src0_e30a18.html), src1:[e30a18](https://llvm.org/docs/AMDGPU/gfx950_src1_e30a18.html), src2:[e30a18](https://llvm.org/docs/AMDGPU/gfx950_src2_e30a18.html) [op_sel](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-op-sel), [op_sel_hi](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-op-sel-hi), [neg_lo](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-neg-lo), [neg_hi](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-neg-hi), [clamp](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-clamp), [blgp](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-blgp), [cbsz](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-cbsz), [abid](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-abid) (1 Instructions)
* vdst: `Size: 2 dwords:        v`
* src0: `UNKOWN`
* src1: `UNKOWN`
* src2: `UNKOWN`
```
v_pk_fma_f32    vdst:bdb32f, src0:e30a18, src1:e30a18, src2:e30a18 op_sel op_sel_hi neg_lo neg_hi clamp blgp cbsz abid
```

## vdst:[180bef](https://llvm.org/docs/AMDGPU/gfx950_vdst_180bef.html), src0:[848ff7](https://llvm.org/docs/AMDGPU/gfx950_src0_848ff7.html), src1:[ca334d](https://llvm.org/docs/AMDGPU/gfx950_src1_ca334d.html), src2:[6802ce](https://llvm.org/docs/AMDGPU/gfx950_src2_6802ce.html) [op_sel](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-op-sel), [op_sel_hi](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-op-sel-hi), [neg_lo](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-neg-lo), [neg_hi](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-neg-hi), [clamp](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-clamp), [blgp](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-blgp), [cbsz](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-cbsz), [abid](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-abid) (7 Instructions)
* vdst: `Size: 4 dwords:        v, a`
* src0: `UNKOWN`
* src1: `UNKOWN`
* src2: `UNKOWN`
```
v_smfmac_f32_16x16x128_bf8_bf8  vdst:180bef, src0:848ff7, src1:ca334d, src2:6802ce op_sel op_sel_hi neg_lo neg_hi clamp blgp cbsz abid
v_smfmac_f32_16x16x128_bf8_fp8  vdst:180bef, src0:848ff7, src1:ca334d, src2:6802ce op_sel op_sel_hi neg_lo neg_hi clamp blgp cbsz abid
v_smfmac_f32_16x16x128_fp8_bf8  vdst:180bef, src0:848ff7, src1:ca334d, src2:6802ce op_sel op_sel_hi neg_lo neg_hi clamp blgp cbsz abid
v_smfmac_f32_16x16x128_fp8_fp8  vdst:180bef, src0:848ff7, src1:ca334d, src2:6802ce op_sel op_sel_hi neg_lo neg_hi clamp blgp cbsz abid
v_smfmac_f32_16x16x64_bf16      vdst:180bef, src0:848ff7, src1:ca334d, src2:6802ce op_sel op_sel_hi neg_lo neg_hi clamp blgp cbsz abid
v_smfmac_f32_16x16x64_f16       vdst:180bef, src0:848ff7, src1:ca334d, src2:6802ce op_sel op_sel_hi neg_lo neg_hi clamp blgp cbsz abid
v_smfmac_i32_16x16x128_i8       vdst:180bef, src0:848ff7, src1:ca334d, src2:6802ce op_sel op_sel_hi neg_lo neg_hi clamp blgp cbsz abid
```

## vdst:[180bef](https://llvm.org/docs/AMDGPU/gfx950_vdst_180bef.html), src0:[9ad749](https://llvm.org/docs/AMDGPU/gfx950_src0_9ad749.html), src1:[848ff7](https://llvm.org/docs/AMDGPU/gfx950_src1_848ff7.html), src2:[6802ce](https://llvm.org/docs/AMDGPU/gfx950_src2_6802ce.html) [op_sel](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-op-sel), [op_sel_hi](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-op-sel-hi), [neg_lo](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-neg-lo), [neg_hi](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-neg-hi), [clamp](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-clamp), [blgp](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-blgp), [cbsz](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-cbsz), [abid](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-abid) (7 Instructions)
* vdst: `Size: 4 dwords:        v, a`
* src0: `UNKOWN`
* src1: `UNKOWN`
* src2: `UNKOWN`
```
v_smfmac_f32_16x16x32_bf16      vdst:180bef, src0:9ad749, src1:848ff7, src2:6802ce op_sel op_sel_hi neg_lo neg_hi clamp blgp cbsz abid
v_smfmac_f32_16x16x32_f16       vdst:180bef, src0:9ad749, src1:848ff7, src2:6802ce op_sel op_sel_hi neg_lo neg_hi clamp blgp cbsz abid
v_smfmac_f32_16x16x64_bf8_bf8   vdst:180bef, src0:9ad749, src1:848ff7, src2:6802ce op_sel op_sel_hi neg_lo neg_hi clamp blgp cbsz abid
v_smfmac_f32_16x16x64_bf8_fp8   vdst:180bef, src0:9ad749, src1:848ff7, src2:6802ce op_sel op_sel_hi neg_lo neg_hi clamp blgp cbsz abid
v_smfmac_f32_16x16x64_fp8_bf8   vdst:180bef, src0:9ad749, src1:848ff7, src2:6802ce op_sel op_sel_hi neg_lo neg_hi clamp blgp cbsz abid
v_smfmac_f32_16x16x64_fp8_fp8   vdst:180bef, src0:9ad749, src1:848ff7, src2:6802ce op_sel op_sel_hi neg_lo neg_hi clamp blgp cbsz abid
v_smfmac_i32_16x16x64_i8        vdst:180bef, src0:9ad749, src1:848ff7, src2:6802ce op_sel op_sel_hi neg_lo neg_hi clamp blgp cbsz abid
```

## vdst:[d6f4bd](https://llvm.org/docs/AMDGPU/gfx950_vdst_d6f4bd.html), src0:[9ad749](https://llvm.org/docs/AMDGPU/gfx950_src0_9ad749.html), src1:[848ff7](https://llvm.org/docs/AMDGPU/gfx950_src1_848ff7.html), src2:[6802ce](https://llvm.org/docs/AMDGPU/gfx950_src2_6802ce.html) [op_sel](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-op-sel), [op_sel_hi](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-op-sel-hi), [neg_lo](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-neg-lo), [neg_hi](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-neg-hi), [clamp](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-clamp), [blgp](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-blgp), [cbsz](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-cbsz), [abid](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-abid) (7 Instructions)
* vdst: `Size: 16 dwords:       v, a`
* src0: `UNKOWN`
* src1: `UNKOWN`
* src2: `UNKOWN`
```
v_smfmac_f32_32x32x16_bf16      vdst:d6f4bd, src0:9ad749, src1:848ff7, src2:6802ce op_sel op_sel_hi neg_lo neg_hi clamp blgp cbsz abid
v_smfmac_f32_32x32x16_f16       vdst:d6f4bd, src0:9ad749, src1:848ff7, src2:6802ce op_sel op_sel_hi neg_lo neg_hi clamp blgp cbsz abid
v_smfmac_f32_32x32x32_bf8_bf8   vdst:d6f4bd, src0:9ad749, src1:848ff7, src2:6802ce op_sel op_sel_hi neg_lo neg_hi clamp blgp cbsz abid
v_smfmac_f32_32x32x32_bf8_fp8   vdst:d6f4bd, src0:9ad749, src1:848ff7, src2:6802ce op_sel op_sel_hi neg_lo neg_hi clamp blgp cbsz abid
v_smfmac_f32_32x32x32_fp8_bf8   vdst:d6f4bd, src0:9ad749, src1:848ff7, src2:6802ce op_sel op_sel_hi neg_lo neg_hi clamp blgp cbsz abid
v_smfmac_f32_32x32x32_fp8_fp8   vdst:d6f4bd, src0:9ad749, src1:848ff7, src2:6802ce op_sel op_sel_hi neg_lo neg_hi clamp blgp cbsz abid
v_smfmac_i32_32x32x32_i8        vdst:d6f4bd, src0:9ad749, src1:848ff7, src2:6802ce op_sel op_sel_hi neg_lo neg_hi clamp blgp cbsz abid
```

## vdst:[d6f4bd](https://llvm.org/docs/AMDGPU/gfx950_vdst_d6f4bd.html), src0:[848ff7](https://llvm.org/docs/AMDGPU/gfx950_src0_848ff7.html), src1:[ca334d](https://llvm.org/docs/AMDGPU/gfx950_src1_ca334d.html), src2:[6802ce](https://llvm.org/docs/AMDGPU/gfx950_src2_6802ce.html) [op_sel](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-op-sel), [op_sel_hi](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-op-sel-hi), [neg_lo](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-neg-lo), [neg_hi](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-neg-hi), [clamp](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-clamp), [blgp](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-blgp), [cbsz](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-cbsz), [abid](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-abid) (7 Instructions)
* vdst: `Size: 16 dwords:       v, a`
* src0: `UNKOWN`
* src1: `UNKOWN`
* src2: `UNKOWN`
```
v_smfmac_f32_32x32x32_bf16      vdst:d6f4bd, src0:848ff7, src1:ca334d, src2:6802ce op_sel op_sel_hi neg_lo neg_hi clamp blgp cbsz abid
v_smfmac_f32_32x32x32_f16       vdst:d6f4bd, src0:848ff7, src1:ca334d, src2:6802ce op_sel op_sel_hi neg_lo neg_hi clamp blgp cbsz abid
v_smfmac_f32_32x32x64_bf8_bf8   vdst:d6f4bd, src0:848ff7, src1:ca334d, src2:6802ce op_sel op_sel_hi neg_lo neg_hi clamp blgp cbsz abid
v_smfmac_f32_32x32x64_bf8_fp8   vdst:d6f4bd, src0:848ff7, src1:ca334d, src2:6802ce op_sel op_sel_hi neg_lo neg_hi clamp blgp cbsz abid
v_smfmac_f32_32x32x64_fp8_bf8   vdst:d6f4bd, src0:848ff7, src1:ca334d, src2:6802ce op_sel op_sel_hi neg_lo neg_hi clamp blgp cbsz abid
v_smfmac_f32_32x32x64_fp8_fp8   vdst:d6f4bd, src0:848ff7, src1:ca334d, src2:6802ce op_sel op_sel_hi neg_lo neg_hi clamp blgp cbsz abid
v_smfmac_i32_32x32x64_i8        vdst:d6f4bd, src0:848ff7, src1:ca334d, src2:6802ce op_sel op_sel_hi neg_lo neg_hi clamp blgp cbsz abid
```
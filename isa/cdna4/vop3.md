<!-- Copyright Advanced Micro Devices, Inc. -->
<!-- SPDX-License-Identifier: MIT -->

# 17 Operand Types:
```
vdst:89680f: Size: 1 dword:     v
vdst:bdb32f: Size: 2 dwords:    v
vdst:69a144: Size: 4 dwords:    v
src0:1d4114: UNKOWN
src1:14b47a: UNKOWN
src2:14b47a: UNKOWN
src1:e30a18: UNKOWN
vdst:363335: UNKOWN
src1:d52854: UNKOWN
vdst:5f7812: UNKOWN
vdst:2eda77: UNKOWN
src2:e30a18: UNKOWN
sdst:1db612: UNKOWN
sdst:3bec61: UNKOWN
src2:e016a1: UNKOWN
vdst:59204c: UNKOWN
src1:43aa79: UNKOWN
```
# 17 Operand Groups:
## vdst:[bdb32f](https://llvm.org/docs/AMDGPU/gfx950_vdst_bdb32f.html), src0:[1d4114](https://llvm.org/docs/AMDGPU/gfx950_src0_1d4114.html), src1:[e30a18](https://llvm.org/docs/AMDGPU/gfx950_src1_e30a18.html)  (7 Instructions)
* vdst: `Size: 2 dwords:        v`
* src0: `UNKOWN`
* src1: `UNKOWN`
```
v_add_f64       vdst:bdb32f, src0:1d4114, src1:e30a18
v_ashrrev_i64   vdst:bdb32f, src0:1d4114, src1:e30a18
v_lshlrev_b64   vdst:bdb32f, src0:1d4114, src1:e30a18
v_lshrrev_b64   vdst:bdb32f, src0:1d4114, src1:e30a18
v_max_f64       vdst:bdb32f, src0:1d4114, src1:e30a18
v_min_f64       vdst:bdb32f, src0:1d4114, src1:e30a18
v_mul_f64       vdst:bdb32f, src0:1d4114, src1:e30a18
```

## vdst:[89680f](https://llvm.org/docs/AMDGPU/gfx950_vdst_89680f.html), src0:[1d4114](https://llvm.org/docs/AMDGPU/gfx950_src0_1d4114.html), src1:[14b47a](https://llvm.org/docs/AMDGPU/gfx950_src1_14b47a.html)  (46 Instructions)
* vdst: `Size: 1 dword: v`
* src0: `UNKOWN`
* src1: `UNKOWN`
```
v_add_i16       vdst:89680f, src0:1d4114, src1:14b47a
v_add_i32       vdst:89680f, src0:1d4114, src1:14b47a
v_bcnt_u32_b32  vdst:89680f, src0:1d4114, src1:14b47a
v_bfm_b32       vdst:89680f, src0:1d4114, src1:14b47a
v_cvt_pk_bf16_f32       vdst:89680f, src0:1d4114, src1:14b47a
v_cvt_pk_bf8_f32        vdst:89680f, src0:1d4114, src1:14b47a
v_cvt_pk_f16_f32        vdst:89680f, src0:1d4114, src1:14b47a
v_cvt_pk_fp8_f32        vdst:89680f, src0:1d4114, src1:14b47a
v_cvt_pk_i16_i32        vdst:89680f, src0:1d4114, src1:14b47a
v_cvt_pk_u16_u32        vdst:89680f, src0:1d4114, src1:14b47a
v_cvt_pkaccum_u8_f32    vdst:89680f, src0:1d4114, src1:14b47a
v_cvt_pknorm_i16_f16    vdst:89680f, src0:1d4114, src1:14b47a
v_cvt_pknorm_i16_f32    vdst:89680f, src0:1d4114, src1:14b47a
v_cvt_pknorm_u16_f16    vdst:89680f, src0:1d4114, src1:14b47a
v_cvt_pknorm_u16_f32    vdst:89680f, src0:1d4114, src1:14b47a
v_cvt_pkrtz_f16_f32     vdst:89680f, src0:1d4114, src1:14b47a
v_cvt_scalef32_f16_bf8  vdst:89680f, src0:1d4114, src1:14b47a
v_cvt_scalef32_f16_fp8  vdst:89680f, src0:1d4114, src1:14b47a
v_cvt_scalef32_f32_bf8  vdst:89680f, src0:1d4114, src1:14b47a
v_cvt_scalef32_f32_fp8  vdst:89680f, src0:1d4114, src1:14b47a
v_cvt_scalef32_pk_bf16_bf8      vdst:89680f, src0:1d4114, src1:14b47a
v_cvt_scalef32_pk_bf16_fp4      vdst:89680f, src0:1d4114, src1:14b47a
v_cvt_scalef32_pk_bf16_fp8      vdst:89680f, src0:1d4114, src1:14b47a
v_cvt_scalef32_pk_bf8_bf16      vdst:89680f, src0:1d4114, src1:14b47a
v_cvt_scalef32_pk_bf8_f16       vdst:89680f, src0:1d4114, src1:14b47a
v_cvt_scalef32_pk_f16_bf8       vdst:89680f, src0:1d4114, src1:14b47a
v_cvt_scalef32_pk_f16_fp4       vdst:89680f, src0:1d4114, src1:14b47a
v_cvt_scalef32_pk_f16_fp8       vdst:89680f, src0:1d4114, src1:14b47a
v_cvt_scalef32_pk_fp4_bf16      vdst:89680f, src0:1d4114, src1:14b47a
v_cvt_scalef32_pk_fp4_f16       vdst:89680f, src0:1d4114, src1:14b47a
v_cvt_scalef32_pk_fp8_bf16      vdst:89680f, src0:1d4114, src1:14b47a
v_cvt_scalef32_pk_fp8_f16       vdst:89680f, src0:1d4114, src1:14b47a
v_cvt_sr_bf16_f32       vdst:89680f, src0:1d4114, src1:14b47a
v_cvt_sr_bf8_f32        vdst:89680f, src0:1d4114, src1:14b47a
v_cvt_sr_f16_f32        vdst:89680f, src0:1d4114, src1:14b47a
v_cvt_sr_fp8_f32        vdst:89680f, src0:1d4114, src1:14b47a
v_ldexp_f32     vdst:89680f, src0:1d4114, src1:14b47a
v_mbcnt_hi_u32_b32      vdst:89680f, src0:1d4114, src1:14b47a
v_mbcnt_lo_u32_b32      vdst:89680f, src0:1d4114, src1:14b47a
v_mul_hi_i32    vdst:89680f, src0:1d4114, src1:14b47a
v_mul_hi_u32    vdst:89680f, src0:1d4114, src1:14b47a
v_mul_legacy_f32        vdst:89680f, src0:1d4114, src1:14b47a
v_mul_lo_u32    vdst:89680f, src0:1d4114, src1:14b47a
v_pack_b32_f16  vdst:89680f, src0:1d4114, src1:14b47a
v_sub_i16       vdst:89680f, src0:1d4114, src1:14b47a
v_sub_i32       vdst:89680f, src0:1d4114, src1:14b47a
```

## vdst:[5f7812](https://llvm.org/docs/AMDGPU/gfx950_vdst_5f7812.html), src0:[1d4114](https://llvm.org/docs/AMDGPU/gfx950_src0_1d4114.html), src1:[14b47a](https://llvm.org/docs/AMDGPU/gfx950_src1_14b47a.html)  (4 Instructions)
* vdst: `UNKOWN`
* src0: `UNKOWN`
* src1: `UNKOWN`
```
v_cvt_scalef32_pk32_bf16_bf6    vdst:5f7812, src0:1d4114, src1:14b47a
v_cvt_scalef32_pk32_bf16_fp6    vdst:5f7812, src0:1d4114, src1:14b47a
v_cvt_scalef32_pk32_f16_bf6     vdst:5f7812, src0:1d4114, src1:14b47a
v_cvt_scalef32_pk32_f16_fp6     vdst:5f7812, src0:1d4114, src1:14b47a
```

## vdst:[363335](https://llvm.org/docs/AMDGPU/gfx950_vdst_363335.html), src0:[1d4114](https://llvm.org/docs/AMDGPU/gfx950_src0_1d4114.html), src1:[14b47a](https://llvm.org/docs/AMDGPU/gfx950_src1_14b47a.html)  (4 Instructions)
* vdst: `UNKOWN`
* src0: `UNKOWN`
* src1: `UNKOWN`
```
v_cvt_scalef32_pk32_bf6_bf16    vdst:363335, src0:1d4114, src1:14b47a
v_cvt_scalef32_pk32_bf6_f16     vdst:363335, src0:1d4114, src1:14b47a
v_cvt_scalef32_pk32_fp6_bf16    vdst:363335, src0:1d4114, src1:14b47a
v_cvt_scalef32_pk32_fp6_f16     vdst:363335, src0:1d4114, src1:14b47a
```

## vdst:[2eda77](https://llvm.org/docs/AMDGPU/gfx950_vdst_2eda77.html), src0:[1d4114](https://llvm.org/docs/AMDGPU/gfx950_src0_1d4114.html), src1:[14b47a](https://llvm.org/docs/AMDGPU/gfx950_src1_14b47a.html)  (2 Instructions)
* vdst: `UNKOWN`
* src0: `UNKOWN`
* src1: `UNKOWN`
```
v_cvt_scalef32_pk32_f32_bf6     vdst:2eda77, src0:1d4114, src1:14b47a
v_cvt_scalef32_pk32_f32_fp6     vdst:2eda77, src0:1d4114, src1:14b47a
```

## vdst:[bdb32f](https://llvm.org/docs/AMDGPU/gfx950_vdst_bdb32f.html), src0:[1d4114](https://llvm.org/docs/AMDGPU/gfx950_src0_1d4114.html), src1:[14b47a](https://llvm.org/docs/AMDGPU/gfx950_src1_14b47a.html)  (5 Instructions)
* vdst: `Size: 2 dwords:        v`
* src0: `UNKOWN`
* src1: `UNKOWN`
```
v_cvt_scalef32_pk_f32_bf8       vdst:bdb32f, src0:1d4114, src1:14b47a
v_cvt_scalef32_pk_f32_fp4       vdst:bdb32f, src0:1d4114, src1:14b47a
v_cvt_scalef32_pk_f32_fp8       vdst:bdb32f, src0:1d4114, src1:14b47a
v_ldexp_f64     vdst:bdb32f, src0:1d4114, src1:14b47a
v_trig_preop_f64        vdst:bdb32f, src0:1d4114, src1:14b47a
```

## vdst:[59204c](https://llvm.org/docs/AMDGPU/gfx950_vdst_59204c.html), src0:[1d4114](https://llvm.org/docs/AMDGPU/gfx950_src0_1d4114.html), src1:[43aa79](https://llvm.org/docs/AMDGPU/gfx950_src1_43aa79.html)  (1 Instructions)
* vdst: `UNKOWN`
* src0: `UNKOWN`
* src1: `UNKOWN`
```
v_readlane_b32  vdst:59204c, src0:1d4114, src1:43aa79
```

## vdst:[89680f](https://llvm.org/docs/AMDGPU/gfx950_vdst_89680f.html), src0:[1d4114](https://llvm.org/docs/AMDGPU/gfx950_src0_1d4114.html), src1:[43aa79](https://llvm.org/docs/AMDGPU/gfx950_src1_43aa79.html)  (1 Instructions)
* vdst: `Size: 1 dword: v`
* src0: `UNKOWN`
* src1: `UNKOWN`
```
v_writelane_b32 vdst:89680f, src0:1d4114, src1:43aa79
```

## vdst:[89680f](https://llvm.org/docs/AMDGPU/gfx950_vdst_89680f.html), src0:[1d4114](https://llvm.org/docs/AMDGPU/gfx950_src0_1d4114.html), src1:[14b47a](https://llvm.org/docs/AMDGPU/gfx950_src1_14b47a.html), src2:[14b47a](https://llvm.org/docs/AMDGPU/gfx950_src2_14b47a.html)  (77 Instructions)
* vdst: `Size: 1 dword: v`
* src0: `UNKOWN`
* src1: `UNKOWN`
* src2: `UNKOWN`
```
v_add3_u32      vdst:89680f, src0:1d4114, src1:14b47a, src2:14b47a
v_add_lshl_u32  vdst:89680f, src0:1d4114, src1:14b47a, src2:14b47a
v_alignbit_b32  vdst:89680f, src0:1d4114, src1:14b47a, src2:14b47a
v_alignbyte_b32 vdst:89680f, src0:1d4114, src1:14b47a, src2:14b47a
v_and_or_b32    vdst:89680f, src0:1d4114, src1:14b47a, src2:14b47a
v_ashr_pk_i8_i32        vdst:89680f, src0:1d4114, src1:14b47a, src2:14b47a
v_ashr_pk_u8_i32        vdst:89680f, src0:1d4114, src1:14b47a, src2:14b47a
v_bfe_i32       vdst:89680f, src0:1d4114, src1:14b47a, src2:14b47a
v_bfe_u32       vdst:89680f, src0:1d4114, src1:14b47a, src2:14b47a
v_bfi_b32       vdst:89680f, src0:1d4114, src1:14b47a, src2:14b47a
v_bitop3_b16    vdst:89680f, src0:1d4114, src1:14b47a, src2:14b47a
v_bitop3_b32    vdst:89680f, src0:1d4114, src1:14b47a, src2:14b47a
v_cubeid_f32    vdst:89680f, src0:1d4114, src1:14b47a, src2:14b47a
v_cubema_f32    vdst:89680f, src0:1d4114, src1:14b47a, src2:14b47a
v_cubesc_f32    vdst:89680f, src0:1d4114, src1:14b47a, src2:14b47a
v_cubetc_f32    vdst:89680f, src0:1d4114, src1:14b47a, src2:14b47a
v_cvt_pk_u8_f32 vdst:89680f, src0:1d4114, src1:14b47a, src2:14b47a
v_cvt_scalef32_pk_bf8_f32       vdst:89680f, src0:1d4114, src1:14b47a, src2:14b47a
v_cvt_scalef32_pk_fp4_f32       vdst:89680f, src0:1d4114, src1:14b47a, src2:14b47a
v_cvt_scalef32_pk_fp8_f32       vdst:89680f, src0:1d4114, src1:14b47a, src2:14b47a
v_cvt_scalef32_sr_bf8_bf16      vdst:89680f, src0:1d4114, src1:14b47a, src2:14b47a
v_cvt_scalef32_sr_bf8_f16       vdst:89680f, src0:1d4114, src1:14b47a, src2:14b47a
v_cvt_scalef32_sr_bf8_f32       vdst:89680f, src0:1d4114, src1:14b47a, src2:14b47a
v_cvt_scalef32_sr_fp8_bf16      vdst:89680f, src0:1d4114, src1:14b47a, src2:14b47a
v_cvt_scalef32_sr_fp8_f16       vdst:89680f, src0:1d4114, src1:14b47a, src2:14b47a
v_cvt_scalef32_sr_fp8_f32       vdst:89680f, src0:1d4114, src1:14b47a, src2:14b47a
v_cvt_scalef32_sr_pk_fp4_bf16   vdst:89680f, src0:1d4114, src1:14b47a, src2:14b47a
v_cvt_scalef32_sr_pk_fp4_f16    vdst:89680f, src0:1d4114, src1:14b47a, src2:14b47a
v_cvt_scalef32_sr_pk_fp4_f32    vdst:89680f, src0:1d4114, src1:14b47a, src2:14b47a
v_div_fixup_f16 vdst:89680f, src0:1d4114, src1:14b47a, src2:14b47a
v_div_fixup_f32 vdst:89680f, src0:1d4114, src1:14b47a, src2:14b47a
v_div_fixup_legacy_f16  vdst:89680f, src0:1d4114, src1:14b47a, src2:14b47a
v_div_fmas_f32  vdst:89680f, src0:1d4114, src1:14b47a, src2:14b47a
v_fma_f16       vdst:89680f, src0:1d4114, src1:14b47a, src2:14b47a
v_fma_f32       vdst:89680f, src0:1d4114, src1:14b47a, src2:14b47a
v_fma_legacy_f16        vdst:89680f, src0:1d4114, src1:14b47a, src2:14b47a
v_lerp_u8       vdst:89680f, src0:1d4114, src1:14b47a, src2:14b47a
v_lshl_add_u32  vdst:89680f, src0:1d4114, src1:14b47a, src2:14b47a
v_lshl_or_b32   vdst:89680f, src0:1d4114, src1:14b47a, src2:14b47a
v_mad_f16       vdst:89680f, src0:1d4114, src1:14b47a, src2:14b47a
v_mad_i16       vdst:89680f, src0:1d4114, src1:14b47a, src2:14b47a
v_mad_i32_i16   vdst:89680f, src0:1d4114, src1:14b47a, src2:14b47a
v_mad_i32_i24   vdst:89680f, src0:1d4114, src1:14b47a, src2:14b47a
v_mad_legacy_f16        vdst:89680f, src0:1d4114, src1:14b47a, src2:14b47a
v_mad_legacy_i16        vdst:89680f, src0:1d4114, src1:14b47a, src2:14b47a
v_mad_legacy_u16        vdst:89680f, src0:1d4114, src1:14b47a, src2:14b47a
v_mad_u16       vdst:89680f, src0:1d4114, src1:14b47a, src2:14b47a
v_mad_u32_u16   vdst:89680f, src0:1d4114, src1:14b47a, src2:14b47a
v_mad_u32_u24   vdst:89680f, src0:1d4114, src1:14b47a, src2:14b47a
v_max3_f16      vdst:89680f, src0:1d4114, src1:14b47a, src2:14b47a
v_max3_f32      vdst:89680f, src0:1d4114, src1:14b47a, src2:14b47a
v_max3_i16      vdst:89680f, src0:1d4114, src1:14b47a, src2:14b47a
v_max3_i32      vdst:89680f, src0:1d4114, src1:14b47a, src2:14b47a
v_max3_u16      vdst:89680f, src0:1d4114, src1:14b47a, src2:14b47a
v_max3_u32      vdst:89680f, src0:1d4114, src1:14b47a, src2:14b47a
v_maximum3_f32  vdst:89680f, src0:1d4114, src1:14b47a, src2:14b47a
v_med3_f16      vdst:89680f, src0:1d4114, src1:14b47a, src2:14b47a
v_med3_f32      vdst:89680f, src0:1d4114, src1:14b47a, src2:14b47a
v_med3_i16      vdst:89680f, src0:1d4114, src1:14b47a, src2:14b47a
v_med3_i32      vdst:89680f, src0:1d4114, src1:14b47a, src2:14b47a
v_med3_u16      vdst:89680f, src0:1d4114, src1:14b47a, src2:14b47a
v_med3_u32      vdst:89680f, src0:1d4114, src1:14b47a, src2:14b47a
v_min3_f16      vdst:89680f, src0:1d4114, src1:14b47a, src2:14b47a
v_min3_f32      vdst:89680f, src0:1d4114, src1:14b47a, src2:14b47a
v_min3_i16      vdst:89680f, src0:1d4114, src1:14b47a, src2:14b47a
v_min3_i32      vdst:89680f, src0:1d4114, src1:14b47a, src2:14b47a
v_min3_u16      vdst:89680f, src0:1d4114, src1:14b47a, src2:14b47a
v_min3_u32      vdst:89680f, src0:1d4114, src1:14b47a, src2:14b47a
v_minimum3_f32  vdst:89680f, src0:1d4114, src1:14b47a, src2:14b47a
v_msad_u8       vdst:89680f, src0:1d4114, src1:14b47a, src2:14b47a
v_or3_b32       vdst:89680f, src0:1d4114, src1:14b47a, src2:14b47a
v_perm_b32      vdst:89680f, src0:1d4114, src1:14b47a, src2:14b47a
v_sad_hi_u8     vdst:89680f, src0:1d4114, src1:14b47a, src2:14b47a
v_sad_u16       vdst:89680f, src0:1d4114, src1:14b47a, src2:14b47a
v_sad_u32       vdst:89680f, src0:1d4114, src1:14b47a, src2:14b47a
v_sad_u8        vdst:89680f, src0:1d4114, src1:14b47a, src2:14b47a
v_xad_u32       vdst:89680f, src0:1d4114, src1:14b47a, src2:14b47a
```

## vdst:[363335](https://llvm.org/docs/AMDGPU/gfx950_vdst_363335.html), src0:[1d4114](https://llvm.org/docs/AMDGPU/gfx950_src0_1d4114.html), src1:[d52854](https://llvm.org/docs/AMDGPU/gfx950_src1_d52854.html), src2:[14b47a](https://llvm.org/docs/AMDGPU/gfx950_src2_14b47a.html)  (2 Instructions)
* vdst: `UNKOWN`
* src0: `UNKOWN`
* src1: `UNKOWN`
* src2: `UNKOWN`
```
v_cvt_scalef32_2xpk16_bf6_f32   vdst:363335, src0:1d4114, src1:d52854, src2:14b47a
v_cvt_scalef32_2xpk16_fp6_f32   vdst:363335, src0:1d4114, src1:d52854, src2:14b47a
```

## vdst:[363335](https://llvm.org/docs/AMDGPU/gfx950_vdst_363335.html), src0:[1d4114](https://llvm.org/docs/AMDGPU/gfx950_src0_1d4114.html), src1:[14b47a](https://llvm.org/docs/AMDGPU/gfx950_src1_14b47a.html), src2:[14b47a](https://llvm.org/docs/AMDGPU/gfx950_src2_14b47a.html)  (6 Instructions)
* vdst: `UNKOWN`
* src0: `UNKOWN`
* src1: `UNKOWN`
* src2: `UNKOWN`
```
v_cvt_scalef32_sr_pk32_bf6_bf16 vdst:363335, src0:1d4114, src1:14b47a, src2:14b47a
v_cvt_scalef32_sr_pk32_bf6_f16  vdst:363335, src0:1d4114, src1:14b47a, src2:14b47a
v_cvt_scalef32_sr_pk32_bf6_f32  vdst:363335, src0:1d4114, src1:14b47a, src2:14b47a
v_cvt_scalef32_sr_pk32_fp6_bf16 vdst:363335, src0:1d4114, src1:14b47a, src2:14b47a
v_cvt_scalef32_sr_pk32_fp6_f16  vdst:363335, src0:1d4114, src1:14b47a, src2:14b47a
v_cvt_scalef32_sr_pk32_fp6_f32  vdst:363335, src0:1d4114, src1:14b47a, src2:14b47a
```

## vdst:[bdb32f](https://llvm.org/docs/AMDGPU/gfx950_vdst_bdb32f.html), src0:[1d4114](https://llvm.org/docs/AMDGPU/gfx950_src0_1d4114.html), src1:[e30a18](https://llvm.org/docs/AMDGPU/gfx950_src1_e30a18.html), src2:[e30a18](https://llvm.org/docs/AMDGPU/gfx950_src2_e30a18.html)  (3 Instructions)
* vdst: `Size: 2 dwords:        v`
* src0: `UNKOWN`
* src1: `UNKOWN`
* src2: `UNKOWN`
```
v_div_fixup_f64 vdst:bdb32f, src0:1d4114, src1:e30a18, src2:e30a18
v_div_fmas_f64  vdst:bdb32f, src0:1d4114, src1:e30a18, src2:e30a18
v_fma_f64       vdst:bdb32f, src0:1d4114, src1:e30a18, src2:e30a18
```

## vdst:[bdb32f](https://llvm.org/docs/AMDGPU/gfx950_vdst_bdb32f.html), src0:[1d4114](https://llvm.org/docs/AMDGPU/gfx950_src0_1d4114.html), src1:[14b47a](https://llvm.org/docs/AMDGPU/gfx950_src1_14b47a.html), src2:[e30a18](https://llvm.org/docs/AMDGPU/gfx950_src2_e30a18.html)  (3 Instructions)
* vdst: `Size: 2 dwords:        v`
* src0: `UNKOWN`
* src1: `UNKOWN`
* src2: `UNKOWN`
```
v_lshl_add_u64  vdst:bdb32f, src0:1d4114, src1:14b47a, src2:e30a18
v_mqsad_pk_u16_u8       vdst:bdb32f, src0:1d4114, src1:14b47a, src2:e30a18
v_qsad_pk_u16_u8        vdst:bdb32f, src0:1d4114, src1:14b47a, src2:e30a18
```

## vdst:[69a144](https://llvm.org/docs/AMDGPU/gfx950_vdst_69a144.html), src0:[1d4114](https://llvm.org/docs/AMDGPU/gfx950_src0_1d4114.html), src1:[14b47a](https://llvm.org/docs/AMDGPU/gfx950_src1_14b47a.html), src2:[e016a1](https://llvm.org/docs/AMDGPU/gfx950_src2_e016a1.html)  (1 Instructions)
* vdst: `Size: 4 dwords:        v`
* src0: `UNKOWN`
* src1: `UNKOWN`
* src2: `UNKOWN`
```
v_mqsad_u32_u8  vdst:69a144, src0:1d4114, src1:14b47a, src2:e016a1
```

## vdst:[89680f](https://llvm.org/docs/AMDGPU/gfx950_vdst_89680f.html), sdst:[1db612](https://llvm.org/docs/AMDGPU/gfx950_sdst_1db612.html), src0:[1d4114](https://llvm.org/docs/AMDGPU/gfx950_src0_1d4114.html), src1:[14b47a](https://llvm.org/docs/AMDGPU/gfx950_src1_14b47a.html), src2:[14b47a](https://llvm.org/docs/AMDGPU/gfx950_src2_14b47a.html)  (1 Instructions)
* vdst: `Size: 1 dword: v`
* sdst: `UNKOWN`
* src0: `UNKOWN`
* src1: `UNKOWN`
* src2: `UNKOWN`
```
v_div_scale_f32 vdst:89680f, sdst:1db612, src0:1d4114, src1:14b47a, src2:14b47a
```

## vdst:[bdb32f](https://llvm.org/docs/AMDGPU/gfx950_vdst_bdb32f.html), sdst:[1db612](https://llvm.org/docs/AMDGPU/gfx950_sdst_1db612.html), src0:[1d4114](https://llvm.org/docs/AMDGPU/gfx950_src0_1d4114.html), src1:[e30a18](https://llvm.org/docs/AMDGPU/gfx950_src1_e30a18.html), src2:[e30a18](https://llvm.org/docs/AMDGPU/gfx950_src2_e30a18.html)  (1 Instructions)
* vdst: `Size: 2 dwords:        v`
* sdst: `UNKOWN`
* src0: `UNKOWN`
* src1: `UNKOWN`
* src2: `UNKOWN`
```
v_div_scale_f64 vdst:bdb32f, sdst:1db612, src0:1d4114, src1:e30a18, src2:e30a18
```

## vdst:[bdb32f](https://llvm.org/docs/AMDGPU/gfx950_vdst_bdb32f.html), sdst:[3bec61](https://llvm.org/docs/AMDGPU/gfx950_sdst_3bec61.html), src0:[1d4114](https://llvm.org/docs/AMDGPU/gfx950_src0_1d4114.html), src1:[14b47a](https://llvm.org/docs/AMDGPU/gfx950_src1_14b47a.html), src2:[e30a18](https://llvm.org/docs/AMDGPU/gfx950_src2_e30a18.html)  (2 Instructions)
* vdst: `Size: 2 dwords:        v`
* sdst: `UNKOWN`
* src0: `UNKOWN`
* src1: `UNKOWN`
* src2: `UNKOWN`
```
v_mad_i64_i32   vdst:bdb32f, sdst:3bec61, src0:1d4114, src1:14b47a, src2:e30a18
v_mad_u64_u32   vdst:bdb32f, sdst:3bec61, src0:1d4114, src1:14b47a, src2:e30a18
```
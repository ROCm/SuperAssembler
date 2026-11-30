<!-- Copyright Advanced Micro Devices, Inc. -->
<!-- SPDX-License-Identifier: MIT -->

# 9 Operand Types:
```
vdst:78dd0a: Size: 1 dword:     a
vdst:89680f: Size: 1 dword:     v
vdst:bdb32f: Size: 2 dwords:    v
src0:1027ca: UNKOWN
src0:06ee74: UNKOWN
src0:62f8c2: UNKOWN
src0:6802ce: UNKOWN
vdst:59204c: UNKOWN
src0:516946: UNKOWN
```
# 8 Operand Groups:
##  [src0_sel](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-src0-sel), [src1_sel](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-src1-sel), [dst_sel](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-dst-sel), [dst_unused](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-dst-unused), [bank_mask](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-bank-mask), [row_mask](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-row-mask), [bound_ctrl](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-bound-ctrl), [quad_perm](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-dpp-ctrl), [row_shr](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-dpp-ctrl), [row_shl](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-dpp-ctrl), [row_ror](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-dpp-ctrl), [row_bcast](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-dpp-ctrl) (2 Instructions)
```
v_clrexcp        src0_sel src1_sel dst_sel dst_unused bank_mask row_mask bound_ctrl quad_perm row_shr row_shl row_ror row_bcast
v_nop    src0_sel src1_sel dst_sel dst_unused bank_mask row_mask bound_ctrl quad_perm row_shr row_shl row_ror row_bcast
```

## vdst:[78dd0a](https://llvm.org/docs/AMDGPU/gfx950_vdst_78dd0a.html), src0:[1027ca](https://llvm.org/docs/AMDGPU/gfx950_src0_1027ca.html) [src0_sel](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-src0-sel), [src1_sel](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-src1-sel), [dst_sel](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-dst-sel), [dst_unused](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-dst-unused), [bank_mask](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-bank-mask), [row_mask](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-row-mask), [bound_ctrl](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-bound-ctrl), [quad_perm](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-dpp-ctrl), [row_shr](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-dpp-ctrl), [row_shl](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-dpp-ctrl), [row_ror](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-dpp-ctrl), [row_bcast](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-dpp-ctrl) (1 Instructions)
* vdst: `Size: 1 dword: a`
* src0: `UNKOWN`
```
v_accvgpr_mov_b32       vdst:78dd0a, src0:1027ca src0_sel src1_sel dst_sel dst_unused bank_mask row_mask bound_ctrl quad_perm row_shr row_shl row_ror row_bcast
```

## vdst:[89680f](https://llvm.org/docs/AMDGPU/gfx950_vdst_89680f.html), src0:[06ee74](https://llvm.org/docs/AMDGPU/gfx950_src0_06ee74.html) [src0_sel](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-src0-sel), [src1_sel](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-src1-sel), [dst_sel](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-dst-sel), [dst_unused](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-dst-unused), [bank_mask](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-bank-mask), [row_mask](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-row-mask), [bound_ctrl](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-bound-ctrl), [quad_perm](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-dpp-ctrl), [row_shr](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-dpp-ctrl), [row_shl](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-dpp-ctrl), [row_ror](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-dpp-ctrl), [row_bcast](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-dpp-ctrl) (62 Instructions)
* vdst: `Size: 1 dword: v`
* src0: `UNKOWN`
```
v_bfrev_b32     vdst:89680f, src0:06ee74 src0_sel src1_sel dst_sel dst_unused bank_mask row_mask bound_ctrl quad_perm row_shr row_shl row_ror row_bcast
v_ceil_f16      vdst:89680f, src0:06ee74 src0_sel src1_sel dst_sel dst_unused bank_mask row_mask bound_ctrl quad_perm row_shr row_shl row_ror row_bcast
v_ceil_f32      vdst:89680f, src0:06ee74 src0_sel src1_sel dst_sel dst_unused bank_mask row_mask bound_ctrl quad_perm row_shr row_shl row_ror row_bcast
v_cos_f16       vdst:89680f, src0:06ee74 src0_sel src1_sel dst_sel dst_unused bank_mask row_mask bound_ctrl quad_perm row_shr row_shl row_ror row_bcast
v_cos_f32       vdst:89680f, src0:06ee74 src0_sel src1_sel dst_sel dst_unused bank_mask row_mask bound_ctrl quad_perm row_shr row_shl row_ror row_bcast
v_cvt_f16_f32   vdst:89680f, src0:06ee74 src0_sel src1_sel dst_sel dst_unused bank_mask row_mask bound_ctrl quad_perm row_shr row_shl row_ror row_bcast
v_cvt_f16_i16   vdst:89680f, src0:06ee74 src0_sel src1_sel dst_sel dst_unused bank_mask row_mask bound_ctrl quad_perm row_shr row_shl row_ror row_bcast
v_cvt_f16_u16   vdst:89680f, src0:06ee74 src0_sel src1_sel dst_sel dst_unused bank_mask row_mask bound_ctrl quad_perm row_shr row_shl row_ror row_bcast
v_cvt_f32_bf16  vdst:89680f, src0:06ee74 src0_sel src1_sel dst_sel dst_unused bank_mask row_mask bound_ctrl quad_perm row_shr row_shl row_ror row_bcast
v_cvt_f32_bf8   vdst:89680f, src0:06ee74 src0_sel src1_sel dst_sel dst_unused bank_mask row_mask bound_ctrl quad_perm row_shr row_shl row_ror row_bcast
v_cvt_f32_f16   vdst:89680f, src0:06ee74 src0_sel src1_sel dst_sel dst_unused bank_mask row_mask bound_ctrl quad_perm row_shr row_shl row_ror row_bcast
v_cvt_f32_fp8   vdst:89680f, src0:06ee74 src0_sel src1_sel dst_sel dst_unused bank_mask row_mask bound_ctrl quad_perm row_shr row_shl row_ror row_bcast
v_cvt_f32_i32   vdst:89680f, src0:06ee74 src0_sel src1_sel dst_sel dst_unused bank_mask row_mask bound_ctrl quad_perm row_shr row_shl row_ror row_bcast
v_cvt_f32_u32   vdst:89680f, src0:06ee74 src0_sel src1_sel dst_sel dst_unused bank_mask row_mask bound_ctrl quad_perm row_shr row_shl row_ror row_bcast
v_cvt_f32_ubyte0        vdst:89680f, src0:06ee74 src0_sel src1_sel dst_sel dst_unused bank_mask row_mask bound_ctrl quad_perm row_shr row_shl row_ror row_bcast
v_cvt_f32_ubyte1        vdst:89680f, src0:06ee74 src0_sel src1_sel dst_sel dst_unused bank_mask row_mask bound_ctrl quad_perm row_shr row_shl row_ror row_bcast
v_cvt_f32_ubyte2        vdst:89680f, src0:06ee74 src0_sel src1_sel dst_sel dst_unused bank_mask row_mask bound_ctrl quad_perm row_shr row_shl row_ror row_bcast
v_cvt_f32_ubyte3        vdst:89680f, src0:06ee74 src0_sel src1_sel dst_sel dst_unused bank_mask row_mask bound_ctrl quad_perm row_shr row_shl row_ror row_bcast
v_cvt_flr_i32_f32       vdst:89680f, src0:06ee74 src0_sel src1_sel dst_sel dst_unused bank_mask row_mask bound_ctrl quad_perm row_shr row_shl row_ror row_bcast
v_cvt_i16_f16   vdst:89680f, src0:06ee74 src0_sel src1_sel dst_sel dst_unused bank_mask row_mask bound_ctrl quad_perm row_shr row_shl row_ror row_bcast
v_cvt_i32_f32   vdst:89680f, src0:06ee74 src0_sel src1_sel dst_sel dst_unused bank_mask row_mask bound_ctrl quad_perm row_shr row_shl row_ror row_bcast
v_cvt_norm_i16_f16      vdst:89680f, src0:06ee74 src0_sel src1_sel dst_sel dst_unused bank_mask row_mask bound_ctrl quad_perm row_shr row_shl row_ror row_bcast
v_cvt_norm_u16_f16      vdst:89680f, src0:06ee74 src0_sel src1_sel dst_sel dst_unused bank_mask row_mask bound_ctrl quad_perm row_shr row_shl row_ror row_bcast
v_cvt_off_f32_i4        vdst:89680f, src0:06ee74 src0_sel src1_sel dst_sel dst_unused bank_mask row_mask bound_ctrl quad_perm row_shr row_shl row_ror row_bcast
v_cvt_rpi_i32_f32       vdst:89680f, src0:06ee74 src0_sel src1_sel dst_sel dst_unused bank_mask row_mask bound_ctrl quad_perm row_shr row_shl row_ror row_bcast
v_cvt_u16_f16   vdst:89680f, src0:06ee74 src0_sel src1_sel dst_sel dst_unused bank_mask row_mask bound_ctrl quad_perm row_shr row_shl row_ror row_bcast
v_cvt_u32_f32   vdst:89680f, src0:06ee74 src0_sel src1_sel dst_sel dst_unused bank_mask row_mask bound_ctrl quad_perm row_shr row_shl row_ror row_bcast
v_exp_f16       vdst:89680f, src0:06ee74 src0_sel src1_sel dst_sel dst_unused bank_mask row_mask bound_ctrl quad_perm row_shr row_shl row_ror row_bcast
v_exp_f32       vdst:89680f, src0:06ee74 src0_sel src1_sel dst_sel dst_unused bank_mask row_mask bound_ctrl quad_perm row_shr row_shl row_ror row_bcast
v_exp_legacy_f32        vdst:89680f, src0:06ee74 src0_sel src1_sel dst_sel dst_unused bank_mask row_mask bound_ctrl quad_perm row_shr row_shl row_ror row_bcast
v_ffbh_i32      vdst:89680f, src0:06ee74 src0_sel src1_sel dst_sel dst_unused bank_mask row_mask bound_ctrl quad_perm row_shr row_shl row_ror row_bcast
v_ffbh_u32      vdst:89680f, src0:06ee74 src0_sel src1_sel dst_sel dst_unused bank_mask row_mask bound_ctrl quad_perm row_shr row_shl row_ror row_bcast
v_ffbl_b32      vdst:89680f, src0:06ee74 src0_sel src1_sel dst_sel dst_unused bank_mask row_mask bound_ctrl quad_perm row_shr row_shl row_ror row_bcast
v_floor_f16     vdst:89680f, src0:06ee74 src0_sel src1_sel dst_sel dst_unused bank_mask row_mask bound_ctrl quad_perm row_shr row_shl row_ror row_bcast
v_floor_f32     vdst:89680f, src0:06ee74 src0_sel src1_sel dst_sel dst_unused bank_mask row_mask bound_ctrl quad_perm row_shr row_shl row_ror row_bcast
v_fract_f16     vdst:89680f, src0:06ee74 src0_sel src1_sel dst_sel dst_unused bank_mask row_mask bound_ctrl quad_perm row_shr row_shl row_ror row_bcast
v_fract_f32     vdst:89680f, src0:06ee74 src0_sel src1_sel dst_sel dst_unused bank_mask row_mask bound_ctrl quad_perm row_shr row_shl row_ror row_bcast
v_frexp_exp_i16_f16     vdst:89680f, src0:06ee74 src0_sel src1_sel dst_sel dst_unused bank_mask row_mask bound_ctrl quad_perm row_shr row_shl row_ror row_bcast
v_frexp_exp_i32_f32     vdst:89680f, src0:06ee74 src0_sel src1_sel dst_sel dst_unused bank_mask row_mask bound_ctrl quad_perm row_shr row_shl row_ror row_bcast
v_frexp_mant_f16        vdst:89680f, src0:06ee74 src0_sel src1_sel dst_sel dst_unused bank_mask row_mask bound_ctrl quad_perm row_shr row_shl row_ror row_bcast
v_frexp_mant_f32        vdst:89680f, src0:06ee74 src0_sel src1_sel dst_sel dst_unused bank_mask row_mask bound_ctrl quad_perm row_shr row_shl row_ror row_bcast
v_log_f16       vdst:89680f, src0:06ee74 src0_sel src1_sel dst_sel dst_unused bank_mask row_mask bound_ctrl quad_perm row_shr row_shl row_ror row_bcast
v_log_f32       vdst:89680f, src0:06ee74 src0_sel src1_sel dst_sel dst_unused bank_mask row_mask bound_ctrl quad_perm row_shr row_shl row_ror row_bcast
v_log_legacy_f32        vdst:89680f, src0:06ee74 src0_sel src1_sel dst_sel dst_unused bank_mask row_mask bound_ctrl quad_perm row_shr row_shl row_ror row_bcast
v_mov_b32       vdst:89680f, src0:06ee74 src0_sel src1_sel dst_sel dst_unused bank_mask row_mask bound_ctrl quad_perm row_shr row_shl row_ror row_bcast
v_not_b32       vdst:89680f, src0:06ee74 src0_sel src1_sel dst_sel dst_unused bank_mask row_mask bound_ctrl quad_perm row_shr row_shl row_ror row_bcast
v_prng_b32      vdst:89680f, src0:06ee74 src0_sel src1_sel dst_sel dst_unused bank_mask row_mask bound_ctrl quad_perm row_shr row_shl row_ror row_bcast
v_rcp_f16       vdst:89680f, src0:06ee74 src0_sel src1_sel dst_sel dst_unused bank_mask row_mask bound_ctrl quad_perm row_shr row_shl row_ror row_bcast
v_rcp_f32       vdst:89680f, src0:06ee74 src0_sel src1_sel dst_sel dst_unused bank_mask row_mask bound_ctrl quad_perm row_shr row_shl row_ror row_bcast
v_rcp_iflag_f32 vdst:89680f, src0:06ee74 src0_sel src1_sel dst_sel dst_unused bank_mask row_mask bound_ctrl quad_perm row_shr row_shl row_ror row_bcast
v_rndne_f16     vdst:89680f, src0:06ee74 src0_sel src1_sel dst_sel dst_unused bank_mask row_mask bound_ctrl quad_perm row_shr row_shl row_ror row_bcast
v_rndne_f32     vdst:89680f, src0:06ee74 src0_sel src1_sel dst_sel dst_unused bank_mask row_mask bound_ctrl quad_perm row_shr row_shl row_ror row_bcast
v_rsq_f16       vdst:89680f, src0:06ee74 src0_sel src1_sel dst_sel dst_unused bank_mask row_mask bound_ctrl quad_perm row_shr row_shl row_ror row_bcast
v_rsq_f32       vdst:89680f, src0:06ee74 src0_sel src1_sel dst_sel dst_unused bank_mask row_mask bound_ctrl quad_perm row_shr row_shl row_ror row_bcast
v_sat_pk_u8_i16 vdst:89680f, src0:06ee74 src0_sel src1_sel dst_sel dst_unused bank_mask row_mask bound_ctrl quad_perm row_shr row_shl row_ror row_bcast
v_screen_partition_4se_b32      vdst:89680f, src0:06ee74 src0_sel src1_sel dst_sel dst_unused bank_mask row_mask bound_ctrl quad_perm row_shr row_shl row_ror row_bcast
v_sin_f16       vdst:89680f, src0:06ee74 src0_sel src1_sel dst_sel dst_unused bank_mask row_mask bound_ctrl quad_perm row_shr row_shl row_ror row_bcast
v_sin_f32       vdst:89680f, src0:06ee74 src0_sel src1_sel dst_sel dst_unused bank_mask row_mask bound_ctrl quad_perm row_shr row_shl row_ror row_bcast
v_sqrt_f16      vdst:89680f, src0:06ee74 src0_sel src1_sel dst_sel dst_unused bank_mask row_mask bound_ctrl quad_perm row_shr row_shl row_ror row_bcast
v_sqrt_f32      vdst:89680f, src0:06ee74 src0_sel src1_sel dst_sel dst_unused bank_mask row_mask bound_ctrl quad_perm row_shr row_shl row_ror row_bcast
v_trunc_f16     vdst:89680f, src0:06ee74 src0_sel src1_sel dst_sel dst_unused bank_mask row_mask bound_ctrl quad_perm row_shr row_shl row_ror row_bcast
v_trunc_f32     vdst:89680f, src0:06ee74 src0_sel src1_sel dst_sel dst_unused bank_mask row_mask bound_ctrl quad_perm row_shr row_shl row_ror row_bcast
```

## vdst:[bdb32f](https://llvm.org/docs/AMDGPU/gfx950_vdst_bdb32f.html), src0:[62f8c2](https://llvm.org/docs/AMDGPU/gfx950_src0_62f8c2.html) [src0_sel](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-src0-sel), [src1_sel](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-src1-sel), [dst_sel](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-dst-sel), [dst_unused](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-dst-unused), [bank_mask](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-bank-mask), [row_mask](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-row-mask), [bound_ctrl](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-bound-ctrl), [quad_perm](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-dpp-ctrl), [row_shr](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-dpp-ctrl), [row_shl](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-dpp-ctrl), [row_ror](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-dpp-ctrl), [row_bcast](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-dpp-ctrl) (10 Instructions)
* vdst: `Size: 2 dwords:        v`
* src0: `UNKOWN`
```
v_ceil_f64      vdst:bdb32f, src0:62f8c2 src0_sel src1_sel dst_sel dst_unused bank_mask row_mask bound_ctrl quad_perm row_shr row_shl row_ror row_bcast
v_floor_f64     vdst:bdb32f, src0:62f8c2 src0_sel src1_sel dst_sel dst_unused bank_mask row_mask bound_ctrl quad_perm row_shr row_shl row_ror row_bcast
v_fract_f64     vdst:bdb32f, src0:62f8c2 src0_sel src1_sel dst_sel dst_unused bank_mask row_mask bound_ctrl quad_perm row_shr row_shl row_ror row_bcast
v_frexp_mant_f64        vdst:bdb32f, src0:62f8c2 src0_sel src1_sel dst_sel dst_unused bank_mask row_mask bound_ctrl quad_perm row_shr row_shl row_ror row_bcast
v_mov_b64       vdst:bdb32f, src0:62f8c2 src0_sel src1_sel dst_sel dst_unused bank_mask row_mask bound_ctrl quad_perm row_shr row_shl row_ror row_bcast
v_rcp_f64       vdst:bdb32f, src0:62f8c2 src0_sel src1_sel dst_sel dst_unused bank_mask row_mask bound_ctrl quad_perm row_shr row_shl row_ror row_bcast
v_rndne_f64     vdst:bdb32f, src0:62f8c2 src0_sel src1_sel dst_sel dst_unused bank_mask row_mask bound_ctrl quad_perm row_shr row_shl row_ror row_bcast
v_rsq_f64       vdst:bdb32f, src0:62f8c2 src0_sel src1_sel dst_sel dst_unused bank_mask row_mask bound_ctrl quad_perm row_shr row_shl row_ror row_bcast
v_sqrt_f64      vdst:bdb32f, src0:62f8c2 src0_sel src1_sel dst_sel dst_unused bank_mask row_mask bound_ctrl quad_perm row_shr row_shl row_ror row_bcast
v_trunc_f64     vdst:bdb32f, src0:62f8c2 src0_sel src1_sel dst_sel dst_unused bank_mask row_mask bound_ctrl quad_perm row_shr row_shl row_ror row_bcast
```

## vdst:[89680f](https://llvm.org/docs/AMDGPU/gfx950_vdst_89680f.html), src0:[62f8c2](https://llvm.org/docs/AMDGPU/gfx950_src0_62f8c2.html) [src0_sel](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-src0-sel), [src1_sel](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-src1-sel), [dst_sel](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-dst-sel), [dst_unused](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-dst-unused), [bank_mask](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-bank-mask), [row_mask](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-row-mask), [bound_ctrl](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-bound-ctrl), [quad_perm](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-dpp-ctrl), [row_shr](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-dpp-ctrl), [row_shl](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-dpp-ctrl), [row_ror](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-dpp-ctrl), [row_bcast](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-dpp-ctrl) (4 Instructions)
* vdst: `Size: 1 dword: v`
* src0: `UNKOWN`
```
v_cvt_f32_f64   vdst:89680f, src0:62f8c2 src0_sel src1_sel dst_sel dst_unused bank_mask row_mask bound_ctrl quad_perm row_shr row_shl row_ror row_bcast
v_cvt_i32_f64   vdst:89680f, src0:62f8c2 src0_sel src1_sel dst_sel dst_unused bank_mask row_mask bound_ctrl quad_perm row_shr row_shl row_ror row_bcast
v_cvt_u32_f64   vdst:89680f, src0:62f8c2 src0_sel src1_sel dst_sel dst_unused bank_mask row_mask bound_ctrl quad_perm row_shr row_shl row_ror row_bcast
v_frexp_exp_i32_f64     vdst:89680f, src0:62f8c2 src0_sel src1_sel dst_sel dst_unused bank_mask row_mask bound_ctrl quad_perm row_shr row_shl row_ror row_bcast
```

## vdst:[bdb32f](https://llvm.org/docs/AMDGPU/gfx950_vdst_bdb32f.html), src0:[06ee74](https://llvm.org/docs/AMDGPU/gfx950_src0_06ee74.html) [src0_sel](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-src0-sel), [src1_sel](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-src1-sel), [dst_sel](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-dst-sel), [dst_unused](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-dst-unused), [bank_mask](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-bank-mask), [row_mask](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-row-mask), [bound_ctrl](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-bound-ctrl), [quad_perm](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-dpp-ctrl), [row_shr](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-dpp-ctrl), [row_shl](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-dpp-ctrl), [row_ror](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-dpp-ctrl), [row_bcast](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-dpp-ctrl) (5 Instructions)
* vdst: `Size: 2 dwords:        v`
* src0: `UNKOWN`
```
v_cvt_f64_f32   vdst:bdb32f, src0:06ee74 src0_sel src1_sel dst_sel dst_unused bank_mask row_mask bound_ctrl quad_perm row_shr row_shl row_ror row_bcast
v_cvt_f64_i32   vdst:bdb32f, src0:06ee74 src0_sel src1_sel dst_sel dst_unused bank_mask row_mask bound_ctrl quad_perm row_shr row_shl row_ror row_bcast
v_cvt_f64_u32   vdst:bdb32f, src0:06ee74 src0_sel src1_sel dst_sel dst_unused bank_mask row_mask bound_ctrl quad_perm row_shr row_shl row_ror row_bcast
v_cvt_pk_f32_bf8        vdst:bdb32f, src0:06ee74 src0_sel src1_sel dst_sel dst_unused bank_mask row_mask bound_ctrl quad_perm row_shr row_shl row_ror row_bcast
v_cvt_pk_f32_fp8        vdst:bdb32f, src0:06ee74 src0_sel src1_sel dst_sel dst_unused bank_mask row_mask bound_ctrl quad_perm row_shr row_shl row_ror row_bcast
```

## vdst:[89680f](https://llvm.org/docs/AMDGPU/gfx950_vdst_89680f.html), src0:[6802ce](https://llvm.org/docs/AMDGPU/gfx950_src0_6802ce.html) [src0_sel](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-src0-sel), [src1_sel](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-src1-sel), [dst_sel](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-dst-sel), [dst_unused](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-dst-unused), [bank_mask](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-bank-mask), [row_mask](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-row-mask), [bound_ctrl](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-bound-ctrl), [quad_perm](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-dpp-ctrl), [row_shr](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-dpp-ctrl), [row_shl](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-dpp-ctrl), [row_ror](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-dpp-ctrl), [row_bcast](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-dpp-ctrl) (3 Instructions)
* vdst: `Size: 1 dword: v`
* src0: `UNKOWN`
```
v_permlane16_swap_b32   vdst:89680f, src0:6802ce src0_sel src1_sel dst_sel dst_unused bank_mask row_mask bound_ctrl quad_perm row_shr row_shl row_ror row_bcast
v_permlane32_swap_b32   vdst:89680f, src0:6802ce src0_sel src1_sel dst_sel dst_unused bank_mask row_mask bound_ctrl quad_perm row_shr row_shl row_ror row_bcast
v_swap_b32      vdst:89680f, src0:6802ce src0_sel src1_sel dst_sel dst_unused bank_mask row_mask bound_ctrl quad_perm row_shr row_shl row_ror row_bcast
```

## vdst:[59204c](https://llvm.org/docs/AMDGPU/gfx950_vdst_59204c.html), src0:[516946](https://llvm.org/docs/AMDGPU/gfx950_src0_516946.html) [src0_sel](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-src0-sel), [src1_sel](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-src1-sel), [dst_sel](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-dst-sel), [dst_unused](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-dst-unused), [bank_mask](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-bank-mask), [row_mask](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-row-mask), [bound_ctrl](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-bound-ctrl), [quad_perm](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-dpp-ctrl), [row_shr](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-dpp-ctrl), [row_shl](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-dpp-ctrl), [row_ror](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-dpp-ctrl), [row_bcast](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-dpp-ctrl) (1 Instructions)
* vdst: `UNKOWN`
* src0: `UNKOWN`
```
v_readfirstlane_b32     vdst:59204c, src0:516946 src0_sel src1_sel dst_sel dst_unused bank_mask row_mask bound_ctrl quad_perm row_shr row_shl row_ror row_bcast
```
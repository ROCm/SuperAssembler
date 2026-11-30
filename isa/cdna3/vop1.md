<!-- Copyright Advanced Micro Devices, Inc. -->
<!-- SPDX-License-Identifier: MIT -->

# 12 Operand Types:
```
vdst:78dd0a: Size: 1 dword:     a
vsrc:1027ca: Size: 1 dword:     a
sdst:59204c: Size: 1 dword:     s, flat_scratch, xnack_mask, ttmp
vdst:89680f: Size: 1 dword:     v
vsrc:6802ce: Size: 1 dword:     v
src:d578c4: Size: 1 dword:      v, s, flat_scratch, xnack_mask, vcc, ttmp, m0, exec, vccz, execz, scc, constant
src:e1561c: Size: 1 dword:      v, s, flat_scratch, xnack_mask, vcc, ttmp, m0, exec, vccz, execz, scc, constant, literal
src:d95796: Size: 1 dword:      v, s, flat_scratch, xnack_mask, vcc, ttmp, m0, exec, vccz, execz, scc, iconst, ival
src:4de5c6: Size: 1 dword:      v, s, flat_scratch, xnack_mask, vcc, ttmp, m0, exec, vccz, execz, scc, iconst, ival, literal
vdst:bdb32f: Size: 2 dwords:    v
vsrc:fd235e: Size: 2 dwords:    v
src:56ed80: Size: 2 dwords:     v, s, flat_scratch, xnack_mask, vcc, ttmp, exec, vccz, execz, scc, constant, literal
```
# 31 Operand Groups:
##   (2 Instructions)
```
v_clrexcp        
v_nop    
```

## vdst:[78dd0a](https://llvm.org/docs/AMDGPU/gfx940_vdst_78dd0a.html), vsrc:[1027ca](https://llvm.org/docs/AMDGPU/gfx940_vsrc_1027ca.html)  (1 Instructions)
* vdst: `Size: 1 dword: a`
* vsrc: `Size: 1 dword: a`
```
v_accvgpr_mov_b32       vdst:78dd0a, vsrc:1027ca
```

## vdst:[89680f](https://llvm.org/docs/AMDGPU/gfx940_vdst_89680f.html), src:[e1561c](https://llvm.org/docs/AMDGPU/gfx940_src_e1561c.html)  (55 Instructions)
* vdst: `Size: 1 dword: v`
* src: `Size: 1 dword:  v, s, flat_scratch, xnack_mask, vcc, ttmp, m0, exec, vccz, execz, scc, constant, literal`
```
v_bfrev_b32     vdst:89680f, src:e1561c
v_ceil_f16      vdst:89680f, src:e1561c
v_ceil_f32      vdst:89680f, src:e1561c
v_cos_f16       vdst:89680f, src:e1561c
v_cos_f32       vdst:89680f, src:e1561c
v_cvt_f16_f32   vdst:89680f, src:e1561c
v_cvt_f32_f16   vdst:89680f, src:e1561c
v_cvt_f32_i32   vdst:89680f, src:e1561c
v_cvt_f32_u32   vdst:89680f, src:e1561c
v_cvt_f32_ubyte0        vdst:89680f, src:e1561c
v_cvt_f32_ubyte1        vdst:89680f, src:e1561c
v_cvt_f32_ubyte2        vdst:89680f, src:e1561c
v_cvt_f32_ubyte3        vdst:89680f, src:e1561c
v_cvt_flr_i32_f32       vdst:89680f, src:e1561c
v_cvt_i16_f16   vdst:89680f, src:e1561c
v_cvt_i32_f32   vdst:89680f, src:e1561c
v_cvt_norm_i16_f16      vdst:89680f, src:e1561c
v_cvt_norm_u16_f16      vdst:89680f, src:e1561c
v_cvt_off_f32_i4        vdst:89680f, src:e1561c
v_cvt_rpi_i32_f32       vdst:89680f, src:e1561c
v_cvt_u16_f16   vdst:89680f, src:e1561c
v_cvt_u32_f32   vdst:89680f, src:e1561c
v_exp_f16       vdst:89680f, src:e1561c
v_exp_f32       vdst:89680f, src:e1561c
v_exp_legacy_f32        vdst:89680f, src:e1561c
v_ffbh_i32      vdst:89680f, src:e1561c
v_ffbh_u32      vdst:89680f, src:e1561c
v_ffbl_b32      vdst:89680f, src:e1561c
v_floor_f16     vdst:89680f, src:e1561c
v_floor_f32     vdst:89680f, src:e1561c
v_fract_f16     vdst:89680f, src:e1561c
v_fract_f32     vdst:89680f, src:e1561c
v_frexp_exp_i16_f16     vdst:89680f, src:e1561c
v_frexp_exp_i32_f32     vdst:89680f, src:e1561c
v_frexp_mant_f16        vdst:89680f, src:e1561c
v_frexp_mant_f32        vdst:89680f, src:e1561c
v_log_f16       vdst:89680f, src:e1561c
v_log_f32       vdst:89680f, src:e1561c
v_log_legacy_f32        vdst:89680f, src:e1561c
v_mov_b32       vdst:89680f, src:e1561c
v_not_b32       vdst:89680f, src:e1561c
v_rcp_f16       vdst:89680f, src:e1561c
v_rcp_f32       vdst:89680f, src:e1561c
v_rcp_iflag_f32 vdst:89680f, src:e1561c
v_rndne_f16     vdst:89680f, src:e1561c
v_rndne_f32     vdst:89680f, src:e1561c
v_rsq_f16       vdst:89680f, src:e1561c
v_rsq_f32       vdst:89680f, src:e1561c
v_screen_partition_4se_b32      vdst:89680f, src:e1561c
v_sin_f16       vdst:89680f, src:e1561c
v_sin_f32       vdst:89680f, src:e1561c
v_sqrt_f16      vdst:89680f, src:e1561c
v_sqrt_f32      vdst:89680f, src:e1561c
v_trunc_f16     vdst:89680f, src:e1561c
v_trunc_f32     vdst:89680f, src:e1561c
```

## vdst:[89680f](https://llvm.org/docs/AMDGPU/gfx940_vdst_89680f.html), vsrc:[6802ce](https://llvm.org/docs/AMDGPU/gfx940_vsrc_6802ce.html) [dpp32_ctrl](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-dpp32-ctrl), [row_mask](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-row-mask), [bank_mask](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-bank-mask), [bound_ctrl](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-bound-ctrl) (57 Instructions)    
* vdst: `Size: 1 dword: v`
* vsrc: `Size: 1 dword: v`
```
v_bfrev_b32_dpp vdst:89680f, vsrc:6802ce dpp32_ctrl row_mask bank_mask bound_ctrl
v_ceil_f16_dpp  vdst:89680f, vsrc:6802ce dpp32_ctrl row_mask bank_mask bound_ctrl
v_ceil_f32_dpp  vdst:89680f, vsrc:6802ce dpp32_ctrl row_mask bank_mask bound_ctrl
v_cos_f16_dpp   vdst:89680f, vsrc:6802ce dpp32_ctrl row_mask bank_mask bound_ctrl
v_cos_f32_dpp   vdst:89680f, vsrc:6802ce dpp32_ctrl row_mask bank_mask bound_ctrl
v_cvt_f16_f32_dpp       vdst:89680f, vsrc:6802ce dpp32_ctrl row_mask bank_mask bound_ctrl
v_cvt_f16_i16_dpp       vdst:89680f, vsrc:6802ce dpp32_ctrl row_mask bank_mask bound_ctrl
v_cvt_f16_u16_dpp       vdst:89680f, vsrc:6802ce dpp32_ctrl row_mask bank_mask bound_ctrl
v_cvt_f32_f16_dpp       vdst:89680f, vsrc:6802ce dpp32_ctrl row_mask bank_mask bound_ctrl
v_cvt_f32_i32_dpp       vdst:89680f, vsrc:6802ce dpp32_ctrl row_mask bank_mask bound_ctrl
v_cvt_f32_u32_dpp       vdst:89680f, vsrc:6802ce dpp32_ctrl row_mask bank_mask bound_ctrl
v_cvt_f32_ubyte0_dpp    vdst:89680f, vsrc:6802ce dpp32_ctrl row_mask bank_mask bound_ctrl
v_cvt_f32_ubyte1_dpp    vdst:89680f, vsrc:6802ce dpp32_ctrl row_mask bank_mask bound_ctrl
v_cvt_f32_ubyte2_dpp    vdst:89680f, vsrc:6802ce dpp32_ctrl row_mask bank_mask bound_ctrl
v_cvt_f32_ubyte3_dpp    vdst:89680f, vsrc:6802ce dpp32_ctrl row_mask bank_mask bound_ctrl
v_cvt_flr_i32_f32_dpp   vdst:89680f, vsrc:6802ce dpp32_ctrl row_mask bank_mask bound_ctrl
v_cvt_i16_f16_dpp       vdst:89680f, vsrc:6802ce dpp32_ctrl row_mask bank_mask bound_ctrl
v_cvt_i32_f32_dpp       vdst:89680f, vsrc:6802ce dpp32_ctrl row_mask bank_mask bound_ctrl
v_cvt_norm_i16_f16_dpp  vdst:89680f, vsrc:6802ce dpp32_ctrl row_mask bank_mask bound_ctrl
v_cvt_norm_u16_f16_dpp  vdst:89680f, vsrc:6802ce dpp32_ctrl row_mask bank_mask bound_ctrl
v_cvt_off_f32_i4_dpp    vdst:89680f, vsrc:6802ce dpp32_ctrl row_mask bank_mask bound_ctrl
v_cvt_rpi_i32_f32_dpp   vdst:89680f, vsrc:6802ce dpp32_ctrl row_mask bank_mask bound_ctrl
v_cvt_u16_f16_dpp       vdst:89680f, vsrc:6802ce dpp32_ctrl row_mask bank_mask bound_ctrl
v_cvt_u32_f32_dpp       vdst:89680f, vsrc:6802ce dpp32_ctrl row_mask bank_mask bound_ctrl
v_exp_f16_dpp   vdst:89680f, vsrc:6802ce dpp32_ctrl row_mask bank_mask bound_ctrl
v_exp_f32_dpp   vdst:89680f, vsrc:6802ce dpp32_ctrl row_mask bank_mask bound_ctrl
v_exp_legacy_f32_dpp    vdst:89680f, vsrc:6802ce dpp32_ctrl row_mask bank_mask bound_ctrl
v_ffbh_i32_dpp  vdst:89680f, vsrc:6802ce dpp32_ctrl row_mask bank_mask bound_ctrl
v_ffbh_u32_dpp  vdst:89680f, vsrc:6802ce dpp32_ctrl row_mask bank_mask bound_ctrl
v_ffbl_b32_dpp  vdst:89680f, vsrc:6802ce dpp32_ctrl row_mask bank_mask bound_ctrl
v_floor_f16_dpp vdst:89680f, vsrc:6802ce dpp32_ctrl row_mask bank_mask bound_ctrl
v_floor_f32_dpp vdst:89680f, vsrc:6802ce dpp32_ctrl row_mask bank_mask bound_ctrl
v_fract_f16_dpp vdst:89680f, vsrc:6802ce dpp32_ctrl row_mask bank_mask bound_ctrl
v_fract_f32_dpp vdst:89680f, vsrc:6802ce dpp32_ctrl row_mask bank_mask bound_ctrl
v_frexp_exp_i16_f16_dpp vdst:89680f, vsrc:6802ce dpp32_ctrl row_mask bank_mask bound_ctrl
v_frexp_exp_i32_f32_dpp vdst:89680f, vsrc:6802ce dpp32_ctrl row_mask bank_mask bound_ctrl
v_frexp_mant_f16_dpp    vdst:89680f, vsrc:6802ce dpp32_ctrl row_mask bank_mask bound_ctrl
v_frexp_mant_f32_dpp    vdst:89680f, vsrc:6802ce dpp32_ctrl row_mask bank_mask bound_ctrl
v_log_f16_dpp   vdst:89680f, vsrc:6802ce dpp32_ctrl row_mask bank_mask bound_ctrl
v_log_f32_dpp   vdst:89680f, vsrc:6802ce dpp32_ctrl row_mask bank_mask bound_ctrl
v_log_legacy_f32_dpp    vdst:89680f, vsrc:6802ce dpp32_ctrl row_mask bank_mask bound_ctrl
v_mov_b32_dpp   vdst:89680f, vsrc:6802ce dpp32_ctrl row_mask bank_mask bound_ctrl
v_not_b32_dpp   vdst:89680f, vsrc:6802ce dpp32_ctrl row_mask bank_mask bound_ctrl
v_rcp_f16_dpp   vdst:89680f, vsrc:6802ce dpp32_ctrl row_mask bank_mask bound_ctrl
v_rcp_f32_dpp   vdst:89680f, vsrc:6802ce dpp32_ctrl row_mask bank_mask bound_ctrl
v_rcp_iflag_f32_dpp     vdst:89680f, vsrc:6802ce dpp32_ctrl row_mask bank_mask bound_ctrl
v_rndne_f16_dpp vdst:89680f, vsrc:6802ce dpp32_ctrl row_mask bank_mask bound_ctrl
v_rndne_f32_dpp vdst:89680f, vsrc:6802ce dpp32_ctrl row_mask bank_mask bound_ctrl
v_rsq_f16_dpp   vdst:89680f, vsrc:6802ce dpp32_ctrl row_mask bank_mask bound_ctrl
v_rsq_f32_dpp   vdst:89680f, vsrc:6802ce dpp32_ctrl row_mask bank_mask bound_ctrl
v_screen_partition_4se_b32_dpp  vdst:89680f, vsrc:6802ce dpp32_ctrl row_mask bank_mask bound_ctrl
v_sin_f16_dpp   vdst:89680f, vsrc:6802ce dpp32_ctrl row_mask bank_mask bound_ctrl
v_sin_f32_dpp   vdst:89680f, vsrc:6802ce dpp32_ctrl row_mask bank_mask bound_ctrl
v_sqrt_f16_dpp  vdst:89680f, vsrc:6802ce dpp32_ctrl row_mask bank_mask bound_ctrl
v_sqrt_f32_dpp  vdst:89680f, vsrc:6802ce dpp32_ctrl row_mask bank_mask bound_ctrl
v_trunc_f16_dpp vdst:89680f, vsrc:6802ce dpp32_ctrl row_mask bank_mask bound_ctrl
v_trunc_f32_dpp vdst:89680f, vsrc:6802ce dpp32_ctrl row_mask bank_mask bound_ctrl
```

## vdst:[89680f](https://llvm.org/docs/AMDGPU/gfx940_vdst_89680f.html), src:[d578c4](https://llvm.org/docs/AMDGPU/gfx940_src_d578c4.html) [dst_sel](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-dst-sel), [dst_unused](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-dst-unused), [src0_sel](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-src0-sel) (11 Instructions)
* vdst: `Size: 1 dword: v`
* src: `Size: 1 dword:  v, s, flat_scratch, xnack_mask, vcc, ttmp, m0, exec, vccz, execz, scc, constant`
```
v_bfrev_b32_sdwa        vdst:89680f, src:d578c4 dst_sel dst_unused src0_sel
v_cvt_flr_i32_f32_sdwa  vdst:89680f, src:d578c4 dst_sel dst_unused src0_sel
v_cvt_rpi_i32_f32_sdwa  vdst:89680f, src:d578c4 dst_sel dst_unused src0_sel
v_ffbh_i32_sdwa vdst:89680f, src:d578c4 dst_sel dst_unused src0_sel
v_ffbh_u32_sdwa vdst:89680f, src:d578c4 dst_sel dst_unused src0_sel
v_ffbl_b32_sdwa vdst:89680f, src:d578c4 dst_sel dst_unused src0_sel
v_frexp_exp_i16_f16_sdwa        vdst:89680f, src:d578c4 dst_sel dst_unused src0_sel
v_frexp_exp_i32_f32_sdwa        vdst:89680f, src:d578c4 dst_sel dst_unused src0_sel
v_mov_b32_sdwa  vdst:89680f, src:d578c4 dst_sel dst_unused src0_sel
v_not_b32_sdwa  vdst:89680f, src:d578c4 dst_sel dst_unused src0_sel
v_screen_partition_4se_b32_sdwa vdst:89680f, src:d578c4 dst_sel dst_unused src0_sel
```

## vdst:[89680f](https://llvm.org/docs/AMDGPU/gfx940_vdst_89680f.html), src:[d578c4](https://llvm.org/docs/AMDGPU/gfx940_src_d578c4.html) [clamp](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-clamp), [omod](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-omod), [dst_sel](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-dst-sel), [dst_unused](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-dst-unused), [src0_sel](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-src0-sel) (38 Instructions)
* vdst: `Size: 1 dword: v`
* src: `Size: 1 dword:  v, s, flat_scratch, xnack_mask, vcc, ttmp, m0, exec, vccz, execz, scc, constant`
```
v_ceil_f16_sdwa vdst:89680f, src:d578c4 clamp omod dst_sel dst_unused src0_sel
v_ceil_f32_sdwa vdst:89680f, src:d578c4 clamp omod dst_sel dst_unused src0_sel
v_cos_f16_sdwa  vdst:89680f, src:d578c4 clamp omod dst_sel dst_unused src0_sel
v_cos_f32_sdwa  vdst:89680f, src:d578c4 clamp omod dst_sel dst_unused src0_sel
v_cvt_f16_f32_sdwa      vdst:89680f, src:d578c4 clamp omod dst_sel dst_unused src0_sel
v_cvt_f32_f16_sdwa      vdst:89680f, src:d578c4 clamp omod dst_sel dst_unused src0_sel
v_cvt_f32_i32_sdwa      vdst:89680f, src:d578c4 clamp omod dst_sel dst_unused src0_sel
v_cvt_f32_u32_sdwa      vdst:89680f, src:d578c4 clamp omod dst_sel dst_unused src0_sel
v_cvt_f32_ubyte0_sdwa   vdst:89680f, src:d578c4 clamp omod dst_sel dst_unused src0_sel
v_cvt_f32_ubyte1_sdwa   vdst:89680f, src:d578c4 clamp omod dst_sel dst_unused src0_sel
v_cvt_f32_ubyte2_sdwa   vdst:89680f, src:d578c4 clamp omod dst_sel dst_unused src0_sel
v_cvt_f32_ubyte3_sdwa   vdst:89680f, src:d578c4 clamp omod dst_sel dst_unused src0_sel
v_cvt_off_f32_i4_sdwa   vdst:89680f, src:d578c4 clamp omod dst_sel dst_unused src0_sel
v_exp_f16_sdwa  vdst:89680f, src:d578c4 clamp omod dst_sel dst_unused src0_sel
v_exp_f32_sdwa  vdst:89680f, src:d578c4 clamp omod dst_sel dst_unused src0_sel
v_exp_legacy_f32_sdwa   vdst:89680f, src:d578c4 clamp omod dst_sel dst_unused src0_sel
v_floor_f16_sdwa        vdst:89680f, src:d578c4 clamp omod dst_sel dst_unused src0_sel
v_floor_f32_sdwa        vdst:89680f, src:d578c4 clamp omod dst_sel dst_unused src0_sel
v_fract_f16_sdwa        vdst:89680f, src:d578c4 clamp omod dst_sel dst_unused src0_sel
v_fract_f32_sdwa        vdst:89680f, src:d578c4 clamp omod dst_sel dst_unused src0_sel
v_frexp_mant_f16_sdwa   vdst:89680f, src:d578c4 clamp omod dst_sel dst_unused src0_sel
v_frexp_mant_f32_sdwa   vdst:89680f, src:d578c4 clamp omod dst_sel dst_unused src0_sel
v_log_f16_sdwa  vdst:89680f, src:d578c4 clamp omod dst_sel dst_unused src0_sel
v_log_f32_sdwa  vdst:89680f, src:d578c4 clamp omod dst_sel dst_unused src0_sel
v_log_legacy_f32_sdwa   vdst:89680f, src:d578c4 clamp omod dst_sel dst_unused src0_sel
v_rcp_f16_sdwa  vdst:89680f, src:d578c4 clamp omod dst_sel dst_unused src0_sel
v_rcp_f32_sdwa  vdst:89680f, src:d578c4 clamp omod dst_sel dst_unused src0_sel
v_rcp_iflag_f32_sdwa    vdst:89680f, src:d578c4 clamp omod dst_sel dst_unused src0_sel
v_rndne_f16_sdwa        vdst:89680f, src:d578c4 clamp omod dst_sel dst_unused src0_sel
v_rndne_f32_sdwa        vdst:89680f, src:d578c4 clamp omod dst_sel dst_unused src0_sel
v_rsq_f16_sdwa  vdst:89680f, src:d578c4 clamp omod dst_sel dst_unused src0_sel
v_rsq_f32_sdwa  vdst:89680f, src:d578c4 clamp omod dst_sel dst_unused src0_sel
v_sin_f16_sdwa  vdst:89680f, src:d578c4 clamp omod dst_sel dst_unused src0_sel
v_sin_f32_sdwa  vdst:89680f, src:d578c4 clamp omod dst_sel dst_unused src0_sel
v_sqrt_f16_sdwa vdst:89680f, src:d578c4 clamp omod dst_sel dst_unused src0_sel
v_sqrt_f32_sdwa vdst:89680f, src:d578c4 clamp omod dst_sel dst_unused src0_sel
v_trunc_f16_sdwa        vdst:89680f, src:d578c4 clamp omod dst_sel dst_unused src0_sel
v_trunc_f32_sdwa        vdst:89680f, src:d578c4 clamp omod dst_sel dst_unused src0_sel
```

## vdst:[bdb32f](https://llvm.org/docs/AMDGPU/gfx940_vdst_bdb32f.html), src:[56ed80](https://llvm.org/docs/AMDGPU/gfx940_src_56ed80.html)  (10 Instructions)
* vdst: `Size: 2 dwords:        v`
* src: `Size: 2 dwords: v, s, flat_scratch, xnack_mask, vcc, ttmp, exec, vccz, execz, scc, constant, literal`
```
v_ceil_f64      vdst:bdb32f, src:56ed80
v_floor_f64     vdst:bdb32f, src:56ed80
v_fract_f64     vdst:bdb32f, src:56ed80
v_frexp_mant_f64        vdst:bdb32f, src:56ed80
v_mov_b64       vdst:bdb32f, src:56ed80
v_rcp_f64       vdst:bdb32f, src:56ed80
v_rndne_f64     vdst:bdb32f, src:56ed80
v_rsq_f64       vdst:bdb32f, src:56ed80
v_sqrt_f64      vdst:bdb32f, src:56ed80
v_trunc_f64     vdst:bdb32f, src:56ed80
```

## vdst:[bdb32f](https://llvm.org/docs/AMDGPU/gfx940_vdst_bdb32f.html), vsrc:[fd235e](https://llvm.org/docs/AMDGPU/gfx940_vsrc_fd235e.html) [dpp64_ctrl](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-dpp64-ctrl), [row_mask](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-row-mask), [bank_mask](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-bank-mask), [bound_ctrl](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-bound-ctrl) (6 Instructions)     
* vdst: `Size: 2 dwords:        v`
* vsrc: `Size: 2 dwords:        v`
```
v_ceil_f64_dpp  vdst:bdb32f, vsrc:fd235e dpp64_ctrl row_mask bank_mask bound_ctrl
v_floor_f64_dpp vdst:bdb32f, vsrc:fd235e dpp64_ctrl row_mask bank_mask bound_ctrl
v_fract_f64_dpp vdst:bdb32f, vsrc:fd235e dpp64_ctrl row_mask bank_mask bound_ctrl
v_frexp_mant_f64_dpp    vdst:bdb32f, vsrc:fd235e dpp64_ctrl row_mask bank_mask bound_ctrl
v_mov_b64_dpp   vdst:bdb32f, vsrc:fd235e dpp64_ctrl row_mask bank_mask bound_ctrl
v_trunc_f64_dpp vdst:bdb32f, vsrc:fd235e dpp64_ctrl row_mask bank_mask bound_ctrl
```

## vdst:[89680f](https://llvm.org/docs/AMDGPU/gfx940_vdst_89680f.html), src:[4de5c6](https://llvm.org/docs/AMDGPU/gfx940_src_4de5c6.html)  (2 Instructions)
* vdst: `Size: 1 dword: v`
* src: `Size: 1 dword:  v, s, flat_scratch, xnack_mask, vcc, ttmp, m0, exec, vccz, execz, scc, iconst, ival, literal`
```
v_cvt_f16_i16   vdst:89680f, src:4de5c6
v_cvt_f16_u16   vdst:89680f, src:4de5c6
```

## vdst:[89680f](https://llvm.org/docs/AMDGPU/gfx940_vdst_89680f.html), src:[d95796](https://llvm.org/docs/AMDGPU/gfx940_src_d95796.html) [clamp](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-clamp), [omod](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-omod), [dst_sel](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-dst-sel), [dst_unused](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-dst-unused), [src0_sel](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-src0-sel) (2 Instructions)
* vdst: `Size: 1 dword: v`
* src: `Size: 1 dword:  v, s, flat_scratch, xnack_mask, vcc, ttmp, m0, exec, vccz, execz, scc, iconst, ival`
```
v_cvt_f16_i16_sdwa      vdst:89680f, src:d95796 clamp omod dst_sel dst_unused src0_sel
v_cvt_f16_u16_sdwa      vdst:89680f, src:d95796 clamp omod dst_sel dst_unused src0_sel
```

## vdst:[89680f](https://llvm.org/docs/AMDGPU/gfx940_vdst_89680f.html), src:[e1561c:bf8x4](https://llvm.org/docs/AMDGPU/gfx940_src_e1561c.html)  (1 Instructions)
* vdst: `Size: 1 dword: v`
* src: `Size: 1 dword:  v, s, flat_scratch, xnack_mask, vcc, ttmp, m0, exec, vccz, execz, scc, constant, literal`
```
v_cvt_f32_bf8   vdst:89680f, src:e1561c:bf8x4
```

## vdst:[89680f](https://llvm.org/docs/AMDGPU/gfx940_vdst_89680f.html), vsrc:[6802ce:bf8x4](https://llvm.org/docs/AMDGPU/gfx940_vsrc_6802ce.html) [dpp32_ctrl](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-dpp32-ctrl), [row_mask](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-row-mask), [bank_mask](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-bank-mask), [bound_ctrl](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-bound-ctrl) (1 Instructions)
* vdst: `Size: 1 dword: v`
* vsrc: `Size: 1 dword: v`
```
v_cvt_f32_bf8_dpp       vdst:89680f, vsrc:6802ce:bf8x4 dpp32_ctrl row_mask bank_mask bound_ctrl
```

## vdst:[89680f](https://llvm.org/docs/AMDGPU/gfx940_vdst_89680f.html), src:[d578c4:bf8x4](https://llvm.org/docs/AMDGPU/gfx940_src_d578c4.html) [clamp](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-clamp), [omod](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-omod), [src0_sel](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-src0-sel) (1 Instructions)
* vdst: `Size: 1 dword: v`
* src: `Size: 1 dword:  v, s, flat_scratch, xnack_mask, vcc, ttmp, m0, exec, vccz, execz, scc, constant`
```
v_cvt_f32_bf8_sdwa      vdst:89680f, src:d578c4:bf8x4 clamp omod src0_sel
```

## vdst:[89680f](https://llvm.org/docs/AMDGPU/gfx940_vdst_89680f.html), src:[56ed80](https://llvm.org/docs/AMDGPU/gfx940_src_56ed80.html)  (4 Instructions)
* vdst: `Size: 1 dword: v`
* src: `Size: 2 dwords: v, s, flat_scratch, xnack_mask, vcc, ttmp, exec, vccz, execz, scc, constant, literal`
```
v_cvt_f32_f64   vdst:89680f, src:56ed80
v_cvt_i32_f64   vdst:89680f, src:56ed80
v_cvt_u32_f64   vdst:89680f, src:56ed80
v_frexp_exp_i32_f64     vdst:89680f, src:56ed80
```

## vdst:[89680f](https://llvm.org/docs/AMDGPU/gfx940_vdst_89680f.html), vsrc:[fd235e](https://llvm.org/docs/AMDGPU/gfx940_vsrc_fd235e.html) [dpp64_ctrl](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-dpp64-ctrl), [row_mask](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-row-mask), [bank_mask](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-bank-mask), [bound_ctrl](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-bound-ctrl) (4 Instructions)     
* vdst: `Size: 1 dword: v`
* vsrc: `Size: 2 dwords:        v`
```
v_cvt_f32_f64_dpp       vdst:89680f, vsrc:fd235e dpp64_ctrl row_mask bank_mask bound_ctrl
v_cvt_i32_f64_dpp       vdst:89680f, vsrc:fd235e dpp64_ctrl row_mask bank_mask bound_ctrl
v_cvt_u32_f64_dpp       vdst:89680f, vsrc:fd235e dpp64_ctrl row_mask bank_mask bound_ctrl
v_frexp_exp_i32_f64_dpp vdst:89680f, vsrc:fd235e dpp64_ctrl row_mask bank_mask bound_ctrl
```

## vdst:[89680f](https://llvm.org/docs/AMDGPU/gfx940_vdst_89680f.html), src:[e1561c:f8x4](https://llvm.org/docs/AMDGPU/gfx940_src_e1561c.html)  (1 Instructions)
* vdst: `Size: 1 dword: v`
* src: `Size: 1 dword:  v, s, flat_scratch, xnack_mask, vcc, ttmp, m0, exec, vccz, execz, scc, constant, literal`
```
v_cvt_f32_fp8   vdst:89680f, src:e1561c:f8x4
```

## vdst:[89680f](https://llvm.org/docs/AMDGPU/gfx940_vdst_89680f.html), vsrc:[6802ce:f8x4](https://llvm.org/docs/AMDGPU/gfx940_vsrc_6802ce.html) [dpp32_ctrl](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-dpp32-ctrl), [row_mask](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-row-mask), [bank_mask](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-bank-mask), [bound_ctrl](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-bound-ctrl) (1 Instructions)
* vdst: `Size: 1 dword: v`
* vsrc: `Size: 1 dword: v`
```
v_cvt_f32_fp8_dpp       vdst:89680f, vsrc:6802ce:f8x4 dpp32_ctrl row_mask bank_mask bound_ctrl
```

## vdst:[89680f](https://llvm.org/docs/AMDGPU/gfx940_vdst_89680f.html), src:[d578c4:f8x4](https://llvm.org/docs/AMDGPU/gfx940_src_d578c4.html) [clamp](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-clamp), [omod](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-omod), [src0_sel](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-src0-sel) (1 Instructions)
* vdst: `Size: 1 dword: v`
* src: `Size: 1 dword:  v, s, flat_scratch, xnack_mask, vcc, ttmp, m0, exec, vccz, execz, scc, constant`
```
v_cvt_f32_fp8_sdwa      vdst:89680f, src:d578c4:f8x4 clamp omod src0_sel
```

## vdst:[bdb32f](https://llvm.org/docs/AMDGPU/gfx940_vdst_bdb32f.html), src:[e1561c](https://llvm.org/docs/AMDGPU/gfx940_src_e1561c.html)  (3 Instructions)
* vdst: `Size: 2 dwords:        v`
* src: `Size: 1 dword:  v, s, flat_scratch, xnack_mask, vcc, ttmp, m0, exec, vccz, execz, scc, constant, literal`
```
v_cvt_f64_f32   vdst:bdb32f, src:e1561c
v_cvt_f64_i32   vdst:bdb32f, src:e1561c
v_cvt_f64_u32   vdst:bdb32f, src:e1561c
```

## vdst:[89680f](https://llvm.org/docs/AMDGPU/gfx940_vdst_89680f.html), src:[d578c4](https://llvm.org/docs/AMDGPU/gfx940_src_d578c4.html) [clamp](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-clamp), [dst_sel](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-dst-sel), [dst_unused](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-dst-unused), [src0_sel](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-src0-sel) (6 Instructions)
* vdst: `Size: 1 dword: v`
* src: `Size: 1 dword:  v, s, flat_scratch, xnack_mask, vcc, ttmp, m0, exec, vccz, execz, scc, constant`
```
v_cvt_i16_f16_sdwa      vdst:89680f, src:d578c4 clamp dst_sel dst_unused src0_sel
v_cvt_i32_f32_sdwa      vdst:89680f, src:d578c4 clamp dst_sel dst_unused src0_sel
v_cvt_norm_i16_f16_sdwa vdst:89680f, src:d578c4 clamp dst_sel dst_unused src0_sel
v_cvt_norm_u16_f16_sdwa vdst:89680f, src:d578c4 clamp dst_sel dst_unused src0_sel
v_cvt_u16_f16_sdwa      vdst:89680f, src:d578c4 clamp dst_sel dst_unused src0_sel
v_cvt_u32_f32_sdwa      vdst:89680f, src:d578c4 clamp dst_sel dst_unused src0_sel
```

## vdst:[bdb32f](https://llvm.org/docs/AMDGPU/gfx940_vdst_bdb32f.html), src:[e1561c:bf8x4](https://llvm.org/docs/AMDGPU/gfx940_src_e1561c.html)  (1 Instructions)
* vdst: `Size: 2 dwords:        v`
* src: `Size: 1 dword:  v, s, flat_scratch, xnack_mask, vcc, ttmp, m0, exec, vccz, execz, scc, constant, literal`
```
v_cvt_pk_f32_bf8        vdst:bdb32f, src:e1561c:bf8x4
```

## vdst:[bdb32f](https://llvm.org/docs/AMDGPU/gfx940_vdst_bdb32f.html), vsrc:[6802ce:bf8x4](https://llvm.org/docs/AMDGPU/gfx940_vsrc_6802ce.html) [dpp32_ctrl](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-dpp32-ctrl), [row_mask](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-row-mask), [bank_mask](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-bank-mask), [bound_ctrl](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-bound-ctrl) (1 Instructions)
* vdst: `Size: 2 dwords:        v`
* vsrc: `Size: 1 dword: v`
```
v_cvt_pk_f32_bf8_dpp    vdst:bdb32f, vsrc:6802ce:bf8x4 dpp32_ctrl row_mask bank_mask bound_ctrl
```

## vdst:[bdb32f](https://llvm.org/docs/AMDGPU/gfx940_vdst_bdb32f.html), src:[d578c4:bf8x4](https://llvm.org/docs/AMDGPU/gfx940_src_d578c4.html) [clamp](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-clamp), [omod](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-omod), [src0_sel](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-src0-sel) (1 Instructions)
* vdst: `Size: 2 dwords:        v`
* src: `Size: 1 dword:  v, s, flat_scratch, xnack_mask, vcc, ttmp, m0, exec, vccz, execz, scc, constant`
```
v_cvt_pk_f32_bf8_sdwa   vdst:bdb32f, src:d578c4:bf8x4 clamp omod src0_sel
```

## vdst:[bdb32f](https://llvm.org/docs/AMDGPU/gfx940_vdst_bdb32f.html), src:[e1561c:f8x4](https://llvm.org/docs/AMDGPU/gfx940_src_e1561c.html)  (1 Instructions)
* vdst: `Size: 2 dwords:        v`
* src: `Size: 1 dword:  v, s, flat_scratch, xnack_mask, vcc, ttmp, m0, exec, vccz, execz, scc, constant, literal`
```
v_cvt_pk_f32_fp8        vdst:bdb32f, src:e1561c:f8x4
```

## vdst:[bdb32f](https://llvm.org/docs/AMDGPU/gfx940_vdst_bdb32f.html), vsrc:[6802ce:f8x4](https://llvm.org/docs/AMDGPU/gfx940_vsrc_6802ce.html) [dpp32_ctrl](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-dpp32-ctrl), [row_mask](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-row-mask), [bank_mask](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-bank-mask), [bound_ctrl](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-bound-ctrl) (1 Instructions)
* vdst: `Size: 2 dwords:        v`
* vsrc: `Size: 1 dword: v`
```
v_cvt_pk_f32_fp8_dpp    vdst:bdb32f, vsrc:6802ce:f8x4 dpp32_ctrl row_mask bank_mask bound_ctrl
```

## vdst:[bdb32f](https://llvm.org/docs/AMDGPU/gfx940_vdst_bdb32f.html), src:[d578c4:f8x4](https://llvm.org/docs/AMDGPU/gfx940_src_d578c4.html) [clamp](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-clamp), [omod](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-omod), [src0_sel](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-src0-sel) (1 Instructions)
* vdst: `Size: 2 dwords:        v`
* src: `Size: 1 dword:  v, s, flat_scratch, xnack_mask, vcc, ttmp, m0, exec, vccz, execz, scc, constant`
```
v_cvt_pk_f32_fp8_sdwa   vdst:bdb32f, src:d578c4:f8x4 clamp omod src0_sel
```

## sdst:[59204c](https://llvm.org/docs/AMDGPU/gfx940_sdst_59204c.html), vsrc:[6802ce](https://llvm.org/docs/AMDGPU/gfx940_vsrc_6802ce.html)  (1 Instructions)
* sdst: `Size: 1 dword: s, flat_scratch, xnack_mask, ttmp`
* vsrc: `Size: 1 dword: v`
```
v_readfirstlane_b32     sdst:59204c, vsrc:6802ce
```

## vdst:[89680f:u8x4](https://llvm.org/docs/AMDGPU/gfx940_vdst_89680f.html), src:[e1561c](https://llvm.org/docs/AMDGPU/gfx940_src_e1561c.html)  (1 Instructions)
* vdst: `Size: 1 dword: v`
* src: `Size: 1 dword:  v, s, flat_scratch, xnack_mask, vcc, ttmp, m0, exec, vccz, execz, scc, constant, literal`
```
v_sat_pk_u8_i16 vdst:89680f:u8x4, src:e1561c
```

## vdst:[89680f:u8x4](https://llvm.org/docs/AMDGPU/gfx940_vdst_89680f.html), vsrc:[6802ce](https://llvm.org/docs/AMDGPU/gfx940_vsrc_6802ce.html) [dpp32_ctrl](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-dpp32-ctrl), [row_mask](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-row-mask), [bank_mask](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-bank-mask), [bound_ctrl](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-bound-ctrl) (1 Instructions)
* vdst: `Size: 1 dword: v`
* vsrc: `Size: 1 dword: v`
```
v_sat_pk_u8_i16_dpp     vdst:89680f:u8x4, vsrc:6802ce dpp32_ctrl row_mask bank_mask bound_ctrl
```

## vdst:[89680f:u8x4](https://llvm.org/docs/AMDGPU/gfx940_vdst_89680f.html), src:[d578c4](https://llvm.org/docs/AMDGPU/gfx940_src_d578c4.html) [dst_sel](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-dst-sel), [dst_unused](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-dst-unused), [src0_sel](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-src0-sel) (1 Instructions)
* vdst: `Size: 1 dword: v`
* src: `Size: 1 dword:  v, s, flat_scratch, xnack_mask, vcc, ttmp, m0, exec, vccz, execz, scc, constant`
```
v_sat_pk_u8_i16_sdwa    vdst:89680f:u8x4, src:d578c4 dst_sel dst_unused src0_sel
```

## vdst:[89680f](https://llvm.org/docs/AMDGPU/gfx940_vdst_89680f.html), vsrc:[6802ce](https://llvm.org/docs/AMDGPU/gfx940_vsrc_6802ce.html)  (1 Instructions)
* vdst: `Size: 1 dword: v`
* vsrc: `Size: 1 dword: v`
```
v_swap_b32      vdst:89680f, vsrc:6802ce
```
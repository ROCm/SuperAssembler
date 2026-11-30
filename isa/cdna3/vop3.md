<!-- Copyright Advanced Micro Devices, Inc. -->
<!-- SPDX-License-Identifier: MIT -->

# 24 Operand Types:
```
sdst:59204c: Size: 1 dword:     s, flat_scratch, xnack_mask, ttmp
ssrc0:4db4a9: Size: 1 dword:    s, flat_scratch, xnack_mask, vcc, ttmp, m0, exec, vccz, execz, scc, constant
ssrc1:57838b: Size: 1 dword:    s, flat_scratch, xnack_mask, vcc, ttmp, m0, iconst
vdst:89680f: Size: 1 dword:     v
vsrc0:6802ce: Size: 1 dword:    v
src0:d578c4: Size: 1 dword:     v, s, flat_scratch, xnack_mask, vcc, ttmp, m0, exec, vccz, execz, scc, constant
src1:d578c4: Size: 1 dword:     v, s, flat_scratch, xnack_mask, vcc, ttmp, m0, exec, vccz, execz, scc, constant
src2:d578c4: Size: 1 dword:     v, s, flat_scratch, xnack_mask, vcc, ttmp, m0, exec, vccz, execz, scc, constant
src:d578c4: Size: 1 dword:      v, s, flat_scratch, xnack_mask, vcc, ttmp, m0, exec, vccz, execz, scc, constant
src0:d95796: Size: 1 dword:     v, s, flat_scratch, xnack_mask, vcc, ttmp, m0, exec, vccz, execz, scc, iconst, ival
src1:d95796: Size: 1 dword:     v, s, flat_scratch, xnack_mask, vcc, ttmp, m0, exec, vccz, execz, scc, iconst, ival
src2:d95796: Size: 1 dword:     v, s, flat_scratch, xnack_mask, vcc, ttmp, m0, exec, vccz, execz, scc, iconst, ival
src:d95796: Size: 1 dword:      v, s, flat_scratch, xnack_mask, vcc, ttmp, m0, exec, vccz, execz, scc, iconst, ival
sdst:718cc4: Size: 2 dwords:    s, flat_scratch, xnack_mask, vcc, ttmp
ssrc2:e9f591: Size: 2 dwords:   s, flat_scratch, xnack_mask, vcc, ttmp
sdst:a319e6: Size: 2 dwords:    s, flat_scratch, xnack_mask, vcc, ttmp, exec
vdst:bdb32f: Size: 2 dwords:    v
src0:f73668: Size: 2 dwords:    v, s, flat_scratch, xnack_mask, vcc, ttmp, exec, vccz, execz, scc, constant
src1:f73668: Size: 2 dwords:    v, s, flat_scratch, xnack_mask, vcc, ttmp, exec, vccz, execz, scc, constant
src:f73668: Size: 2 dwords:     v, s, flat_scratch, xnack_mask, vcc, ttmp, exec, vccz, execz, scc, constant
src2:f73668: Size: 2 dwords:    v, s, flat_scratch, xnack_mask, vcc, ttmp, exec, vccz, execz, scc, constant
vcc: Size: 2 dwords:    vcc
vdst:69a144: Size: 4 dwords:    v
vsrc2:e016a1: Size: 4 dwords:   v
```
# 87 Operand Groups:
##   (2 Instructions)
```
v_clrexcp_e64
v_nop_e64
```

## vdst:[89680f](https://llvm.org/docs/AMDGPU/gfx940_vdst_89680f.html), src:[d578c4](https://llvm.org/docs/AMDGPU/gfx940_src_d578c4.html)  (11 Instructions)
* vdst: `Size: 1 dword: v`
* src: `Size: 1 dword:  v, s, flat_scratch, xnack_mask, vcc, ttmp, m0, exec, vccz, execz, scc, constant`
```
v_bfrev_b32_e64 vdst:89680f, src:d578c4
v_cvt_flr_i32_f32_e64   vdst:89680f, src:d578c4
v_cvt_rpi_i32_f32_e64   vdst:89680f, src:d578c4
v_ffbh_i32_e64  vdst:89680f, src:d578c4
v_ffbh_u32_e64  vdst:89680f, src:d578c4
v_ffbl_b32_e64  vdst:89680f, src:d578c4
v_frexp_exp_i16_f16_e64 vdst:89680f, src:d578c4
v_frexp_exp_i32_f32_e64 vdst:89680f, src:d578c4
v_mov_b32_e64   vdst:89680f, src:d578c4
v_not_b32_e64   vdst:89680f, src:d578c4
v_screen_partition_4se_b32_e64  vdst:89680f, src:d578c4
```

## vdst:[89680f](https://llvm.org/docs/AMDGPU/gfx940_vdst_89680f.html), src:[d578c4](https://llvm.org/docs/AMDGPU/gfx940_src_d578c4.html) [clamp](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-clamp), [omod](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-omod) (38 Instructions)
* vdst: `Size: 1 dword: v`
* src: `Size: 1 dword:  v, s, flat_scratch, xnack_mask, vcc, ttmp, m0, exec, vccz, execz, scc, constant`
```
v_ceil_f16_e64  vdst:89680f, src:d578c4 clamp omod
v_ceil_f32_e64  vdst:89680f, src:d578c4 clamp omod
v_cos_f16_e64   vdst:89680f, src:d578c4 clamp omod
v_cos_f32_e64   vdst:89680f, src:d578c4 clamp omod
v_cvt_f16_f32_e64       vdst:89680f, src:d578c4 clamp omod
v_cvt_f32_f16_e64       vdst:89680f, src:d578c4 clamp omod
v_cvt_f32_i32_e64       vdst:89680f, src:d578c4 clamp omod
v_cvt_f32_u32_e64       vdst:89680f, src:d578c4 clamp omod
v_cvt_f32_ubyte0_e64    vdst:89680f, src:d578c4 clamp omod
v_cvt_f32_ubyte1_e64    vdst:89680f, src:d578c4 clamp omod
v_cvt_f32_ubyte2_e64    vdst:89680f, src:d578c4 clamp omod
v_cvt_f32_ubyte3_e64    vdst:89680f, src:d578c4 clamp omod
v_cvt_off_f32_i4_e64    vdst:89680f, src:d578c4 clamp omod
v_exp_f16_e64   vdst:89680f, src:d578c4 clamp omod
v_exp_f32_e64   vdst:89680f, src:d578c4 clamp omod
v_exp_legacy_f32_e64    vdst:89680f, src:d578c4 clamp omod
v_floor_f16_e64 vdst:89680f, src:d578c4 clamp omod
v_floor_f32_e64 vdst:89680f, src:d578c4 clamp omod
v_fract_f16_e64 vdst:89680f, src:d578c4 clamp omod
v_fract_f32_e64 vdst:89680f, src:d578c4 clamp omod
v_frexp_mant_f16_e64    vdst:89680f, src:d578c4 clamp omod
v_frexp_mant_f32_e64    vdst:89680f, src:d578c4 clamp omod
v_log_f16_e64   vdst:89680f, src:d578c4 clamp omod
v_log_f32_e64   vdst:89680f, src:d578c4 clamp omod
v_log_legacy_f32_e64    vdst:89680f, src:d578c4 clamp omod
v_rcp_f16_e64   vdst:89680f, src:d578c4 clamp omod
v_rcp_f32_e64   vdst:89680f, src:d578c4 clamp omod
v_rcp_iflag_f32_e64     vdst:89680f, src:d578c4 clamp omod
v_rndne_f16_e64 vdst:89680f, src:d578c4 clamp omod
v_rndne_f32_e64 vdst:89680f, src:d578c4 clamp omod
v_rsq_f16_e64   vdst:89680f, src:d578c4 clamp omod
v_rsq_f32_e64   vdst:89680f, src:d578c4 clamp omod
v_sin_f16_e64   vdst:89680f, src:d578c4 clamp omod
v_sin_f32_e64   vdst:89680f, src:d578c4 clamp omod
v_sqrt_f16_e64  vdst:89680f, src:d578c4 clamp omod
v_sqrt_f32_e64  vdst:89680f, src:d578c4 clamp omod
v_trunc_f16_e64 vdst:89680f, src:d578c4 clamp omod
v_trunc_f32_e64 vdst:89680f, src:d578c4 clamp omod
```

## vdst:[bdb32f](https://llvm.org/docs/AMDGPU/gfx940_vdst_bdb32f.html), src:[f73668](https://llvm.org/docs/AMDGPU/gfx940_src_f73668.html) [clamp](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-clamp), [omod](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-omod) (9 Instructions)
* vdst: `Size: 2 dwords:        v`
* src: `Size: 2 dwords: v, s, flat_scratch, xnack_mask, vcc, ttmp, exec, vccz, execz, scc, constant`
```
v_ceil_f64_e64  vdst:bdb32f, src:f73668 clamp omod
v_floor_f64_e64 vdst:bdb32f, src:f73668 clamp omod
v_fract_f64_e64 vdst:bdb32f, src:f73668 clamp omod
v_frexp_mant_f64_e64    vdst:bdb32f, src:f73668 clamp omod
v_rcp_f64_e64   vdst:bdb32f, src:f73668 clamp omod
v_rndne_f64_e64 vdst:bdb32f, src:f73668 clamp omod
v_rsq_f64_e64   vdst:bdb32f, src:f73668 clamp omod
v_sqrt_f64_e64  vdst:bdb32f, src:f73668 clamp omod
v_trunc_f64_e64 vdst:bdb32f, src:f73668 clamp omod
```

## vdst:[89680f](https://llvm.org/docs/AMDGPU/gfx940_vdst_89680f.html), src:[d95796](https://llvm.org/docs/AMDGPU/gfx940_src_d95796.html) [clamp](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-clamp), [omod](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-omod) (2 Instructions)
* vdst: `Size: 1 dword: v`
* src: `Size: 1 dword:  v, s, flat_scratch, xnack_mask, vcc, ttmp, m0, exec, vccz, execz, scc, iconst, ival`
```
v_cvt_f16_i16_e64       vdst:89680f, src:d95796 clamp omod
v_cvt_f16_u16_e64       vdst:89680f, src:d95796 clamp omod
```

## vdst:[89680f](https://llvm.org/docs/AMDGPU/gfx940_vdst_89680f.html), src:[d578c4:bf8x4](https://llvm.org/docs/AMDGPU/gfx940_src_d578c4.html) [clamp](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-clamp), [omod](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-omod) (1 Instructions)
* vdst: `Size: 1 dword: v`
* src: `Size: 1 dword:  v, s, flat_scratch, xnack_mask, vcc, ttmp, m0, exec, vccz, execz, scc, constant`
```
v_cvt_f32_bf8_e64       vdst:89680f, src:d578c4:bf8x4 clamp omod
```

## vdst:[89680f](https://llvm.org/docs/AMDGPU/gfx940_vdst_89680f.html), src:[f73668](https://llvm.org/docs/AMDGPU/gfx940_src_f73668.html) [clamp](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-clamp), [omod](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-omod) (1 Instructions)
* vdst: `Size: 1 dword: v`
* src: `Size: 2 dwords: v, s, flat_scratch, xnack_mask, vcc, ttmp, exec, vccz, execz, scc, constant`
```
v_cvt_f32_f64_e64       vdst:89680f, src:f73668 clamp omod
```

## vdst:[89680f](https://llvm.org/docs/AMDGPU/gfx940_vdst_89680f.html), src:[d578c4:f8x4](https://llvm.org/docs/AMDGPU/gfx940_src_d578c4.html) [clamp](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-clamp), [omod](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-omod) (1 Instructions)
* vdst: `Size: 1 dword: v`
* src: `Size: 1 dword:  v, s, flat_scratch, xnack_mask, vcc, ttmp, m0, exec, vccz, execz, scc, constant`
```
v_cvt_f32_fp8_e64       vdst:89680f, src:d578c4:f8x4 clamp omod
```

## vdst:[bdb32f](https://llvm.org/docs/AMDGPU/gfx940_vdst_bdb32f.html), src:[d578c4](https://llvm.org/docs/AMDGPU/gfx940_src_d578c4.html) [clamp](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-clamp), [omod](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-omod) (3 Instructions)
* vdst: `Size: 2 dwords:        v`
* src: `Size: 1 dword:  v, s, flat_scratch, xnack_mask, vcc, ttmp, m0, exec, vccz, execz, scc, constant`
```
v_cvt_f64_f32_e64       vdst:bdb32f, src:d578c4 clamp omod
v_cvt_f64_i32_e64       vdst:bdb32f, src:d578c4 clamp omod
v_cvt_f64_u32_e64       vdst:bdb32f, src:d578c4 clamp omod
```

## vdst:[89680f](https://llvm.org/docs/AMDGPU/gfx940_vdst_89680f.html), src:[d578c4](https://llvm.org/docs/AMDGPU/gfx940_src_d578c4.html) [clamp](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-clamp) (6 Instructions)
* vdst: `Size: 1 dword: v`
* src: `Size: 1 dword:  v, s, flat_scratch, xnack_mask, vcc, ttmp, m0, exec, vccz, execz, scc, constant`
```
v_cvt_i16_f16_e64       vdst:89680f, src:d578c4 clamp
v_cvt_i32_f32_e64       vdst:89680f, src:d578c4 clamp
v_cvt_norm_i16_f16_e64  vdst:89680f, src:d578c4 clamp
v_cvt_norm_u16_f16_e64  vdst:89680f, src:d578c4 clamp
v_cvt_u16_f16_e64       vdst:89680f, src:d578c4 clamp
v_cvt_u32_f32_e64       vdst:89680f, src:d578c4 clamp
```

## vdst:[89680f](https://llvm.org/docs/AMDGPU/gfx940_vdst_89680f.html), src:[f73668](https://llvm.org/docs/AMDGPU/gfx940_src_f73668.html) [clamp](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-clamp) (2 Instructions)
* vdst: `Size: 1 dword: v`
* src: `Size: 2 dwords: v, s, flat_scratch, xnack_mask, vcc, ttmp, exec, vccz, execz, scc, constant`
```
v_cvt_i32_f64_e64       vdst:89680f, src:f73668 clamp
v_cvt_u32_f64_e64       vdst:89680f, src:f73668 clamp
```

## vdst:[89680f](https://llvm.org/docs/AMDGPU/gfx940_vdst_89680f.html), src:[f73668](https://llvm.org/docs/AMDGPU/gfx940_src_f73668.html)  (1 Instructions)
* vdst: `Size: 1 dword: v`
* src: `Size: 2 dwords: v, s, flat_scratch, xnack_mask, vcc, ttmp, exec, vccz, execz, scc, constant`
```
v_frexp_exp_i32_f64_e64 vdst:89680f, src:f73668
```

## vdst:[bdb32f](https://llvm.org/docs/AMDGPU/gfx940_vdst_bdb32f.html), src:[f73668](https://llvm.org/docs/AMDGPU/gfx940_src_f73668.html)  (1 Instructions)
* vdst: `Size: 2 dwords:        v`
* src: `Size: 2 dwords: v, s, flat_scratch, xnack_mask, vcc, ttmp, exec, vccz, execz, scc, constant`
```
v_mov_b64_e64   vdst:bdb32f, src:f73668
```

## vdst:[89680f:u8x4](https://llvm.org/docs/AMDGPU/gfx940_vdst_89680f.html), src:[d578c4](https://llvm.org/docs/AMDGPU/gfx940_src_d578c4.html)  (1 Instructions)
* vdst: `Size: 1 dword: v`
* src: `Size: 1 dword:  v, s, flat_scratch, xnack_mask, vcc, ttmp, m0, exec, vccz, execz, scc, constant`
```
v_sat_pk_u8_i16_e64     vdst:89680f:u8x4, src:d578c4
```

## vdst:[89680f](https://llvm.org/docs/AMDGPU/gfx940_vdst_89680f.html), src0:[d578c4](https://llvm.org/docs/AMDGPU/gfx940_src_d578c4.html), src1:[d578c4](https://llvm.org/docs/AMDGPU/gfx940_src_d578c4.html) [clamp](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-clamp), [omod](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-omod) (15 Instructions)
* vdst: `Size: 1 dword: v`
* src0: `Size: 1 dword: v, s, flat_scratch, xnack_mask, vcc, ttmp, m0, exec, vccz, execz, scc, constant`
* src1: `Size: 1 dword: v, s, flat_scratch, xnack_mask, vcc, ttmp, m0, exec, vccz, execz, scc, constant`
```
v_add_f16_e64   vdst:89680f, src0:d578c4, src1:d578c4 clamp omod
v_add_f32_e64   vdst:89680f, src0:d578c4, src1:d578c4 clamp omod
v_fmac_f32_e64  vdst:89680f, src0:d578c4, src1:d578c4 clamp omod
v_mac_f16_e64   vdst:89680f, src0:d578c4, src1:d578c4 clamp omod
v_max_f16_e64   vdst:89680f, src0:d578c4, src1:d578c4 clamp omod
v_max_f32_e64   vdst:89680f, src0:d578c4, src1:d578c4 clamp omod
v_min_f16_e64   vdst:89680f, src0:d578c4, src1:d578c4 clamp omod
v_min_f32_e64   vdst:89680f, src0:d578c4, src1:d578c4 clamp omod
v_mul_f16_e64   vdst:89680f, src0:d578c4, src1:d578c4 clamp omod
v_mul_f32_e64   vdst:89680f, src0:d578c4, src1:d578c4 clamp omod
v_mul_legacy_f32        vdst:89680f, src0:d578c4, src1:d578c4 clamp omod
v_sub_f16_e64   vdst:89680f, src0:d578c4, src1:d578c4 clamp omod
v_sub_f32_e64   vdst:89680f, src0:d578c4, src1:d578c4 clamp omod
v_subrev_f16_e64        vdst:89680f, src0:d578c4, src1:d578c4 clamp omod
v_subrev_f32_e64        vdst:89680f, src0:d578c4, src1:d578c4 clamp omod
```

## vdst:[bdb32f](https://llvm.org/docs/AMDGPU/gfx940_vdst_bdb32f.html), src0:[f73668](https://llvm.org/docs/AMDGPU/gfx940_src_f73668.html), src1:[f73668](https://llvm.org/docs/AMDGPU/gfx940_src_f73668.html) [clamp](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-clamp), [omod](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-omod) (5 Instructions)
* vdst: `Size: 2 dwords:        v`
* src0: `Size: 2 dwords:        v, s, flat_scratch, xnack_mask, vcc, ttmp, exec, vccz, execz, scc, constant`
* src1: `Size: 2 dwords:        v, s, flat_scratch, xnack_mask, vcc, ttmp, exec, vccz, execz, scc, constant`
```
v_add_f64       vdst:bdb32f, src0:f73668, src1:f73668 clamp omod
v_fmac_f64_e64  vdst:bdb32f, src0:f73668, src1:f73668 clamp omod
v_max_f64       vdst:bdb32f, src0:f73668, src1:f73668 clamp omod
v_min_f64       vdst:bdb32f, src0:f73668, src1:f73668 clamp omod
v_mul_f64       vdst:bdb32f, src0:f73668, src1:f73668 clamp omod
```

## vdst:[89680f](https://llvm.org/docs/AMDGPU/gfx940_vdst_89680f.html), src0:[d95796](https://llvm.org/docs/AMDGPU/gfx940_src_d95796.html), src1:[d95796](https://llvm.org/docs/AMDGPU/gfx940_src_d95796.html) [op_sel](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-vop3-op-sel), [clamp](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-clamp) (2 Instructions)
* vdst: `Size: 1 dword: v`
* src0: `Size: 1 dword: v, s, flat_scratch, xnack_mask, vcc, ttmp, m0, exec, vccz, execz, scc, iconst, ival`
* src1: `Size: 1 dword: v, s, flat_scratch, xnack_mask, vcc, ttmp, m0, exec, vccz, execz, scc, iconst, ival`
```
v_add_i16       vdst:89680f, src0:d95796, src1:d95796 op_sel clamp
v_sub_i16       vdst:89680f, src0:d95796, src1:d95796 op_sel clamp
```

## vdst:[89680f](https://llvm.org/docs/AMDGPU/gfx940_vdst_89680f.html), src0:[d578c4](https://llvm.org/docs/AMDGPU/gfx940_src_d578c4.html), src1:[d578c4](https://llvm.org/docs/AMDGPU/gfx940_src_d578c4.html) [clamp](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-clamp) (7 Instructions)
* vdst: `Size: 1 dword: v`
* src0: `Size: 1 dword: v, s, flat_scratch, xnack_mask, vcc, ttmp, m0, exec, vccz, execz, scc, constant`
* src1: `Size: 1 dword: v, s, flat_scratch, xnack_mask, vcc, ttmp, m0, exec, vccz, execz, scc, constant`
```
v_add_i32       vdst:89680f, src0:d578c4, src1:d578c4 clamp
v_add_u32_e64   vdst:89680f, src0:d578c4, src1:d578c4 clamp
v_mul_i32_i24_e64       vdst:89680f, src0:d578c4, src1:d578c4 clamp
v_mul_u32_u24_e64       vdst:89680f, src0:d578c4, src1:d578c4 clamp
v_sub_i32       vdst:89680f, src0:d578c4, src1:d578c4 clamp
v_sub_u32_e64   vdst:89680f, src0:d578c4, src1:d578c4 clamp
v_subrev_u32_e64        vdst:89680f, src0:d578c4, src1:d578c4 clamp
```

## vdst:[89680f](https://llvm.org/docs/AMDGPU/gfx940_vdst_89680f.html), src0:[d95796](https://llvm.org/docs/AMDGPU/gfx940_src_d95796.html), src1:[d95796](https://llvm.org/docs/AMDGPU/gfx940_src_d95796.html) [clamp](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-clamp) (3 Instructions)
* vdst: `Size: 1 dword: v`
* src0: `Size: 1 dword: v, s, flat_scratch, xnack_mask, vcc, ttmp, m0, exec, vccz, execz, scc, iconst, ival`
* src1: `Size: 1 dword: v, s, flat_scratch, xnack_mask, vcc, ttmp, m0, exec, vccz, execz, scc, iconst, ival`
```
v_add_u16_e64   vdst:89680f, src0:d95796, src1:d95796 clamp
v_sub_u16_e64   vdst:89680f, src0:d95796, src1:d95796 clamp
v_subrev_u16_e64        vdst:89680f, src0:d95796, src1:d95796 clamp
```

## vdst:[89680f](https://llvm.org/docs/AMDGPU/gfx940_vdst_89680f.html), src0:[d578c4](https://llvm.org/docs/AMDGPU/gfx940_src_d578c4.html), src1:[d578c4](https://llvm.org/docs/AMDGPU/gfx940_src_d578c4.html)  (17 Instructions)
* vdst: `Size: 1 dword: v`
* src0: `Size: 1 dword: v, s, flat_scratch, xnack_mask, vcc, ttmp, m0, exec, vccz, execz, scc, constant`
* src1: `Size: 1 dword: v, s, flat_scratch, xnack_mask, vcc, ttmp, m0, exec, vccz, execz, scc, constant`
```
v_and_b32_e64   vdst:89680f, src0:d578c4, src1:d578c4
v_bcnt_u32_b32  vdst:89680f, src0:d578c4, src1:d578c4
v_bfm_b32       vdst:89680f, src0:d578c4, src1:d578c4
v_max_i32_e64   vdst:89680f, src0:d578c4, src1:d578c4
v_max_u32_e64   vdst:89680f, src0:d578c4, src1:d578c4
v_mbcnt_hi_u32_b32      vdst:89680f, src0:d578c4, src1:d578c4
v_mbcnt_lo_u32_b32      vdst:89680f, src0:d578c4, src1:d578c4
v_min_i32_e64   vdst:89680f, src0:d578c4, src1:d578c4
v_min_u32_e64   vdst:89680f, src0:d578c4, src1:d578c4
v_mul_hi_i32    vdst:89680f, src0:d578c4, src1:d578c4
v_mul_hi_i32_i24_e64    vdst:89680f, src0:d578c4, src1:d578c4
v_mul_hi_u32    vdst:89680f, src0:d578c4, src1:d578c4
v_mul_hi_u32_u24_e64    vdst:89680f, src0:d578c4, src1:d578c4
v_mul_lo_u32    vdst:89680f, src0:d578c4, src1:d578c4
v_or_b32_e64    vdst:89680f, src0:d578c4, src1:d578c4
v_xnor_b32_e64  vdst:89680f, src0:d578c4, src1:d578c4
v_xor_b32_e64   vdst:89680f, src0:d578c4, src1:d578c4
```

## vdst:[89680f](https://llvm.org/docs/AMDGPU/gfx940_vdst_89680f.html), src0:[d95796:u16](https://llvm.org/docs/AMDGPU/gfx940_src_d95796.html), src1:[d95796](https://llvm.org/docs/AMDGPU/gfx940_src_d95796.html)  (3 Instructions)
* vdst: `Size: 1 dword: v`
* src0: `Size: 1 dword: v, s, flat_scratch, xnack_mask, vcc, ttmp, m0, exec, vccz, execz, scc, iconst, ival`
* src1: `Size: 1 dword: v, s, flat_scratch, xnack_mask, vcc, ttmp, m0, exec, vccz, execz, scc, iconst, ival`
```
v_ashrrev_i16_e64       vdst:89680f, src0:d95796:u16, src1:d95796
v_lshlrev_b16_e64       vdst:89680f, src0:d95796:u16, src1:d95796
v_lshrrev_b16_e64       vdst:89680f, src0:d95796:u16, src1:d95796
```

## vdst:[89680f](https://llvm.org/docs/AMDGPU/gfx940_vdst_89680f.html), src0:[d578c4:u32](https://llvm.org/docs/AMDGPU/gfx940_src_d578c4.html), src1:[d578c4](https://llvm.org/docs/AMDGPU/gfx940_src_d578c4.html)  (3 Instructions)
* vdst: `Size: 1 dword: v`
* src0: `Size: 1 dword: v, s, flat_scratch, xnack_mask, vcc, ttmp, m0, exec, vccz, execz, scc, constant`
* src1: `Size: 1 dword: v, s, flat_scratch, xnack_mask, vcc, ttmp, m0, exec, vccz, execz, scc, constant`
```
v_ashrrev_i32_e64       vdst:89680f, src0:d578c4:u32, src1:d578c4
v_lshlrev_b32_e64       vdst:89680f, src0:d578c4:u32, src1:d578c4
v_lshrrev_b32_e64       vdst:89680f, src0:d578c4:u32, src1:d578c4
```

## vdst:[bdb32f](https://llvm.org/docs/AMDGPU/gfx940_vdst_bdb32f.html), src0:[d578c4:u32](https://llvm.org/docs/AMDGPU/gfx940_src_d578c4.html), src1:[f73668](https://llvm.org/docs/AMDGPU/gfx940_src_f73668.html)  (3 Instructions)
* vdst: `Size: 2 dwords:        v`
* src0: `Size: 1 dword: v, s, flat_scratch, xnack_mask, vcc, ttmp, m0, exec, vccz, execz, scc, constant`
* src1: `Size: 2 dwords:        v, s, flat_scratch, xnack_mask, vcc, ttmp, exec, vccz, execz, scc, constant`
```
v_ashrrev_i64   vdst:bdb32f, src0:d578c4:u32, src1:f73668
v_lshlrev_b64   vdst:bdb32f, src0:d578c4:u32, src1:f73668
v_lshrrev_b64   vdst:bdb32f, src0:d578c4:u32, src1:f73668
```

## sdst:[718cc4](https://llvm.org/docs/AMDGPU/gfx940_sdst_718cc4.html), src0:[d578c4](https://llvm.org/docs/AMDGPU/gfx940_src_d578c4.html), src1:[d578c4:b32](https://llvm.org/docs/AMDGPU/gfx940_src_d578c4.html)  (2 Instructions)
* sdst: `Size: 2 dwords:        s, flat_scratch, xnack_mask, vcc, ttmp`
* src0: `Size: 1 dword: v, s, flat_scratch, xnack_mask, vcc, ttmp, m0, exec, vccz, execz, scc, constant`
* src1: `Size: 1 dword: v, s, flat_scratch, xnack_mask, vcc, ttmp, m0, exec, vccz, execz, scc, constant`
```
v_cmp_class_f16_e64     sdst:718cc4, src0:d578c4, src1:d578c4:b32
v_cmp_class_f32_e64     sdst:718cc4, src0:d578c4, src1:d578c4:b32
```

## sdst:[718cc4](https://llvm.org/docs/AMDGPU/gfx940_sdst_718cc4.html), src0:[f73668](https://llvm.org/docs/AMDGPU/gfx940_src_f73668.html), src1:[d578c4:b32](https://llvm.org/docs/AMDGPU/gfx940_src_d578c4.html)  (1 Instructions)
* sdst: `Size: 2 dwords:        s, flat_scratch, xnack_mask, vcc, ttmp`
* src0: `Size: 2 dwords:        v, s, flat_scratch, xnack_mask, vcc, ttmp, exec, vccz, execz, scc, constant`
* src1: `Size: 1 dword: v, s, flat_scratch, xnack_mask, vcc, ttmp, m0, exec, vccz, execz, scc, constant`
```
v_cmp_class_f64_e64     sdst:718cc4, src0:f73668, src1:d578c4:b32
```

## sdst:[718cc4](https://llvm.org/docs/AMDGPU/gfx940_sdst_718cc4.html), src0:[d578c4](https://llvm.org/docs/AMDGPU/gfx940_src_d578c4.html), src1:[d578c4](https://llvm.org/docs/AMDGPU/gfx940_src_d578c4.html) [clamp](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-clamp) (32 Instructions)
* sdst: `Size: 2 dwords:        s, flat_scratch, xnack_mask, vcc, ttmp`
* src0: `Size: 1 dword: v, s, flat_scratch, xnack_mask, vcc, ttmp, m0, exec, vccz, execz, scc, constant`
* src1: `Size: 1 dword: v, s, flat_scratch, xnack_mask, vcc, ttmp, m0, exec, vccz, execz, scc, constant`
```
v_cmp_eq_f16_e64        sdst:718cc4, src0:d578c4, src1:d578c4 clamp
v_cmp_eq_f32_e64        sdst:718cc4, src0:d578c4, src1:d578c4 clamp
v_cmp_f_f16_e64 sdst:718cc4, src0:d578c4, src1:d578c4 clamp
v_cmp_f_f32_e64 sdst:718cc4, src0:d578c4, src1:d578c4 clamp
v_cmp_ge_f16_e64        sdst:718cc4, src0:d578c4, src1:d578c4 clamp
v_cmp_ge_f32_e64        sdst:718cc4, src0:d578c4, src1:d578c4 clamp
v_cmp_gt_f16_e64        sdst:718cc4, src0:d578c4, src1:d578c4 clamp
v_cmp_gt_f32_e64        sdst:718cc4, src0:d578c4, src1:d578c4 clamp
v_cmp_le_f16_e64        sdst:718cc4, src0:d578c4, src1:d578c4 clamp
v_cmp_le_f32_e64        sdst:718cc4, src0:d578c4, src1:d578c4 clamp
v_cmp_lg_f16_e64        sdst:718cc4, src0:d578c4, src1:d578c4 clamp
v_cmp_lg_f32_e64        sdst:718cc4, src0:d578c4, src1:d578c4 clamp
v_cmp_lt_f16_e64        sdst:718cc4, src0:d578c4, src1:d578c4 clamp
v_cmp_lt_f32_e64        sdst:718cc4, src0:d578c4, src1:d578c4 clamp
v_cmp_neq_f16_e64       sdst:718cc4, src0:d578c4, src1:d578c4 clamp
v_cmp_neq_f32_e64       sdst:718cc4, src0:d578c4, src1:d578c4 clamp
v_cmp_nge_f16_e64       sdst:718cc4, src0:d578c4, src1:d578c4 clamp
v_cmp_nge_f32_e64       sdst:718cc4, src0:d578c4, src1:d578c4 clamp
v_cmp_ngt_f16_e64       sdst:718cc4, src0:d578c4, src1:d578c4 clamp
v_cmp_ngt_f32_e64       sdst:718cc4, src0:d578c4, src1:d578c4 clamp
v_cmp_nle_f16_e64       sdst:718cc4, src0:d578c4, src1:d578c4 clamp
v_cmp_nle_f32_e64       sdst:718cc4, src0:d578c4, src1:d578c4 clamp
v_cmp_nlg_f16_e64       sdst:718cc4, src0:d578c4, src1:d578c4 clamp
v_cmp_nlg_f32_e64       sdst:718cc4, src0:d578c4, src1:d578c4 clamp
v_cmp_nlt_f16_e64       sdst:718cc4, src0:d578c4, src1:d578c4 clamp
v_cmp_nlt_f32_e64       sdst:718cc4, src0:d578c4, src1:d578c4 clamp
v_cmp_o_f16_e64 sdst:718cc4, src0:d578c4, src1:d578c4 clamp
v_cmp_o_f32_e64 sdst:718cc4, src0:d578c4, src1:d578c4 clamp
v_cmp_tru_f16_e64       sdst:718cc4, src0:d578c4, src1:d578c4 clamp
v_cmp_tru_f32_e64       sdst:718cc4, src0:d578c4, src1:d578c4 clamp
v_cmp_u_f16_e64 sdst:718cc4, src0:d578c4, src1:d578c4 clamp
v_cmp_u_f32_e64 sdst:718cc4, src0:d578c4, src1:d578c4 clamp
```

## sdst:[718cc4](https://llvm.org/docs/AMDGPU/gfx940_sdst_718cc4.html), src0:[f73668](https://llvm.org/docs/AMDGPU/gfx940_src_f73668.html), src1:[f73668](https://llvm.org/docs/AMDGPU/gfx940_src_f73668.html) [clamp](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-clamp) (16 Instructions)
* sdst: `Size: 2 dwords:        s, flat_scratch, xnack_mask, vcc, ttmp`
* src0: `Size: 2 dwords:        v, s, flat_scratch, xnack_mask, vcc, ttmp, exec, vccz, execz, scc, constant`
* src1: `Size: 2 dwords:        v, s, flat_scratch, xnack_mask, vcc, ttmp, exec, vccz, execz, scc, constant`
```
v_cmp_eq_f64_e64        sdst:718cc4, src0:f73668, src1:f73668 clamp
v_cmp_f_f64_e64 sdst:718cc4, src0:f73668, src1:f73668 clamp
v_cmp_ge_f64_e64        sdst:718cc4, src0:f73668, src1:f73668 clamp
v_cmp_gt_f64_e64        sdst:718cc4, src0:f73668, src1:f73668 clamp
v_cmp_le_f64_e64        sdst:718cc4, src0:f73668, src1:f73668 clamp
v_cmp_lg_f64_e64        sdst:718cc4, src0:f73668, src1:f73668 clamp
v_cmp_lt_f64_e64        sdst:718cc4, src0:f73668, src1:f73668 clamp
v_cmp_neq_f64_e64       sdst:718cc4, src0:f73668, src1:f73668 clamp
v_cmp_nge_f64_e64       sdst:718cc4, src0:f73668, src1:f73668 clamp
v_cmp_ngt_f64_e64       sdst:718cc4, src0:f73668, src1:f73668 clamp
v_cmp_nle_f64_e64       sdst:718cc4, src0:f73668, src1:f73668 clamp
v_cmp_nlg_f64_e64       sdst:718cc4, src0:f73668, src1:f73668 clamp
v_cmp_nlt_f64_e64       sdst:718cc4, src0:f73668, src1:f73668 clamp
v_cmp_o_f64_e64 sdst:718cc4, src0:f73668, src1:f73668 clamp
v_cmp_tru_f64_e64       sdst:718cc4, src0:f73668, src1:f73668 clamp
v_cmp_u_f64_e64 sdst:718cc4, src0:f73668, src1:f73668 clamp
```

## sdst:[718cc4](https://llvm.org/docs/AMDGPU/gfx940_sdst_718cc4.html), src0:[d95796](https://llvm.org/docs/AMDGPU/gfx940_src_d95796.html), src1:[d95796](https://llvm.org/docs/AMDGPU/gfx940_src_d95796.html)  (16 Instructions)
* sdst: `Size: 2 dwords:        s, flat_scratch, xnack_mask, vcc, ttmp`
* src0: `Size: 1 dword: v, s, flat_scratch, xnack_mask, vcc, ttmp, m0, exec, vccz, execz, scc, iconst, ival`
* src1: `Size: 1 dword: v, s, flat_scratch, xnack_mask, vcc, ttmp, m0, exec, vccz, execz, scc, iconst, ival`
```
v_cmp_eq_i16_e64        sdst:718cc4, src0:d95796, src1:d95796
v_cmp_eq_u16_e64        sdst:718cc4, src0:d95796, src1:d95796
v_cmp_f_i16_e64 sdst:718cc4, src0:d95796, src1:d95796
v_cmp_f_u16_e64 sdst:718cc4, src0:d95796, src1:d95796
v_cmp_ge_i16_e64        sdst:718cc4, src0:d95796, src1:d95796
v_cmp_ge_u16_e64        sdst:718cc4, src0:d95796, src1:d95796
v_cmp_gt_i16_e64        sdst:718cc4, src0:d95796, src1:d95796
v_cmp_gt_u16_e64        sdst:718cc4, src0:d95796, src1:d95796
v_cmp_le_i16_e64        sdst:718cc4, src0:d95796, src1:d95796
v_cmp_le_u16_e64        sdst:718cc4, src0:d95796, src1:d95796
v_cmp_lt_i16_e64        sdst:718cc4, src0:d95796, src1:d95796
v_cmp_lt_u16_e64        sdst:718cc4, src0:d95796, src1:d95796
v_cmp_ne_i16_e64        sdst:718cc4, src0:d95796, src1:d95796
v_cmp_ne_u16_e64        sdst:718cc4, src0:d95796, src1:d95796
v_cmp_t_i16_e64 sdst:718cc4, src0:d95796, src1:d95796
v_cmp_t_u16_e64 sdst:718cc4, src0:d95796, src1:d95796
```

## sdst:[718cc4](https://llvm.org/docs/AMDGPU/gfx940_sdst_718cc4.html), src0:[d578c4](https://llvm.org/docs/AMDGPU/gfx940_src_d578c4.html), src1:[d578c4](https://llvm.org/docs/AMDGPU/gfx940_src_d578c4.html)  (16 Instructions)
* sdst: `Size: 2 dwords:        s, flat_scratch, xnack_mask, vcc, ttmp`
* src0: `Size: 1 dword: v, s, flat_scratch, xnack_mask, vcc, ttmp, m0, exec, vccz, execz, scc, constant`
* src1: `Size: 1 dword: v, s, flat_scratch, xnack_mask, vcc, ttmp, m0, exec, vccz, execz, scc, constant`
```
v_cmp_eq_i32_e64        sdst:718cc4, src0:d578c4, src1:d578c4
v_cmp_eq_u32_e64        sdst:718cc4, src0:d578c4, src1:d578c4
v_cmp_f_i32_e64 sdst:718cc4, src0:d578c4, src1:d578c4
v_cmp_f_u32_e64 sdst:718cc4, src0:d578c4, src1:d578c4
v_cmp_ge_i32_e64        sdst:718cc4, src0:d578c4, src1:d578c4
v_cmp_ge_u32_e64        sdst:718cc4, src0:d578c4, src1:d578c4
v_cmp_gt_i32_e64        sdst:718cc4, src0:d578c4, src1:d578c4
v_cmp_gt_u32_e64        sdst:718cc4, src0:d578c4, src1:d578c4
v_cmp_le_i32_e64        sdst:718cc4, src0:d578c4, src1:d578c4
v_cmp_le_u32_e64        sdst:718cc4, src0:d578c4, src1:d578c4
v_cmp_lt_i32_e64        sdst:718cc4, src0:d578c4, src1:d578c4
v_cmp_lt_u32_e64        sdst:718cc4, src0:d578c4, src1:d578c4
v_cmp_ne_i32_e64        sdst:718cc4, src0:d578c4, src1:d578c4
v_cmp_ne_u32_e64        sdst:718cc4, src0:d578c4, src1:d578c4
v_cmp_t_i32_e64 sdst:718cc4, src0:d578c4, src1:d578c4
v_cmp_t_u32_e64 sdst:718cc4, src0:d578c4, src1:d578c4
```

## sdst:[718cc4](https://llvm.org/docs/AMDGPU/gfx940_sdst_718cc4.html), src0:[f73668](https://llvm.org/docs/AMDGPU/gfx940_src_f73668.html), src1:[f73668](https://llvm.org/docs/AMDGPU/gfx940_src_f73668.html)  (16 Instructions)
* sdst: `Size: 2 dwords:        s, flat_scratch, xnack_mask, vcc, ttmp`
* src0: `Size: 2 dwords:        v, s, flat_scratch, xnack_mask, vcc, ttmp, exec, vccz, execz, scc, constant`
* src1: `Size: 2 dwords:        v, s, flat_scratch, xnack_mask, vcc, ttmp, exec, vccz, execz, scc, constant`
```
v_cmp_eq_i64_e64        sdst:718cc4, src0:f73668, src1:f73668
v_cmp_eq_u64_e64        sdst:718cc4, src0:f73668, src1:f73668
v_cmp_f_i64_e64 sdst:718cc4, src0:f73668, src1:f73668
v_cmp_f_u64_e64 sdst:718cc4, src0:f73668, src1:f73668
v_cmp_ge_i64_e64        sdst:718cc4, src0:f73668, src1:f73668
v_cmp_ge_u64_e64        sdst:718cc4, src0:f73668, src1:f73668
v_cmp_gt_i64_e64        sdst:718cc4, src0:f73668, src1:f73668
v_cmp_gt_u64_e64        sdst:718cc4, src0:f73668, src1:f73668
v_cmp_le_i64_e64        sdst:718cc4, src0:f73668, src1:f73668
v_cmp_le_u64_e64        sdst:718cc4, src0:f73668, src1:f73668
v_cmp_lt_i64_e64        sdst:718cc4, src0:f73668, src1:f73668
v_cmp_lt_u64_e64        sdst:718cc4, src0:f73668, src1:f73668
v_cmp_ne_i64_e64        sdst:718cc4, src0:f73668, src1:f73668
v_cmp_ne_u64_e64        sdst:718cc4, src0:f73668, src1:f73668
v_cmp_t_i64_e64 sdst:718cc4, src0:f73668, src1:f73668
v_cmp_t_u64_e64 sdst:718cc4, src0:f73668, src1:f73668
```

## sdst:[a319e6](https://llvm.org/docs/AMDGPU/gfx940_sdst_a319e6.html), src0:[d578c4](https://llvm.org/docs/AMDGPU/gfx940_src_d578c4.html), src1:[d578c4:b32](https://llvm.org/docs/AMDGPU/gfx940_src_d578c4.html)  (2 Instructions)
* sdst: `Size: 2 dwords:        s, flat_scratch, xnack_mask, vcc, ttmp, exec`
* src0: `Size: 1 dword: v, s, flat_scratch, xnack_mask, vcc, ttmp, m0, exec, vccz, execz, scc, constant`
* src1: `Size: 1 dword: v, s, flat_scratch, xnack_mask, vcc, ttmp, m0, exec, vccz, execz, scc, constant`
```
v_cmpx_class_f16_e64    sdst:a319e6, src0:d578c4, src1:d578c4:b32
v_cmpx_class_f32_e64    sdst:a319e6, src0:d578c4, src1:d578c4:b32
```

## sdst:[a319e6](https://llvm.org/docs/AMDGPU/gfx940_sdst_a319e6.html), src0:[f73668](https://llvm.org/docs/AMDGPU/gfx940_src_f73668.html), src1:[d578c4:b32](https://llvm.org/docs/AMDGPU/gfx940_src_d578c4.html)  (1 Instructions)
* sdst: `Size: 2 dwords:        s, flat_scratch, xnack_mask, vcc, ttmp, exec`
* src0: `Size: 2 dwords:        v, s, flat_scratch, xnack_mask, vcc, ttmp, exec, vccz, execz, scc, constant`
* src1: `Size: 1 dword: v, s, flat_scratch, xnack_mask, vcc, ttmp, m0, exec, vccz, execz, scc, constant`
```
v_cmpx_class_f64_e64    sdst:a319e6, src0:f73668, src1:d578c4:b32
```

## sdst:[a319e6](https://llvm.org/docs/AMDGPU/gfx940_sdst_a319e6.html), src0:[d578c4](https://llvm.org/docs/AMDGPU/gfx940_src_d578c4.html), src1:[d578c4](https://llvm.org/docs/AMDGPU/gfx940_src_d578c4.html) [clamp](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-clamp) (32 Instructions)
* sdst: `Size: 2 dwords:        s, flat_scratch, xnack_mask, vcc, ttmp, exec`
* src0: `Size: 1 dword: v, s, flat_scratch, xnack_mask, vcc, ttmp, m0, exec, vccz, execz, scc, constant`
* src1: `Size: 1 dword: v, s, flat_scratch, xnack_mask, vcc, ttmp, m0, exec, vccz, execz, scc, constant`
```
v_cmpx_eq_f16_e64       sdst:a319e6, src0:d578c4, src1:d578c4 clamp
v_cmpx_eq_f32_e64       sdst:a319e6, src0:d578c4, src1:d578c4 clamp
v_cmpx_f_f16_e64        sdst:a319e6, src0:d578c4, src1:d578c4 clamp
v_cmpx_f_f32_e64        sdst:a319e6, src0:d578c4, src1:d578c4 clamp
v_cmpx_ge_f16_e64       sdst:a319e6, src0:d578c4, src1:d578c4 clamp
v_cmpx_ge_f32_e64       sdst:a319e6, src0:d578c4, src1:d578c4 clamp
v_cmpx_gt_f16_e64       sdst:a319e6, src0:d578c4, src1:d578c4 clamp
v_cmpx_gt_f32_e64       sdst:a319e6, src0:d578c4, src1:d578c4 clamp
v_cmpx_le_f16_e64       sdst:a319e6, src0:d578c4, src1:d578c4 clamp
v_cmpx_le_f32_e64       sdst:a319e6, src0:d578c4, src1:d578c4 clamp
v_cmpx_lg_f16_e64       sdst:a319e6, src0:d578c4, src1:d578c4 clamp
v_cmpx_lg_f32_e64       sdst:a319e6, src0:d578c4, src1:d578c4 clamp
v_cmpx_lt_f16_e64       sdst:a319e6, src0:d578c4, src1:d578c4 clamp
v_cmpx_lt_f32_e64       sdst:a319e6, src0:d578c4, src1:d578c4 clamp
v_cmpx_neq_f16_e64      sdst:a319e6, src0:d578c4, src1:d578c4 clamp
v_cmpx_neq_f32_e64      sdst:a319e6, src0:d578c4, src1:d578c4 clamp
v_cmpx_nge_f16_e64      sdst:a319e6, src0:d578c4, src1:d578c4 clamp
v_cmpx_nge_f32_e64      sdst:a319e6, src0:d578c4, src1:d578c4 clamp
v_cmpx_ngt_f16_e64      sdst:a319e6, src0:d578c4, src1:d578c4 clamp
v_cmpx_ngt_f32_e64      sdst:a319e6, src0:d578c4, src1:d578c4 clamp
v_cmpx_nle_f16_e64      sdst:a319e6, src0:d578c4, src1:d578c4 clamp
v_cmpx_nle_f32_e64      sdst:a319e6, src0:d578c4, src1:d578c4 clamp
v_cmpx_nlg_f16_e64      sdst:a319e6, src0:d578c4, src1:d578c4 clamp
v_cmpx_nlg_f32_e64      sdst:a319e6, src0:d578c4, src1:d578c4 clamp
v_cmpx_nlt_f16_e64      sdst:a319e6, src0:d578c4, src1:d578c4 clamp
v_cmpx_nlt_f32_e64      sdst:a319e6, src0:d578c4, src1:d578c4 clamp
v_cmpx_o_f16_e64        sdst:a319e6, src0:d578c4, src1:d578c4 clamp
v_cmpx_o_f32_e64        sdst:a319e6, src0:d578c4, src1:d578c4 clamp
v_cmpx_tru_f16_e64      sdst:a319e6, src0:d578c4, src1:d578c4 clamp
v_cmpx_tru_f32_e64      sdst:a319e6, src0:d578c4, src1:d578c4 clamp
v_cmpx_u_f16_e64        sdst:a319e6, src0:d578c4, src1:d578c4 clamp
v_cmpx_u_f32_e64        sdst:a319e6, src0:d578c4, src1:d578c4 clamp
```

## sdst:[a319e6](https://llvm.org/docs/AMDGPU/gfx940_sdst_a319e6.html), src0:[f73668](https://llvm.org/docs/AMDGPU/gfx940_src_f73668.html), src1:[f73668](https://llvm.org/docs/AMDGPU/gfx940_src_f73668.html) [clamp](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-clamp) (16 Instructions)
* sdst: `Size: 2 dwords:        s, flat_scratch, xnack_mask, vcc, ttmp, exec`
* src0: `Size: 2 dwords:        v, s, flat_scratch, xnack_mask, vcc, ttmp, exec, vccz, execz, scc, constant`
* src1: `Size: 2 dwords:        v, s, flat_scratch, xnack_mask, vcc, ttmp, exec, vccz, execz, scc, constant`
```
v_cmpx_eq_f64_e64       sdst:a319e6, src0:f73668, src1:f73668 clamp
v_cmpx_f_f64_e64        sdst:a319e6, src0:f73668, src1:f73668 clamp
v_cmpx_ge_f64_e64       sdst:a319e6, src0:f73668, src1:f73668 clamp
v_cmpx_gt_f64_e64       sdst:a319e6, src0:f73668, src1:f73668 clamp
v_cmpx_le_f64_e64       sdst:a319e6, src0:f73668, src1:f73668 clamp
v_cmpx_lg_f64_e64       sdst:a319e6, src0:f73668, src1:f73668 clamp
v_cmpx_lt_f64_e64       sdst:a319e6, src0:f73668, src1:f73668 clamp
v_cmpx_neq_f64_e64      sdst:a319e6, src0:f73668, src1:f73668 clamp
v_cmpx_nge_f64_e64      sdst:a319e6, src0:f73668, src1:f73668 clamp
v_cmpx_ngt_f64_e64      sdst:a319e6, src0:f73668, src1:f73668 clamp
v_cmpx_nle_f64_e64      sdst:a319e6, src0:f73668, src1:f73668 clamp
v_cmpx_nlg_f64_e64      sdst:a319e6, src0:f73668, src1:f73668 clamp
v_cmpx_nlt_f64_e64      sdst:a319e6, src0:f73668, src1:f73668 clamp
v_cmpx_o_f64_e64        sdst:a319e6, src0:f73668, src1:f73668 clamp
v_cmpx_tru_f64_e64      sdst:a319e6, src0:f73668, src1:f73668 clamp
v_cmpx_u_f64_e64        sdst:a319e6, src0:f73668, src1:f73668 clamp
```

## sdst:[a319e6](https://llvm.org/docs/AMDGPU/gfx940_sdst_a319e6.html), src0:[d95796](https://llvm.org/docs/AMDGPU/gfx940_src_d95796.html), src1:[d95796](https://llvm.org/docs/AMDGPU/gfx940_src_d95796.html)  (16 Instructions)
* sdst: `Size: 2 dwords:        s, flat_scratch, xnack_mask, vcc, ttmp, exec`
* src0: `Size: 1 dword: v, s, flat_scratch, xnack_mask, vcc, ttmp, m0, exec, vccz, execz, scc, iconst, ival`
* src1: `Size: 1 dword: v, s, flat_scratch, xnack_mask, vcc, ttmp, m0, exec, vccz, execz, scc, iconst, ival`
```
v_cmpx_eq_i16_e64       sdst:a319e6, src0:d95796, src1:d95796
v_cmpx_eq_u16_e64       sdst:a319e6, src0:d95796, src1:d95796
v_cmpx_f_i16_e64        sdst:a319e6, src0:d95796, src1:d95796
v_cmpx_f_u16_e64        sdst:a319e6, src0:d95796, src1:d95796
v_cmpx_ge_i16_e64       sdst:a319e6, src0:d95796, src1:d95796
v_cmpx_ge_u16_e64       sdst:a319e6, src0:d95796, src1:d95796
v_cmpx_gt_i16_e64       sdst:a319e6, src0:d95796, src1:d95796
v_cmpx_gt_u16_e64       sdst:a319e6, src0:d95796, src1:d95796
v_cmpx_le_i16_e64       sdst:a319e6, src0:d95796, src1:d95796
v_cmpx_le_u16_e64       sdst:a319e6, src0:d95796, src1:d95796
v_cmpx_lt_i16_e64       sdst:a319e6, src0:d95796, src1:d95796
v_cmpx_lt_u16_e64       sdst:a319e6, src0:d95796, src1:d95796
v_cmpx_ne_i16_e64       sdst:a319e6, src0:d95796, src1:d95796
v_cmpx_ne_u16_e64       sdst:a319e6, src0:d95796, src1:d95796
v_cmpx_t_i16_e64        sdst:a319e6, src0:d95796, src1:d95796
v_cmpx_t_u16_e64        sdst:a319e6, src0:d95796, src1:d95796
```

## sdst:[a319e6](https://llvm.org/docs/AMDGPU/gfx940_sdst_a319e6.html), src0:[d578c4](https://llvm.org/docs/AMDGPU/gfx940_src_d578c4.html), src1:[d578c4](https://llvm.org/docs/AMDGPU/gfx940_src_d578c4.html)  (16 Instructions)
* sdst: `Size: 2 dwords:        s, flat_scratch, xnack_mask, vcc, ttmp, exec`
* src0: `Size: 1 dword: v, s, flat_scratch, xnack_mask, vcc, ttmp, m0, exec, vccz, execz, scc, constant`
* src1: `Size: 1 dword: v, s, flat_scratch, xnack_mask, vcc, ttmp, m0, exec, vccz, execz, scc, constant`
```
v_cmpx_eq_i32_e64       sdst:a319e6, src0:d578c4, src1:d578c4
v_cmpx_eq_u32_e64       sdst:a319e6, src0:d578c4, src1:d578c4
v_cmpx_f_i32_e64        sdst:a319e6, src0:d578c4, src1:d578c4
v_cmpx_f_u32_e64        sdst:a319e6, src0:d578c4, src1:d578c4
v_cmpx_ge_i32_e64       sdst:a319e6, src0:d578c4, src1:d578c4
v_cmpx_ge_u32_e64       sdst:a319e6, src0:d578c4, src1:d578c4
v_cmpx_gt_i32_e64       sdst:a319e6, src0:d578c4, src1:d578c4
v_cmpx_gt_u32_e64       sdst:a319e6, src0:d578c4, src1:d578c4
v_cmpx_le_i32_e64       sdst:a319e6, src0:d578c4, src1:d578c4
v_cmpx_le_u32_e64       sdst:a319e6, src0:d578c4, src1:d578c4
v_cmpx_lt_i32_e64       sdst:a319e6, src0:d578c4, src1:d578c4
v_cmpx_lt_u32_e64       sdst:a319e6, src0:d578c4, src1:d578c4
v_cmpx_ne_i32_e64       sdst:a319e6, src0:d578c4, src1:d578c4
v_cmpx_ne_u32_e64       sdst:a319e6, src0:d578c4, src1:d578c4
v_cmpx_t_i32_e64        sdst:a319e6, src0:d578c4, src1:d578c4
v_cmpx_t_u32_e64        sdst:a319e6, src0:d578c4, src1:d578c4
```

## sdst:[a319e6](https://llvm.org/docs/AMDGPU/gfx940_sdst_a319e6.html), src0:[f73668](https://llvm.org/docs/AMDGPU/gfx940_src_f73668.html), src1:[f73668](https://llvm.org/docs/AMDGPU/gfx940_src_f73668.html)  (16 Instructions)
* sdst: `Size: 2 dwords:        s, flat_scratch, xnack_mask, vcc, ttmp, exec`
* src0: `Size: 2 dwords:        v, s, flat_scratch, xnack_mask, vcc, ttmp, exec, vccz, execz, scc, constant`
* src1: `Size: 2 dwords:        v, s, flat_scratch, xnack_mask, vcc, ttmp, exec, vccz, execz, scc, constant`
```
v_cmpx_eq_i64_e64       sdst:a319e6, src0:f73668, src1:f73668
v_cmpx_eq_u64_e64       sdst:a319e6, src0:f73668, src1:f73668
v_cmpx_f_i64_e64        sdst:a319e6, src0:f73668, src1:f73668
v_cmpx_f_u64_e64        sdst:a319e6, src0:f73668, src1:f73668
v_cmpx_ge_i64_e64       sdst:a319e6, src0:f73668, src1:f73668
v_cmpx_ge_u64_e64       sdst:a319e6, src0:f73668, src1:f73668
v_cmpx_gt_i64_e64       sdst:a319e6, src0:f73668, src1:f73668
v_cmpx_gt_u64_e64       sdst:a319e6, src0:f73668, src1:f73668
v_cmpx_le_i64_e64       sdst:a319e6, src0:f73668, src1:f73668
v_cmpx_le_u64_e64       sdst:a319e6, src0:f73668, src1:f73668
v_cmpx_lt_i64_e64       sdst:a319e6, src0:f73668, src1:f73668
v_cmpx_lt_u64_e64       sdst:a319e6, src0:f73668, src1:f73668
v_cmpx_ne_i64_e64       sdst:a319e6, src0:f73668, src1:f73668
v_cmpx_ne_u64_e64       sdst:a319e6, src0:f73668, src1:f73668
v_cmpx_t_i64_e64        sdst:a319e6, src0:f73668, src1:f73668
v_cmpx_t_u64_e64        sdst:a319e6, src0:f73668, src1:f73668
```

## vdst:[89680f:bf8x4](https://llvm.org/docs/AMDGPU/gfx940_vdst_89680f.html), src0:[d578c4:m](https://llvm.org/docs/AMDGPU/gfx940_src_d578c4.html), src1:[d578c4:m](https://llvm.org/docs/AMDGPU/gfx940_src_d578c4.html) [op_sel](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-vop3-op-sel) (1 Instructions)
* vdst: `Size: 1 dword: v`
* src0: `Size: 1 dword: v, s, flat_scratch, xnack_mask, vcc, ttmp, m0, exec, vccz, execz, scc, constant`
* src1: `Size: 1 dword: v, s, flat_scratch, xnack_mask, vcc, ttmp, m0, exec, vccz, execz, scc, constant`
```
v_cvt_pk_bf8_f32        vdst:89680f:bf8x4, src0:d578c4:m, src1:d578c4:m op_sel
```

## vdst:[89680f:f8x4](https://llvm.org/docs/AMDGPU/gfx940_vdst_89680f.html), src0:[d578c4:m](https://llvm.org/docs/AMDGPU/gfx940_src_d578c4.html), src1:[d578c4:m](https://llvm.org/docs/AMDGPU/gfx940_src_d578c4.html) [op_sel](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-vop3-op-sel) (1 Instructions)
* vdst: `Size: 1 dword: v`
* src0: `Size: 1 dword: v, s, flat_scratch, xnack_mask, vcc, ttmp, m0, exec, vccz, execz, scc, constant`
* src1: `Size: 1 dword: v, s, flat_scratch, xnack_mask, vcc, ttmp, m0, exec, vccz, execz, scc, constant`
```
v_cvt_pk_fp8_f32        vdst:89680f:f8x4, src0:d578c4:m, src1:d578c4:m op_sel
```

## vdst:[89680f](https://llvm.org/docs/AMDGPU/gfx940_vdst_89680f.html), src0:[d578c4:i32](https://llvm.org/docs/AMDGPU/gfx940_src_d578c4.html), src1:[d578c4:i32](https://llvm.org/docs/AMDGPU/gfx940_src_d578c4.html)  (1 Instructions)
* vdst: `Size: 1 dword: v`
* src0: `Size: 1 dword: v, s, flat_scratch, xnack_mask, vcc, ttmp, m0, exec, vccz, execz, scc, constant`
* src1: `Size: 1 dword: v, s, flat_scratch, xnack_mask, vcc, ttmp, m0, exec, vccz, execz, scc, constant`
```
v_cvt_pk_i16_i32        vdst:89680f, src0:d578c4:i32, src1:d578c4:i32
```

## vdst:[89680f](https://llvm.org/docs/AMDGPU/gfx940_vdst_89680f.html), src0:[d578c4:u32](https://llvm.org/docs/AMDGPU/gfx940_src_d578c4.html), src1:[d578c4:u32](https://llvm.org/docs/AMDGPU/gfx940_src_d578c4.html)  (1 Instructions)
* vdst: `Size: 1 dword: v`
* src0: `Size: 1 dword: v, s, flat_scratch, xnack_mask, vcc, ttmp, m0, exec, vccz, execz, scc, constant`
* src1: `Size: 1 dword: v, s, flat_scratch, xnack_mask, vcc, ttmp, m0, exec, vccz, execz, scc, constant`
```
v_cvt_pk_u16_u32        vdst:89680f, src0:d578c4:u32, src1:d578c4:u32
```

## vdst:[89680f:b32](https://llvm.org/docs/AMDGPU/gfx940_vdst_89680f.html), src0:[d578c4:m](https://llvm.org/docs/AMDGPU/gfx940_src_d578c4.html), src1:[d578c4:u32](https://llvm.org/docs/AMDGPU/gfx940_src_d578c4.html)  (1 Instructions)
* vdst: `Size: 1 dword: v`
* src0: `Size: 1 dword: v, s, flat_scratch, xnack_mask, vcc, ttmp, m0, exec, vccz, execz, scc, constant`
* src1: `Size: 1 dword: v, s, flat_scratch, xnack_mask, vcc, ttmp, m0, exec, vccz, execz, scc, constant`
```
v_cvt_pkaccum_u8_f32    vdst:89680f:b32, src0:d578c4:m, src1:d578c4:u32
```

## vdst:[89680f](https://llvm.org/docs/AMDGPU/gfx940_vdst_89680f.html), src0:[d578c4:m](https://llvm.org/docs/AMDGPU/gfx940_src_d578c4.html), src1:[d578c4:m](https://llvm.org/docs/AMDGPU/gfx940_src_d578c4.html) [op_sel](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-vop3-op-sel) (2 Instructions)
* vdst: `Size: 1 dword: v`
* src0: `Size: 1 dword: v, s, flat_scratch, xnack_mask, vcc, ttmp, m0, exec, vccz, execz, scc, constant`
* src1: `Size: 1 dword: v, s, flat_scratch, xnack_mask, vcc, ttmp, m0, exec, vccz, execz, scc, constant`
```
v_cvt_pknorm_i16_f16    vdst:89680f, src0:d578c4:m, src1:d578c4:m op_sel
v_cvt_pknorm_u16_f16    vdst:89680f, src0:d578c4:m, src1:d578c4:m op_sel
```

## vdst:[89680f](https://llvm.org/docs/AMDGPU/gfx940_vdst_89680f.html), src0:[d578c4:m](https://llvm.org/docs/AMDGPU/gfx940_src_d578c4.html), src1:[d578c4:m](https://llvm.org/docs/AMDGPU/gfx940_src_d578c4.html)  (3 Instructions)
* vdst: `Size: 1 dword: v`
* src0: `Size: 1 dword: v, s, flat_scratch, xnack_mask, vcc, ttmp, m0, exec, vccz, execz, scc, constant`
* src1: `Size: 1 dword: v, s, flat_scratch, xnack_mask, vcc, ttmp, m0, exec, vccz, execz, scc, constant`
```
v_cvt_pknorm_i16_f32    vdst:89680f, src0:d578c4:m, src1:d578c4:m
v_cvt_pknorm_u16_f32    vdst:89680f, src0:d578c4:m, src1:d578c4:m
v_cvt_pkrtz_f16_f32     vdst:89680f, src0:d578c4:m, src1:d578c4:m
```

## vdst:[89680f:bf8x4](https://llvm.org/docs/AMDGPU/gfx940_vdst_89680f.html), src0:[d578c4](https://llvm.org/docs/AMDGPU/gfx940_src_d578c4.html), src1:[d578c4:u32](https://llvm.org/docs/AMDGPU/gfx940_src_d578c4.html) [op_sel](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-vop3-op-sel) (1 Instructions)
* vdst: `Size: 1 dword: v`
* src0: `Size: 1 dword: v, s, flat_scratch, xnack_mask, vcc, ttmp, m0, exec, vccz, execz, scc, constant`
* src1: `Size: 1 dword: v, s, flat_scratch, xnack_mask, vcc, ttmp, m0, exec, vccz, execz, scc, constant`
```
v_cvt_sr_bf8_f32        vdst:89680f:bf8x4, src0:d578c4, src1:d578c4:u32 op_sel
```

## vdst:[89680f:f8x4](https://llvm.org/docs/AMDGPU/gfx940_vdst_89680f.html), src0:[d578c4](https://llvm.org/docs/AMDGPU/gfx940_src_d578c4.html), src1:[d578c4:u32](https://llvm.org/docs/AMDGPU/gfx940_src_d578c4.html) [op_sel](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-vop3-op-sel) (1 Instructions)
* vdst: `Size: 1 dword: v`
* src0: `Size: 1 dword: v, s, flat_scratch, xnack_mask, vcc, ttmp, m0, exec, vccz, execz, scc, constant`
* src1: `Size: 1 dword: v, s, flat_scratch, xnack_mask, vcc, ttmp, m0, exec, vccz, execz, scc, constant`
```
v_cvt_sr_fp8_f32        vdst:89680f:f8x4, src0:d578c4, src1:d578c4:u32 op_sel
```

## vdst:[89680f](https://llvm.org/docs/AMDGPU/gfx940_vdst_89680f.html), src0:[d578c4:m](https://llvm.org/docs/AMDGPU/gfx940_src_d578c4.html), src1:[d578c4:m](https://llvm.org/docs/AMDGPU/gfx940_src_d578c4.html) [clamp](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-clamp), [omod](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-omod) (1 Instructions)
* vdst: `Size: 1 dword: v`
* src0: `Size: 1 dword: v, s, flat_scratch, xnack_mask, vcc, ttmp, m0, exec, vccz, execz, scc, constant`
* src1: `Size: 1 dword: v, s, flat_scratch, xnack_mask, vcc, ttmp, m0, exec, vccz, execz, scc, constant`
```
v_dot2c_f32_f16_e64     vdst:89680f, src0:d578c4:m, src1:d578c4:m clamp omod
```

## vdst:[89680f](https://llvm.org/docs/AMDGPU/gfx940_vdst_89680f.html), src0:[d578c4:i16x2](https://llvm.org/docs/AMDGPU/gfx940_src_d578c4.html), src1:[d578c4:i16x2](https://llvm.org/docs/AMDGPU/gfx940_src_d578c4.html) [clamp](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-clamp) (1 Instructions)
* vdst: `Size: 1 dword: v`
* src0: `Size: 1 dword: v, s, flat_scratch, xnack_mask, vcc, ttmp, m0, exec, vccz, execz, scc, constant`
* src1: `Size: 1 dword: v, s, flat_scratch, xnack_mask, vcc, ttmp, m0, exec, vccz, execz, scc, constant`
```
v_dot2c_i32_i16_e64     vdst:89680f, src0:d578c4:i16x2, src1:d578c4:i16x2 clamp
```

## vdst:[89680f](https://llvm.org/docs/AMDGPU/gfx940_vdst_89680f.html), src0:[d578c4:i8x4](https://llvm.org/docs/AMDGPU/gfx940_src_d578c4.html), src1:[d578c4:i8x4](https://llvm.org/docs/AMDGPU/gfx940_src_d578c4.html) [clamp](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-clamp) (1 Instructions)
* vdst: `Size: 1 dword: v`
* src0: `Size: 1 dword: v, s, flat_scratch, xnack_mask, vcc, ttmp, m0, exec, vccz, execz, scc, constant`
* src1: `Size: 1 dword: v, s, flat_scratch, xnack_mask, vcc, ttmp, m0, exec, vccz, execz, scc, constant`
```
v_dot4c_i32_i8_e64      vdst:89680f, src0:d578c4:i8x4, src1:d578c4:i8x4 clamp
```

## vdst:[89680f](https://llvm.org/docs/AMDGPU/gfx940_vdst_89680f.html), src0:[d578c4:i4x8](https://llvm.org/docs/AMDGPU/gfx940_src_d578c4.html), src1:[d578c4:i4x8](https://llvm.org/docs/AMDGPU/gfx940_src_d578c4.html) [clamp](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-clamp) (1 Instructions)
* vdst: `Size: 1 dword: v`
* src0: `Size: 1 dword: v, s, flat_scratch, xnack_mask, vcc, ttmp, m0, exec, vccz, execz, scc, constant`
* src1: `Size: 1 dword: v, s, flat_scratch, xnack_mask, vcc, ttmp, m0, exec, vccz, execz, scc, constant`
```
v_dot8c_i32_i4_e64      vdst:89680f, src0:d578c4:i4x8, src1:d578c4:i4x8 clamp
```

## vdst:[89680f](https://llvm.org/docs/AMDGPU/gfx940_vdst_89680f.html), src0:[d578c4](https://llvm.org/docs/AMDGPU/gfx940_src_d578c4.html), src1:[d578c4:i16](https://llvm.org/docs/AMDGPU/gfx940_src_d578c4.html) [clamp](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-clamp), [omod](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-omod) (1 Instructions)
* vdst: `Size: 1 dword: v`
* src0: `Size: 1 dword: v, s, flat_scratch, xnack_mask, vcc, ttmp, m0, exec, vccz, execz, scc, constant`
* src1: `Size: 1 dword: v, s, flat_scratch, xnack_mask, vcc, ttmp, m0, exec, vccz, execz, scc, constant`
```
v_ldexp_f16_e64 vdst:89680f, src0:d578c4, src1:d578c4:i16 clamp omod
```

## vdst:[89680f](https://llvm.org/docs/AMDGPU/gfx940_vdst_89680f.html), src0:[d578c4](https://llvm.org/docs/AMDGPU/gfx940_src_d578c4.html), src1:[d578c4:i32](https://llvm.org/docs/AMDGPU/gfx940_src_d578c4.html) [clamp](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-clamp), [omod](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-omod) (1 Instructions)
* vdst: `Size: 1 dword: v`
* src0: `Size: 1 dword: v, s, flat_scratch, xnack_mask, vcc, ttmp, m0, exec, vccz, execz, scc, constant`
* src1: `Size: 1 dword: v, s, flat_scratch, xnack_mask, vcc, ttmp, m0, exec, vccz, execz, scc, constant`
```
v_ldexp_f32     vdst:89680f, src0:d578c4, src1:d578c4:i32 clamp omod
```

## vdst:[bdb32f](https://llvm.org/docs/AMDGPU/gfx940_vdst_bdb32f.html), src0:[f73668](https://llvm.org/docs/AMDGPU/gfx940_src_f73668.html), src1:[d578c4:i32](https://llvm.org/docs/AMDGPU/gfx940_src_d578c4.html) [clamp](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-clamp), [omod](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-omod) (1 Instructions)
* vdst: `Size: 2 dwords:        v`
* src0: `Size: 2 dwords:        v, s, flat_scratch, xnack_mask, vcc, ttmp, exec, vccz, execz, scc, constant`
* src1: `Size: 1 dword: v, s, flat_scratch, xnack_mask, vcc, ttmp, m0, exec, vccz, execz, scc, constant`
```
v_ldexp_f64     vdst:bdb32f, src0:f73668, src1:d578c4:i32 clamp omod
```

## vdst:[89680f](https://llvm.org/docs/AMDGPU/gfx940_vdst_89680f.html), src0:[d95796](https://llvm.org/docs/AMDGPU/gfx940_src_d95796.html), src1:[d95796](https://llvm.org/docs/AMDGPU/gfx940_src_d95796.html)  (5 Instructions)
* vdst: `Size: 1 dword: v`
* src0: `Size: 1 dword: v, s, flat_scratch, xnack_mask, vcc, ttmp, m0, exec, vccz, execz, scc, iconst, ival`
* src1: `Size: 1 dword: v, s, flat_scratch, xnack_mask, vcc, ttmp, m0, exec, vccz, execz, scc, iconst, ival`
```
v_max_i16_e64   vdst:89680f, src0:d95796, src1:d95796
v_max_u16_e64   vdst:89680f, src0:d95796, src1:d95796
v_min_i16_e64   vdst:89680f, src0:d95796, src1:d95796
v_min_u16_e64   vdst:89680f, src0:d95796, src1:d95796
v_mul_lo_u16_e64        vdst:89680f, src0:d95796, src1:d95796
```

## vdst:[89680f](https://llvm.org/docs/AMDGPU/gfx940_vdst_89680f.html), src0:[d578c4](https://llvm.org/docs/AMDGPU/gfx940_src_d578c4.html), src1:[d578c4](https://llvm.org/docs/AMDGPU/gfx940_src_d578c4.html) [op_sel](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-vop3-op-sel) (1 Instructions)
* vdst: `Size: 1 dword: v`
* src0: `Size: 1 dword: v, s, flat_scratch, xnack_mask, vcc, ttmp, m0, exec, vccz, execz, scc, constant`
* src1: `Size: 1 dword: v, s, flat_scratch, xnack_mask, vcc, ttmp, m0, exec, vccz, execz, scc, constant`
```
v_pack_b32_f16  vdst:89680f, src0:d578c4, src1:d578c4 op_sel
```

## sdst:[59204c](https://llvm.org/docs/AMDGPU/gfx940_sdst_59204c.html), vsrc0:[6802ce](https://llvm.org/docs/AMDGPU/gfx940_vsrc_6802ce.html), ssrc1:[57838b](https://llvm.org/docs/AMDGPU/gfx940_ssrc_57838b.html)  (1 Instructions)
* sdst: `Size: 1 dword: s, flat_scratch, xnack_mask, ttmp`
* vsrc0: `Size: 1 dword:        v`
* ssrc1: `Size: 1 dword:        s, flat_scratch, xnack_mask, vcc, ttmp, m0, iconst`
```
v_readlane_b32  sdst:59204c, vsrc0:6802ce, ssrc1:57838b
```

## vdst:[bdb32f](https://llvm.org/docs/AMDGPU/gfx940_vdst_bdb32f.html), src0:[f73668](https://llvm.org/docs/AMDGPU/gfx940_src_f73668.html), src1:[d578c4:u32](https://llvm.org/docs/AMDGPU/gfx940_src_d578c4.html) [clamp](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-clamp), [omod](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-omod) (1 Instructions)
* vdst: `Size: 2 dwords:        v`
* src0: `Size: 2 dwords:        v, s, flat_scratch, xnack_mask, vcc, ttmp, exec, vccz, execz, scc, constant`
* src1: `Size: 1 dword: v, s, flat_scratch, xnack_mask, vcc, ttmp, m0, exec, vccz, execz, scc, constant`
```
v_trig_preop_f64        vdst:bdb32f, src0:f73668, src1:d578c4:u32 clamp omod
```

## vdst:[89680f](https://llvm.org/docs/AMDGPU/gfx940_vdst_89680f.html), ssrc0:[4db4a9](https://llvm.org/docs/AMDGPU/gfx940_ssrc_4db4a9.html), ssrc1:[57838b](https://llvm.org/docs/AMDGPU/gfx940_ssrc_57838b.html)  (1 Instructions)
* vdst: `Size: 1 dword: v`
* ssrc0: `Size: 1 dword:        s, flat_scratch, xnack_mask, vcc, ttmp, m0, exec, vccz, execz, scc, constant`
* ssrc1: `Size: 1 dword:        s, flat_scratch, xnack_mask, vcc, ttmp, m0, iconst`
```
v_writelane_b32 vdst:89680f, ssrc0:4db4a9, ssrc1:57838b
```

## vdst:[89680f](https://llvm.org/docs/AMDGPU/gfx940_vdst_89680f.html), src0:[d578c4](https://llvm.org/docs/AMDGPU/gfx940_src_d578c4.html), src1:[d578c4](https://llvm.org/docs/AMDGPU/gfx940_src_d578c4.html), src2:[d578c4](https://llvm.org/docs/AMDGPU/gfx940_src_d578c4.html)  (15 Instructions)
* vdst: `Size: 1 dword: v`
* src0: `Size: 1 dword: v, s, flat_scratch, xnack_mask, vcc, ttmp, m0, exec, vccz, execz, scc, constant`
* src1: `Size: 1 dword: v, s, flat_scratch, xnack_mask, vcc, ttmp, m0, exec, vccz, execz, scc, constant`
* src2: `Size: 1 dword: v, s, flat_scratch, xnack_mask, vcc, ttmp, m0, exec, vccz, execz, scc, constant`
```
v_add3_u32      vdst:89680f, src0:d578c4, src1:d578c4, src2:d578c4
v_add_lshl_u32  vdst:89680f, src0:d578c4, src1:d578c4, src2:d578c4
v_and_or_b32    vdst:89680f, src0:d578c4, src1:d578c4, src2:d578c4
v_bfe_u32       vdst:89680f, src0:d578c4, src1:d578c4, src2:d578c4
v_bfi_b32       vdst:89680f, src0:d578c4, src1:d578c4, src2:d578c4
v_lshl_add_u32  vdst:89680f, src0:d578c4, src1:d578c4, src2:d578c4
v_max3_i32      vdst:89680f, src0:d578c4, src1:d578c4, src2:d578c4
v_max3_u32      vdst:89680f, src0:d578c4, src1:d578c4, src2:d578c4
v_med3_i32      vdst:89680f, src0:d578c4, src1:d578c4, src2:d578c4
v_med3_u32      vdst:89680f, src0:d578c4, src1:d578c4, src2:d578c4
v_min3_i32      vdst:89680f, src0:d578c4, src1:d578c4, src2:d578c4
v_min3_u32      vdst:89680f, src0:d578c4, src1:d578c4, src2:d578c4
v_or3_b32       vdst:89680f, src0:d578c4, src1:d578c4, src2:d578c4
v_perm_b32      vdst:89680f, src0:d578c4, src1:d578c4, src2:d578c4
v_xad_u32       vdst:89680f, src0:d578c4, src1:d578c4, src2:d578c4
```

## vdst:[89680f](https://llvm.org/docs/AMDGPU/gfx940_vdst_89680f.html), sdst:[718cc4](https://llvm.org/docs/AMDGPU/gfx940_sdst_718cc4.html), src0:[d578c4](https://llvm.org/docs/AMDGPU/gfx940_src_d578c4.html), src1:[d578c4](https://llvm.org/docs/AMDGPU/gfx940_src_d578c4.html) [clamp](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-clamp) (3 Instructions)
* vdst: `Size: 1 dword: v`
* sdst: `Size: 2 dwords:        s, flat_scratch, xnack_mask, vcc, ttmp`
* src0: `Size: 1 dword: v, s, flat_scratch, xnack_mask, vcc, ttmp, m0, exec, vccz, execz, scc, constant`
* src1: `Size: 1 dword: v, s, flat_scratch, xnack_mask, vcc, ttmp, m0, exec, vccz, execz, scc, constant`
```
v_add_co_u32_e64        vdst:89680f, sdst:718cc4, src0:d578c4, src1:d578c4 clamp
v_sub_co_u32_e64        vdst:89680f, sdst:718cc4, src0:d578c4, src1:d578c4 clamp
v_subrev_co_u32_e64     vdst:89680f, sdst:718cc4, src0:d578c4, src1:d578c4 clamp
```

## vdst:[89680f](https://llvm.org/docs/AMDGPU/gfx940_vdst_89680f.html), src0:[d578c4](https://llvm.org/docs/AMDGPU/gfx940_src_d578c4.html), src1:[d578c4](https://llvm.org/docs/AMDGPU/gfx940_src_d578c4.html), src2:[d95796:b16](https://llvm.org/docs/AMDGPU/gfx940_src_d95796.html)  (2 Instructions)
* vdst: `Size: 1 dword: v`
* src0: `Size: 1 dword: v, s, flat_scratch, xnack_mask, vcc, ttmp, m0, exec, vccz, execz, scc, constant`
* src1: `Size: 1 dword: v, s, flat_scratch, xnack_mask, vcc, ttmp, m0, exec, vccz, execz, scc, constant`
* src2: `Size: 1 dword: v, s, flat_scratch, xnack_mask, vcc, ttmp, m0, exec, vccz, execz, scc, iconst, ival`
```
v_alignbit_b32  vdst:89680f, src0:d578c4, src1:d578c4, src2:d95796:b16
v_alignbyte_b32 vdst:89680f, src0:d578c4, src1:d578c4, src2:d95796:b16
```

## vdst:[89680f](https://llvm.org/docs/AMDGPU/gfx940_vdst_89680f.html), src0:[d578c4](https://llvm.org/docs/AMDGPU/gfx940_src_d578c4.html), src1:[d578c4:u32](https://llvm.org/docs/AMDGPU/gfx940_src_d578c4.html), src2:[d578c4:u32](https://llvm.org/docs/AMDGPU/gfx940_src_d578c4.html)  (1 Instructions)
* vdst: `Size: 1 dword: v`
* src0: `Size: 1 dword: v, s, flat_scratch, xnack_mask, vcc, ttmp, m0, exec, vccz, execz, scc, constant`
* src1: `Size: 1 dword: v, s, flat_scratch, xnack_mask, vcc, ttmp, m0, exec, vccz, execz, scc, constant`
* src2: `Size: 1 dword: v, s, flat_scratch, xnack_mask, vcc, ttmp, m0, exec, vccz, execz, scc, constant`
```
v_bfe_i32       vdst:89680f, src0:d578c4, src1:d578c4:u32, src2:d578c4:u32
```

## vdst:[89680f](https://llvm.org/docs/AMDGPU/gfx940_vdst_89680f.html), src0:[d578c4](https://llvm.org/docs/AMDGPU/gfx940_src_d578c4.html), src1:[d578c4](https://llvm.org/docs/AMDGPU/gfx940_src_d578c4.html), ssrc2:[e9f591](https://llvm.org/docs/AMDGPU/gfx940_ssrc_e9f591.html)  (1 Instructions)
* vdst: `Size: 1 dword: v`
* src0: `Size: 1 dword: v, s, flat_scratch, xnack_mask, vcc, ttmp, m0, exec, vccz, execz, scc, constant`
* src1: `Size: 1 dword: v, s, flat_scratch, xnack_mask, vcc, ttmp, m0, exec, vccz, execz, scc, constant`
* ssrc2: `Size: 2 dwords:       s, flat_scratch, xnack_mask, vcc, ttmp`
```
v_cndmask_b32_e64       vdst:89680f, src0:d578c4, src1:d578c4, ssrc2:e9f591
```

## vdst:[89680f](https://llvm.org/docs/AMDGPU/gfx940_vdst_89680f.html), src0:[d578c4](https://llvm.org/docs/AMDGPU/gfx940_src_d578c4.html), src1:[d578c4](https://llvm.org/docs/AMDGPU/gfx940_src_d578c4.html), src2:[d578c4](https://llvm.org/docs/AMDGPU/gfx940_src_d578c4.html) [clamp](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-clamp), [omod](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-omod) (13 Instructions)
* vdst: `Size: 1 dword: v`
* src0: `Size: 1 dword: v, s, flat_scratch, xnack_mask, vcc, ttmp, m0, exec, vccz, execz, scc, constant`
* src1: `Size: 1 dword: v, s, flat_scratch, xnack_mask, vcc, ttmp, m0, exec, vccz, execz, scc, constant`
* src2: `Size: 1 dword: v, s, flat_scratch, xnack_mask, vcc, ttmp, m0, exec, vccz, execz, scc, constant`
```
v_cubeid_f32    vdst:89680f, src0:d578c4, src1:d578c4, src2:d578c4 clamp omod
v_cubema_f32    vdst:89680f, src0:d578c4, src1:d578c4, src2:d578c4 clamp omod
v_cubesc_f32    vdst:89680f, src0:d578c4, src1:d578c4, src2:d578c4 clamp omod
v_cubetc_f32    vdst:89680f, src0:d578c4, src1:d578c4, src2:d578c4 clamp omod
v_div_fixup_f32 vdst:89680f, src0:d578c4, src1:d578c4, src2:d578c4 clamp omod
v_div_fixup_legacy_f16  vdst:89680f, src0:d578c4, src1:d578c4, src2:d578c4 clamp omod
v_div_fmas_f32  vdst:89680f, src0:d578c4, src1:d578c4, src2:d578c4 clamp omod
v_fma_f32       vdst:89680f, src0:d578c4, src1:d578c4, src2:d578c4 clamp omod
v_fma_legacy_f16        vdst:89680f, src0:d578c4, src1:d578c4, src2:d578c4 clamp omod
v_mad_legacy_f16        vdst:89680f, src0:d578c4, src1:d578c4, src2:d578c4 clamp omod
v_max3_f32      vdst:89680f, src0:d578c4, src1:d578c4, src2:d578c4 clamp omod
v_med3_f32      vdst:89680f, src0:d578c4, src1:d578c4, src2:d578c4 clamp omod
v_min3_f32      vdst:89680f, src0:d578c4, src1:d578c4, src2:d578c4 clamp omod
```

## vdst:[89680f:b32](https://llvm.org/docs/AMDGPU/gfx940_vdst_89680f.html), src0:[d578c4:m](https://llvm.org/docs/AMDGPU/gfx940_src_d578c4.html), src1:[d578c4:u32](https://llvm.org/docs/AMDGPU/gfx940_src_d578c4.html), src2:[d578c4:u32](https://llvm.org/docs/AMDGPU/gfx940_src_d578c4.html)  (1 Instructions)
* vdst: `Size: 1 dword: v`
* src0: `Size: 1 dword: v, s, flat_scratch, xnack_mask, vcc, ttmp, m0, exec, vccz, execz, scc, constant`
* src1: `Size: 1 dword: v, s, flat_scratch, xnack_mask, vcc, ttmp, m0, exec, vccz, execz, scc, constant`
* src2: `Size: 1 dword: v, s, flat_scratch, xnack_mask, vcc, ttmp, m0, exec, vccz, execz, scc, constant`
```
v_cvt_pk_u8_f32 vdst:89680f:b32, src0:d578c4:m, src1:d578c4:u32, src2:d578c4:u32
```

## vdst:[89680f](https://llvm.org/docs/AMDGPU/gfx940_vdst_89680f.html), src0:[d578c4](https://llvm.org/docs/AMDGPU/gfx940_src_d578c4.html), src1:[d578c4](https://llvm.org/docs/AMDGPU/gfx940_src_d578c4.html), src2:[d578c4](https://llvm.org/docs/AMDGPU/gfx940_src_d578c4.html) [op_sel](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-vop3-op-sel), [clamp](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-clamp), [omod](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-omod) (6 Instructions)
* vdst: `Size: 1 dword: v`
* src0: `Size: 1 dword: v, s, flat_scratch, xnack_mask, vcc, ttmp, m0, exec, vccz, execz, scc, constant`
* src1: `Size: 1 dword: v, s, flat_scratch, xnack_mask, vcc, ttmp, m0, exec, vccz, execz, scc, constant`
* src2: `Size: 1 dword: v, s, flat_scratch, xnack_mask, vcc, ttmp, m0, exec, vccz, execz, scc, constant`
```
v_div_fixup_f16 vdst:89680f, src0:d578c4, src1:d578c4, src2:d578c4 op_sel clamp omod
v_fma_f16       vdst:89680f, src0:d578c4, src1:d578c4, src2:d578c4 op_sel clamp omod
v_mad_f16       vdst:89680f, src0:d578c4, src1:d578c4, src2:d578c4 op_sel clamp omod
v_max3_f16      vdst:89680f, src0:d578c4, src1:d578c4, src2:d578c4 op_sel clamp omod
v_med3_f16      vdst:89680f, src0:d578c4, src1:d578c4, src2:d578c4 op_sel clamp omod
v_min3_f16      vdst:89680f, src0:d578c4, src1:d578c4, src2:d578c4 op_sel clamp omod
```

## vdst:[bdb32f](https://llvm.org/docs/AMDGPU/gfx940_vdst_bdb32f.html), src0:[f73668](https://llvm.org/docs/AMDGPU/gfx940_src_f73668.html), src1:[f73668](https://llvm.org/docs/AMDGPU/gfx940_src_f73668.html), src2:[f73668](https://llvm.org/docs/AMDGPU/gfx940_src_f73668.html) [clamp](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-clamp), [omod](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-omod) (3 Instructions)
* vdst: `Size: 2 dwords:        v`
* src0: `Size: 2 dwords:        v, s, flat_scratch, xnack_mask, vcc, ttmp, exec, vccz, execz, scc, constant`
* src1: `Size: 2 dwords:        v, s, flat_scratch, xnack_mask, vcc, ttmp, exec, vccz, execz, scc, constant`
* src2: `Size: 2 dwords:        v, s, flat_scratch, xnack_mask, vcc, ttmp, exec, vccz, execz, scc, constant`
```
v_div_fixup_f64 vdst:bdb32f, src0:f73668, src1:f73668, src2:f73668 clamp omod
v_div_fmas_f64  vdst:bdb32f, src0:f73668, src1:f73668, src2:f73668 clamp omod
v_fma_f64       vdst:bdb32f, src0:f73668, src1:f73668, src2:f73668 clamp omod
```

## vdst:[89680f:u32](https://llvm.org/docs/AMDGPU/gfx940_vdst_89680f.html), src0:[d578c4:b32](https://llvm.org/docs/AMDGPU/gfx940_src_d578c4.html), src1:[d578c4:b32](https://llvm.org/docs/AMDGPU/gfx940_src_d578c4.html), src2:[d578c4:b32](https://llvm.org/docs/AMDGPU/gfx940_src_d578c4.html)  (1 Instructions)
* vdst: `Size: 1 dword: v`
* src0: `Size: 1 dword: v, s, flat_scratch, xnack_mask, vcc, ttmp, m0, exec, vccz, execz, scc, constant`
* src1: `Size: 1 dword: v, s, flat_scratch, xnack_mask, vcc, ttmp, m0, exec, vccz, execz, scc, constant`
* src2: `Size: 1 dword: v, s, flat_scratch, xnack_mask, vcc, ttmp, m0, exec, vccz, execz, scc, constant`
```
v_lerp_u8       vdst:89680f:u32, src0:d578c4:b32, src1:d578c4:b32, src2:d578c4:b32
```

## vdst:[bdb32f](https://llvm.org/docs/AMDGPU/gfx940_vdst_bdb32f.html), src0:[f73668](https://llvm.org/docs/AMDGPU/gfx940_src_f73668.html), src1:[d578c4:u32](https://llvm.org/docs/AMDGPU/gfx940_src_d578c4.html), src2:[f73668](https://llvm.org/docs/AMDGPU/gfx940_src_f73668.html)  (1 Instructions)
* vdst: `Size: 2 dwords:        v`
* src0: `Size: 2 dwords:        v, s, flat_scratch, xnack_mask, vcc, ttmp, exec, vccz, execz, scc, constant`
* src1: `Size: 1 dword: v, s, flat_scratch, xnack_mask, vcc, ttmp, m0, exec, vccz, execz, scc, constant`
* src2: `Size: 2 dwords:        v, s, flat_scratch, xnack_mask, vcc, ttmp, exec, vccz, execz, scc, constant`
```
v_lshl_add_u64  vdst:bdb32f, src0:f73668, src1:d578c4:u32, src2:f73668
```

## vdst:[89680f](https://llvm.org/docs/AMDGPU/gfx940_vdst_89680f.html), src0:[d578c4](https://llvm.org/docs/AMDGPU/gfx940_src_d578c4.html), src1:[d578c4:u32](https://llvm.org/docs/AMDGPU/gfx940_src_d578c4.html), src2:[d578c4](https://llvm.org/docs/AMDGPU/gfx940_src_d578c4.html)  (1 Instructions)
* vdst: `Size: 1 dword: v`
* src0: `Size: 1 dword: v, s, flat_scratch, xnack_mask, vcc, ttmp, m0, exec, vccz, execz, scc, constant`
* src1: `Size: 1 dword: v, s, flat_scratch, xnack_mask, vcc, ttmp, m0, exec, vccz, execz, scc, constant`
* src2: `Size: 1 dword: v, s, flat_scratch, xnack_mask, vcc, ttmp, m0, exec, vccz, execz, scc, constant`
```
v_lshl_or_b32   vdst:89680f, src0:d578c4, src1:d578c4:u32, src2:d578c4
```

## vdst:[89680f](https://llvm.org/docs/AMDGPU/gfx940_vdst_89680f.html), src0:[d95796](https://llvm.org/docs/AMDGPU/gfx940_src_d95796.html), src1:[d95796](https://llvm.org/docs/AMDGPU/gfx940_src_d95796.html), src2:[d95796](https://llvm.org/docs/AMDGPU/gfx940_src_d95796.html) [op_sel](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-vop3-op-sel), [clamp](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-clamp) (2 Instructions)
* vdst: `Size: 1 dword: v`
* src0: `Size: 1 dword: v, s, flat_scratch, xnack_mask, vcc, ttmp, m0, exec, vccz, execz, scc, iconst, ival`
* src1: `Size: 1 dword: v, s, flat_scratch, xnack_mask, vcc, ttmp, m0, exec, vccz, execz, scc, iconst, ival`
* src2: `Size: 1 dword: v, s, flat_scratch, xnack_mask, vcc, ttmp, m0, exec, vccz, execz, scc, iconst, ival`
```
v_mad_i16       vdst:89680f, src0:d95796, src1:d95796, src2:d95796 op_sel clamp
v_mad_u16       vdst:89680f, src0:d95796, src1:d95796, src2:d95796 op_sel clamp
```

## vdst:[89680f](https://llvm.org/docs/AMDGPU/gfx940_vdst_89680f.html), src0:[d95796](https://llvm.org/docs/AMDGPU/gfx940_src_d95796.html), src1:[d95796](https://llvm.org/docs/AMDGPU/gfx940_src_d95796.html), src2:[d578c4:i32](https://llvm.org/docs/AMDGPU/gfx940_src_d578c4.html) [op_sel](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-vop3-op-sel), [clamp](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-clamp) (1 Instructions)
* vdst: `Size: 1 dword: v`
* src0: `Size: 1 dword: v, s, flat_scratch, xnack_mask, vcc, ttmp, m0, exec, vccz, execz, scc, iconst, ival`
* src1: `Size: 1 dword: v, s, flat_scratch, xnack_mask, vcc, ttmp, m0, exec, vccz, execz, scc, iconst, ival`
* src2: `Size: 1 dword: v, s, flat_scratch, xnack_mask, vcc, ttmp, m0, exec, vccz, execz, scc, constant`
```
v_mad_i32_i16   vdst:89680f, src0:d95796, src1:d95796, src2:d578c4:i32 op_sel clamp
```

## vdst:[89680f](https://llvm.org/docs/AMDGPU/gfx940_vdst_89680f.html), src0:[d578c4](https://llvm.org/docs/AMDGPU/gfx940_src_d578c4.html), src1:[d578c4](https://llvm.org/docs/AMDGPU/gfx940_src_d578c4.html), src2:[d578c4:i32](https://llvm.org/docs/AMDGPU/gfx940_src_d578c4.html) [clamp](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-clamp) (1 Instructions)
* vdst: `Size: 1 dword: v`
* src0: `Size: 1 dword: v, s, flat_scratch, xnack_mask, vcc, ttmp, m0, exec, vccz, execz, scc, constant`
* src1: `Size: 1 dword: v, s, flat_scratch, xnack_mask, vcc, ttmp, m0, exec, vccz, execz, scc, constant`
* src2: `Size: 1 dword: v, s, flat_scratch, xnack_mask, vcc, ttmp, m0, exec, vccz, execz, scc, constant`
```
v_mad_i32_i24   vdst:89680f, src0:d578c4, src1:d578c4, src2:d578c4:i32 clamp
```

## vdst:[89680f](https://llvm.org/docs/AMDGPU/gfx940_vdst_89680f.html), src0:[d95796](https://llvm.org/docs/AMDGPU/gfx940_src_d95796.html), src1:[d95796](https://llvm.org/docs/AMDGPU/gfx940_src_d95796.html), src2:[d95796](https://llvm.org/docs/AMDGPU/gfx940_src_d95796.html) [clamp](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-clamp) (2 Instructions)
* vdst: `Size: 1 dword: v`
* src0: `Size: 1 dword: v, s, flat_scratch, xnack_mask, vcc, ttmp, m0, exec, vccz, execz, scc, iconst, ival`
* src1: `Size: 1 dword: v, s, flat_scratch, xnack_mask, vcc, ttmp, m0, exec, vccz, execz, scc, iconst, ival`
* src2: `Size: 1 dword: v, s, flat_scratch, xnack_mask, vcc, ttmp, m0, exec, vccz, execz, scc, iconst, ival`
```
v_mad_legacy_i16        vdst:89680f, src0:d95796, src1:d95796, src2:d95796 clamp
v_mad_legacy_u16        vdst:89680f, src0:d95796, src1:d95796, src2:d95796 clamp
```

## vdst:[89680f](https://llvm.org/docs/AMDGPU/gfx940_vdst_89680f.html), src0:[d95796](https://llvm.org/docs/AMDGPU/gfx940_src_d95796.html), src1:[d95796](https://llvm.org/docs/AMDGPU/gfx940_src_d95796.html), src2:[d578c4:u32](https://llvm.org/docs/AMDGPU/gfx940_src_d578c4.html) [op_sel](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-vop3-op-sel), [clamp](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-clamp) (1 Instructions)
* vdst: `Size: 1 dword: v`
* src0: `Size: 1 dword: v, s, flat_scratch, xnack_mask, vcc, ttmp, m0, exec, vccz, execz, scc, iconst, ival`
* src1: `Size: 1 dword: v, s, flat_scratch, xnack_mask, vcc, ttmp, m0, exec, vccz, execz, scc, iconst, ival`
* src2: `Size: 1 dword: v, s, flat_scratch, xnack_mask, vcc, ttmp, m0, exec, vccz, execz, scc, constant`
```
v_mad_u32_u16   vdst:89680f, src0:d95796, src1:d95796, src2:d578c4:u32 op_sel clamp
```

## vdst:[89680f](https://llvm.org/docs/AMDGPU/gfx940_vdst_89680f.html), src0:[d578c4](https://llvm.org/docs/AMDGPU/gfx940_src_d578c4.html), src1:[d578c4](https://llvm.org/docs/AMDGPU/gfx940_src_d578c4.html), src2:[d578c4:u32](https://llvm.org/docs/AMDGPU/gfx940_src_d578c4.html) [clamp](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-clamp) (1 Instructions)
* vdst: `Size: 1 dword: v`
* src0: `Size: 1 dword: v, s, flat_scratch, xnack_mask, vcc, ttmp, m0, exec, vccz, execz, scc, constant`
* src1: `Size: 1 dword: v, s, flat_scratch, xnack_mask, vcc, ttmp, m0, exec, vccz, execz, scc, constant`
* src2: `Size: 1 dword: v, s, flat_scratch, xnack_mask, vcc, ttmp, m0, exec, vccz, execz, scc, constant`
```
v_mad_u32_u24   vdst:89680f, src0:d578c4, src1:d578c4, src2:d578c4:u32 clamp
```

## vdst:[89680f](https://llvm.org/docs/AMDGPU/gfx940_vdst_89680f.html), src0:[d95796](https://llvm.org/docs/AMDGPU/gfx940_src_d95796.html), src1:[d95796](https://llvm.org/docs/AMDGPU/gfx940_src_d95796.html), src2:[d95796](https://llvm.org/docs/AMDGPU/gfx940_src_d95796.html) [op_sel](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-vop3-op-sel) (6 Instructions)
* vdst: `Size: 1 dword: v`
* src0: `Size: 1 dword: v, s, flat_scratch, xnack_mask, vcc, ttmp, m0, exec, vccz, execz, scc, iconst, ival`
* src1: `Size: 1 dword: v, s, flat_scratch, xnack_mask, vcc, ttmp, m0, exec, vccz, execz, scc, iconst, ival`
* src2: `Size: 1 dword: v, s, flat_scratch, xnack_mask, vcc, ttmp, m0, exec, vccz, execz, scc, iconst, ival`
```
v_max3_i16      vdst:89680f, src0:d95796, src1:d95796, src2:d95796 op_sel
v_max3_u16      vdst:89680f, src0:d95796, src1:d95796, src2:d95796 op_sel
v_med3_i16      vdst:89680f, src0:d95796, src1:d95796, src2:d95796 op_sel
v_med3_u16      vdst:89680f, src0:d95796, src1:d95796, src2:d95796 op_sel
v_min3_i16      vdst:89680f, src0:d95796, src1:d95796, src2:d95796 op_sel
v_min3_u16      vdst:89680f, src0:d95796, src1:d95796, src2:d95796 op_sel
```

## vdst:[bdb32f:u16x4](https://llvm.org/docs/AMDGPU/gfx940_vdst_bdb32f.html), src0:[f73668:u8x8](https://llvm.org/docs/AMDGPU/gfx940_src_f73668.html), src1:[d578c4:u8x4](https://llvm.org/docs/AMDGPU/gfx940_src_d578c4.html), src2:[f73668:u16x4](https://llvm.org/docs/AMDGPU/gfx940_src_f73668.html) [clamp](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-clamp) (2 Instructions)
* vdst: `Size: 2 dwords:        v`
* src0: `Size: 2 dwords:        v, s, flat_scratch, xnack_mask, vcc, ttmp, exec, vccz, execz, scc, constant`
* src1: `Size: 1 dword: v, s, flat_scratch, xnack_mask, vcc, ttmp, m0, exec, vccz, execz, scc, constant`
* src2: `Size: 2 dwords:        v, s, flat_scratch, xnack_mask, vcc, ttmp, exec, vccz, execz, scc, constant`
```
v_mqsad_pk_u16_u8       vdst:bdb32f:u16x4, src0:f73668:u8x8, src1:d578c4:u8x4, src2:f73668:u16x4 clamp
v_qsad_pk_u16_u8        vdst:bdb32f:u16x4, src0:f73668:u8x8, src1:d578c4:u8x4, src2:f73668:u16x4 clamp
```

## vdst:[69a144:u32x4](https://llvm.org/docs/AMDGPU/gfx940_vdst_69a144.html), src0:[f73668:u8x8](https://llvm.org/docs/AMDGPU/gfx940_src_f73668.html), src1:[d578c4:u8x4](https://llvm.org/docs/AMDGPU/gfx940_src_d578c4.html), vsrc2:[e016a1:u32x4](https://llvm.org/docs/AMDGPU/gfx940_vsrc_e016a1.html) [clamp](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-clamp) (1 Instructions)
* vdst: `Size: 4 dwords:        v`
* src0: `Size: 2 dwords:        v, s, flat_scratch, xnack_mask, vcc, ttmp, exec, vccz, execz, scc, constant`
* src1: `Size: 1 dword: v, s, flat_scratch, xnack_mask, vcc, ttmp, m0, exec, vccz, execz, scc, constant`
* vsrc2: `Size: 4 dwords:       v`
```
v_mqsad_u32_u8  vdst:69a144:u32x4, src0:f73668:u8x8, src1:d578c4:u8x4, vsrc2:e016a1:u32x4 clamp
```

## vdst:[89680f:u32](https://llvm.org/docs/AMDGPU/gfx940_vdst_89680f.html), src0:[d578c4:u8x4](https://llvm.org/docs/AMDGPU/gfx940_src_d578c4.html), src1:[d578c4:u8x4](https://llvm.org/docs/AMDGPU/gfx940_src_d578c4.html), src2:[d578c4:u32](https://llvm.org/docs/AMDGPU/gfx940_src_d578c4.html) [clamp](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-clamp) (3 Instructions)
* vdst: `Size: 1 dword: v`
* src0: `Size: 1 dword: v, s, flat_scratch, xnack_mask, vcc, ttmp, m0, exec, vccz, execz, scc, constant`
* src1: `Size: 1 dword: v, s, flat_scratch, xnack_mask, vcc, ttmp, m0, exec, vccz, execz, scc, constant`
* src2: `Size: 1 dword: v, s, flat_scratch, xnack_mask, vcc, ttmp, m0, exec, vccz, execz, scc, constant`
```
v_msad_u8       vdst:89680f:u32, src0:d578c4:u8x4, src1:d578c4:u8x4, src2:d578c4:u32 clamp
v_sad_hi_u8     vdst:89680f:u32, src0:d578c4:u8x4, src1:d578c4:u8x4, src2:d578c4:u32 clamp
v_sad_u8        vdst:89680f:u32, src0:d578c4:u8x4, src1:d578c4:u8x4, src2:d578c4:u32 clamp
```

## vdst:[89680f:u32](https://llvm.org/docs/AMDGPU/gfx940_vdst_89680f.html), src0:[d578c4:u16x2](https://llvm.org/docs/AMDGPU/gfx940_src_d578c4.html), src1:[d578c4:u16x2](https://llvm.org/docs/AMDGPU/gfx940_src_d578c4.html), src2:[d578c4:u32](https://llvm.org/docs/AMDGPU/gfx940_src_d578c4.html) [clamp](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-clamp) (1 Instructions)
* vdst: `Size: 1 dword: v`
* src0: `Size: 1 dword: v, s, flat_scratch, xnack_mask, vcc, ttmp, m0, exec, vccz, execz, scc, constant`
* src1: `Size: 1 dword: v, s, flat_scratch, xnack_mask, vcc, ttmp, m0, exec, vccz, execz, scc, constant`
* src2: `Size: 1 dword: v, s, flat_scratch, xnack_mask, vcc, ttmp, m0, exec, vccz, execz, scc, constant`
```
v_sad_u16       vdst:89680f:u32, src0:d578c4:u16x2, src1:d578c4:u16x2, src2:d578c4:u32 clamp
```

## vdst:[89680f](https://llvm.org/docs/AMDGPU/gfx940_vdst_89680f.html), src0:[d578c4](https://llvm.org/docs/AMDGPU/gfx940_src_d578c4.html), src1:[d578c4](https://llvm.org/docs/AMDGPU/gfx940_src_d578c4.html), src2:[d578c4](https://llvm.org/docs/AMDGPU/gfx940_src_d578c4.html) [clamp](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-clamp) (1 Instructions)
* vdst: `Size: 1 dword: v`
* src0: `Size: 1 dword: v, s, flat_scratch, xnack_mask, vcc, ttmp, m0, exec, vccz, execz, scc, constant`
* src1: `Size: 1 dword: v, s, flat_scratch, xnack_mask, vcc, ttmp, m0, exec, vccz, execz, scc, constant`
* src2: `Size: 1 dword: v, s, flat_scratch, xnack_mask, vcc, ttmp, m0, exec, vccz, execz, scc, constant`
```
v_sad_u32       vdst:89680f, src0:d578c4, src1:d578c4, src2:d578c4 clamp
```

## vdst:[89680f](https://llvm.org/docs/AMDGPU/gfx940_vdst_89680f.html), sdst:[718cc4](https://llvm.org/docs/AMDGPU/gfx940_sdst_718cc4.html), src0:[d578c4](https://llvm.org/docs/AMDGPU/gfx940_src_d578c4.html), src1:[d578c4](https://llvm.org/docs/AMDGPU/gfx940_src_d578c4.html), ssrc2:[e9f591](https://llvm.org/docs/AMDGPU/gfx940_ssrc_e9f591.html) [clamp](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-clamp) (3 Instructions)
* vdst: `Size: 1 dword: v`
* sdst: `Size: 2 dwords:        s, flat_scratch, xnack_mask, vcc, ttmp`
* src0: `Size: 1 dword: v, s, flat_scratch, xnack_mask, vcc, ttmp, m0, exec, vccz, execz, scc, constant`
* src1: `Size: 1 dword: v, s, flat_scratch, xnack_mask, vcc, ttmp, m0, exec, vccz, execz, scc, constant`
* ssrc2: `Size: 2 dwords:       s, flat_scratch, xnack_mask, vcc, ttmp`
```
v_addc_co_u32_e64       vdst:89680f, sdst:718cc4, src0:d578c4, src1:d578c4, ssrc2:e9f591 clamp
v_subb_co_u32_e64       vdst:89680f, sdst:718cc4, src0:d578c4, src1:d578c4, ssrc2:e9f591 clamp
v_subbrev_co_u32_e64    vdst:89680f, sdst:718cc4, src0:d578c4, src1:d578c4, ssrc2:e9f591 clamp
```

## vdst:[89680f](https://llvm.org/docs/AMDGPU/gfx940_vdst_89680f.html), vcc:[None](https://llvm.org/docs/AMDGPU/gfx940_vcc.html), src0:[d578c4](https://llvm.org/docs/AMDGPU/gfx940_src_d578c4.html), src1:[d578c4](https://llvm.org/docs/AMDGPU/gfx940_src_d578c4.html), src2:[d578c4](https://llvm.org/docs/AMDGPU/gfx940_src_d578c4.html)  (1 Instructions)
* vdst: `Size: 1 dword: v`
* vcc: `Size: 2 dwords: vcc`
* src0: `Size: 1 dword: v, s, flat_scratch, xnack_mask, vcc, ttmp, m0, exec, vccz, execz, scc, constant`
* src1: `Size: 1 dword: v, s, flat_scratch, xnack_mask, vcc, ttmp, m0, exec, vccz, execz, scc, constant`
* src2: `Size: 1 dword: v, s, flat_scratch, xnack_mask, vcc, ttmp, m0, exec, vccz, execz, scc, constant`
```
v_div_scale_f32 vdst:89680f, vcc, src0:d578c4, src1:d578c4, src2:d578c4
```

## vdst:[bdb32f](https://llvm.org/docs/AMDGPU/gfx940_vdst_bdb32f.html), vcc:[None](https://llvm.org/docs/AMDGPU/gfx940_vcc.html), src0:[f73668](https://llvm.org/docs/AMDGPU/gfx940_src_f73668.html), src1:[f73668](https://llvm.org/docs/AMDGPU/gfx940_src_f73668.html), src2:[f73668](https://llvm.org/docs/AMDGPU/gfx940_src_f73668.html)  (1 Instructions)
* vdst: `Size: 2 dwords:        v`
* vcc: `Size: 2 dwords: vcc`
* src0: `Size: 2 dwords:        v, s, flat_scratch, xnack_mask, vcc, ttmp, exec, vccz, execz, scc, constant`
* src1: `Size: 2 dwords:        v, s, flat_scratch, xnack_mask, vcc, ttmp, exec, vccz, execz, scc, constant`
* src2: `Size: 2 dwords:        v, s, flat_scratch, xnack_mask, vcc, ttmp, exec, vccz, execz, scc, constant`
```
v_div_scale_f64 vdst:bdb32f, vcc, src0:f73668, src1:f73668, src2:f73668
```

## vdst:[bdb32f](https://llvm.org/docs/AMDGPU/gfx940_vdst_bdb32f.html), sdst:[718cc4](https://llvm.org/docs/AMDGPU/gfx940_sdst_718cc4.html), src0:[d578c4](https://llvm.org/docs/AMDGPU/gfx940_src_d578c4.html), src1:[d578c4](https://llvm.org/docs/AMDGPU/gfx940_src_d578c4.html), src2:[f73668:i64](https://llvm.org/docs/AMDGPU/gfx940_src_f73668.html) [clamp](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-clamp) (1 Instructions)
* vdst: `Size: 2 dwords:        v`
* sdst: `Size: 2 dwords:        s, flat_scratch, xnack_mask, vcc, ttmp`
* src0: `Size: 1 dword: v, s, flat_scratch, xnack_mask, vcc, ttmp, m0, exec, vccz, execz, scc, constant`
* src1: `Size: 1 dword: v, s, flat_scratch, xnack_mask, vcc, ttmp, m0, exec, vccz, execz, scc, constant`
* src2: `Size: 2 dwords:        v, s, flat_scratch, xnack_mask, vcc, ttmp, exec, vccz, execz, scc, constant`
```
v_mad_i64_i32   vdst:bdb32f, sdst:718cc4, src0:d578c4, src1:d578c4, src2:f73668:i64 clamp
```

## vdst:[bdb32f](https://llvm.org/docs/AMDGPU/gfx940_vdst_bdb32f.html), sdst:[718cc4](https://llvm.org/docs/AMDGPU/gfx940_sdst_718cc4.html), src0:[d578c4](https://llvm.org/docs/AMDGPU/gfx940_src_d578c4.html), src1:[d578c4](https://llvm.org/docs/AMDGPU/gfx940_src_d578c4.html), src2:[f73668:u64](https://llvm.org/docs/AMDGPU/gfx940_src_f73668.html) [clamp](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-clamp) (1 Instructions)
* vdst: `Size: 2 dwords:        v`
* sdst: `Size: 2 dwords:        s, flat_scratch, xnack_mask, vcc, ttmp`
* src0: `Size: 1 dword: v, s, flat_scratch, xnack_mask, vcc, ttmp, m0, exec, vccz, execz, scc, constant`
* src1: `Size: 1 dword: v, s, flat_scratch, xnack_mask, vcc, ttmp, m0, exec, vccz, execz, scc, constant`
* src2: `Size: 2 dwords:        v, s, flat_scratch, xnack_mask, vcc, ttmp, exec, vccz, execz, scc, constant`
```
v_mad_u64_u32   vdst:bdb32f, sdst:718cc4, src0:d578c4, src1:d578c4, src2:f73668:u64 clamp
```
<!-- Copyright Advanced Micro Devices, Inc. -->
<!-- SPDX-License-Identifier: MIT -->

# 10 Operand Types:
```
vdst:89680f: Size: 1 dword:     v
vdst:bdb32f: Size: 2 dwords:    v
vcc: Size: 2 dwords:    vcc
src0:06ee74: UNKOWN
vsrc1:6802ce: UNKOWN
src0:0f0007: UNKOWN
literal:81e671: UNKOWN
src0:62f8c2: UNKOWN
vsrc1:fd235e: UNKOWN
literal:39b593: UNKOWN
```
# 12 Operand Groups:
## vdst:[89680f](https://llvm.org/docs/AMDGPU/gfx950_vdst_89680f.html), src0:[06ee74](https://llvm.org/docs/AMDGPU/gfx950_src0_06ee74.html), vsrc1:[6802ce](https://llvm.org/docs/AMDGPU/gfx950_vsrc1_6802ce.html) [src0_sel](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-src0-sel), [src1_sel](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-src1-sel), [dst_sel](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-dst-sel), [dst_unused](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-dst-unused), [bank_mask](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-bank-mask), [row_mask](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-row-mask), [bound_ctrl](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-bound-ctrl), [quad_perm](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-dpp-ctrl), [row_shr](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-dpp-ctrl), [row_shl](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-dpp-ctrl), [row_ror](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-dpp-ctrl), [row_bcast](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-dpp-ctrl) (41 Instructions)
* vdst: `Size: 1 dword: v`
* src0: `UNKOWN`
* vsrc1: `UNKOWN`
```
v_add_f16       vdst:89680f, src0:06ee74, vsrc1:6802ce src0_sel src1_sel dst_sel dst_unused bank_mask row_mask bound_ctrl quad_perm row_shr row_shl row_ror row_bcast
v_add_f32       vdst:89680f, src0:06ee74, vsrc1:6802ce src0_sel src1_sel dst_sel dst_unused bank_mask row_mask bound_ctrl quad_perm row_shr row_shl row_ror row_bcast
v_add_u16       vdst:89680f, src0:06ee74, vsrc1:6802ce src0_sel src1_sel dst_sel dst_unused bank_mask row_mask bound_ctrl quad_perm row_shr row_shl row_ror row_bcast
v_add_u32       vdst:89680f, src0:06ee74, vsrc1:6802ce src0_sel src1_sel dst_sel dst_unused bank_mask row_mask bound_ctrl quad_perm row_shr row_shl row_ror row_bcast
v_and_b32       vdst:89680f, src0:06ee74, vsrc1:6802ce src0_sel src1_sel dst_sel dst_unused bank_mask row_mask bound_ctrl quad_perm row_shr row_shl row_ror row_bcast
v_dot2c_f32_bf16        vdst:89680f, src0:06ee74, vsrc1:6802ce src0_sel src1_sel dst_sel dst_unused bank_mask row_mask bound_ctrl quad_perm row_shr row_shl row_ror row_bcast
v_dot2c_f32_f16 vdst:89680f, src0:06ee74, vsrc1:6802ce src0_sel src1_sel dst_sel dst_unused bank_mask row_mask bound_ctrl quad_perm row_shr row_shl row_ror row_bcast
v_dot2c_i32_i16 vdst:89680f, src0:06ee74, vsrc1:6802ce src0_sel src1_sel dst_sel dst_unused bank_mask row_mask bound_ctrl quad_perm row_shr row_shl row_ror row_bcast
v_dot4c_i32_i8  vdst:89680f, src0:06ee74, vsrc1:6802ce src0_sel src1_sel dst_sel dst_unused bank_mask row_mask bound_ctrl quad_perm row_shr row_shl row_ror row_bcast
v_dot8c_i32_i4  vdst:89680f, src0:06ee74, vsrc1:6802ce src0_sel src1_sel dst_sel dst_unused bank_mask row_mask bound_ctrl quad_perm row_shr row_shl row_ror row_bcast
v_fmac_f32      vdst:89680f, src0:06ee74, vsrc1:6802ce src0_sel src1_sel dst_sel dst_unused bank_mask row_mask bound_ctrl quad_perm row_shr row_shl row_ror row_bcast
v_ldexp_f16     vdst:89680f, src0:06ee74, vsrc1:6802ce src0_sel src1_sel dst_sel dst_unused bank_mask row_mask bound_ctrl quad_perm row_shr row_shl row_ror row_bcast
v_mac_f16       vdst:89680f, src0:06ee74, vsrc1:6802ce src0_sel src1_sel dst_sel dst_unused bank_mask row_mask bound_ctrl quad_perm row_shr row_shl row_ror row_bcast
v_max_f16       vdst:89680f, src0:06ee74, vsrc1:6802ce src0_sel src1_sel dst_sel dst_unused bank_mask row_mask bound_ctrl quad_perm row_shr row_shl row_ror row_bcast
v_max_f32       vdst:89680f, src0:06ee74, vsrc1:6802ce src0_sel src1_sel dst_sel dst_unused bank_mask row_mask bound_ctrl quad_perm row_shr row_shl row_ror row_bcast
v_max_i16       vdst:89680f, src0:06ee74, vsrc1:6802ce src0_sel src1_sel dst_sel dst_unused bank_mask row_mask bound_ctrl quad_perm row_shr row_shl row_ror row_bcast
v_max_i32       vdst:89680f, src0:06ee74, vsrc1:6802ce src0_sel src1_sel dst_sel dst_unused bank_mask row_mask bound_ctrl quad_perm row_shr row_shl row_ror row_bcast
v_max_u16       vdst:89680f, src0:06ee74, vsrc1:6802ce src0_sel src1_sel dst_sel dst_unused bank_mask row_mask bound_ctrl quad_perm row_shr row_shl row_ror row_bcast
v_max_u32       vdst:89680f, src0:06ee74, vsrc1:6802ce src0_sel src1_sel dst_sel dst_unused bank_mask row_mask bound_ctrl quad_perm row_shr row_shl row_ror row_bcast
v_min_f16       vdst:89680f, src0:06ee74, vsrc1:6802ce src0_sel src1_sel dst_sel dst_unused bank_mask row_mask bound_ctrl quad_perm row_shr row_shl row_ror row_bcast
v_min_f32       vdst:89680f, src0:06ee74, vsrc1:6802ce src0_sel src1_sel dst_sel dst_unused bank_mask row_mask bound_ctrl quad_perm row_shr row_shl row_ror row_bcast
v_min_i16       vdst:89680f, src0:06ee74, vsrc1:6802ce src0_sel src1_sel dst_sel dst_unused bank_mask row_mask bound_ctrl quad_perm row_shr row_shl row_ror row_bcast
v_min_i32       vdst:89680f, src0:06ee74, vsrc1:6802ce src0_sel src1_sel dst_sel dst_unused bank_mask row_mask bound_ctrl quad_perm row_shr row_shl row_ror row_bcast
v_min_u16       vdst:89680f, src0:06ee74, vsrc1:6802ce src0_sel src1_sel dst_sel dst_unused bank_mask row_mask bound_ctrl quad_perm row_shr row_shl row_ror row_bcast
v_min_u32       vdst:89680f, src0:06ee74, vsrc1:6802ce src0_sel src1_sel dst_sel dst_unused bank_mask row_mask bound_ctrl quad_perm row_shr row_shl row_ror row_bcast
v_mul_f16       vdst:89680f, src0:06ee74, vsrc1:6802ce src0_sel src1_sel dst_sel dst_unused bank_mask row_mask bound_ctrl quad_perm row_shr row_shl row_ror row_bcast
v_mul_f32       vdst:89680f, src0:06ee74, vsrc1:6802ce src0_sel src1_sel dst_sel dst_unused bank_mask row_mask bound_ctrl quad_perm row_shr row_shl row_ror row_bcast
v_mul_hi_i32_i24        vdst:89680f, src0:06ee74, vsrc1:6802ce src0_sel src1_sel dst_sel dst_unused bank_mask row_mask bound_ctrl quad_perm row_shr row_shl row_ror row_bcast
v_mul_hi_u32_u24        vdst:89680f, src0:06ee74, vsrc1:6802ce src0_sel src1_sel dst_sel dst_unused bank_mask row_mask bound_ctrl quad_perm row_shr row_shl row_ror row_bcast
v_mul_i32_i24   vdst:89680f, src0:06ee74, vsrc1:6802ce src0_sel src1_sel dst_sel dst_unused bank_mask row_mask bound_ctrl quad_perm row_shr row_shl row_ror row_bcast
v_mul_lo_u16    vdst:89680f, src0:06ee74, vsrc1:6802ce src0_sel src1_sel dst_sel dst_unused bank_mask row_mask bound_ctrl quad_perm row_shr row_shl row_ror row_bcast
v_mul_u32_u24   vdst:89680f, src0:06ee74, vsrc1:6802ce src0_sel src1_sel dst_sel dst_unused bank_mask row_mask bound_ctrl quad_perm row_shr row_shl row_ror row_bcast
v_or_b32        vdst:89680f, src0:06ee74, vsrc1:6802ce src0_sel src1_sel dst_sel dst_unused bank_mask row_mask bound_ctrl quad_perm row_shr row_shl row_ror row_bcast
v_pk_fmac_f16   vdst:89680f, src0:06ee74, vsrc1:6802ce src0_sel src1_sel dst_sel dst_unused bank_mask row_mask bound_ctrl quad_perm row_shr row_shl row_ror row_bcast
v_sub_f16       vdst:89680f, src0:06ee74, vsrc1:6802ce src0_sel src1_sel dst_sel dst_unused bank_mask row_mask bound_ctrl quad_perm row_shr row_shl row_ror row_bcast
v_sub_f32       vdst:89680f, src0:06ee74, vsrc1:6802ce src0_sel src1_sel dst_sel dst_unused bank_mask row_mask bound_ctrl quad_perm row_shr row_shl row_ror row_bcast
v_sub_u16       vdst:89680f, src0:06ee74, vsrc1:6802ce src0_sel src1_sel dst_sel dst_unused bank_mask row_mask bound_ctrl quad_perm row_shr row_shl row_ror row_bcast
v_sub_u32       vdst:89680f, src0:06ee74, vsrc1:6802ce src0_sel src1_sel dst_sel dst_unused bank_mask row_mask bound_ctrl quad_perm row_shr row_shl row_ror row_bcast
v_subrev_f32    vdst:89680f, src0:06ee74, vsrc1:6802ce src0_sel src1_sel dst_sel dst_unused bank_mask row_mask bound_ctrl quad_perm row_shr row_shl row_ror row_bcast
v_xnor_b32      vdst:89680f, src0:06ee74, vsrc1:6802ce src0_sel src1_sel dst_sel dst_unused bank_mask row_mask bound_ctrl quad_perm row_shr row_shl row_ror row_bcast
v_xor_b32       vdst:89680f, src0:06ee74, vsrc1:6802ce src0_sel src1_sel dst_sel dst_unused bank_mask row_mask bound_ctrl quad_perm row_shr row_shl row_ror row_bcast
```

## vdst:[89680f](https://llvm.org/docs/AMDGPU/gfx950_vdst_89680f.html), src0:[0f0007](https://llvm.org/docs/AMDGPU/gfx950_src0_0f0007.html), vsrc1:[6802ce](https://llvm.org/docs/AMDGPU/gfx950_vsrc1_6802ce.html) [src0_sel](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-src0-sel), [src1_sel](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-src1-sel), [dst_sel](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-dst-sel), [dst_unused](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-dst-unused), [bank_mask](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-bank-mask), [row_mask](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-row-mask), [bound_ctrl](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-bound-ctrl), [quad_perm](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-dpp-ctrl), [row_shr](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-dpp-ctrl), [row_shl](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-dpp-ctrl), [row_ror](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-dpp-ctrl), [row_bcast](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-dpp-ctrl) (9 Instructions)
* vdst: `Size: 1 dword: v`
* src0: `UNKOWN`
* vsrc1: `UNKOWN`
```
v_ashrrev_i16   vdst:89680f, src0:0f0007, vsrc1:6802ce src0_sel src1_sel dst_sel dst_unused bank_mask row_mask bound_ctrl quad_perm row_shr row_shl row_ror row_bcast
v_ashrrev_i32   vdst:89680f, src0:0f0007, vsrc1:6802ce src0_sel src1_sel dst_sel dst_unused bank_mask row_mask bound_ctrl quad_perm row_shr row_shl row_ror row_bcast
v_lshlrev_b16   vdst:89680f, src0:0f0007, vsrc1:6802ce src0_sel src1_sel dst_sel dst_unused bank_mask row_mask bound_ctrl quad_perm row_shr row_shl row_ror row_bcast
v_lshlrev_b32   vdst:89680f, src0:0f0007, vsrc1:6802ce src0_sel src1_sel dst_sel dst_unused bank_mask row_mask bound_ctrl quad_perm row_shr row_shl row_ror row_bcast
v_lshrrev_b16   vdst:89680f, src0:0f0007, vsrc1:6802ce src0_sel src1_sel dst_sel dst_unused bank_mask row_mask bound_ctrl quad_perm row_shr row_shl row_ror row_bcast
v_lshrrev_b32   vdst:89680f, src0:0f0007, vsrc1:6802ce src0_sel src1_sel dst_sel dst_unused bank_mask row_mask bound_ctrl quad_perm row_shr row_shl row_ror row_bcast
v_subrev_f16    vdst:89680f, src0:0f0007, vsrc1:6802ce src0_sel src1_sel dst_sel dst_unused bank_mask row_mask bound_ctrl quad_perm row_shr row_shl row_ror row_bcast
v_subrev_u16    vdst:89680f, src0:0f0007, vsrc1:6802ce src0_sel src1_sel dst_sel dst_unused bank_mask row_mask bound_ctrl quad_perm row_shr row_shl row_ror row_bcast
v_subrev_u32    vdst:89680f, src0:0f0007, vsrc1:6802ce src0_sel src1_sel dst_sel dst_unused bank_mask row_mask bound_ctrl quad_perm row_shr row_shl row_ror row_bcast
```

## vdst:[bdb32f](https://llvm.org/docs/AMDGPU/gfx950_vdst_bdb32f.html), src0:[62f8c2](https://llvm.org/docs/AMDGPU/gfx950_src0_62f8c2.html), vsrc1:[fd235e](https://llvm.org/docs/AMDGPU/gfx950_vsrc1_fd235e.html) [src0_sel](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-src0-sel), [src1_sel](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-src1-sel), [dst_sel](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-dst-sel), [dst_unused](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-dst-unused), [bank_mask](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-bank-mask), [row_mask](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-row-mask), [bound_ctrl](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-bound-ctrl), [quad_perm](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-dpp-ctrl), [row_shr](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-dpp-ctrl), [row_shl](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-dpp-ctrl), [row_ror](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-dpp-ctrl), [row_bcast](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-dpp-ctrl) (1 Instructions)
* vdst: `Size: 2 dwords:        v`
* src0: `UNKOWN`
* vsrc1: `UNKOWN`
```
v_fmac_f64      vdst:bdb32f, src0:62f8c2, vsrc1:fd235e src0_sel src1_sel dst_sel dst_unused bank_mask row_mask bound_ctrl quad_perm row_shr row_shl row_ror row_bcast
```

## vdst:[89680f](https://llvm.org/docs/AMDGPU/gfx950_vdst_89680f.html), vcc:[None](https://llvm.org/docs/AMDGPU/gfx950_vcc.html), src0:[06ee74](https://llvm.org/docs/AMDGPU/gfx950_src0_06ee74.html), vsrc1:[6802ce](https://llvm.org/docs/AMDGPU/gfx950_vsrc1_6802ce.html) [src0_sel](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-src0-sel), [src1_sel](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-src1-sel), [dst_sel](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-dst-sel), [dst_unused](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-dst-unused), [bank_mask](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-bank-mask), [row_mask](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-row-mask), [bound_ctrl](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-bound-ctrl), [quad_perm](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-dpp-ctrl), [row_shr](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-dpp-ctrl), [row_shl](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-dpp-ctrl), [row_ror](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-dpp-ctrl), [row_bcast](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-dpp-ctrl) (2 Instructions)
* vdst: `Size: 1 dword: v`
* vcc: `Size: 2 dwords: vcc`
* src0: `UNKOWN`
* vsrc1: `UNKOWN`
```
v_add_co_u32    vdst:89680f, vcc, src0:06ee74, vsrc1:6802ce src0_sel src1_sel dst_sel dst_unused bank_mask row_mask bound_ctrl quad_perm row_shr row_shl row_ror row_bcast
v_sub_co_u32    vdst:89680f, vcc, src0:06ee74, vsrc1:6802ce src0_sel src1_sel dst_sel dst_unused bank_mask row_mask bound_ctrl quad_perm row_shr row_shl row_ror row_bcast
```

## vdst:[89680f](https://llvm.org/docs/AMDGPU/gfx950_vdst_89680f.html), src0:[06ee74](https://llvm.org/docs/AMDGPU/gfx950_src0_06ee74.html), vsrc1:[6802ce](https://llvm.org/docs/AMDGPU/gfx950_vsrc1_6802ce.html), vcc:[None](https://llvm.org/docs/AMDGPU/gfx950_vcc.html) [src0_sel](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-src0-sel), [src1_sel](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-src1-sel), [dst_sel](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-dst-sel), [dst_unused](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-dst-unused), [bank_mask](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-bank-mask), [row_mask](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-row-mask), [bound_ctrl](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-bound-ctrl), [quad_perm](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-dpp-ctrl), [row_shr](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-dpp-ctrl), [row_shl](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-dpp-ctrl), [row_ror](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-dpp-ctrl), [row_bcast](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-dpp-ctrl) (1 Instructions)
* vdst: `Size: 1 dword: v`
* src0: `UNKOWN`
* vsrc1: `UNKOWN`
* vcc: `Size: 2 dwords: vcc`
```
v_cndmask_b32   vdst:89680f, src0:06ee74, vsrc1:6802ce, vcc src0_sel src1_sel dst_sel dst_unused bank_mask row_mask bound_ctrl quad_perm row_shr row_shl row_ror row_bcast
```

## vdst:[89680f](https://llvm.org/docs/AMDGPU/gfx950_vdst_89680f.html), src0:[06ee74](https://llvm.org/docs/AMDGPU/gfx950_src0_06ee74.html), vsrc1:[6802ce](https://llvm.org/docs/AMDGPU/gfx950_vsrc1_6802ce.html), literal:[81e671](https://llvm.org/docs/AMDGPU/gfx950_literal_81e671.html) [src0_sel](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-src0-sel), [src1_sel](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-src1-sel), [dst_sel](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-dst-sel), [dst_unused](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-dst-unused), [bank_mask](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-bank-mask), [row_mask](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-row-mask), [bound_ctrl](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-bound-ctrl), [quad_perm](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-dpp-ctrl), [row_shr](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-dpp-ctrl), [row_shl](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-dpp-ctrl), [row_ror](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-dpp-ctrl), [row_bcast](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-dpp-ctrl) (1 Instructions)
* vdst: `Size: 1 dword: v`
* src0: `UNKOWN`
* vsrc1: `UNKOWN`
* literal: `UNKOWN`
```
v_fmaak_f32     vdst:89680f, src0:06ee74, vsrc1:6802ce, literal:81e671 src0_sel src1_sel dst_sel dst_unused bank_mask row_mask bound_ctrl quad_perm row_shr row_shl row_ror row_bcast
```

## vdst:[89680f](https://llvm.org/docs/AMDGPU/gfx950_vdst_89680f.html), src0:[06ee74](https://llvm.org/docs/AMDGPU/gfx950_src0_06ee74.html), literal:[81e671](https://llvm.org/docs/AMDGPU/gfx950_literal_81e671.html), vsrc1:[6802ce](https://llvm.org/docs/AMDGPU/gfx950_vsrc1_6802ce.html) [src0_sel](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-src0-sel), [src1_sel](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-src1-sel), [dst_sel](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-dst-sel), [dst_unused](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-dst-unused), [bank_mask](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-bank-mask), [row_mask](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-row-mask), [bound_ctrl](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-bound-ctrl), [quad_perm](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-dpp-ctrl), [row_shr](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-dpp-ctrl), [row_shl](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-dpp-ctrl), [row_ror](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-dpp-ctrl), [row_bcast](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-dpp-ctrl) (1 Instructions)
* vdst: `Size: 1 dword: v`
* src0: `UNKOWN`
* literal: `UNKOWN`
* vsrc1: `UNKOWN`
```
v_fmamk_f32     vdst:89680f, src0:06ee74, literal:81e671, vsrc1:6802ce src0_sel src1_sel dst_sel dst_unused bank_mask row_mask bound_ctrl quad_perm row_shr row_shl row_ror row_bcast
```

## vdst:[89680f](https://llvm.org/docs/AMDGPU/gfx950_vdst_89680f.html), src0:[06ee74](https://llvm.org/docs/AMDGPU/gfx950_src0_06ee74.html), vsrc1:[6802ce](https://llvm.org/docs/AMDGPU/gfx950_vsrc1_6802ce.html), literal:[39b593](https://llvm.org/docs/AMDGPU/gfx950_literal_39b593.html) [src0_sel](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-src0-sel), [src1_sel](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-src1-sel), [dst_sel](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-dst-sel), [dst_unused](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-dst-unused), [bank_mask](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-bank-mask), [row_mask](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-row-mask), [bound_ctrl](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-bound-ctrl), [quad_perm](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-dpp-ctrl), [row_shr](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-dpp-ctrl), [row_shl](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-dpp-ctrl), [row_ror](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-dpp-ctrl), [row_bcast](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-dpp-ctrl) (1 Instructions)
* vdst: `Size: 1 dword: v`
* src0: `UNKOWN`
* vsrc1: `UNKOWN`
* literal: `UNKOWN`
```
v_madak_f16     vdst:89680f, src0:06ee74, vsrc1:6802ce, literal:39b593 src0_sel src1_sel dst_sel dst_unused bank_mask row_mask bound_ctrl quad_perm row_shr row_shl row_ror row_bcast
```

## vdst:[89680f](https://llvm.org/docs/AMDGPU/gfx950_vdst_89680f.html), src0:[06ee74](https://llvm.org/docs/AMDGPU/gfx950_src0_06ee74.html), literal:[39b593](https://llvm.org/docs/AMDGPU/gfx950_literal_39b593.html), vsrc1:[6802ce](https://llvm.org/docs/AMDGPU/gfx950_vsrc1_6802ce.html) [src0_sel](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-src0-sel), [src1_sel](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-src1-sel), [dst_sel](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-dst-sel), [dst_unused](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-dst-unused), [bank_mask](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-bank-mask), [row_mask](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-row-mask), [bound_ctrl](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-bound-ctrl), [quad_perm](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-dpp-ctrl), [row_shr](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-dpp-ctrl), [row_shl](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-dpp-ctrl), [row_ror](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-dpp-ctrl), [row_bcast](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-dpp-ctrl) (1 Instructions)
* vdst: `Size: 1 dword: v`
* src0: `UNKOWN`
* literal: `UNKOWN`
* vsrc1: `UNKOWN`
```
v_madmk_f16     vdst:89680f, src0:06ee74, literal:39b593, vsrc1:6802ce src0_sel src1_sel dst_sel dst_unused bank_mask row_mask bound_ctrl quad_perm row_shr row_shl row_ror row_bcast
```

## vdst:[89680f](https://llvm.org/docs/AMDGPU/gfx950_vdst_89680f.html), vcc:[None](https://llvm.org/docs/AMDGPU/gfx950_vcc.html), src0:[0f0007](https://llvm.org/docs/AMDGPU/gfx950_src0_0f0007.html), vsrc1:[6802ce](https://llvm.org/docs/AMDGPU/gfx950_vsrc1_6802ce.html) [src0_sel](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-src0-sel), [src1_sel](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-src1-sel), [dst_sel](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-dst-sel), [dst_unused](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-dst-unused), [bank_mask](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-bank-mask), [row_mask](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-row-mask), [bound_ctrl](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-bound-ctrl), [quad_perm](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-dpp-ctrl), [row_shr](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-dpp-ctrl), [row_shl](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-dpp-ctrl), [row_ror](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-dpp-ctrl), [row_bcast](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-dpp-ctrl) (1 Instructions)
* vdst: `Size: 1 dword: v`
* vcc: `Size: 2 dwords: vcc`
* src0: `UNKOWN`
* vsrc1: `UNKOWN`
```
v_subrev_co_u32 vdst:89680f, vcc, src0:0f0007, vsrc1:6802ce src0_sel src1_sel dst_sel dst_unused bank_mask row_mask bound_ctrl quad_perm row_shr row_shl row_ror row_bcast
```

## vdst:[89680f](https://llvm.org/docs/AMDGPU/gfx950_vdst_89680f.html), vcc:[None](https://llvm.org/docs/AMDGPU/gfx950_vcc.html), src0:[06ee74](https://llvm.org/docs/AMDGPU/gfx950_src0_06ee74.html), vsrc1:[6802ce](https://llvm.org/docs/AMDGPU/gfx950_vsrc1_6802ce.html), vcc:[None](https://llvm.org/docs/AMDGPU/gfx950_vcc.html) [src0_sel](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-src0-sel), [src1_sel](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-src1-sel), [dst_sel](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-dst-sel), [dst_unused](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-dst-unused), [bank_mask](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-bank-mask), [row_mask](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-row-mask), [bound_ctrl](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-bound-ctrl), [quad_perm](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-dpp-ctrl), [row_shr](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-dpp-ctrl), [row_shl](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-dpp-ctrl), [row_ror](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-dpp-ctrl), [row_bcast](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-dpp-ctrl) (2 Instructions)
* vdst: `Size: 1 dword: v`
* vcc: `Size: 2 dwords: vcc`
* src0: `UNKOWN`
* vsrc1: `UNKOWN`
* vcc: `Size: 2 dwords: vcc`
```
v_addc_co_u32   vdst:89680f, vcc, src0:06ee74, vsrc1:6802ce, vcc src0_sel src1_sel dst_sel dst_unused bank_mask row_mask bound_ctrl quad_perm row_shr row_shl row_ror row_bcast
v_subb_co_u32   vdst:89680f, vcc, src0:06ee74, vsrc1:6802ce, vcc src0_sel src1_sel dst_sel dst_unused bank_mask row_mask bound_ctrl quad_perm row_shr row_shl row_ror row_bcast
```

## vdst:[89680f](https://llvm.org/docs/AMDGPU/gfx950_vdst_89680f.html), vcc:[None](https://llvm.org/docs/AMDGPU/gfx950_vcc.html), src0:[0f0007](https://llvm.org/docs/AMDGPU/gfx950_src0_0f0007.html), vsrc1:[6802ce](https://llvm.org/docs/AMDGPU/gfx950_vsrc1_6802ce.html), vcc:[None](https://llvm.org/docs/AMDGPU/gfx950_vcc.html) [src0_sel](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-src0-sel), [src1_sel](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-src1-sel), [dst_sel](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-dst-sel), [dst_unused](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-dst-unused), [bank_mask](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-bank-mask), [row_mask](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-row-mask), [bound_ctrl](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-bound-ctrl), [quad_perm](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-dpp-ctrl), [row_shr](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-dpp-ctrl), [row_shl](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-dpp-ctrl), [row_ror](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-dpp-ctrl), [row_bcast](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-dpp-ctrl) (1 Instructions)
* vdst: `Size: 1 dword: v`
* vcc: `Size: 2 dwords: vcc`
* src0: `UNKOWN`
* vsrc1: `UNKOWN`
* vcc: `Size: 2 dwords: vcc`
```
v_subbrev_co_u32        vdst:89680f, vcc, src0:0f0007, vsrc1:6802ce, vcc src0_sel src1_sel dst_sel dst_unused bank_mask row_mask bound_ctrl quad_perm row_shr row_shl row_ror row_bcast
```
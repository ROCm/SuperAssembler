<!-- Copyright Advanced Micro Devices, Inc. -->
<!-- SPDX-License-Identifier: MIT -->

# 12 Operand Types:
```
vsrc1:6802ce: Size: 1 dword:    v
src0:d578c4: Size: 1 dword:     v, s, flat_scratch, xnack_mask, vcc, ttmp, m0, exec, vccz, execz, scc, constant
src1:d578c4: Size: 1 dword:     v, s, flat_scratch, xnack_mask, vcc, ttmp, m0, exec, vccz, execz, scc, constant
src0:e1561c: Size: 1 dword:     v, s, flat_scratch, xnack_mask, vcc, ttmp, m0, exec, vccz, execz, scc, constant, literal
src0:d95796: Size: 1 dword:     v, s, flat_scratch, xnack_mask, vcc, ttmp, m0, exec, vccz, execz, scc, iconst, ival
src1:d95796: Size: 1 dword:     v, s, flat_scratch, xnack_mask, vcc, ttmp, m0, exec, vccz, execz, scc, iconst, ival
src0:4de5c6: Size: 1 dword:     v, s, flat_scratch, xnack_mask, vcc, ttmp, m0, exec, vccz, execz, scc, iconst, ival, literal
sdst:718cc4: Size: 2 dwords:    s, flat_scratch, xnack_mask, vcc, ttmp
sdst:a319e6: Size: 2 dwords:    s, flat_scratch, xnack_mask, vcc, ttmp, exec
vsrc1:fd235e: Size: 2 dwords:   v
src0:56ed80: Size: 2 dwords:    v, s, flat_scratch, xnack_mask, vcc, ttmp, exec, vccz, execz, scc, constant, literal
vcc: Size: 2 dwords:    vcc
```
# 11 Operand Groups:
## vcc:[None](https://llvm.org/docs/AMDGPU/gfx940_vcc.html), src0:[e1561c](https://llvm.org/docs/AMDGPU/gfx940_src_e1561c.html), vsrc1:[6802ce:b32](https://llvm.org/docs/AMDGPU/gfx940_vsrc_6802ce.html)  (4 Instructions)
* vcc: `Size: 2 dwords: vcc`
* src0: `Size: 1 dword: v, s, flat_scratch, xnack_mask, vcc, ttmp, m0, exec, vccz, execz, scc, constant, literal`
* vsrc1: `Size: 1 dword:        v`
```
v_cmp_class_f16 vcc, src0:e1561c, vsrc1:6802ce:b32 
v_cmp_class_f32 vcc, src0:e1561c, vsrc1:6802ce:b32 
v_cmpx_class_f16        vcc, src0:e1561c, vsrc1:6802ce:b32 
v_cmpx_class_f32        vcc, src0:e1561c, vsrc1:6802ce:b32 
```

## sdst:[718cc4](https://llvm.org/docs/AMDGPU/gfx940_sdst_718cc4.html), src0:[d578c4](https://llvm.org/docs/AMDGPU/gfx940_src_d578c4.html), src1:[d578c4:m](https://llvm.org/docs/AMDGPU/gfx940_src_d578c4.html) [src0_sel](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-src0-sel), [src1_sel](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-src1-sel) (2 Instructions)
* sdst: `Size: 2 dwords:        s, flat_scratch, xnack_mask, vcc, ttmp`
* src0: `Size: 1 dword: v, s, flat_scratch, xnack_mask, vcc, ttmp, m0, exec, vccz, execz, scc, constant`
* src1: `Size: 1 dword: v, s, flat_scratch, xnack_mask, vcc, ttmp, m0, exec, vccz, execz, scc, constant`
```
v_cmp_class_f16_sdwa    sdst:718cc4, src0:d578c4, src1:d578c4:m src0_sel src1_sel
v_cmp_class_f32_sdwa    sdst:718cc4, src0:d578c4, src1:d578c4:m src0_sel src1_sel
```

## vcc:[None](https://llvm.org/docs/AMDGPU/gfx940_vcc.html), src0:[56ed80](https://llvm.org/docs/AMDGPU/gfx940_src_56ed80.html), vsrc1:[6802ce:b32](https://llvm.org/docs/AMDGPU/gfx940_vsrc_6802ce.html)  (2 Instructions)
* vcc: `Size: 2 dwords: vcc`
* src0: `Size: 2 dwords:        v, s, flat_scratch, xnack_mask, vcc, ttmp, exec, vccz, execz, scc, constant, literal`
* vsrc1: `Size: 1 dword:        v`
```
v_cmp_class_f64 vcc, src0:56ed80, vsrc1:6802ce:b32
v_cmpx_class_f64        vcc, src0:56ed80, vsrc1:6802ce:b32
```

## vcc:[None](https://llvm.org/docs/AMDGPU/gfx940_vcc.html), src0:[e1561c](https://llvm.org/docs/AMDGPU/gfx940_src_e1561c.html), vsrc1:[6802ce](https://llvm.org/docs/AMDGPU/gfx940_vsrc_6802ce.html)  (96 Instructions)
* vcc: `Size: 2 dwords: vcc`
* src0: `Size: 1 dword: v, s, flat_scratch, xnack_mask, vcc, ttmp, m0, exec, vccz, execz, scc, constant, literal`
* vsrc1: `Size: 1 dword:        v`
```
v_cmp_eq_f16    vcc, src0:e1561c, vsrc1:6802ce
v_cmp_eq_f32    vcc, src0:e1561c, vsrc1:6802ce
v_cmp_eq_i32    vcc, src0:e1561c, vsrc1:6802ce
v_cmp_eq_u32    vcc, src0:e1561c, vsrc1:6802ce
v_cmp_f_f16     vcc, src0:e1561c, vsrc1:6802ce
v_cmp_f_f32     vcc, src0:e1561c, vsrc1:6802ce
v_cmp_f_i32     vcc, src0:e1561c, vsrc1:6802ce
v_cmp_f_u32     vcc, src0:e1561c, vsrc1:6802ce
v_cmp_ge_f16    vcc, src0:e1561c, vsrc1:6802ce
v_cmp_ge_f32    vcc, src0:e1561c, vsrc1:6802ce
v_cmp_ge_i32    vcc, src0:e1561c, vsrc1:6802ce
v_cmp_ge_u32    vcc, src0:e1561c, vsrc1:6802ce
v_cmp_gt_f16    vcc, src0:e1561c, vsrc1:6802ce
v_cmp_gt_f32    vcc, src0:e1561c, vsrc1:6802ce
v_cmp_gt_i32    vcc, src0:e1561c, vsrc1:6802ce
v_cmp_gt_u32    vcc, src0:e1561c, vsrc1:6802ce
v_cmp_le_f16    vcc, src0:e1561c, vsrc1:6802ce
v_cmp_le_f32    vcc, src0:e1561c, vsrc1:6802ce
v_cmp_le_i32    vcc, src0:e1561c, vsrc1:6802ce
v_cmp_le_u32    vcc, src0:e1561c, vsrc1:6802ce
v_cmp_lg_f16    vcc, src0:e1561c, vsrc1:6802ce
v_cmp_lg_f32    vcc, src0:e1561c, vsrc1:6802ce
v_cmp_lt_f16    vcc, src0:e1561c, vsrc1:6802ce
v_cmp_lt_f32    vcc, src0:e1561c, vsrc1:6802ce
v_cmp_lt_i32    vcc, src0:e1561c, vsrc1:6802ce
v_cmp_lt_u32    vcc, src0:e1561c, vsrc1:6802ce
v_cmp_ne_i32    vcc, src0:e1561c, vsrc1:6802ce
v_cmp_ne_u32    vcc, src0:e1561c, vsrc1:6802ce
v_cmp_neq_f16   vcc, src0:e1561c, vsrc1:6802ce
v_cmp_neq_f32   vcc, src0:e1561c, vsrc1:6802ce
v_cmp_nge_f16   vcc, src0:e1561c, vsrc1:6802ce
v_cmp_nge_f32   vcc, src0:e1561c, vsrc1:6802ce
v_cmp_ngt_f16   vcc, src0:e1561c, vsrc1:6802ce
v_cmp_ngt_f32   vcc, src0:e1561c, vsrc1:6802ce
v_cmp_nle_f16   vcc, src0:e1561c, vsrc1:6802ce
v_cmp_nle_f32   vcc, src0:e1561c, vsrc1:6802ce
v_cmp_nlg_f16   vcc, src0:e1561c, vsrc1:6802ce
v_cmp_nlg_f32   vcc, src0:e1561c, vsrc1:6802ce
v_cmp_nlt_f16   vcc, src0:e1561c, vsrc1:6802ce
v_cmp_nlt_f32   vcc, src0:e1561c, vsrc1:6802ce
v_cmp_o_f16     vcc, src0:e1561c, vsrc1:6802ce
v_cmp_o_f32     vcc, src0:e1561c, vsrc1:6802ce
v_cmp_t_i32     vcc, src0:e1561c, vsrc1:6802ce
v_cmp_t_u32     vcc, src0:e1561c, vsrc1:6802ce
v_cmp_tru_f16   vcc, src0:e1561c, vsrc1:6802ce
v_cmp_tru_f32   vcc, src0:e1561c, vsrc1:6802ce
v_cmp_u_f16     vcc, src0:e1561c, vsrc1:6802ce
v_cmp_u_f32     vcc, src0:e1561c, vsrc1:6802ce
v_cmpx_eq_f16   vcc, src0:e1561c, vsrc1:6802ce
v_cmpx_eq_f32   vcc, src0:e1561c, vsrc1:6802ce
v_cmpx_eq_i32   vcc, src0:e1561c, vsrc1:6802ce
v_cmpx_eq_u32   vcc, src0:e1561c, vsrc1:6802ce
v_cmpx_f_f16    vcc, src0:e1561c, vsrc1:6802ce
v_cmpx_f_f32    vcc, src0:e1561c, vsrc1:6802ce
v_cmpx_f_i32    vcc, src0:e1561c, vsrc1:6802ce
v_cmpx_f_u32    vcc, src0:e1561c, vsrc1:6802ce
v_cmpx_ge_f16   vcc, src0:e1561c, vsrc1:6802ce
v_cmpx_ge_f32   vcc, src0:e1561c, vsrc1:6802ce
v_cmpx_ge_i32   vcc, src0:e1561c, vsrc1:6802ce
v_cmpx_ge_u32   vcc, src0:e1561c, vsrc1:6802ce
v_cmpx_gt_f16   vcc, src0:e1561c, vsrc1:6802ce
v_cmpx_gt_f32   vcc, src0:e1561c, vsrc1:6802ce
v_cmpx_gt_i32   vcc, src0:e1561c, vsrc1:6802ce
v_cmpx_gt_u32   vcc, src0:e1561c, vsrc1:6802ce
v_cmpx_le_f16   vcc, src0:e1561c, vsrc1:6802ce
v_cmpx_le_f32   vcc, src0:e1561c, vsrc1:6802ce
v_cmpx_le_i32   vcc, src0:e1561c, vsrc1:6802ce
v_cmpx_le_u32   vcc, src0:e1561c, vsrc1:6802ce
v_cmpx_lg_f16   vcc, src0:e1561c, vsrc1:6802ce
v_cmpx_lg_f32   vcc, src0:e1561c, vsrc1:6802ce
v_cmpx_lt_f16   vcc, src0:e1561c, vsrc1:6802ce
v_cmpx_lt_f32   vcc, src0:e1561c, vsrc1:6802ce
v_cmpx_lt_i32   vcc, src0:e1561c, vsrc1:6802ce
v_cmpx_lt_u32   vcc, src0:e1561c, vsrc1:6802ce
v_cmpx_ne_i32   vcc, src0:e1561c, vsrc1:6802ce
v_cmpx_ne_u32   vcc, src0:e1561c, vsrc1:6802ce
v_cmpx_neq_f16  vcc, src0:e1561c, vsrc1:6802ce
v_cmpx_neq_f32  vcc, src0:e1561c, vsrc1:6802ce
v_cmpx_nge_f16  vcc, src0:e1561c, vsrc1:6802ce
v_cmpx_nge_f32  vcc, src0:e1561c, vsrc1:6802ce
v_cmpx_ngt_f16  vcc, src0:e1561c, vsrc1:6802ce
v_cmpx_ngt_f32  vcc, src0:e1561c, vsrc1:6802ce
v_cmpx_nle_f16  vcc, src0:e1561c, vsrc1:6802ce
v_cmpx_nle_f32  vcc, src0:e1561c, vsrc1:6802ce
v_cmpx_nlg_f16  vcc, src0:e1561c, vsrc1:6802ce
v_cmpx_nlg_f32  vcc, src0:e1561c, vsrc1:6802ce
v_cmpx_nlt_f16  vcc, src0:e1561c, vsrc1:6802ce
v_cmpx_nlt_f32  vcc, src0:e1561c, vsrc1:6802ce
v_cmpx_o_f16    vcc, src0:e1561c, vsrc1:6802ce
v_cmpx_o_f32    vcc, src0:e1561c, vsrc1:6802ce
v_cmpx_t_i32    vcc, src0:e1561c, vsrc1:6802ce
v_cmpx_t_u32    vcc, src0:e1561c, vsrc1:6802ce
v_cmpx_tru_f16  vcc, src0:e1561c, vsrc1:6802ce
v_cmpx_tru_f32  vcc, src0:e1561c, vsrc1:6802ce
v_cmpx_u_f16    vcc, src0:e1561c, vsrc1:6802ce
v_cmpx_u_f32    vcc, src0:e1561c, vsrc1:6802ce
```

## sdst:[718cc4](https://llvm.org/docs/AMDGPU/gfx940_sdst_718cc4.html), src0:[d578c4](https://llvm.org/docs/AMDGPU/gfx940_src_d578c4.html), src1:[d578c4](https://llvm.org/docs/AMDGPU/gfx940_src_d578c4.html) [src0_sel](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-src0-sel), [src1_sel](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-src1-sel) (48 Instructions)
* sdst: `Size: 2 dwords:        s, flat_scratch, xnack_mask, vcc, ttmp`
* src0: `Size: 1 dword: v, s, flat_scratch, xnack_mask, vcc, ttmp, m0, exec, vccz, execz, scc, constant`
* src1: `Size: 1 dword: v, s, flat_scratch, xnack_mask, vcc, ttmp, m0, exec, vccz, execz, scc, constant`
```
v_cmp_eq_f16_sdwa       sdst:718cc4, src0:d578c4, src1:d578c4 src0_sel src1_sel
v_cmp_eq_f32_sdwa       sdst:718cc4, src0:d578c4, src1:d578c4 src0_sel src1_sel
v_cmp_eq_i32_sdwa       sdst:718cc4, src0:d578c4, src1:d578c4 src0_sel src1_sel
v_cmp_eq_u32_sdwa       sdst:718cc4, src0:d578c4, src1:d578c4 src0_sel src1_sel
v_cmp_f_f16_sdwa        sdst:718cc4, src0:d578c4, src1:d578c4 src0_sel src1_sel
v_cmp_f_f32_sdwa        sdst:718cc4, src0:d578c4, src1:d578c4 src0_sel src1_sel
v_cmp_f_i32_sdwa        sdst:718cc4, src0:d578c4, src1:d578c4 src0_sel src1_sel
v_cmp_f_u32_sdwa        sdst:718cc4, src0:d578c4, src1:d578c4 src0_sel src1_sel
v_cmp_ge_f16_sdwa       sdst:718cc4, src0:d578c4, src1:d578c4 src0_sel src1_sel
v_cmp_ge_f32_sdwa       sdst:718cc4, src0:d578c4, src1:d578c4 src0_sel src1_sel
v_cmp_ge_i32_sdwa       sdst:718cc4, src0:d578c4, src1:d578c4 src0_sel src1_sel
v_cmp_ge_u32_sdwa       sdst:718cc4, src0:d578c4, src1:d578c4 src0_sel src1_sel
v_cmp_gt_f16_sdwa       sdst:718cc4, src0:d578c4, src1:d578c4 src0_sel src1_sel
v_cmp_gt_f32_sdwa       sdst:718cc4, src0:d578c4, src1:d578c4 src0_sel src1_sel
v_cmp_gt_i32_sdwa       sdst:718cc4, src0:d578c4, src1:d578c4 src0_sel src1_sel
v_cmp_gt_u32_sdwa       sdst:718cc4, src0:d578c4, src1:d578c4 src0_sel src1_sel
v_cmp_le_f16_sdwa       sdst:718cc4, src0:d578c4, src1:d578c4 src0_sel src1_sel
v_cmp_le_f32_sdwa       sdst:718cc4, src0:d578c4, src1:d578c4 src0_sel src1_sel
v_cmp_le_i32_sdwa       sdst:718cc4, src0:d578c4, src1:d578c4 src0_sel src1_sel
v_cmp_le_u32_sdwa       sdst:718cc4, src0:d578c4, src1:d578c4 src0_sel src1_sel
v_cmp_lg_f16_sdwa       sdst:718cc4, src0:d578c4, src1:d578c4 src0_sel src1_sel
v_cmp_lg_f32_sdwa       sdst:718cc4, src0:d578c4, src1:d578c4 src0_sel src1_sel
v_cmp_lt_f16_sdwa       sdst:718cc4, src0:d578c4, src1:d578c4 src0_sel src1_sel
v_cmp_lt_f32_sdwa       sdst:718cc4, src0:d578c4, src1:d578c4 src0_sel src1_sel
v_cmp_lt_i32_sdwa       sdst:718cc4, src0:d578c4, src1:d578c4 src0_sel src1_sel
v_cmp_lt_u32_sdwa       sdst:718cc4, src0:d578c4, src1:d578c4 src0_sel src1_sel
v_cmp_ne_i32_sdwa       sdst:718cc4, src0:d578c4, src1:d578c4 src0_sel src1_sel
v_cmp_ne_u32_sdwa       sdst:718cc4, src0:d578c4, src1:d578c4 src0_sel src1_sel
v_cmp_neq_f16_sdwa      sdst:718cc4, src0:d578c4, src1:d578c4 src0_sel src1_sel
v_cmp_neq_f32_sdwa      sdst:718cc4, src0:d578c4, src1:d578c4 src0_sel src1_sel
v_cmp_nge_f16_sdwa      sdst:718cc4, src0:d578c4, src1:d578c4 src0_sel src1_sel
v_cmp_nge_f32_sdwa      sdst:718cc4, src0:d578c4, src1:d578c4 src0_sel src1_sel
v_cmp_ngt_f16_sdwa      sdst:718cc4, src0:d578c4, src1:d578c4 src0_sel src1_sel
v_cmp_ngt_f32_sdwa      sdst:718cc4, src0:d578c4, src1:d578c4 src0_sel src1_sel
v_cmp_nle_f16_sdwa      sdst:718cc4, src0:d578c4, src1:d578c4 src0_sel src1_sel
v_cmp_nle_f32_sdwa      sdst:718cc4, src0:d578c4, src1:d578c4 src0_sel src1_sel
v_cmp_nlg_f16_sdwa      sdst:718cc4, src0:d578c4, src1:d578c4 src0_sel src1_sel
v_cmp_nlg_f32_sdwa      sdst:718cc4, src0:d578c4, src1:d578c4 src0_sel src1_sel
v_cmp_nlt_f16_sdwa      sdst:718cc4, src0:d578c4, src1:d578c4 src0_sel src1_sel
v_cmp_nlt_f32_sdwa      sdst:718cc4, src0:d578c4, src1:d578c4 src0_sel src1_sel
v_cmp_o_f16_sdwa        sdst:718cc4, src0:d578c4, src1:d578c4 src0_sel src1_sel
v_cmp_o_f32_sdwa        sdst:718cc4, src0:d578c4, src1:d578c4 src0_sel src1_sel
v_cmp_t_i32_sdwa        sdst:718cc4, src0:d578c4, src1:d578c4 src0_sel src1_sel
v_cmp_t_u32_sdwa        sdst:718cc4, src0:d578c4, src1:d578c4 src0_sel src1_sel
v_cmp_tru_f16_sdwa      sdst:718cc4, src0:d578c4, src1:d578c4 src0_sel src1_sel
v_cmp_tru_f32_sdwa      sdst:718cc4, src0:d578c4, src1:d578c4 src0_sel src1_sel
v_cmp_u_f16_sdwa        sdst:718cc4, src0:d578c4, src1:d578c4 src0_sel src1_sel
v_cmp_u_f32_sdwa        sdst:718cc4, src0:d578c4, src1:d578c4 src0_sel src1_sel
```

## vcc:[None](https://llvm.org/docs/AMDGPU/gfx940_vcc.html), src0:[56ed80](https://llvm.org/docs/AMDGPU/gfx940_src_56ed80.html), vsrc1:[fd235e](https://llvm.org/docs/AMDGPU/gfx940_vsrc_fd235e.html)  (64 Instructions)
* vcc: `Size: 2 dwords: vcc`
* src0: `Size: 2 dwords:        v, s, flat_scratch, xnack_mask, vcc, ttmp, exec, vccz, execz, scc, constant, literal`
* vsrc1: `Size: 2 dwords:       v`
```
v_cmp_eq_f64    vcc, src0:56ed80, vsrc1:fd235e
v_cmp_eq_i64    vcc, src0:56ed80, vsrc1:fd235e
v_cmp_eq_u64    vcc, src0:56ed80, vsrc1:fd235e
v_cmp_f_f64     vcc, src0:56ed80, vsrc1:fd235e
v_cmp_f_i64     vcc, src0:56ed80, vsrc1:fd235e
v_cmp_f_u64     vcc, src0:56ed80, vsrc1:fd235e
v_cmp_ge_f64    vcc, src0:56ed80, vsrc1:fd235e
v_cmp_ge_i64    vcc, src0:56ed80, vsrc1:fd235e
v_cmp_ge_u64    vcc, src0:56ed80, vsrc1:fd235e
v_cmp_gt_f64    vcc, src0:56ed80, vsrc1:fd235e
v_cmp_gt_i64    vcc, src0:56ed80, vsrc1:fd235e
v_cmp_gt_u64    vcc, src0:56ed80, vsrc1:fd235e
v_cmp_le_f64    vcc, src0:56ed80, vsrc1:fd235e
v_cmp_le_i64    vcc, src0:56ed80, vsrc1:fd235e 
v_cmp_le_u64    vcc, src0:56ed80, vsrc1:fd235e
v_cmp_lg_f64    vcc, src0:56ed80, vsrc1:fd235e
v_cmp_lt_f64    vcc, src0:56ed80, vsrc1:fd235e
v_cmp_lt_i64    vcc, src0:56ed80, vsrc1:fd235e
v_cmp_lt_u64    vcc, src0:56ed80, vsrc1:fd235e
v_cmp_ne_i64    vcc, src0:56ed80, vsrc1:fd235e
v_cmp_ne_u64    vcc, src0:56ed80, vsrc1:fd235e
v_cmp_neq_f64   vcc, src0:56ed80, vsrc1:fd235e
v_cmp_nge_f64   vcc, src0:56ed80, vsrc1:fd235e
v_cmp_ngt_f64   vcc, src0:56ed80, vsrc1:fd235e
v_cmp_nle_f64   vcc, src0:56ed80, vsrc1:fd235e
v_cmp_nlg_f64   vcc, src0:56ed80, vsrc1:fd235e
v_cmp_nlt_f64   vcc, src0:56ed80, vsrc1:fd235e
v_cmp_o_f64     vcc, src0:56ed80, vsrc1:fd235e
v_cmp_t_i64     vcc, src0:56ed80, vsrc1:fd235e
v_cmp_t_u64     vcc, src0:56ed80, vsrc1:fd235e
v_cmp_tru_f64   vcc, src0:56ed80, vsrc1:fd235e
v_cmp_u_f64     vcc, src0:56ed80, vsrc1:fd235e
v_cmpx_eq_f64   vcc, src0:56ed80, vsrc1:fd235e
v_cmpx_eq_i64   vcc, src0:56ed80, vsrc1:fd235e
v_cmpx_eq_u64   vcc, src0:56ed80, vsrc1:fd235e
v_cmpx_f_f64    vcc, src0:56ed80, vsrc1:fd235e
v_cmpx_f_i64    vcc, src0:56ed80, vsrc1:fd235e
v_cmpx_f_u64    vcc, src0:56ed80, vsrc1:fd235e
v_cmpx_ge_f64   vcc, src0:56ed80, vsrc1:fd235e
v_cmpx_ge_i64   vcc, src0:56ed80, vsrc1:fd235e
v_cmpx_ge_u64   vcc, src0:56ed80, vsrc1:fd235e
v_cmpx_gt_f64   vcc, src0:56ed80, vsrc1:fd235e
v_cmpx_gt_i64   vcc, src0:56ed80, vsrc1:fd235e
v_cmpx_gt_u64   vcc, src0:56ed80, vsrc1:fd235e
v_cmpx_le_f64   vcc, src0:56ed80, vsrc1:fd235e
v_cmpx_le_i64   vcc, src0:56ed80, vsrc1:fd235e
v_cmpx_le_u64   vcc, src0:56ed80, vsrc1:fd235e
v_cmpx_lg_f64   vcc, src0:56ed80, vsrc1:fd235e
v_cmpx_lt_f64   vcc, src0:56ed80, vsrc1:fd235e
v_cmpx_lt_i64   vcc, src0:56ed80, vsrc1:fd235e
v_cmpx_lt_u64   vcc, src0:56ed80, vsrc1:fd235e
v_cmpx_ne_i64   vcc, src0:56ed80, vsrc1:fd235e
v_cmpx_ne_u64   vcc, src0:56ed80, vsrc1:fd235e
v_cmpx_neq_f64  vcc, src0:56ed80, vsrc1:fd235e
v_cmpx_nge_f64  vcc, src0:56ed80, vsrc1:fd235e
v_cmpx_ngt_f64  vcc, src0:56ed80, vsrc1:fd235e
v_cmpx_nle_f64  vcc, src0:56ed80, vsrc1:fd235e
v_cmpx_nlg_f64  vcc, src0:56ed80, vsrc1:fd235e
v_cmpx_nlt_f64  vcc, src0:56ed80, vsrc1:fd235e
v_cmpx_o_f64    vcc, src0:56ed80, vsrc1:fd235e
v_cmpx_t_i64    vcc, src0:56ed80, vsrc1:fd235e
v_cmpx_t_u64    vcc, src0:56ed80, vsrc1:fd235e
v_cmpx_tru_f64  vcc, src0:56ed80, vsrc1:fd235e
v_cmpx_u_f64    vcc, src0:56ed80, vsrc1:fd235e
```

## vcc:[None](https://llvm.org/docs/AMDGPU/gfx940_vcc.html), src0:[4de5c6](https://llvm.org/docs/AMDGPU/gfx940_src_4de5c6.html), vsrc1:[6802ce](https://llvm.org/docs/AMDGPU/gfx940_vsrc_6802ce.html)  (32 Instructions)
* vcc: `Size: 2 dwords: vcc`
* src0: `Size: 1 dword: v, s, flat_scratch, xnack_mask, vcc, ttmp, m0, exec, vccz, execz, scc, iconst, ival, literal`
* vsrc1: `Size: 1 dword:        v`
```
v_cmp_eq_i16    vcc, src0:4de5c6, vsrc1:6802ce
v_cmp_eq_u16    vcc, src0:4de5c6, vsrc1:6802ce
v_cmp_f_i16     vcc, src0:4de5c6, vsrc1:6802ce
v_cmp_f_u16     vcc, src0:4de5c6, vsrc1:6802ce
v_cmp_ge_i16    vcc, src0:4de5c6, vsrc1:6802ce
v_cmp_ge_u16    vcc, src0:4de5c6, vsrc1:6802ce
v_cmp_gt_i16    vcc, src0:4de5c6, vsrc1:6802ce
v_cmp_gt_u16    vcc, src0:4de5c6, vsrc1:6802ce
v_cmp_le_i16    vcc, src0:4de5c6, vsrc1:6802ce
v_cmp_le_u16    vcc, src0:4de5c6, vsrc1:6802ce
v_cmp_lt_i16    vcc, src0:4de5c6, vsrc1:6802ce
v_cmp_lt_u16    vcc, src0:4de5c6, vsrc1:6802ce
v_cmp_ne_i16    vcc, src0:4de5c6, vsrc1:6802ce
v_cmp_ne_u16    vcc, src0:4de5c6, vsrc1:6802ce
v_cmp_t_i16     vcc, src0:4de5c6, vsrc1:6802ce
v_cmp_t_u16     vcc, src0:4de5c6, vsrc1:6802ce
v_cmpx_eq_i16   vcc, src0:4de5c6, vsrc1:6802ce
v_cmpx_eq_u16   vcc, src0:4de5c6, vsrc1:6802ce
v_cmpx_f_i16    vcc, src0:4de5c6, vsrc1:6802ce
v_cmpx_f_u16    vcc, src0:4de5c6, vsrc1:6802ce
v_cmpx_ge_i16   vcc, src0:4de5c6, vsrc1:6802ce
v_cmpx_ge_u16   vcc, src0:4de5c6, vsrc1:6802ce
v_cmpx_gt_i16   vcc, src0:4de5c6, vsrc1:6802ce
v_cmpx_gt_u16   vcc, src0:4de5c6, vsrc1:6802ce
v_cmpx_le_i16   vcc, src0:4de5c6, vsrc1:6802ce
v_cmpx_le_u16   vcc, src0:4de5c6, vsrc1:6802ce
v_cmpx_lt_i16   vcc, src0:4de5c6, vsrc1:6802ce
v_cmpx_lt_u16   vcc, src0:4de5c6, vsrc1:6802ce
v_cmpx_ne_i16   vcc, src0:4de5c6, vsrc1:6802ce
v_cmpx_ne_u16   vcc, src0:4de5c6, vsrc1:6802ce
v_cmpx_t_i16    vcc, src0:4de5c6, vsrc1:6802ce
v_cmpx_t_u16    vcc, src0:4de5c6, vsrc1:6802ce
```

## sdst:[718cc4](https://llvm.org/docs/AMDGPU/gfx940_sdst_718cc4.html), src0:[d95796](https://llvm.org/docs/AMDGPU/gfx940_src_d95796.html), src1:[d95796](https://llvm.org/docs/AMDGPU/gfx940_src_d95796.html) [src0_sel](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-src0-sel), [src1_sel](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-src1-sel) (16 Instructions)
* sdst: `Size: 2 dwords:        s, flat_scratch, xnack_mask, vcc, ttmp`
* src0: `Size: 1 dword: v, s, flat_scratch, xnack_mask, vcc, ttmp, m0, exec, vccz, execz, scc, iconst, ival`
* src1: `Size: 1 dword: v, s, flat_scratch, xnack_mask, vcc, ttmp, m0, exec, vccz, execz, scc, iconst, ival`
```
v_cmp_eq_i16_sdwa       sdst:718cc4, src0:d95796, src1:d95796 src0_sel src1_sel
v_cmp_eq_u16_sdwa       sdst:718cc4, src0:d95796, src1:d95796 src0_sel src1_sel
v_cmp_f_i16_sdwa        sdst:718cc4, src0:d95796, src1:d95796 src0_sel src1_sel
v_cmp_f_u16_sdwa        sdst:718cc4, src0:d95796, src1:d95796 src0_sel src1_sel
v_cmp_ge_i16_sdwa       sdst:718cc4, src0:d95796, src1:d95796 src0_sel src1_sel
v_cmp_ge_u16_sdwa       sdst:718cc4, src0:d95796, src1:d95796 src0_sel src1_sel
v_cmp_gt_i16_sdwa       sdst:718cc4, src0:d95796, src1:d95796 src0_sel src1_sel
v_cmp_gt_u16_sdwa       sdst:718cc4, src0:d95796, src1:d95796 src0_sel src1_sel
v_cmp_le_i16_sdwa       sdst:718cc4, src0:d95796, src1:d95796 src0_sel src1_sel
v_cmp_le_u16_sdwa       sdst:718cc4, src0:d95796, src1:d95796 src0_sel src1_sel
v_cmp_lt_i16_sdwa       sdst:718cc4, src0:d95796, src1:d95796 src0_sel src1_sel
v_cmp_lt_u16_sdwa       sdst:718cc4, src0:d95796, src1:d95796 src0_sel src1_sel
v_cmp_ne_i16_sdwa       sdst:718cc4, src0:d95796, src1:d95796 src0_sel src1_sel
v_cmp_ne_u16_sdwa       sdst:718cc4, src0:d95796, src1:d95796 src0_sel src1_sel
v_cmp_t_i16_sdwa        sdst:718cc4, src0:d95796, src1:d95796 src0_sel src1_sel
v_cmp_t_u16_sdwa        sdst:718cc4, src0:d95796, src1:d95796 src0_sel src1_sel
```

## sdst:[a319e6](https://llvm.org/docs/AMDGPU/gfx940_sdst_a319e6.html), src0:[d578c4](https://llvm.org/docs/AMDGPU/gfx940_src_d578c4.html), src1:[d578c4:m](https://llvm.org/docs/AMDGPU/gfx940_src_d578c4.html) [src0_sel](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-src0-sel), [src1_sel](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-src1-sel) (2 Instructions)
* sdst: `Size: 2 dwords:        s, flat_scratch, xnack_mask, vcc, ttmp, exec`
* src0: `Size: 1 dword: v, s, flat_scratch, xnack_mask, vcc, ttmp, m0, exec, vccz, execz, scc, constant`
* src1: `Size: 1 dword: v, s, flat_scratch, xnack_mask, vcc, ttmp, m0, exec, vccz, execz, scc, constant`
```
v_cmpx_class_f16_sdwa   sdst:a319e6, src0:d578c4, src1:d578c4:m src0_sel src1_sel
v_cmpx_class_f32_sdwa   sdst:a319e6, src0:d578c4, src1:d578c4:m src0_sel src1_sel
```

## sdst:[a319e6](https://llvm.org/docs/AMDGPU/gfx940_sdst_a319e6.html), src0:[d578c4](https://llvm.org/docs/AMDGPU/gfx940_src_d578c4.html), src1:[d578c4](https://llvm.org/docs/AMDGPU/gfx940_src_d578c4.html) [src0_sel](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-src0-sel), [src1_sel](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-src1-sel) (48 Instructions)
* sdst: `Size: 2 dwords:        s, flat_scratch, xnack_mask, vcc, ttmp, exec`
* src0: `Size: 1 dword: v, s, flat_scratch, xnack_mask, vcc, ttmp, m0, exec, vccz, execz, scc, constant`
* src1: `Size: 1 dword: v, s, flat_scratch, xnack_mask, vcc, ttmp, m0, exec, vccz, execz, scc, constant`
```
v_cmpx_eq_f16_sdwa      sdst:a319e6, src0:d578c4, src1:d578c4 src0_sel src1_sel
v_cmpx_eq_f32_sdwa      sdst:a319e6, src0:d578c4, src1:d578c4 src0_sel src1_sel
v_cmpx_eq_i32_sdwa      sdst:a319e6, src0:d578c4, src1:d578c4 src0_sel src1_sel
v_cmpx_eq_u32_sdwa      sdst:a319e6, src0:d578c4, src1:d578c4 src0_sel src1_sel
v_cmpx_f_f16_sdwa       sdst:a319e6, src0:d578c4, src1:d578c4 src0_sel src1_sel
v_cmpx_f_f32_sdwa       sdst:a319e6, src0:d578c4, src1:d578c4 src0_sel src1_sel
v_cmpx_f_i32_sdwa       sdst:a319e6, src0:d578c4, src1:d578c4 src0_sel src1_sel
v_cmpx_f_u32_sdwa       sdst:a319e6, src0:d578c4, src1:d578c4 src0_sel src1_sel
v_cmpx_ge_f16_sdwa      sdst:a319e6, src0:d578c4, src1:d578c4 src0_sel src1_sel
v_cmpx_ge_f32_sdwa      sdst:a319e6, src0:d578c4, src1:d578c4 src0_sel src1_sel
v_cmpx_ge_i32_sdwa      sdst:a319e6, src0:d578c4, src1:d578c4 src0_sel src1_sel
v_cmpx_ge_u32_sdwa      sdst:a319e6, src0:d578c4, src1:d578c4 src0_sel src1_sel
v_cmpx_gt_f16_sdwa      sdst:a319e6, src0:d578c4, src1:d578c4 src0_sel src1_sel
v_cmpx_gt_f32_sdwa      sdst:a319e6, src0:d578c4, src1:d578c4 src0_sel src1_sel
v_cmpx_gt_i32_sdwa      sdst:a319e6, src0:d578c4, src1:d578c4 src0_sel src1_sel
v_cmpx_gt_u32_sdwa      sdst:a319e6, src0:d578c4, src1:d578c4 src0_sel src1_sel
v_cmpx_le_f16_sdwa      sdst:a319e6, src0:d578c4, src1:d578c4 src0_sel src1_sel
v_cmpx_le_f32_sdwa      sdst:a319e6, src0:d578c4, src1:d578c4 src0_sel src1_sel
v_cmpx_le_i32_sdwa      sdst:a319e6, src0:d578c4, src1:d578c4 src0_sel src1_sel
v_cmpx_le_u32_sdwa      sdst:a319e6, src0:d578c4, src1:d578c4 src0_sel src1_sel
v_cmpx_lg_f16_sdwa      sdst:a319e6, src0:d578c4, src1:d578c4 src0_sel src1_sel
v_cmpx_lg_f32_sdwa      sdst:a319e6, src0:d578c4, src1:d578c4 src0_sel src1_sel
v_cmpx_lt_f16_sdwa      sdst:a319e6, src0:d578c4, src1:d578c4 src0_sel src1_sel
v_cmpx_lt_f32_sdwa      sdst:a319e6, src0:d578c4, src1:d578c4 src0_sel src1_sel
v_cmpx_lt_i32_sdwa      sdst:a319e6, src0:d578c4, src1:d578c4 src0_sel src1_sel
v_cmpx_lt_u32_sdwa      sdst:a319e6, src0:d578c4, src1:d578c4 src0_sel src1_sel
v_cmpx_ne_i32_sdwa      sdst:a319e6, src0:d578c4, src1:d578c4 src0_sel src1_sel
v_cmpx_ne_u32_sdwa      sdst:a319e6, src0:d578c4, src1:d578c4 src0_sel src1_sel
v_cmpx_neq_f16_sdwa     sdst:a319e6, src0:d578c4, src1:d578c4 src0_sel src1_sel
v_cmpx_neq_f32_sdwa     sdst:a319e6, src0:d578c4, src1:d578c4 src0_sel src1_sel
v_cmpx_nge_f16_sdwa     sdst:a319e6, src0:d578c4, src1:d578c4 src0_sel src1_sel
v_cmpx_nge_f32_sdwa     sdst:a319e6, src0:d578c4, src1:d578c4 src0_sel src1_sel
v_cmpx_ngt_f16_sdwa     sdst:a319e6, src0:d578c4, src1:d578c4 src0_sel src1_sel
v_cmpx_ngt_f32_sdwa     sdst:a319e6, src0:d578c4, src1:d578c4 src0_sel src1_sel
v_cmpx_nle_f16_sdwa     sdst:a319e6, src0:d578c4, src1:d578c4 src0_sel src1_sel
v_cmpx_nle_f32_sdwa     sdst:a319e6, src0:d578c4, src1:d578c4 src0_sel src1_sel
v_cmpx_nlg_f16_sdwa     sdst:a319e6, src0:d578c4, src1:d578c4 src0_sel src1_sel
v_cmpx_nlg_f32_sdwa     sdst:a319e6, src0:d578c4, src1:d578c4 src0_sel src1_sel
v_cmpx_nlt_f16_sdwa     sdst:a319e6, src0:d578c4, src1:d578c4 src0_sel src1_sel
v_cmpx_nlt_f32_sdwa     sdst:a319e6, src0:d578c4, src1:d578c4 src0_sel src1_sel
v_cmpx_o_f16_sdwa       sdst:a319e6, src0:d578c4, src1:d578c4 src0_sel src1_sel
v_cmpx_o_f32_sdwa       sdst:a319e6, src0:d578c4, src1:d578c4 src0_sel src1_sel
v_cmpx_t_i32_sdwa       sdst:a319e6, src0:d578c4, src1:d578c4 src0_sel src1_sel
v_cmpx_t_u32_sdwa       sdst:a319e6, src0:d578c4, src1:d578c4 src0_sel src1_sel
v_cmpx_tru_f16_sdwa     sdst:a319e6, src0:d578c4, src1:d578c4 src0_sel src1_sel
v_cmpx_tru_f32_sdwa     sdst:a319e6, src0:d578c4, src1:d578c4 src0_sel src1_sel
v_cmpx_u_f16_sdwa       sdst:a319e6, src0:d578c4, src1:d578c4 src0_sel src1_sel
v_cmpx_u_f32_sdwa       sdst:a319e6, src0:d578c4, src1:d578c4 src0_sel src1_sel
```

## sdst:[a319e6](https://llvm.org/docs/AMDGPU/gfx940_sdst_a319e6.html), src0:[d95796](https://llvm.org/docs/AMDGPU/gfx940_src_d95796.html), src1:[d95796](https://llvm.org/docs/AMDGPU/gfx940_src_d95796.html) [src0_sel](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-src0-sel), [src1_sel](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-src1-sel) (16 Instructions)
* sdst: `Size: 2 dwords:        s, flat_scratch, xnack_mask, vcc, ttmp, exec`
* src0: `Size: 1 dword: v, s, flat_scratch, xnack_mask, vcc, ttmp, m0, exec, vccz, execz, scc, iconst, ival`
* src1: `Size: 1 dword: v, s, flat_scratch, xnack_mask, vcc, ttmp, m0, exec, vccz, execz, scc, iconst, ival`
```
v_cmpx_eq_i16_sdwa      sdst:a319e6, src0:d95796, src1:d95796 src0_sel src1_sel
v_cmpx_eq_u16_sdwa      sdst:a319e6, src0:d95796, src1:d95796 src0_sel src1_sel
v_cmpx_f_i16_sdwa       sdst:a319e6, src0:d95796, src1:d95796 src0_sel src1_sel
v_cmpx_f_u16_sdwa       sdst:a319e6, src0:d95796, src1:d95796 src0_sel src1_sel
v_cmpx_ge_i16_sdwa      sdst:a319e6, src0:d95796, src1:d95796 src0_sel src1_sel
v_cmpx_ge_u16_sdwa      sdst:a319e6, src0:d95796, src1:d95796 src0_sel src1_sel
v_cmpx_gt_i16_sdwa      sdst:a319e6, src0:d95796, src1:d95796 src0_sel src1_sel
v_cmpx_gt_u16_sdwa      sdst:a319e6, src0:d95796, src1:d95796 src0_sel src1_sel
v_cmpx_le_i16_sdwa      sdst:a319e6, src0:d95796, src1:d95796 src0_sel src1_sel
v_cmpx_le_u16_sdwa      sdst:a319e6, src0:d95796, src1:d95796 src0_sel src1_sel
v_cmpx_lt_i16_sdwa      sdst:a319e6, src0:d95796, src1:d95796 src0_sel src1_sel
v_cmpx_lt_u16_sdwa      sdst:a319e6, src0:d95796, src1:d95796 src0_sel src1_sel
v_cmpx_ne_i16_sdwa      sdst:a319e6, src0:d95796, src1:d95796 src0_sel src1_sel
v_cmpx_ne_u16_sdwa      sdst:a319e6, src0:d95796, src1:d95796 src0_sel src1_sel
v_cmpx_t_i16_sdwa       sdst:a319e6, src0:d95796, src1:d95796 src0_sel src1_sel
v_cmpx_t_u16_sdwa       sdst:a319e6, src0:d95796, src1:d95796 src0_sel src1_sel
```
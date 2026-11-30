<!-- Copyright Advanced Micro Devices, Inc. -->
<!-- SPDX-License-Identifier: MIT -->

# 13 Operand Types:
```
vaddr:f20ee4: Size: 1 dword:    v
vdata:be4895: Size: 1 dword:    v, a
vdst:fa7dbd: Size: 1 dword:     v, a
vdata0:be4895: Size: 1 dword:   v, a
vdata1:be4895: Size: 1 dword:   v, a
vdata:9ad749: Size: 2 dwords:   v, a
vdst:0f48d1: Size: 2 dwords:    v, a
vdata0:9ad749: Size: 2 dwords:  v, a
vdata1:9ad749: Size: 2 dwords:  v, a
vdst:260aca: Size: 3 dwords:    v, a
vdata:cfb402: Size: 3 dwords:   v, a
vdst:180bef: Size: 4 dwords:    v, a
vdata:848ff7: Size: 4 dwords:   v, a
```
# 26 Operand Groups:
##  [offset](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-ds-offset16), [gds](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-gds) (3 Instructions)
```
ds_gws_sema_p    offset gds
ds_gws_sema_release_all  offset gds
ds_gws_sema_v    offset gds
```

##   (1 Instructions)
```
ds_nop
```

## vdst:[fa7dbd](https://llvm.org/docs/AMDGPU/gfx940_vdst_fa7dbd.html) [offset](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-ds-offset16), [gds](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-gds) (3 Instructions)        
* vdst: `Size: 1 dword: v, a`
```
ds_append       vdst:fa7dbd offset gds
ds_consume      vdst:fa7dbd offset gds
ds_read_addtid_b32      vdst:fa7dbd offset gds
```

## vdata:[be4895](https://llvm.org/docs/AMDGPU/gfx940_vdata_be4895.html) [offset](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-ds-offset16), [gds](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-gds) (4 Instructions)      
* vdata: `Size: 1 dword:        v, a`
```
ds_gws_barrier  vdata:be4895 offset gds
ds_gws_init     vdata:be4895 offset gds
ds_gws_sema_br  vdata:be4895 offset gds
ds_write_addtid_b32     vdata:be4895 offset gds
```

## vaddr:[f20ee4](https://llvm.org/docs/AMDGPU/gfx940_vaddr_f20ee4.html), vdata:[be4895](https://llvm.org/docs/AMDGPU/gfx940_vdata_be4895.html) [offset](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-ds-offset16), [gds](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-gds) (22 Instructions)
* vaddr: `Size: 1 dword:        v`
* vdata: `Size: 1 dword:        v, a`
```
ds_add_f32      vaddr:f20ee4, vdata:be4895 offset gds
ds_add_u32      vaddr:f20ee4, vdata:be4895 offset gds
ds_and_b32      vaddr:f20ee4, vdata:be4895 offset gds
ds_dec_u32      vaddr:f20ee4, vdata:be4895 offset gds
ds_inc_u32      vaddr:f20ee4, vdata:be4895 offset gds
ds_max_f32      vaddr:f20ee4, vdata:be4895 offset gds
ds_max_i32      vaddr:f20ee4, vdata:be4895 offset gds
ds_max_u32      vaddr:f20ee4, vdata:be4895 offset gds
ds_min_f32      vaddr:f20ee4, vdata:be4895 offset gds
ds_min_i32      vaddr:f20ee4, vdata:be4895 offset gds
ds_min_u32      vaddr:f20ee4, vdata:be4895 offset gds
ds_or_b32       vaddr:f20ee4, vdata:be4895 offset gds
ds_pk_add_bf16  vaddr:f20ee4, vdata:be4895 offset gds
ds_pk_add_f16   vaddr:f20ee4, vdata:be4895 offset gds
ds_rsub_u32     vaddr:f20ee4, vdata:be4895 offset gds
ds_sub_u32      vaddr:f20ee4, vdata:be4895 offset gds
ds_write_b16    vaddr:f20ee4, vdata:be4895 offset gds
ds_write_b16_d16_hi     vaddr:f20ee4, vdata:be4895 offset gds
ds_write_b32    vaddr:f20ee4, vdata:be4895 offset gds
ds_write_b8     vaddr:f20ee4, vdata:be4895 offset gds
ds_write_b8_d16_hi      vaddr:f20ee4, vdata:be4895 offset gds
ds_xor_b32      vaddr:f20ee4, vdata:be4895 offset gds
```

## vaddr:[f20ee4](https://llvm.org/docs/AMDGPU/gfx940_vaddr_f20ee4.html), vdata:[9ad749](https://llvm.org/docs/AMDGPU/gfx940_vdata_9ad749.html) [offset](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-ds-offset16), [gds](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-gds) (16 Instructions)
* vaddr: `Size: 1 dword:        v`
* vdata: `Size: 2 dwords:       v, a`
```
ds_add_f64      vaddr:f20ee4, vdata:9ad749 offset gds
ds_add_u64      vaddr:f20ee4, vdata:9ad749 offset gds
ds_and_b64      vaddr:f20ee4, vdata:9ad749 offset gds
ds_dec_u64      vaddr:f20ee4, vdata:9ad749 offset gds
ds_inc_u64      vaddr:f20ee4, vdata:9ad749 offset gds
ds_max_f64      vaddr:f20ee4, vdata:9ad749 offset gds
ds_max_i64      vaddr:f20ee4, vdata:9ad749 offset gds
ds_max_u64      vaddr:f20ee4, vdata:9ad749 offset gds
ds_min_f64      vaddr:f20ee4, vdata:9ad749 offset gds
ds_min_i64      vaddr:f20ee4, vdata:9ad749 offset gds
ds_min_u64      vaddr:f20ee4, vdata:9ad749 offset gds
ds_or_b64       vaddr:f20ee4, vdata:9ad749 offset gds
ds_rsub_u64     vaddr:f20ee4, vdata:9ad749 offset gds
ds_sub_u64      vaddr:f20ee4, vdata:9ad749 offset gds
ds_write_b64    vaddr:f20ee4, vdata:9ad749 offset gds
ds_xor_b64      vaddr:f20ee4, vdata:9ad749 offset gds
```

## vdst:[0f48d1:b32x2](https://llvm.org/docs/AMDGPU/gfx940_vdst_0f48d1.html), vaddr:[f20ee4](https://llvm.org/docs/AMDGPU/gfx940_vaddr_f20ee4.html) [offset0](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-ds-offset80), [offset1](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-ds-offset81), [gds](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-gds) (2 Instructions)
* vdst: `Size: 2 dwords:        v, a`
* vaddr: `Size: 1 dword:        v`
```
ds_read2_b32    vdst:0f48d1:b32x2, vaddr:f20ee4 offset0 offset1 gds
ds_read2st64_b32        vdst:0f48d1:b32x2, vaddr:f20ee4 offset0 offset1 gds
```

## vdst:[180bef:b64x2](https://llvm.org/docs/AMDGPU/gfx940_vdst_180bef.html), vaddr:[f20ee4](https://llvm.org/docs/AMDGPU/gfx940_vaddr_f20ee4.html) [offset0](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-ds-offset80), [offset1](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-ds-offset81), [gds](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-gds) (2 Instructions)
* vdst: `Size: 4 dwords:        v, a`
* vaddr: `Size: 1 dword:        v`
```
ds_read2_b64    vdst:180bef:b64x2, vaddr:f20ee4 offset0 offset1 gds
ds_read2st64_b64        vdst:180bef:b64x2, vaddr:f20ee4 offset0 offset1 gds
```

## vdst:[180bef](https://llvm.org/docs/AMDGPU/gfx940_vdst_180bef.html), vaddr:[f20ee4](https://llvm.org/docs/AMDGPU/gfx940_vaddr_f20ee4.html) [offset](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-ds-offset16), [gds](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-gds) (1 Instructions)
* vdst: `Size: 4 dwords:        v, a`
* vaddr: `Size: 1 dword:        v`
```
ds_read_b128    vdst:180bef, vaddr:f20ee4 offset gds
```

## vdst:[fa7dbd](https://llvm.org/docs/AMDGPU/gfx940_vdst_fa7dbd.html), vaddr:[f20ee4](https://llvm.org/docs/AMDGPU/gfx940_vaddr_f20ee4.html) [offset](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-ds-offset16), [gds](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-gds) (11 Instructions)
* vdst: `Size: 1 dword: v, a`
* vaddr: `Size: 1 dword:        v`
```
ds_read_b32     vdst:fa7dbd, vaddr:f20ee4 offset gds
ds_read_i16     vdst:fa7dbd, vaddr:f20ee4 offset gds
ds_read_i8      vdst:fa7dbd, vaddr:f20ee4 offset gds
ds_read_i8_d16  vdst:fa7dbd, vaddr:f20ee4 offset gds
ds_read_i8_d16_hi       vdst:fa7dbd, vaddr:f20ee4 offset gds
ds_read_u16     vdst:fa7dbd, vaddr:f20ee4 offset gds
ds_read_u16_d16 vdst:fa7dbd, vaddr:f20ee4 offset gds
ds_read_u16_d16_hi      vdst:fa7dbd, vaddr:f20ee4 offset gds
ds_read_u8      vdst:fa7dbd, vaddr:f20ee4 offset gds
ds_read_u8_d16  vdst:fa7dbd, vaddr:f20ee4 offset gds
ds_read_u8_d16_hi       vdst:fa7dbd, vaddr:f20ee4 offset gds
```

## vdst:[0f48d1](https://llvm.org/docs/AMDGPU/gfx940_vdst_0f48d1.html), vaddr:[f20ee4](https://llvm.org/docs/AMDGPU/gfx940_vaddr_f20ee4.html) [offset](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-ds-offset16), [gds](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-gds) (1 Instructions)
* vdst: `Size: 2 dwords:        v, a`
* vaddr: `Size: 1 dword:        v`
```
ds_read_b64     vdst:0f48d1, vaddr:f20ee4 offset gds
```

## vdst:[260aca](https://llvm.org/docs/AMDGPU/gfx940_vdst_260aca.html), vaddr:[f20ee4](https://llvm.org/docs/AMDGPU/gfx940_vaddr_f20ee4.html) [offset](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-ds-offset16), [gds](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-gds) (1 Instructions)
* vdst: `Size: 3 dwords:        v, a`
* vaddr: `Size: 1 dword:        v`
```
ds_read_b96     vdst:260aca, vaddr:f20ee4 offset gds
```

## vdst:[fa7dbd](https://llvm.org/docs/AMDGPU/gfx940_vdst_fa7dbd.html), vaddr:[f20ee4](https://llvm.org/docs/AMDGPU/gfx940_vaddr_f20ee4.html) [pattern](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-sw-offset16), [gds](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-gds) (1 Instructions)
* vdst: `Size: 1 dword: v, a`
* vaddr: `Size: 1 dword:        v`
```
ds_swizzle_b32  vdst:fa7dbd, vaddr:f20ee4 pattern gds
```

## vaddr:[f20ee4](https://llvm.org/docs/AMDGPU/gfx940_vaddr_f20ee4.html), vdata:[848ff7](https://llvm.org/docs/AMDGPU/gfx940_vdata_848ff7.html) [offset](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-ds-offset16), [gds](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-gds) (1 Instructions)
* vaddr: `Size: 1 dword:        v`
* vdata: `Size: 4 dwords:       v, a`
```
ds_write_b128   vaddr:f20ee4, vdata:848ff7 offset gds
```

## vaddr:[f20ee4](https://llvm.org/docs/AMDGPU/gfx940_vaddr_f20ee4.html), vdata:[cfb402](https://llvm.org/docs/AMDGPU/gfx940_vdata_cfb402.html) [offset](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-ds-offset16), [gds](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-gds) (1 Instructions)
* vaddr: `Size: 1 dword:        v`
* vdata: `Size: 3 dwords:       v, a`
```
ds_write_b96    vaddr:f20ee4, vdata:cfb402 offset gds
```

## vdst:[fa7dbd](https://llvm.org/docs/AMDGPU/gfx940_vdst_fa7dbd.html), vaddr:[f20ee4](https://llvm.org/docs/AMDGPU/gfx940_vaddr_f20ee4.html), vdata:[be4895](https://llvm.org/docs/AMDGPU/gfx940_vdata_be4895.html) [offset](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-ds-offset16), [gds](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-gds) (18 Instructions)
* vdst: `Size: 1 dword: v, a`
* vaddr: `Size: 1 dword:        v`
* vdata: `Size: 1 dword:        v, a`
```
ds_add_rtn_f32  vdst:fa7dbd, vaddr:f20ee4, vdata:be4895 offset gds
ds_add_rtn_u32  vdst:fa7dbd, vaddr:f20ee4, vdata:be4895 offset gds
ds_and_rtn_b32  vdst:fa7dbd, vaddr:f20ee4, vdata:be4895 offset gds
ds_dec_rtn_u32  vdst:fa7dbd, vaddr:f20ee4, vdata:be4895 offset gds
ds_inc_rtn_u32  vdst:fa7dbd, vaddr:f20ee4, vdata:be4895 offset gds
ds_max_rtn_f32  vdst:fa7dbd, vaddr:f20ee4, vdata:be4895 offset gds
ds_max_rtn_i32  vdst:fa7dbd, vaddr:f20ee4, vdata:be4895 offset gds
ds_max_rtn_u32  vdst:fa7dbd, vaddr:f20ee4, vdata:be4895 offset gds
ds_min_rtn_f32  vdst:fa7dbd, vaddr:f20ee4, vdata:be4895 offset gds
ds_min_rtn_i32  vdst:fa7dbd, vaddr:f20ee4, vdata:be4895 offset gds
ds_min_rtn_u32  vdst:fa7dbd, vaddr:f20ee4, vdata:be4895 offset gds
ds_or_rtn_b32   vdst:fa7dbd, vaddr:f20ee4, vdata:be4895 offset gds
ds_pk_add_rtn_bf16      vdst:fa7dbd, vaddr:f20ee4, vdata:be4895 offset gds
ds_pk_add_rtn_f16       vdst:fa7dbd, vaddr:f20ee4, vdata:be4895 offset gds
ds_rsub_rtn_u32 vdst:fa7dbd, vaddr:f20ee4, vdata:be4895 offset gds
ds_sub_rtn_u32  vdst:fa7dbd, vaddr:f20ee4, vdata:be4895 offset gds
ds_wrxchg_rtn_b32       vdst:fa7dbd, vaddr:f20ee4, vdata:be4895 offset gds
ds_xor_rtn_b32  vdst:fa7dbd, vaddr:f20ee4, vdata:be4895 offset gds
```

## vdst:[0f48d1](https://llvm.org/docs/AMDGPU/gfx940_vdst_0f48d1.html), vaddr:[f20ee4](https://llvm.org/docs/AMDGPU/gfx940_vaddr_f20ee4.html), vdata:[9ad749](https://llvm.org/docs/AMDGPU/gfx940_vdata_9ad749.html) [offset](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-ds-offset16), [gds](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-gds) (17 Instructions)
* vdst: `Size: 2 dwords:        v, a`
* vaddr: `Size: 1 dword:        v`
* vdata: `Size: 2 dwords:       v, a`
```
ds_add_rtn_f64  vdst:0f48d1, vaddr:f20ee4, vdata:9ad749 offset gds
ds_add_rtn_u64  vdst:0f48d1, vaddr:f20ee4, vdata:9ad749 offset gds
ds_and_rtn_b64  vdst:0f48d1, vaddr:f20ee4, vdata:9ad749 offset gds
ds_condxchg32_rtn_b64   vdst:0f48d1, vaddr:f20ee4, vdata:9ad749 offset gds
ds_dec_rtn_u64  vdst:0f48d1, vaddr:f20ee4, vdata:9ad749 offset gds
ds_inc_rtn_u64  vdst:0f48d1, vaddr:f20ee4, vdata:9ad749 offset gds
ds_max_rtn_f64  vdst:0f48d1, vaddr:f20ee4, vdata:9ad749 offset gds
ds_max_rtn_i64  vdst:0f48d1, vaddr:f20ee4, vdata:9ad749 offset gds
ds_max_rtn_u64  vdst:0f48d1, vaddr:f20ee4, vdata:9ad749 offset gds
ds_min_rtn_f64  vdst:0f48d1, vaddr:f20ee4, vdata:9ad749 offset gds
ds_min_rtn_i64  vdst:0f48d1, vaddr:f20ee4, vdata:9ad749 offset gds
ds_min_rtn_u64  vdst:0f48d1, vaddr:f20ee4, vdata:9ad749 offset gds
ds_or_rtn_b64   vdst:0f48d1, vaddr:f20ee4, vdata:9ad749 offset gds
ds_rsub_rtn_u64 vdst:0f48d1, vaddr:f20ee4, vdata:9ad749 offset gds
ds_sub_rtn_u64  vdst:0f48d1, vaddr:f20ee4, vdata:9ad749 offset gds
ds_wrxchg_rtn_b64       vdst:0f48d1, vaddr:f20ee4, vdata:9ad749 offset gds
ds_xor_rtn_b64  vdst:0f48d1, vaddr:f20ee4, vdata:9ad749 offset gds
```

## vdst:[fa7dbd](https://llvm.org/docs/AMDGPU/gfx940_vdst_fa7dbd.html), vaddr:[f20ee4](https://llvm.org/docs/AMDGPU/gfx940_vaddr_f20ee4.html), vdata:[be4895](https://llvm.org/docs/AMDGPU/gfx940_vdata_be4895.html) [offset](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-ds-offset16) (2 Instructions)
* vdst: `Size: 1 dword: v, a`
* vaddr: `Size: 1 dword:        v`
* vdata: `Size: 1 dword:        v, a`
```
ds_bpermute_b32 vdst:fa7dbd, vaddr:f20ee4, vdata:be4895 offset
ds_permute_b32  vdst:fa7dbd, vaddr:f20ee4, vdata:be4895 offset
```

## vaddr:[f20ee4](https://llvm.org/docs/AMDGPU/gfx940_vaddr_f20ee4.html), vdata0:[be4895](https://llvm.org/docs/AMDGPU/gfx940_vdata0_be4895.html), vdata1:[be4895](https://llvm.org/docs/AMDGPU/gfx940_vdata1_be4895.html) [offset](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-ds-offset16), [gds](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-gds) (3 Instructions)
* vaddr: `Size: 1 dword:        v`
* vdata0: `Size: 1 dword:       v, a`
* vdata1: `Size: 1 dword:       v, a`
```
ds_cmpst_b32    vaddr:f20ee4, vdata0:be4895, vdata1:be4895 offset gds
ds_cmpst_f32    vaddr:f20ee4, vdata0:be4895, vdata1:be4895 offset gds
ds_mskor_b32    vaddr:f20ee4, vdata0:be4895, vdata1:be4895 offset gds
```

## vaddr:[f20ee4](https://llvm.org/docs/AMDGPU/gfx940_vaddr_f20ee4.html), vdata0:[9ad749](https://llvm.org/docs/AMDGPU/gfx940_vdata0_9ad749.html), vdata1:[9ad749](https://llvm.org/docs/AMDGPU/gfx940_vdata1_9ad749.html) [offset](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-ds-offset16), [gds](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-gds) (3 Instructions)
* vaddr: `Size: 1 dword:        v`
* vdata0: `Size: 2 dwords:      v, a`
* vdata1: `Size: 2 dwords:      v, a`
```
ds_cmpst_b64    vaddr:f20ee4, vdata0:9ad749, vdata1:9ad749 offset gds
ds_cmpst_f64    vaddr:f20ee4, vdata0:9ad749, vdata1:9ad749 offset gds
ds_mskor_b64    vaddr:f20ee4, vdata0:9ad749, vdata1:9ad749 offset gds
```

## vaddr:[f20ee4](https://llvm.org/docs/AMDGPU/gfx940_vaddr_f20ee4.html), vdata0:[be4895](https://llvm.org/docs/AMDGPU/gfx940_vdata0_be4895.html), vdata1:[be4895](https://llvm.org/docs/AMDGPU/gfx940_vdata1_be4895.html) [offset0](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-ds-offset80), [offset1](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-ds-offset81), [gds](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-gds) (2 Instructions)
* vaddr: `Size: 1 dword:        v`
* vdata0: `Size: 1 dword:       v, a`
* vdata1: `Size: 1 dword:       v, a`
```
ds_write2_b32   vaddr:f20ee4, vdata0:be4895, vdata1:be4895 offset0 offset1 gds
ds_write2st64_b32       vaddr:f20ee4, vdata0:be4895, vdata1:be4895 offset0 offset1 gds
```

## vaddr:[f20ee4](https://llvm.org/docs/AMDGPU/gfx940_vaddr_f20ee4.html), vdata0:[9ad749](https://llvm.org/docs/AMDGPU/gfx940_vdata0_9ad749.html), vdata1:[9ad749](https://llvm.org/docs/AMDGPU/gfx940_vdata1_9ad749.html) [offset0](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-ds-offset80), [offset1](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-ds-offset81), [gds](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-gds) (2 Instructions)
* vaddr: `Size: 1 dword:        v`
* vdata0: `Size: 2 dwords:      v, a`
* vdata1: `Size: 2 dwords:      v, a`
```
ds_write2_b64   vaddr:f20ee4, vdata0:9ad749, vdata1:9ad749 offset0 offset1 gds
ds_write2st64_b64       vaddr:f20ee4, vdata0:9ad749, vdata1:9ad749 offset0 offset1 gds
```

## vdst:[fa7dbd](https://llvm.org/docs/AMDGPU/gfx940_vdst_fa7dbd.html), vaddr:[f20ee4](https://llvm.org/docs/AMDGPU/gfx940_vaddr_f20ee4.html), vdata0:[be4895](https://llvm.org/docs/AMDGPU/gfx940_vdata0_be4895.html), vdata1:[be4895](https://llvm.org/docs/AMDGPU/gfx940_vdata1_be4895.html) [offset](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-ds-offset16), [gds](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-gds) (4 Instructions)
* vdst: `Size: 1 dword: v, a`
* vaddr: `Size: 1 dword:        v`
* vdata0: `Size: 1 dword:       v, a`
* vdata1: `Size: 1 dword:       v, a`
```
ds_cmpst_rtn_b32        vdst:fa7dbd, vaddr:f20ee4, vdata0:be4895, vdata1:be4895 offset gds
ds_cmpst_rtn_f32        vdst:fa7dbd, vaddr:f20ee4, vdata0:be4895, vdata1:be4895 offset gds
ds_mskor_rtn_b32        vdst:fa7dbd, vaddr:f20ee4, vdata0:be4895, vdata1:be4895 offset gds
ds_wrap_rtn_b32 vdst:fa7dbd, vaddr:f20ee4, vdata0:be4895, vdata1:be4895 offset gds
```

## vdst:[0f48d1](https://llvm.org/docs/AMDGPU/gfx940_vdst_0f48d1.html), vaddr:[f20ee4](https://llvm.org/docs/AMDGPU/gfx940_vaddr_f20ee4.html), vdata0:[9ad749](https://llvm.org/docs/AMDGPU/gfx940_vdata0_9ad749.html), vdata1:[9ad749](https://llvm.org/docs/AMDGPU/gfx940_vdata1_9ad749.html) [offset](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-ds-offset16), [gds](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-gds) (3 Instructions)
* vdst: `Size: 2 dwords:        v, a`
* vaddr: `Size: 1 dword:        v`
* vdata0: `Size: 2 dwords:      v, a`
* vdata1: `Size: 2 dwords:      v, a`
```
ds_cmpst_rtn_b64        vdst:0f48d1, vaddr:f20ee4, vdata0:9ad749, vdata1:9ad749 offset gds
ds_cmpst_rtn_f64        vdst:0f48d1, vaddr:f20ee4, vdata0:9ad749, vdata1:9ad749 offset gds
ds_mskor_rtn_b64        vdst:0f48d1, vaddr:f20ee4, vdata0:9ad749, vdata1:9ad749 offset gds
```

## vdst:[0f48d1:b32x2](https://llvm.org/docs/AMDGPU/gfx940_vdst_0f48d1.html), vaddr:[f20ee4](https://llvm.org/docs/AMDGPU/gfx940_vaddr_f20ee4.html), vdata0:[be4895](https://llvm.org/docs/AMDGPU/gfx940_vdata0_be4895.html), vdata1:[be4895](https://llvm.org/docs/AMDGPU/gfx940_vdata1_be4895.html) [offset0](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-ds-offset80), [offset1](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-ds-offset81), [gds](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-gds) (2 Instructions)
* vdst: `Size: 2 dwords:        v, a`
* vaddr: `Size: 1 dword:        v`
* vdata0: `Size: 1 dword:       v, a`
* vdata1: `Size: 1 dword:       v, a`
```
ds_wrxchg2_rtn_b32      vdst:0f48d1:b32x2, vaddr:f20ee4, vdata0:be4895, vdata1:be4895 offset0 offset1 gds
ds_wrxchg2st64_rtn_b32  vdst:0f48d1:b32x2, vaddr:f20ee4, vdata0:be4895, vdata1:be4895 offset0 offset1 gds
```

## vdst:[180bef:b64x2](https://llvm.org/docs/AMDGPU/gfx940_vdst_180bef.html), vaddr:[f20ee4](https://llvm.org/docs/AMDGPU/gfx940_vaddr_f20ee4.html), vdata0:[9ad749](https://llvm.org/docs/AMDGPU/gfx940_vdata0_9ad749.html), vdata1:[9ad749](https://llvm.org/docs/AMDGPU/gfx940_vdata1_9ad749.html) [offset0](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-ds-offset80), [offset1](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-ds-offset81), [gds](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-gds) (2 Instructions)
* vdst: `Size: 4 dwords:        v, a`
* vaddr: `Size: 1 dword:        v`
* vdata0: `Size: 2 dwords:      v, a`
* vdata1: `Size: 2 dwords:      v, a`
```
ds_wrxchg2_rtn_b64      vdst:180bef:b64x2, vaddr:f20ee4, vdata0:9ad749, vdata1:9ad749 offset0 offset1 gds
ds_wrxchg2st64_rtn_b64  vdst:180bef:b64x2, vaddr:f20ee4, vdata0:9ad749, vdata1:9ad749 offset0 offset1 gds
```
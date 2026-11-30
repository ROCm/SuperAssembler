<!-- Copyright Advanced Micro Devices, Inc. -->
<!-- SPDX-License-Identifier: MIT -->

# 11 Operand Types:
```
vdst:fa7dbd: Size: 1 dword:     v, a
vdst:0f48d1: Size: 2 dwords:    v, a
vdst:260aca: Size: 3 dwords:    v, a
vdst:180bef: Size: 4 dwords:    v, a
addr:c8b8d4: UNKOWN
data0:be4895: UNKOWN
data0:9ad749: UNKOWN
data1:be4895: UNKOWN
data1:9ad749: UNKOWN
data0:848ff7: UNKOWN
data0:cfb402: UNKOWN
```
# 19 Operand Groups:
##  [offset0](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-ds-offset80), [offset1](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-ds-offset81), [offset](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-ds-offset16), [gds](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-gds) (1 Instructions)
```
ds_nop   offset0 offset1 offset gds
```

## vdst:[fa7dbd](https://llvm.org/docs/AMDGPU/gfx950_vdst_fa7dbd.html) [offset0](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-ds-offset80), [offset1](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-ds-offset81), [offset](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-ds-offset16), [gds](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-gds) (3 Instructions)
* vdst: `Size: 1 dword: v, a`
```
ds_append       vdst:fa7dbd offset0 offset1 offset gds
ds_consume      vdst:fa7dbd offset0 offset1 offset gds
ds_read_addtid_b32      vdst:fa7dbd offset0 offset1 offset gds
```

## data0:[be4895](https://llvm.org/docs/AMDGPU/gfx950_data0_be4895.html) [offset0](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-ds-offset80), [offset1](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-ds-offset81), [offset](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-ds-offset16), [gds](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-gds) (1 Instructions)
* data0: `UNKOWN`
```
ds_write_addtid_b32     data0:be4895 offset0 offset1 offset gds
```

## addr:[c8b8d4](https://llvm.org/docs/AMDGPU/gfx950_addr_c8b8d4.html), data0:[be4895](https://llvm.org/docs/AMDGPU/gfx950_data0_be4895.html) [offset0](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-ds-offset80), [offset1](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-ds-offset81), [offset](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-ds-offset16), [gds](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-gds) (22 Instructions)
* addr: `UNKOWN`
* data0: `UNKOWN`
```
ds_add_f32      addr:c8b8d4, data0:be4895 offset0 offset1 offset gds
ds_add_u32      addr:c8b8d4, data0:be4895 offset0 offset1 offset gds
ds_and_b32      addr:c8b8d4, data0:be4895 offset0 offset1 offset gds
ds_dec_u32      addr:c8b8d4, data0:be4895 offset0 offset1 offset gds
ds_inc_u32      addr:c8b8d4, data0:be4895 offset0 offset1 offset gds
ds_max_f32      addr:c8b8d4, data0:be4895 offset0 offset1 offset gds
ds_max_i32      addr:c8b8d4, data0:be4895 offset0 offset1 offset gds
ds_max_u32      addr:c8b8d4, data0:be4895 offset0 offset1 offset gds
ds_min_f32      addr:c8b8d4, data0:be4895 offset0 offset1 offset gds
ds_min_i32      addr:c8b8d4, data0:be4895 offset0 offset1 offset gds
ds_min_u32      addr:c8b8d4, data0:be4895 offset0 offset1 offset gds
ds_or_b32       addr:c8b8d4, data0:be4895 offset0 offset1 offset gds
ds_pk_add_bf16  addr:c8b8d4, data0:be4895 offset0 offset1 offset gds
ds_pk_add_f16   addr:c8b8d4, data0:be4895 offset0 offset1 offset gds
ds_rsub_u32     addr:c8b8d4, data0:be4895 offset0 offset1 offset gds
ds_sub_u32      addr:c8b8d4, data0:be4895 offset0 offset1 offset gds
ds_write_b16    addr:c8b8d4, data0:be4895 offset0 offset1 offset gds
ds_write_b16_d16_hi     addr:c8b8d4, data0:be4895 offset0 offset1 offset gds
ds_write_b32    addr:c8b8d4, data0:be4895 offset0 offset1 offset gds
ds_write_b8     addr:c8b8d4, data0:be4895 offset0 offset1 offset gds
ds_write_b8_d16_hi      addr:c8b8d4, data0:be4895 offset0 offset1 offset gds
ds_xor_b32      addr:c8b8d4, data0:be4895 offset0 offset1 offset gds
```

## addr:[c8b8d4](https://llvm.org/docs/AMDGPU/gfx950_addr_c8b8d4.html), data0:[9ad749](https://llvm.org/docs/AMDGPU/gfx950_data0_9ad749.html) [offset0](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-ds-offset80), [offset1](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-ds-offset81), [offset](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-ds-offset16), [gds](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-gds) (16 Instructions)
* addr: `UNKOWN`
* data0: `UNKOWN`
```
ds_add_f64      addr:c8b8d4, data0:9ad749 offset0 offset1 offset gds
ds_add_u64      addr:c8b8d4, data0:9ad749 offset0 offset1 offset gds
ds_and_b64      addr:c8b8d4, data0:9ad749 offset0 offset1 offset gds
ds_dec_u64      addr:c8b8d4, data0:9ad749 offset0 offset1 offset gds
ds_inc_u64      addr:c8b8d4, data0:9ad749 offset0 offset1 offset gds
ds_max_f64      addr:c8b8d4, data0:9ad749 offset0 offset1 offset gds
ds_max_i64      addr:c8b8d4, data0:9ad749 offset0 offset1 offset gds
ds_max_u64      addr:c8b8d4, data0:9ad749 offset0 offset1 offset gds
ds_min_f64      addr:c8b8d4, data0:9ad749 offset0 offset1 offset gds
ds_min_i64      addr:c8b8d4, data0:9ad749 offset0 offset1 offset gds
ds_min_u64      addr:c8b8d4, data0:9ad749 offset0 offset1 offset gds
ds_or_b64       addr:c8b8d4, data0:9ad749 offset0 offset1 offset gds
ds_rsub_u64     addr:c8b8d4, data0:9ad749 offset0 offset1 offset gds
ds_sub_u64      addr:c8b8d4, data0:9ad749 offset0 offset1 offset gds
ds_write_b64    addr:c8b8d4, data0:9ad749 offset0 offset1 offset gds
ds_xor_b64      addr:c8b8d4, data0:9ad749 offset0 offset1 offset gds
```

## vdst:[0f48d1](https://llvm.org/docs/AMDGPU/gfx950_vdst_0f48d1.html), addr:[c8b8d4](https://llvm.org/docs/AMDGPU/gfx950_addr_c8b8d4.html) [offset0](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-ds-offset80), [offset1](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-ds-offset81), [offset](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-ds-offset16), [gds](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-gds) (6 Instructions)
* vdst: `Size: 2 dwords:        v, a`
* addr: `UNKOWN`
```
ds_read2_b32    vdst:0f48d1, addr:c8b8d4 offset0 offset1 offset gds
ds_read2st64_b32        vdst:0f48d1, addr:c8b8d4 offset0 offset1 offset gds
ds_read_b64     vdst:0f48d1, addr:c8b8d4 offset0 offset1 offset gds
ds_read_b64_tr_b16      vdst:0f48d1, addr:c8b8d4 offset0 offset1 offset gds
ds_read_b64_tr_b4       vdst:0f48d1, addr:c8b8d4 offset0 offset1 offset gds
ds_read_b64_tr_b8       vdst:0f48d1, addr:c8b8d4 offset0 offset1 offset gds
```

## vdst:[180bef](https://llvm.org/docs/AMDGPU/gfx950_vdst_180bef.html), addr:[c8b8d4](https://llvm.org/docs/AMDGPU/gfx950_addr_c8b8d4.html) [offset0](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-ds-offset80), [offset1](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-ds-offset81), [offset](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-ds-offset16), [gds](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-gds) (3 Instructions)
* vdst: `Size: 4 dwords:        v, a`
* addr: `UNKOWN`
```
ds_read2_b64    vdst:180bef, addr:c8b8d4 offset0 offset1 offset gds
ds_read2st64_b64        vdst:180bef, addr:c8b8d4 offset0 offset1 offset gds
ds_read_b128    vdst:180bef, addr:c8b8d4 offset0 offset1 offset gds
```

## vdst:[fa7dbd](https://llvm.org/docs/AMDGPU/gfx950_vdst_fa7dbd.html), addr:[c8b8d4](https://llvm.org/docs/AMDGPU/gfx950_addr_c8b8d4.html) [offset0](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-ds-offset80), [offset1](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-ds-offset81), [offset](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-ds-offset16), [gds](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-gds) (12 Instructions)
* vdst: `Size: 1 dword: v, a`
* addr: `UNKOWN`
```
ds_read_b32     vdst:fa7dbd, addr:c8b8d4 offset0 offset1 offset gds
ds_read_i16     vdst:fa7dbd, addr:c8b8d4 offset0 offset1 offset gds
ds_read_i8      vdst:fa7dbd, addr:c8b8d4 offset0 offset1 offset gds
ds_read_i8_d16  vdst:fa7dbd, addr:c8b8d4 offset0 offset1 offset gds
ds_read_i8_d16_hi       vdst:fa7dbd, addr:c8b8d4 offset0 offset1 offset gds
ds_read_u16     vdst:fa7dbd, addr:c8b8d4 offset0 offset1 offset gds
ds_read_u16_d16 vdst:fa7dbd, addr:c8b8d4 offset0 offset1 offset gds
ds_read_u16_d16_hi      vdst:fa7dbd, addr:c8b8d4 offset0 offset1 offset gds
ds_read_u8      vdst:fa7dbd, addr:c8b8d4 offset0 offset1 offset gds
ds_read_u8_d16  vdst:fa7dbd, addr:c8b8d4 offset0 offset1 offset gds
ds_read_u8_d16_hi       vdst:fa7dbd, addr:c8b8d4 offset0 offset1 offset gds
ds_swizzle_b32  vdst:fa7dbd, addr:c8b8d4 offset0 offset1 offset gds
```

## vdst:[260aca](https://llvm.org/docs/AMDGPU/gfx950_vdst_260aca.html), addr:[c8b8d4](https://llvm.org/docs/AMDGPU/gfx950_addr_c8b8d4.html) [offset0](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-ds-offset80), [offset1](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-ds-offset81), [offset](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-ds-offset16), [gds](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-gds) (2 Instructions)
* vdst: `Size: 3 dwords:        v, a`
* addr: `UNKOWN`
```
ds_read_b96     vdst:260aca, addr:c8b8d4 offset0 offset1 offset gds
ds_read_b96_tr_b6       vdst:260aca, addr:c8b8d4 offset0 offset1 offset gds
```

## addr:[c8b8d4](https://llvm.org/docs/AMDGPU/gfx950_addr_c8b8d4.html), data0:[848ff7](https://llvm.org/docs/AMDGPU/gfx950_data0_848ff7.html) [offset0](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-ds-offset80), [offset1](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-ds-offset81), [offset](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-ds-offset16), [gds](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-gds) (1 Instructions)
* addr: `UNKOWN`
* data0: `UNKOWN`
```
ds_write_b128   addr:c8b8d4, data0:848ff7 offset0 offset1 offset gds
```

## addr:[c8b8d4](https://llvm.org/docs/AMDGPU/gfx950_addr_c8b8d4.html), data0:[cfb402](https://llvm.org/docs/AMDGPU/gfx950_data0_cfb402.html) [offset0](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-ds-offset80), [offset1](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-ds-offset81), [offset](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-ds-offset16), [gds](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-gds) (1 Instructions)
* addr: `UNKOWN`
* data0: `UNKOWN`
```
ds_write_b96    addr:c8b8d4, data0:cfb402 offset0 offset1 offset gds
```

## vdst:[fa7dbd](https://llvm.org/docs/AMDGPU/gfx950_vdst_fa7dbd.html), addr:[c8b8d4](https://llvm.org/docs/AMDGPU/gfx950_addr_c8b8d4.html), data0:[be4895](https://llvm.org/docs/AMDGPU/gfx950_data0_be4895.html) [offset0](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-ds-offset80), [offset1](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-ds-offset81), [offset](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-ds-offset16), [gds](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-gds) (20 Instructions)
* vdst: `Size: 1 dword: v, a`
* addr: `UNKOWN`
* data0: `UNKOWN`
```
ds_add_rtn_f32  vdst:fa7dbd, addr:c8b8d4, data0:be4895 offset0 offset1 offset gds
ds_add_rtn_u32  vdst:fa7dbd, addr:c8b8d4, data0:be4895 offset0 offset1 offset gds
ds_and_rtn_b32  vdst:fa7dbd, addr:c8b8d4, data0:be4895 offset0 offset1 offset gds
ds_bpermute_b32 vdst:fa7dbd, addr:c8b8d4, data0:be4895 offset0 offset1 offset gds
ds_dec_rtn_u32  vdst:fa7dbd, addr:c8b8d4, data0:be4895 offset0 offset1 offset gds
ds_inc_rtn_u32  vdst:fa7dbd, addr:c8b8d4, data0:be4895 offset0 offset1 offset gds
ds_max_rtn_f32  vdst:fa7dbd, addr:c8b8d4, data0:be4895 offset0 offset1 offset gds
ds_max_rtn_i32  vdst:fa7dbd, addr:c8b8d4, data0:be4895 offset0 offset1 offset gds
ds_max_rtn_u32  vdst:fa7dbd, addr:c8b8d4, data0:be4895 offset0 offset1 offset gds
ds_min_rtn_f32  vdst:fa7dbd, addr:c8b8d4, data0:be4895 offset0 offset1 offset gds
ds_min_rtn_i32  vdst:fa7dbd, addr:c8b8d4, data0:be4895 offset0 offset1 offset gds
ds_min_rtn_u32  vdst:fa7dbd, addr:c8b8d4, data0:be4895 offset0 offset1 offset gds
ds_or_rtn_b32   vdst:fa7dbd, addr:c8b8d4, data0:be4895 offset0 offset1 offset gds
ds_permute_b32  vdst:fa7dbd, addr:c8b8d4, data0:be4895 offset0 offset1 offset gds
ds_pk_add_rtn_bf16      vdst:fa7dbd, addr:c8b8d4, data0:be4895 offset0 offset1 offset gds
ds_pk_add_rtn_f16       vdst:fa7dbd, addr:c8b8d4, data0:be4895 offset0 offset1 offset gds
ds_rsub_rtn_u32 vdst:fa7dbd, addr:c8b8d4, data0:be4895 offset0 offset1 offset gds
ds_sub_rtn_u32  vdst:fa7dbd, addr:c8b8d4, data0:be4895 offset0 offset1 offset gds
ds_wrxchg_rtn_b32       vdst:fa7dbd, addr:c8b8d4, data0:be4895 offset0 offset1 offset gds
ds_xor_rtn_b32  vdst:fa7dbd, addr:c8b8d4, data0:be4895 offset0 offset1 offset gds
```

## vdst:[0f48d1](https://llvm.org/docs/AMDGPU/gfx950_vdst_0f48d1.html), addr:[c8b8d4](https://llvm.org/docs/AMDGPU/gfx950_addr_c8b8d4.html), data0:[9ad749](https://llvm.org/docs/AMDGPU/gfx950_data0_9ad749.html) [offset0](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-ds-offset80), [offset1](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-ds-offset81), [offset](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-ds-offset16), [gds](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-gds) (17 Instructions)
* vdst: `Size: 2 dwords:        v, a`
* addr: `UNKOWN`
* data0: `UNKOWN`
```
ds_add_rtn_f64  vdst:0f48d1, addr:c8b8d4, data0:9ad749 offset0 offset1 offset gds
ds_add_rtn_u64  vdst:0f48d1, addr:c8b8d4, data0:9ad749 offset0 offset1 offset gds
ds_and_rtn_b64  vdst:0f48d1, addr:c8b8d4, data0:9ad749 offset0 offset1 offset gds
ds_condxchg32_rtn_b64   vdst:0f48d1, addr:c8b8d4, data0:9ad749 offset0 offset1 offset gds
ds_dec_rtn_u64  vdst:0f48d1, addr:c8b8d4, data0:9ad749 offset0 offset1 offset gds
ds_inc_rtn_u64  vdst:0f48d1, addr:c8b8d4, data0:9ad749 offset0 offset1 offset gds
ds_max_rtn_f64  vdst:0f48d1, addr:c8b8d4, data0:9ad749 offset0 offset1 offset gds
ds_max_rtn_i64  vdst:0f48d1, addr:c8b8d4, data0:9ad749 offset0 offset1 offset gds
ds_max_rtn_u64  vdst:0f48d1, addr:c8b8d4, data0:9ad749 offset0 offset1 offset gds
ds_min_rtn_f64  vdst:0f48d1, addr:c8b8d4, data0:9ad749 offset0 offset1 offset gds
ds_min_rtn_i64  vdst:0f48d1, addr:c8b8d4, data0:9ad749 offset0 offset1 offset gds
ds_min_rtn_u64  vdst:0f48d1, addr:c8b8d4, data0:9ad749 offset0 offset1 offset gds
ds_or_rtn_b64   vdst:0f48d1, addr:c8b8d4, data0:9ad749 offset0 offset1 offset gds
ds_rsub_rtn_u64 vdst:0f48d1, addr:c8b8d4, data0:9ad749 offset0 offset1 offset gds
ds_sub_rtn_u64  vdst:0f48d1, addr:c8b8d4, data0:9ad749 offset0 offset1 offset gds
ds_wrxchg_rtn_b64       vdst:0f48d1, addr:c8b8d4, data0:9ad749 offset0 offset1 offset gds
ds_xor_rtn_b64  vdst:0f48d1, addr:c8b8d4, data0:9ad749 offset0 offset1 offset gds
```

## addr:[c8b8d4](https://llvm.org/docs/AMDGPU/gfx950_addr_c8b8d4.html), data0:[be4895](https://llvm.org/docs/AMDGPU/gfx950_data0_be4895.html), data1:[be4895](https://llvm.org/docs/AMDGPU/gfx950_data1_be4895.html) [offset0](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-ds-offset80), [offset1](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-ds-offset81), [offset](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-ds-offset16), [gds](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-gds) (5 Instructions)
* addr: `UNKOWN`
* data0: `UNKOWN`
* data1: `UNKOWN`
```
ds_cmpst_b32    addr:c8b8d4, data0:be4895, data1:be4895 offset0 offset1 offset gds
ds_cmpst_f32    addr:c8b8d4, data0:be4895, data1:be4895 offset0 offset1 offset gds
ds_mskor_b32    addr:c8b8d4, data0:be4895, data1:be4895 offset0 offset1 offset gds
ds_write2_b32   addr:c8b8d4, data0:be4895, data1:be4895 offset0 offset1 offset gds
ds_write2st64_b32       addr:c8b8d4, data0:be4895, data1:be4895 offset0 offset1 offset gds
```

## addr:[c8b8d4](https://llvm.org/docs/AMDGPU/gfx950_addr_c8b8d4.html), data0:[9ad749](https://llvm.org/docs/AMDGPU/gfx950_data0_9ad749.html), data1:[9ad749](https://llvm.org/docs/AMDGPU/gfx950_data1_9ad749.html) [offset0](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-ds-offset80), [offset1](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-ds-offset81), [offset](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-ds-offset16), [gds](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-gds) (5 Instructions)
* addr: `UNKOWN`
* data0: `UNKOWN`
* data1: `UNKOWN`
```
ds_cmpst_b64    addr:c8b8d4, data0:9ad749, data1:9ad749 offset0 offset1 offset gds
ds_cmpst_f64    addr:c8b8d4, data0:9ad749, data1:9ad749 offset0 offset1 offset gds
ds_mskor_b64    addr:c8b8d4, data0:9ad749, data1:9ad749 offset0 offset1 offset gds
ds_write2_b64   addr:c8b8d4, data0:9ad749, data1:9ad749 offset0 offset1 offset gds
ds_write2st64_b64       addr:c8b8d4, data0:9ad749, data1:9ad749 offset0 offset1 offset gds
```

## vdst:[fa7dbd](https://llvm.org/docs/AMDGPU/gfx950_vdst_fa7dbd.html), addr:[c8b8d4](https://llvm.org/docs/AMDGPU/gfx950_addr_c8b8d4.html), data0:[be4895](https://llvm.org/docs/AMDGPU/gfx950_data0_be4895.html), data1:[be4895](https://llvm.org/docs/AMDGPU/gfx950_data1_be4895.html) [offset0](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-ds-offset80), [offset1](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-ds-offset81), [offset](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-ds-offset16), [gds](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-gds) (4 Instructions)
* vdst: `Size: 1 dword: v, a`
* addr: `UNKOWN`
* data0: `UNKOWN`
* data1: `UNKOWN`
```
ds_cmpst_rtn_b32        vdst:fa7dbd, addr:c8b8d4, data0:be4895, data1:be4895 offset0 offset1 offset gds
ds_cmpst_rtn_f32        vdst:fa7dbd, addr:c8b8d4, data0:be4895, data1:be4895 offset0 offset1 offset gds
ds_mskor_rtn_b32        vdst:fa7dbd, addr:c8b8d4, data0:be4895, data1:be4895 offset0 offset1 offset gds
ds_wrap_rtn_b32 vdst:fa7dbd, addr:c8b8d4, data0:be4895, data1:be4895 offset0 offset1 offset gds
```

## vdst:[0f48d1](https://llvm.org/docs/AMDGPU/gfx950_vdst_0f48d1.html), addr:[c8b8d4](https://llvm.org/docs/AMDGPU/gfx950_addr_c8b8d4.html), data0:[9ad749](https://llvm.org/docs/AMDGPU/gfx950_data0_9ad749.html), data1:[9ad749](https://llvm.org/docs/AMDGPU/gfx950_data1_9ad749.html) [offset0](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-ds-offset80), [offset1](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-ds-offset81), [offset](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-ds-offset16), [gds](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-gds) (3 Instructions)
* vdst: `Size: 2 dwords:        v, a`
* addr: `UNKOWN`
* data0: `UNKOWN`
* data1: `UNKOWN`
```
ds_cmpst_rtn_b64        vdst:0f48d1, addr:c8b8d4, data0:9ad749, data1:9ad749 offset0 offset1 offset gds
ds_cmpst_rtn_f64        vdst:0f48d1, addr:c8b8d4, data0:9ad749, data1:9ad749 offset0 offset1 offset gds
ds_mskor_rtn_b64        vdst:0f48d1, addr:c8b8d4, data0:9ad749, data1:9ad749 offset0 offset1 offset gds
```

## vdst:[0f48d1](https://llvm.org/docs/AMDGPU/gfx950_vdst_0f48d1.html), addr:[c8b8d4](https://llvm.org/docs/AMDGPU/gfx950_addr_c8b8d4.html), data0:[be4895](https://llvm.org/docs/AMDGPU/gfx950_data0_be4895.html), data1:[be4895](https://llvm.org/docs/AMDGPU/gfx950_data1_be4895.html) [offset0](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-ds-offset80), [offset1](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-ds-offset81), [offset](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-ds-offset16), [gds](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-gds) (2 Instructions)
* vdst: `Size: 2 dwords:        v, a`
* addr: `UNKOWN`
* data0: `UNKOWN`
* data1: `UNKOWN`
```
ds_wrxchg2_rtn_b32      vdst:0f48d1, addr:c8b8d4, data0:be4895, data1:be4895 offset0 offset1 offset gds
ds_wrxchg2st64_rtn_b32  vdst:0f48d1, addr:c8b8d4, data0:be4895, data1:be4895 offset0 offset1 offset gds
```

## vdst:[180bef](https://llvm.org/docs/AMDGPU/gfx950_vdst_180bef.html), addr:[c8b8d4](https://llvm.org/docs/AMDGPU/gfx950_addr_c8b8d4.html), data0:[9ad749](https://llvm.org/docs/AMDGPU/gfx950_data0_9ad749.html), data1:[9ad749](https://llvm.org/docs/AMDGPU/gfx950_data1_9ad749.html) [offset0](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-ds-offset80), [offset1](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-ds-offset81), [offset](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-ds-offset16), [gds](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-gds) (2 Instructions)
* vdst: `Size: 4 dwords:        v, a`
* addr: `UNKOWN`
* data0: `UNKOWN`
* data1: `UNKOWN`
```
ds_wrxchg2_rtn_b64      vdst:180bef, addr:c8b8d4, data0:9ad749, data1:9ad749 offset0 offset1 offset gds
ds_wrxchg2st64_rtn_b64  vdst:180bef, addr:c8b8d4, data0:9ad749, data1:9ad749 offset0 offset1 offset gds
```
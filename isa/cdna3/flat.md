<!-- Copyright Advanced Micro Devices, Inc. -->
<!-- SPDX-License-Identifier: MIT -->

# 15 Operand Types:
```
saddr:22dbc1: Size: 1 dword:    off, vaddr, saddr, offset13s, s, flat_scratch, xnack_mask, vcc, ttmp, off
vaddr:6ab80d: Size: 1 dword:    off, vaddr, saddr, offset13s, v, off
vdst:56baf6: Size: 1 dword:     sc0, v, a
vdata:be4895: Size: 1 dword:    v, a
vdst:fa7dbd: Size: 1 dword:     v, a
vaddr:0212e3: Size: 1 or:       vaddr, offset13s, vaddr, saddr, off, saddr, vaddr, offset13s, vaddr, saddr, off, v
saddr:a37373: Size: 2 dwords:   off, vaddr, s, flat_scratch, xnack_mask, vcc, ttmp, off
vdst:bce42a: Size: 2 dwords:    sc0, v, a
vaddr:9f7133: Size: 2 dwords:   v
vdata:9ad749: Size: 2 dwords:   v, a
vdst:0f48d1: Size: 2 dwords:    v, a
vdst:260aca: Size: 3 dwords:    v, a
vdata:cfb402: Size: 3 dwords:   v, a
vdata:848ff7: Size: 4 dwords:   v, a
vdst:180bef: Size: 4 dwords:    v, a
```
# 42 Operand Groups:
## vdst:[fa7dbd](https://llvm.org/docs/AMDGPU/gfx940_vdst_fa7dbd.html), vaddr:[9f7133](https://llvm.org/docs/AMDGPU/gfx940_vaddr_9f7133.html) [offset12](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-flat-offset12), [sc0](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-sc0), [nt](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-nt), [sc1](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-sc1) (11 Instructions)
* vdst: `Size: 1 dword: v, a`
* vaddr: `Size: 2 dwords:       v`
```
flat_load_dword vdst:fa7dbd, vaddr:9f7133 offset12 sc0 nt sc1
flat_load_sbyte vdst:fa7dbd, vaddr:9f7133 offset12 sc0 nt sc1
flat_load_sbyte_d16     vdst:fa7dbd, vaddr:9f7133 offset12 sc0 nt sc1
flat_load_sbyte_d16_hi  vdst:fa7dbd, vaddr:9f7133 offset12 sc0 nt sc1
flat_load_short_d16     vdst:fa7dbd, vaddr:9f7133 offset12 sc0 nt sc1
flat_load_short_d16_hi  vdst:fa7dbd, vaddr:9f7133 offset12 sc0 nt sc1
flat_load_sshort        vdst:fa7dbd, vaddr:9f7133 offset12 sc0 nt sc1
flat_load_ubyte vdst:fa7dbd, vaddr:9f7133 offset12 sc0 nt sc1
flat_load_ubyte_d16     vdst:fa7dbd, vaddr:9f7133 offset12 sc0 nt sc1
flat_load_ubyte_d16_hi  vdst:fa7dbd, vaddr:9f7133 offset12 sc0 nt sc1
flat_load_ushort        vdst:fa7dbd, vaddr:9f7133 offset12 sc0 nt sc1
```

## vdst:[0f48d1](https://llvm.org/docs/AMDGPU/gfx940_vdst_0f48d1.html), vaddr:[9f7133](https://llvm.org/docs/AMDGPU/gfx940_vaddr_9f7133.html) [offset12](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-flat-offset12), [sc0](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-sc0), [nt](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-nt), [sc1](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-sc1) (1 Instructions)
* vdst: `Size: 2 dwords:        v, a`
* vaddr: `Size: 2 dwords:       v`
```
flat_load_dwordx2       vdst:0f48d1, vaddr:9f7133 offset12 sc0 nt sc1
```

## vdst:[260aca](https://llvm.org/docs/AMDGPU/gfx940_vdst_260aca.html), vaddr:[9f7133](https://llvm.org/docs/AMDGPU/gfx940_vaddr_9f7133.html) [offset12](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-flat-offset12), [sc0](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-sc0), [nt](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-nt), [sc1](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-sc1) (1 Instructions)
* vdst: `Size: 3 dwords:        v, a`
* vaddr: `Size: 2 dwords:       v`
```
flat_load_dwordx3       vdst:260aca, vaddr:9f7133 offset12 sc0 nt sc1
```

## vdst:[180bef](https://llvm.org/docs/AMDGPU/gfx940_vdst_180bef.html), vaddr:[9f7133](https://llvm.org/docs/AMDGPU/gfx940_vaddr_9f7133.html) [offset12](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-flat-offset12), [sc0](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-sc0), [nt](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-nt), [sc1](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-sc1) (1 Instructions)
* vdst: `Size: 4 dwords:        v, a`
* vaddr: `Size: 2 dwords:       v`
```
flat_load_dwordx4       vdst:180bef, vaddr:9f7133 offset12 sc0 nt sc1
```

## vaddr:[9f7133](https://llvm.org/docs/AMDGPU/gfx940_vaddr_9f7133.html), vdata:[be4895](https://llvm.org/docs/AMDGPU/gfx940_vdata_be4895.html) [offset12](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-flat-offset12), [sc0](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-sc0), [nt](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-nt), [sc1](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-sc1) (5 Instructions)
* vaddr: `Size: 2 dwords:       v`
* vdata: `Size: 1 dword:        v, a`
```
flat_store_byte vaddr:9f7133, vdata:be4895 offset12 sc0 nt sc1
flat_store_byte_d16_hi  vaddr:9f7133, vdata:be4895 offset12 sc0 nt sc1
flat_store_dword        vaddr:9f7133, vdata:be4895 offset12 sc0 nt sc1
flat_store_short        vaddr:9f7133, vdata:be4895 offset12 sc0 nt sc1
flat_store_short_d16_hi vaddr:9f7133, vdata:be4895 offset12 sc0 nt sc1
```

## vaddr:[9f7133](https://llvm.org/docs/AMDGPU/gfx940_vaddr_9f7133.html), vdata:[9ad749](https://llvm.org/docs/AMDGPU/gfx940_vdata_9ad749.html) [offset12](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-flat-offset12), [sc0](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-sc0), [nt](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-nt), [sc1](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-sc1) (1 Instructions)
* vaddr: `Size: 2 dwords:       v`
* vdata: `Size: 2 dwords:       v, a`
```
flat_store_dwordx2      vaddr:9f7133, vdata:9ad749 offset12 sc0 nt sc1
```

## vaddr:[9f7133](https://llvm.org/docs/AMDGPU/gfx940_vaddr_9f7133.html), vdata:[cfb402](https://llvm.org/docs/AMDGPU/gfx940_vdata_cfb402.html) [offset12](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-flat-offset12), [sc0](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-sc0), [nt](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-nt), [sc1](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-sc1) (1 Instructions)
* vaddr: `Size: 2 dwords:       v`
* vdata: `Size: 3 dwords:       v, a`
```
flat_store_dwordx3      vaddr:9f7133, vdata:cfb402 offset12 sc0 nt sc1
```

## vaddr:[9f7133](https://llvm.org/docs/AMDGPU/gfx940_vaddr_9f7133.html), vdata:[848ff7](https://llvm.org/docs/AMDGPU/gfx940_vdata_848ff7.html) [offset12](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-flat-offset12), [sc0](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-sc0), [nt](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-nt), [sc1](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-sc1) (1 Instructions)
* vaddr: `Size: 2 dwords:       v`
* vdata: `Size: 4 dwords:       v, a`
```
flat_store_dwordx4      vaddr:9f7133, vdata:848ff7 offset12 sc0 nt sc1
```

## vaddr:[0212e3](https://llvm.org/docs/AMDGPU/gfx940_vaddr_0212e3.html), saddr:[a37373](https://llvm.org/docs/AMDGPU/gfx940_saddr_a37373.html) [offset13s](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-flat-offset13s), [sc0](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-sc0), [nt](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-nt), [sc1](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-sc1) (5 Instructions)
* vaddr: `Size: 1 or:   vaddr, offset13s, vaddr, saddr, off, saddr, vaddr, offset13s, vaddr, saddr, off, v`
* saddr: `Size: 2 dwords:       off, vaddr, s, flat_scratch, xnack_mask, vcc, ttmp, off`
```
global_load_lds_dword   vaddr:0212e3, saddr:a37373 offset13s sc0 nt sc1
global_load_lds_sbyte   vaddr:0212e3, saddr:a37373 offset13s sc0 nt sc1
global_load_lds_sshort  vaddr:0212e3, saddr:a37373 offset13s sc0 nt sc1
global_load_lds_ubyte   vaddr:0212e3, saddr:a37373 offset13s sc0 nt sc1
global_load_lds_ushort  vaddr:0212e3, saddr:a37373 offset13s sc0 nt sc1
```

## vaddr:[6ab80d](https://llvm.org/docs/AMDGPU/gfx940_vaddr_6ab80d.html), saddr:[22dbc1](https://llvm.org/docs/AMDGPU/gfx940_saddr_22dbc1.html) [offset13s](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-flat-offset13s), [sc0](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-sc0), [nt](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-nt), [sc1](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-sc1) (5 Instructions)
* vaddr: `Size: 1 dword:        off, vaddr, saddr, offset13s, v, off`
* saddr: `Size: 1 dword:        off, vaddr, saddr, offset13s, s, flat_scratch, xnack_mask, vcc, ttmp, off`
```
scratch_load_lds_dword  vaddr:6ab80d, saddr:22dbc1 offset13s sc0 nt sc1
scratch_load_lds_sbyte  vaddr:6ab80d, saddr:22dbc1 offset13s sc0 nt sc1
scratch_load_lds_sshort vaddr:6ab80d, saddr:22dbc1 offset13s sc0 nt sc1
scratch_load_lds_ubyte  vaddr:6ab80d, saddr:22dbc1 offset13s sc0 nt sc1
scratch_load_lds_ushort vaddr:6ab80d, saddr:22dbc1 offset13s sc0 nt sc1
```

## vdst:[56baf6](https://llvm.org/docs/AMDGPU/gfx940_vdst_56baf6.html), vaddr:[9f7133](https://llvm.org/docs/AMDGPU/gfx940_vaddr_9f7133.html), vdata:[be4895](https://llvm.org/docs/AMDGPU/gfx940_vdata_be4895.html) [offset12](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-flat-offset12), [sc0](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-sc0), [nt](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-nt), [sc1](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-sc1) (9 Instructions)
* vdst: `Size: 1 dword: sc0, v, a`
* vaddr: `Size: 2 dwords:       v`
* vdata: `Size: 1 dword:        v, a`
```
flat_atomic_add vdst:56baf6, vaddr:9f7133, vdata:be4895 offset12 sc0 nt sc1
flat_atomic_add_f32     vdst:56baf6, vaddr:9f7133, vdata:be4895 offset12 sc0 nt sc1
flat_atomic_and vdst:56baf6, vaddr:9f7133, vdata:be4895 offset12 sc0 nt sc1
flat_atomic_or  vdst:56baf6, vaddr:9f7133, vdata:be4895 offset12 sc0 nt sc1
flat_atomic_pk_add_bf16 vdst:56baf6, vaddr:9f7133, vdata:be4895 offset12 sc0 nt sc1
flat_atomic_pk_add_f16  vdst:56baf6, vaddr:9f7133, vdata:be4895 offset12 sc0 nt sc1
flat_atomic_sub vdst:56baf6, vaddr:9f7133, vdata:be4895 offset12 sc0 nt sc1
flat_atomic_swap        vdst:56baf6, vaddr:9f7133, vdata:be4895 offset12 sc0 nt sc1
flat_atomic_xor vdst:56baf6, vaddr:9f7133, vdata:be4895 offset12 sc0 nt sc1
```

## vdst:[bce42a](https://llvm.org/docs/AMDGPU/gfx940_vdst_bce42a.html), vaddr:[9f7133](https://llvm.org/docs/AMDGPU/gfx940_vaddr_9f7133.html), vdata:[9ad749](https://llvm.org/docs/AMDGPU/gfx940_vdata_9ad749.html) [offset12](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-flat-offset12), [sc0](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-sc0), [nt](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-nt), [sc1](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-sc1) (9 Instructions)
* vdst: `Size: 2 dwords:        sc0, v, a`
* vaddr: `Size: 2 dwords:       v`
* vdata: `Size: 2 dwords:       v, a`
```
flat_atomic_add_f64     vdst:bce42a, vaddr:9f7133, vdata:9ad749 offset12 sc0 nt sc1
flat_atomic_add_x2      vdst:bce42a, vaddr:9f7133, vdata:9ad749 offset12 sc0 nt sc1
flat_atomic_and_x2      vdst:bce42a, vaddr:9f7133, vdata:9ad749 offset12 sc0 nt sc1
flat_atomic_max_f64     vdst:bce42a, vaddr:9f7133, vdata:9ad749 offset12 sc0 nt sc1
flat_atomic_min_f64     vdst:bce42a, vaddr:9f7133, vdata:9ad749 offset12 sc0 nt sc1
flat_atomic_or_x2       vdst:bce42a, vaddr:9f7133, vdata:9ad749 offset12 sc0 nt sc1
flat_atomic_sub_x2      vdst:bce42a, vaddr:9f7133, vdata:9ad749 offset12 sc0 nt sc1
flat_atomic_swap_x2     vdst:bce42a, vaddr:9f7133, vdata:9ad749 offset12 sc0 nt sc1
flat_atomic_xor_x2      vdst:bce42a, vaddr:9f7133, vdata:9ad749 offset12 sc0 nt sc1
```

## vdst:[56baf6](https://llvm.org/docs/AMDGPU/gfx940_vdst_56baf6.html), vaddr:[9f7133](https://llvm.org/docs/AMDGPU/gfx940_vaddr_9f7133.html), vdata:[9ad749:b32x2](https://llvm.org/docs/AMDGPU/gfx940_vdata_9ad749.html) [offset12](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-flat-offset12), [sc0](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-sc0), [nt](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-nt), [sc1](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-sc1) (1 Instructions)
* vdst: `Size: 1 dword: sc0, v, a`
* vaddr: `Size: 2 dwords:       v`
* vdata: `Size: 2 dwords:       v, a`
```
flat_atomic_cmpswap     vdst:56baf6, vaddr:9f7133, vdata:9ad749:b32x2 offset12 sc0 nt sc1
```

## vdst:[bce42a](https://llvm.org/docs/AMDGPU/gfx940_vdst_bce42a.html), vaddr:[9f7133](https://llvm.org/docs/AMDGPU/gfx940_vaddr_9f7133.html), vdata:[848ff7:b64x2](https://llvm.org/docs/AMDGPU/gfx940_vdata_848ff7.html) [offset12](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-flat-offset12), [sc0](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-sc0), [nt](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-nt), [sc1](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-sc1) (1 Instructions)
* vdst: `Size: 2 dwords:        sc0, v, a`
* vaddr: `Size: 2 dwords:       v`
* vdata: `Size: 4 dwords:       v, a`
```
flat_atomic_cmpswap_x2  vdst:bce42a, vaddr:9f7133, vdata:848ff7:b64x2 offset12 sc0 nt sc1
```

## vdst:[56baf6:opt](https://llvm.org/docs/AMDGPU/gfx940_vdst_56baf6.html), vaddr:[9f7133](https://llvm.org/docs/AMDGPU/gfx940_vaddr_9f7133.html), vdata:[be4895:u32](https://llvm.org/docs/AMDGPU/gfx940_vdata_be4895.html) [offset12](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-flat-offset12), [sc0](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-sc0), [nt](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-nt), [sc1](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-sc1) (4 Instructions)
* vdst: `Size: 1 dword: sc0, v, a`
* vaddr: `Size: 2 dwords:       v`
* vdata: `Size: 1 dword:        v, a`
```
flat_atomic_dec vdst:56baf6:opt, vaddr:9f7133, vdata:be4895:u32 offset12 sc0 nt sc1
flat_atomic_inc vdst:56baf6:opt, vaddr:9f7133, vdata:be4895:u32 offset12 sc0 nt sc1
flat_atomic_umax        vdst:56baf6:opt, vaddr:9f7133, vdata:be4895:u32 offset12 sc0 nt sc1
flat_atomic_umin        vdst:56baf6:opt, vaddr:9f7133, vdata:be4895:u32 offset12 sc0 nt sc1
```

## vdst:[bce42a:opt](https://llvm.org/docs/AMDGPU/gfx940_vdst_bce42a.html), vaddr:[9f7133](https://llvm.org/docs/AMDGPU/gfx940_vaddr_9f7133.html), vdata:[9ad749:u64](https://llvm.org/docs/AMDGPU/gfx940_vdata_9ad749.html) [offset12](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-flat-offset12), [sc0](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-sc0), [nt](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-nt), [sc1](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-sc1) (4 Instructions)
* vdst: `Size: 2 dwords:        sc0, v, a`
* vaddr: `Size: 2 dwords:       v`
* vdata: `Size: 2 dwords:       v, a`
```
flat_atomic_dec_x2      vdst:bce42a:opt, vaddr:9f7133, vdata:9ad749:u64 offset12 sc0 nt sc1
flat_atomic_inc_x2      vdst:bce42a:opt, vaddr:9f7133, vdata:9ad749:u64 offset12 sc0 nt sc1
flat_atomic_umax_x2     vdst:bce42a:opt, vaddr:9f7133, vdata:9ad749:u64 offset12 sc0 nt sc1
flat_atomic_umin_x2     vdst:bce42a:opt, vaddr:9f7133, vdata:9ad749:u64 offset12 sc0 nt sc1
```

## vdst:[56baf6:opt](https://llvm.org/docs/AMDGPU/gfx940_vdst_56baf6.html), vaddr:[9f7133](https://llvm.org/docs/AMDGPU/gfx940_vaddr_9f7133.html), vdata:[be4895:i32](https://llvm.org/docs/AMDGPU/gfx940_vdata_be4895.html) [offset12](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-flat-offset12), [sc0](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-sc0), [nt](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-nt), [sc1](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-sc1) (2 Instructions)
* vdst: `Size: 1 dword: sc0, v, a`
* vaddr: `Size: 2 dwords:       v`
* vdata: `Size: 1 dword:        v, a`
```
flat_atomic_smax        vdst:56baf6:opt, vaddr:9f7133, vdata:be4895:i32 offset12 sc0 nt sc1
flat_atomic_smin        vdst:56baf6:opt, vaddr:9f7133, vdata:be4895:i32 offset12 sc0 nt sc1
```

## vdst:[bce42a:opt](https://llvm.org/docs/AMDGPU/gfx940_vdst_bce42a.html), vaddr:[9f7133](https://llvm.org/docs/AMDGPU/gfx940_vaddr_9f7133.html), vdata:[9ad749:i64](https://llvm.org/docs/AMDGPU/gfx940_vdata_9ad749.html) [offset12](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-flat-offset12), [sc0](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-sc0), [nt](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-nt), [sc1](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-sc1) (2 Instructions)
* vdst: `Size: 2 dwords:        sc0, v, a`
* vaddr: `Size: 2 dwords:       v`
* vdata: `Size: 2 dwords:       v, a`
```
flat_atomic_smax_x2     vdst:bce42a:opt, vaddr:9f7133, vdata:9ad749:i64 offset12 sc0 nt sc1
flat_atomic_smin_x2     vdst:bce42a:opt, vaddr:9f7133, vdata:9ad749:i64 offset12 sc0 nt sc1
```

## vdst:[fa7dbd](https://llvm.org/docs/AMDGPU/gfx940_vdst_fa7dbd.html), vaddr:[0212e3](https://llvm.org/docs/AMDGPU/gfx940_vaddr_0212e3.html), saddr:[a37373](https://llvm.org/docs/AMDGPU/gfx940_saddr_a37373.html) [offset13s](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-flat-offset13s), [sc0](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-sc0), [nt](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-nt), [sc1](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-sc1) (11 Instructions)
* vdst: `Size: 1 dword: v, a`
* vaddr: `Size: 1 or:   vaddr, offset13s, vaddr, saddr, off, saddr, vaddr, offset13s, vaddr, saddr, off, v`
* saddr: `Size: 2 dwords:       off, vaddr, s, flat_scratch, xnack_mask, vcc, ttmp, off`
```
global_load_dword       vdst:fa7dbd, vaddr:0212e3, saddr:a37373 offset13s sc0 nt sc1
global_load_sbyte       vdst:fa7dbd, vaddr:0212e3, saddr:a37373 offset13s sc0 nt sc1
global_load_sbyte_d16   vdst:fa7dbd, vaddr:0212e3, saddr:a37373 offset13s sc0 nt sc1
global_load_sbyte_d16_hi        vdst:fa7dbd, vaddr:0212e3, saddr:a37373 offset13s sc0 nt sc1
global_load_short_d16   vdst:fa7dbd, vaddr:0212e3, saddr:a37373 offset13s sc0 nt sc1
global_load_short_d16_hi        vdst:fa7dbd, vaddr:0212e3, saddr:a37373 offset13s sc0 nt sc1
global_load_sshort      vdst:fa7dbd, vaddr:0212e3, saddr:a37373 offset13s sc0 nt sc1
global_load_ubyte       vdst:fa7dbd, vaddr:0212e3, saddr:a37373 offset13s sc0 nt sc1
global_load_ubyte_d16   vdst:fa7dbd, vaddr:0212e3, saddr:a37373 offset13s sc0 nt sc1
global_load_ubyte_d16_hi        vdst:fa7dbd, vaddr:0212e3, saddr:a37373 offset13s sc0 nt sc1
global_load_ushort      vdst:fa7dbd, vaddr:0212e3, saddr:a37373 offset13s sc0 nt sc1
```

## vdst:[0f48d1](https://llvm.org/docs/AMDGPU/gfx940_vdst_0f48d1.html), vaddr:[0212e3](https://llvm.org/docs/AMDGPU/gfx940_vaddr_0212e3.html), saddr:[a37373](https://llvm.org/docs/AMDGPU/gfx940_saddr_a37373.html) [offset13s](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-flat-offset13s), [sc0](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-sc0), [nt](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-nt), [sc1](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-sc1) (1 Instructions)
* vdst: `Size: 2 dwords:        v, a`
* vaddr: `Size: 1 or:   vaddr, offset13s, vaddr, saddr, off, saddr, vaddr, offset13s, vaddr, saddr, off, v`
* saddr: `Size: 2 dwords:       off, vaddr, s, flat_scratch, xnack_mask, vcc, ttmp, off`
```
global_load_dwordx2     vdst:0f48d1, vaddr:0212e3, saddr:a37373 offset13s sc0 nt sc1
```

## vdst:[260aca](https://llvm.org/docs/AMDGPU/gfx940_vdst_260aca.html), vaddr:[0212e3](https://llvm.org/docs/AMDGPU/gfx940_vaddr_0212e3.html), saddr:[a37373](https://llvm.org/docs/AMDGPU/gfx940_saddr_a37373.html) [offset13s](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-flat-offset13s), [sc0](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-sc0), [nt](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-nt), [sc1](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-sc1) (1 Instructions)
* vdst: `Size: 3 dwords:        v, a`
* vaddr: `Size: 1 or:   vaddr, offset13s, vaddr, saddr, off, saddr, vaddr, offset13s, vaddr, saddr, off, v`
* saddr: `Size: 2 dwords:       off, vaddr, s, flat_scratch, xnack_mask, vcc, ttmp, off`
```
global_load_dwordx3     vdst:260aca, vaddr:0212e3, saddr:a37373 offset13s sc0 nt sc1
```

## vdst:[180bef](https://llvm.org/docs/AMDGPU/gfx940_vdst_180bef.html), vaddr:[0212e3](https://llvm.org/docs/AMDGPU/gfx940_vaddr_0212e3.html), saddr:[a37373](https://llvm.org/docs/AMDGPU/gfx940_saddr_a37373.html) [offset13s](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-flat-offset13s), [sc0](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-sc0), [nt](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-nt), [sc1](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-sc1) (1 Instructions)
* vdst: `Size: 4 dwords:        v, a`
* vaddr: `Size: 1 or:   vaddr, offset13s, vaddr, saddr, off, saddr, vaddr, offset13s, vaddr, saddr, off, v`
* saddr: `Size: 2 dwords:       off, vaddr, s, flat_scratch, xnack_mask, vcc, ttmp, off`
```
global_load_dwordx4     vdst:180bef, vaddr:0212e3, saddr:a37373 offset13s sc0 nt sc1
```

## vaddr:[0212e3](https://llvm.org/docs/AMDGPU/gfx940_vaddr_0212e3.html), vdata:[be4895](https://llvm.org/docs/AMDGPU/gfx940_vdata_be4895.html), saddr:[a37373](https://llvm.org/docs/AMDGPU/gfx940_saddr_a37373.html) [offset13s](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-flat-offset13s), [sc0](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-sc0), [nt](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-nt), [sc1](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-sc1) (5 Instructions)
* vaddr: `Size: 1 or:   vaddr, offset13s, vaddr, saddr, off, saddr, vaddr, offset13s, vaddr, saddr, off, v`
* vdata: `Size: 1 dword:        v, a`
* saddr: `Size: 2 dwords:       off, vaddr, s, flat_scratch, xnack_mask, vcc, ttmp, off`
```
global_store_byte       vaddr:0212e3, vdata:be4895, saddr:a37373 offset13s sc0 nt sc1
global_store_byte_d16_hi        vaddr:0212e3, vdata:be4895, saddr:a37373 offset13s sc0 nt sc1
global_store_dword      vaddr:0212e3, vdata:be4895, saddr:a37373 offset13s sc0 nt sc1
global_store_short      vaddr:0212e3, vdata:be4895, saddr:a37373 offset13s sc0 nt sc1
global_store_short_d16_hi       vaddr:0212e3, vdata:be4895, saddr:a37373 offset13s sc0 nt sc1
```

## vaddr:[0212e3](https://llvm.org/docs/AMDGPU/gfx940_vaddr_0212e3.html), vdata:[9ad749](https://llvm.org/docs/AMDGPU/gfx940_vdata_9ad749.html), saddr:[a37373](https://llvm.org/docs/AMDGPU/gfx940_saddr_a37373.html) [offset13s](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-flat-offset13s), [sc0](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-sc0), [nt](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-nt), [sc1](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-sc1) (1 Instructions)
* vaddr: `Size: 1 or:   vaddr, offset13s, vaddr, saddr, off, saddr, vaddr, offset13s, vaddr, saddr, off, v`
* vdata: `Size: 2 dwords:       v, a`
* saddr: `Size: 2 dwords:       off, vaddr, s, flat_scratch, xnack_mask, vcc, ttmp, off`
```
global_store_dwordx2    vaddr:0212e3, vdata:9ad749, saddr:a37373 offset13s sc0 nt sc1
```

## vaddr:[0212e3](https://llvm.org/docs/AMDGPU/gfx940_vaddr_0212e3.html), vdata:[cfb402](https://llvm.org/docs/AMDGPU/gfx940_vdata_cfb402.html), saddr:[a37373](https://llvm.org/docs/AMDGPU/gfx940_saddr_a37373.html) [offset13s](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-flat-offset13s), [sc0](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-sc0), [nt](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-nt), [sc1](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-sc1) (1 Instructions)
* vaddr: `Size: 1 or:   vaddr, offset13s, vaddr, saddr, off, saddr, vaddr, offset13s, vaddr, saddr, off, v`
* vdata: `Size: 3 dwords:       v, a`
* saddr: `Size: 2 dwords:       off, vaddr, s, flat_scratch, xnack_mask, vcc, ttmp, off`
```
global_store_dwordx3    vaddr:0212e3, vdata:cfb402, saddr:a37373 offset13s sc0 nt sc1
```

## vaddr:[0212e3](https://llvm.org/docs/AMDGPU/gfx940_vaddr_0212e3.html), vdata:[848ff7](https://llvm.org/docs/AMDGPU/gfx940_vdata_848ff7.html), saddr:[a37373](https://llvm.org/docs/AMDGPU/gfx940_saddr_a37373.html) [offset13s](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-flat-offset13s), [sc0](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-sc0), [nt](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-nt), [sc1](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-sc1) (1 Instructions)
* vaddr: `Size: 1 or:   vaddr, offset13s, vaddr, saddr, off, saddr, vaddr, offset13s, vaddr, saddr, off, v`
* vdata: `Size: 4 dwords:       v, a`
* saddr: `Size: 2 dwords:       off, vaddr, s, flat_scratch, xnack_mask, vcc, ttmp, off`
```
global_store_dwordx4    vaddr:0212e3, vdata:848ff7, saddr:a37373 offset13s sc0 nt sc1
```

## vdst:[fa7dbd](https://llvm.org/docs/AMDGPU/gfx940_vdst_fa7dbd.html), vaddr:[6ab80d](https://llvm.org/docs/AMDGPU/gfx940_vaddr_6ab80d.html), saddr:[22dbc1](https://llvm.org/docs/AMDGPU/gfx940_saddr_22dbc1.html) [offset13s](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-flat-offset13s), [sc0](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-sc0), [nt](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-nt), [sc1](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-sc1) (11 Instructions)
* vdst: `Size: 1 dword: v, a`
* vaddr: `Size: 1 dword:        off, vaddr, saddr, offset13s, v, off`
* saddr: `Size: 1 dword:        off, vaddr, saddr, offset13s, s, flat_scratch, xnack_mask, vcc, ttmp, off`
```
scratch_load_dword      vdst:fa7dbd, vaddr:6ab80d, saddr:22dbc1 offset13s sc0 nt sc1
scratch_load_sbyte      vdst:fa7dbd, vaddr:6ab80d, saddr:22dbc1 offset13s sc0 nt sc1
scratch_load_sbyte_d16  vdst:fa7dbd, vaddr:6ab80d, saddr:22dbc1 offset13s sc0 nt sc1
scratch_load_sbyte_d16_hi       vdst:fa7dbd, vaddr:6ab80d, saddr:22dbc1 offset13s sc0 nt sc1
scratch_load_short_d16  vdst:fa7dbd, vaddr:6ab80d, saddr:22dbc1 offset13s sc0 nt sc1
scratch_load_short_d16_hi       vdst:fa7dbd, vaddr:6ab80d, saddr:22dbc1 offset13s sc0 nt sc1
scratch_load_sshort     vdst:fa7dbd, vaddr:6ab80d, saddr:22dbc1 offset13s sc0 nt sc1
scratch_load_ubyte      vdst:fa7dbd, vaddr:6ab80d, saddr:22dbc1 offset13s sc0 nt sc1
scratch_load_ubyte_d16  vdst:fa7dbd, vaddr:6ab80d, saddr:22dbc1 offset13s sc0 nt sc1
scratch_load_ubyte_d16_hi       vdst:fa7dbd, vaddr:6ab80d, saddr:22dbc1 offset13s sc0 nt sc1
scratch_load_ushort     vdst:fa7dbd, vaddr:6ab80d, saddr:22dbc1 offset13s sc0 nt sc1
```

## vdst:[0f48d1](https://llvm.org/docs/AMDGPU/gfx940_vdst_0f48d1.html), vaddr:[6ab80d](https://llvm.org/docs/AMDGPU/gfx940_vaddr_6ab80d.html), saddr:[22dbc1](https://llvm.org/docs/AMDGPU/gfx940_saddr_22dbc1.html) [offset13s](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-flat-offset13s), [sc0](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-sc0), [nt](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-nt), [sc1](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-sc1) (1 Instructions)
* vdst: `Size: 2 dwords:        v, a`
* vaddr: `Size: 1 dword:        off, vaddr, saddr, offset13s, v, off`
* saddr: `Size: 1 dword:        off, vaddr, saddr, offset13s, s, flat_scratch, xnack_mask, vcc, ttmp, off`
```
scratch_load_dwordx2    vdst:0f48d1, vaddr:6ab80d, saddr:22dbc1 offset13s sc0 nt sc1
```

## vdst:[260aca](https://llvm.org/docs/AMDGPU/gfx940_vdst_260aca.html), vaddr:[6ab80d](https://llvm.org/docs/AMDGPU/gfx940_vaddr_6ab80d.html), saddr:[22dbc1](https://llvm.org/docs/AMDGPU/gfx940_saddr_22dbc1.html) [offset13s](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-flat-offset13s), [sc0](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-sc0), [nt](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-nt), [sc1](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-sc1) (1 Instructions)
* vdst: `Size: 3 dwords:        v, a`
* vaddr: `Size: 1 dword:        off, vaddr, saddr, offset13s, v, off`
* saddr: `Size: 1 dword:        off, vaddr, saddr, offset13s, s, flat_scratch, xnack_mask, vcc, ttmp, off`
```
scratch_load_dwordx3    vdst:260aca, vaddr:6ab80d, saddr:22dbc1 offset13s sc0 nt sc1
```

## vdst:[180bef](https://llvm.org/docs/AMDGPU/gfx940_vdst_180bef.html), vaddr:[6ab80d](https://llvm.org/docs/AMDGPU/gfx940_vaddr_6ab80d.html), saddr:[22dbc1](https://llvm.org/docs/AMDGPU/gfx940_saddr_22dbc1.html) [offset13s](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-flat-offset13s), [sc0](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-sc0), [nt](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-nt), [sc1](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-sc1) (1 Instructions)
* vdst: `Size: 4 dwords:        v, a`
* vaddr: `Size: 1 dword:        off, vaddr, saddr, offset13s, v, off`
* saddr: `Size: 1 dword:        off, vaddr, saddr, offset13s, s, flat_scratch, xnack_mask, vcc, ttmp, off`
```
scratch_load_dwordx4    vdst:180bef, vaddr:6ab80d, saddr:22dbc1 offset13s sc0 nt sc1
```

## vaddr:[6ab80d](https://llvm.org/docs/AMDGPU/gfx940_vaddr_6ab80d.html), vdata:[be4895](https://llvm.org/docs/AMDGPU/gfx940_vdata_be4895.html), saddr:[22dbc1](https://llvm.org/docs/AMDGPU/gfx940_saddr_22dbc1.html) [offset13s](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-flat-offset13s), [sc0](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-sc0), [nt](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-nt), [sc1](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-sc1) (5 Instructions)
* vaddr: `Size: 1 dword:        off, vaddr, saddr, offset13s, v, off`
* vdata: `Size: 1 dword:        v, a`
* saddr: `Size: 1 dword:        off, vaddr, saddr, offset13s, s, flat_scratch, xnack_mask, vcc, ttmp, off`
```
scratch_store_byte      vaddr:6ab80d, vdata:be4895, saddr:22dbc1 offset13s sc0 nt sc1
scratch_store_byte_d16_hi       vaddr:6ab80d, vdata:be4895, saddr:22dbc1 offset13s sc0 nt sc1
scratch_store_dword     vaddr:6ab80d, vdata:be4895, saddr:22dbc1 offset13s sc0 nt sc1
scratch_store_short     vaddr:6ab80d, vdata:be4895, saddr:22dbc1 offset13s sc0 nt sc1
scratch_store_short_d16_hi      vaddr:6ab80d, vdata:be4895, saddr:22dbc1 offset13s sc0 nt sc1
```

## vaddr:[6ab80d](https://llvm.org/docs/AMDGPU/gfx940_vaddr_6ab80d.html), vdata:[9ad749](https://llvm.org/docs/AMDGPU/gfx940_vdata_9ad749.html), saddr:[22dbc1](https://llvm.org/docs/AMDGPU/gfx940_saddr_22dbc1.html) [offset13s](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-flat-offset13s), [sc0](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-sc0), [nt](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-nt), [sc1](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-sc1) (1 Instructions)
* vaddr: `Size: 1 dword:        off, vaddr, saddr, offset13s, v, off`
* vdata: `Size: 2 dwords:       v, a`
* saddr: `Size: 1 dword:        off, vaddr, saddr, offset13s, s, flat_scratch, xnack_mask, vcc, ttmp, off`
```
scratch_store_dwordx2   vaddr:6ab80d, vdata:9ad749, saddr:22dbc1 offset13s sc0 nt sc1
```

## vaddr:[6ab80d](https://llvm.org/docs/AMDGPU/gfx940_vaddr_6ab80d.html), vdata:[cfb402](https://llvm.org/docs/AMDGPU/gfx940_vdata_cfb402.html), saddr:[22dbc1](https://llvm.org/docs/AMDGPU/gfx940_saddr_22dbc1.html) [offset13s](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-flat-offset13s), [sc0](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-sc0), [nt](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-nt), [sc1](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-sc1) (1 Instructions)
* vaddr: `Size: 1 dword:        off, vaddr, saddr, offset13s, v, off`
* vdata: `Size: 3 dwords:       v, a`
* saddr: `Size: 1 dword:        off, vaddr, saddr, offset13s, s, flat_scratch, xnack_mask, vcc, ttmp, off`
```
scratch_store_dwordx3   vaddr:6ab80d, vdata:cfb402, saddr:22dbc1 offset13s sc0 nt sc1
```

## vaddr:[6ab80d](https://llvm.org/docs/AMDGPU/gfx940_vaddr_6ab80d.html), vdata:[848ff7](https://llvm.org/docs/AMDGPU/gfx940_vdata_848ff7.html), saddr:[22dbc1](https://llvm.org/docs/AMDGPU/gfx940_saddr_22dbc1.html) [offset13s](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-flat-offset13s), [sc0](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-sc0), [nt](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-nt), [sc1](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-sc1) (1 Instructions)
* vaddr: `Size: 1 dword:        off, vaddr, saddr, offset13s, v, off`
* vdata: `Size: 4 dwords:       v, a`
* saddr: `Size: 1 dword:        off, vaddr, saddr, offset13s, s, flat_scratch, xnack_mask, vcc, ttmp, off`
```
scratch_store_dwordx4   vaddr:6ab80d, vdata:848ff7, saddr:22dbc1 offset13s sc0 nt sc1
```

## vdst:[56baf6](https://llvm.org/docs/AMDGPU/gfx940_vdst_56baf6.html), vaddr:[0212e3](https://llvm.org/docs/AMDGPU/gfx940_vaddr_0212e3.html), vdata:[be4895](https://llvm.org/docs/AMDGPU/gfx940_vdata_be4895.html), saddr:[a37373](https://llvm.org/docs/AMDGPU/gfx940_saddr_a37373.html) [offset13s](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-flat-offset13s), [sc0](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-sc0), [nt](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-nt), [sc1](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-sc1) (9 Instructions)
* vdst: `Size: 1 dword: sc0, v, a`
* vaddr: `Size: 1 or:   vaddr, offset13s, vaddr, saddr, off, saddr, vaddr, offset13s, vaddr, saddr, off, v`
* vdata: `Size: 1 dword:        v, a`
* saddr: `Size: 2 dwords:       off, vaddr, s, flat_scratch, xnack_mask, vcc, ttmp, off`
```
global_atomic_add       vdst:56baf6, vaddr:0212e3, vdata:be4895, saddr:a37373 offset13s sc0 nt sc1
global_atomic_add_f32   vdst:56baf6, vaddr:0212e3, vdata:be4895, saddr:a37373 offset13s sc0 nt sc1
global_atomic_and       vdst:56baf6, vaddr:0212e3, vdata:be4895, saddr:a37373 offset13s sc0 nt sc1
global_atomic_or        vdst:56baf6, vaddr:0212e3, vdata:be4895, saddr:a37373 offset13s sc0 nt sc1
global_atomic_pk_add_bf16       vdst:56baf6, vaddr:0212e3, vdata:be4895, saddr:a37373 offset13s sc0 nt sc1
global_atomic_pk_add_f16        vdst:56baf6, vaddr:0212e3, vdata:be4895, saddr:a37373 offset13s sc0 nt sc1
global_atomic_sub       vdst:56baf6, vaddr:0212e3, vdata:be4895, saddr:a37373 offset13s sc0 nt sc1
global_atomic_swap      vdst:56baf6, vaddr:0212e3, vdata:be4895, saddr:a37373 offset13s sc0 nt sc1
global_atomic_xor       vdst:56baf6, vaddr:0212e3, vdata:be4895, saddr:a37373 offset13s sc0 nt sc1
```

## vdst:[bce42a](https://llvm.org/docs/AMDGPU/gfx940_vdst_bce42a.html), vaddr:[0212e3](https://llvm.org/docs/AMDGPU/gfx940_vaddr_0212e3.html), vdata:[9ad749](https://llvm.org/docs/AMDGPU/gfx940_vdata_9ad749.html), saddr:[a37373](https://llvm.org/docs/AMDGPU/gfx940_saddr_a37373.html) [offset13s](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-flat-offset13s), [sc0](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-sc0), [nt](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-nt), [sc1](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-sc1) (9 Instructions)
* vdst: `Size: 2 dwords:        sc0, v, a`
* vaddr: `Size: 1 or:   vaddr, offset13s, vaddr, saddr, off, saddr, vaddr, offset13s, vaddr, saddr, off, v`
* vdata: `Size: 2 dwords:       v, a`
* saddr: `Size: 2 dwords:       off, vaddr, s, flat_scratch, xnack_mask, vcc, ttmp, off`
```
global_atomic_add_f64   vdst:bce42a, vaddr:0212e3, vdata:9ad749, saddr:a37373 offset13s sc0 nt sc1
global_atomic_add_x2    vdst:bce42a, vaddr:0212e3, vdata:9ad749, saddr:a37373 offset13s sc0 nt sc1
global_atomic_and_x2    vdst:bce42a, vaddr:0212e3, vdata:9ad749, saddr:a37373 offset13s sc0 nt sc1
global_atomic_max_f64   vdst:bce42a, vaddr:0212e3, vdata:9ad749, saddr:a37373 offset13s sc0 nt sc1
global_atomic_min_f64   vdst:bce42a, vaddr:0212e3, vdata:9ad749, saddr:a37373 offset13s sc0 nt sc1
global_atomic_or_x2     vdst:bce42a, vaddr:0212e3, vdata:9ad749, saddr:a37373 offset13s sc0 nt sc1
global_atomic_sub_x2    vdst:bce42a, vaddr:0212e3, vdata:9ad749, saddr:a37373 offset13s sc0 nt sc1
global_atomic_swap_x2   vdst:bce42a, vaddr:0212e3, vdata:9ad749, saddr:a37373 offset13s sc0 nt sc1
global_atomic_xor_x2    vdst:bce42a, vaddr:0212e3, vdata:9ad749, saddr:a37373 offset13s sc0 nt sc1
```

## vdst:[56baf6](https://llvm.org/docs/AMDGPU/gfx940_vdst_56baf6.html), vaddr:[0212e3](https://llvm.org/docs/AMDGPU/gfx940_vaddr_0212e3.html), vdata:[9ad749:b32x2](https://llvm.org/docs/AMDGPU/gfx940_vdata_9ad749.html), saddr:[a37373](https://llvm.org/docs/AMDGPU/gfx940_saddr_a37373.html) [offset13s](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-flat-offset13s), [sc0](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-sc0), [nt](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-nt), [sc1](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-sc1) (1 Instructions)
* vdst: `Size: 1 dword: sc0, v, a`
* vaddr: `Size: 1 or:   vaddr, offset13s, vaddr, saddr, off, saddr, vaddr, offset13s, vaddr, saddr, off, v`
* vdata: `Size: 2 dwords:       v, a`
* saddr: `Size: 2 dwords:       off, vaddr, s, flat_scratch, xnack_mask, vcc, ttmp, off`
```
global_atomic_cmpswap   vdst:56baf6, vaddr:0212e3, vdata:9ad749:b32x2, saddr:a37373 offset13s sc0 nt sc1
```

## vdst:[bce42a](https://llvm.org/docs/AMDGPU/gfx940_vdst_bce42a.html), vaddr:[0212e3](https://llvm.org/docs/AMDGPU/gfx940_vaddr_0212e3.html), vdata:[848ff7:b64x2](https://llvm.org/docs/AMDGPU/gfx940_vdata_848ff7.html), saddr:[a37373](https://llvm.org/docs/AMDGPU/gfx940_saddr_a37373.html) [offset13s](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-flat-offset13s), [sc0](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-sc0), [nt](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-nt), [sc1](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-sc1) (1 Instructions)
* vdst: `Size: 2 dwords:        sc0, v, a`
* vaddr: `Size: 1 or:   vaddr, offset13s, vaddr, saddr, off, saddr, vaddr, offset13s, vaddr, saddr, off, v`
* vdata: `Size: 4 dwords:       v, a`
* saddr: `Size: 2 dwords:       off, vaddr, s, flat_scratch, xnack_mask, vcc, ttmp, off`
```
global_atomic_cmpswap_x2        vdst:bce42a, vaddr:0212e3, vdata:848ff7:b64x2, saddr:a37373 offset13s sc0 nt sc1
```

## vdst:[56baf6:opt](https://llvm.org/docs/AMDGPU/gfx940_vdst_56baf6.html), vaddr:[0212e3](https://llvm.org/docs/AMDGPU/gfx940_vaddr_0212e3.html), vdata:[be4895:u32](https://llvm.org/docs/AMDGPU/gfx940_vdata_be4895.html), saddr:[a37373](https://llvm.org/docs/AMDGPU/gfx940_saddr_a37373.html) [offset13s](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-flat-offset13s), [sc0](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-sc0), [nt](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-nt), [sc1](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-sc1) (4 Instructions)
* vdst: `Size: 1 dword: sc0, v, a`
* vaddr: `Size: 1 or:   vaddr, offset13s, vaddr, saddr, off, saddr, vaddr, offset13s, vaddr, saddr, off, v`
* vdata: `Size: 1 dword:        v, a`
* saddr: `Size: 2 dwords:       off, vaddr, s, flat_scratch, xnack_mask, vcc, ttmp, off`
```
global_atomic_dec       vdst:56baf6:opt, vaddr:0212e3, vdata:be4895:u32, saddr:a37373 offset13s sc0 nt sc1
global_atomic_inc       vdst:56baf6:opt, vaddr:0212e3, vdata:be4895:u32, saddr:a37373 offset13s sc0 nt sc1
global_atomic_umax      vdst:56baf6:opt, vaddr:0212e3, vdata:be4895:u32, saddr:a37373 offset13s sc0 nt sc1
global_atomic_umin      vdst:56baf6:opt, vaddr:0212e3, vdata:be4895:u32, saddr:a37373 offset13s sc0 nt sc1
```

## vdst:[bce42a:opt](https://llvm.org/docs/AMDGPU/gfx940_vdst_bce42a.html), vaddr:[0212e3](https://llvm.org/docs/AMDGPU/gfx940_vaddr_0212e3.html), vdata:[9ad749:u64](https://llvm.org/docs/AMDGPU/gfx940_vdata_9ad749.html), saddr:[a37373](https://llvm.org/docs/AMDGPU/gfx940_saddr_a37373.html) [offset13s](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-flat-offset13s), [sc0](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-sc0), [nt](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-nt), [sc1](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-sc1) (4 Instructions)
* vdst: `Size: 2 dwords:        sc0, v, a`
* vaddr: `Size: 1 or:   vaddr, offset13s, vaddr, saddr, off, saddr, vaddr, offset13s, vaddr, saddr, off, v`
* vdata: `Size: 2 dwords:       v, a`
* saddr: `Size: 2 dwords:       off, vaddr, s, flat_scratch, xnack_mask, vcc, ttmp, off`
```
global_atomic_dec_x2    vdst:bce42a:opt, vaddr:0212e3, vdata:9ad749:u64, saddr:a37373 offset13s sc0 nt sc1
global_atomic_inc_x2    vdst:bce42a:opt, vaddr:0212e3, vdata:9ad749:u64, saddr:a37373 offset13s sc0 nt sc1
global_atomic_umax_x2   vdst:bce42a:opt, vaddr:0212e3, vdata:9ad749:u64, saddr:a37373 offset13s sc0 nt sc1
global_atomic_umin_x2   vdst:bce42a:opt, vaddr:0212e3, vdata:9ad749:u64, saddr:a37373 offset13s sc0 nt sc1
```

## vdst:[56baf6:opt](https://llvm.org/docs/AMDGPU/gfx940_vdst_56baf6.html), vaddr:[0212e3](https://llvm.org/docs/AMDGPU/gfx940_vaddr_0212e3.html), vdata:[be4895:i32](https://llvm.org/docs/AMDGPU/gfx940_vdata_be4895.html), saddr:[a37373](https://llvm.org/docs/AMDGPU/gfx940_saddr_a37373.html) [offset13s](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-flat-offset13s), [sc0](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-sc0), [nt](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-nt), [sc1](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-sc1) (2 Instructions)
* vdst: `Size: 1 dword: sc0, v, a`
* vaddr: `Size: 1 or:   vaddr, offset13s, vaddr, saddr, off, saddr, vaddr, offset13s, vaddr, saddr, off, v`
* vdata: `Size: 1 dword:        v, a`
* saddr: `Size: 2 dwords:       off, vaddr, s, flat_scratch, xnack_mask, vcc, ttmp, off`
```
global_atomic_smax      vdst:56baf6:opt, vaddr:0212e3, vdata:be4895:i32, saddr:a37373 offset13s sc0 nt sc1
global_atomic_smin      vdst:56baf6:opt, vaddr:0212e3, vdata:be4895:i32, saddr:a37373 offset13s sc0 nt sc1
```

## vdst:[bce42a:opt](https://llvm.org/docs/AMDGPU/gfx940_vdst_bce42a.html), vaddr:[0212e3](https://llvm.org/docs/AMDGPU/gfx940_vaddr_0212e3.html), vdata:[9ad749:i64](https://llvm.org/docs/AMDGPU/gfx940_vdata_9ad749.html), saddr:[a37373](https://llvm.org/docs/AMDGPU/gfx940_saddr_a37373.html) [offset13s](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-flat-offset13s), [sc0](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-sc0), [nt](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-nt), [sc1](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-sc1) (2 Instructions)
* vdst: `Size: 2 dwords:        sc0, v, a`
* vaddr: `Size: 1 or:   vaddr, offset13s, vaddr, saddr, off, saddr, vaddr, offset13s, vaddr, saddr, off, v`
* vdata: `Size: 2 dwords:       v, a`
* saddr: `Size: 2 dwords:       off, vaddr, s, flat_scratch, xnack_mask, vcc, ttmp, off`
```
global_atomic_smax_x2   vdst:bce42a:opt, vaddr:0212e3, vdata:9ad749:i64, saddr:a37373 offset13s sc0 nt sc1
global_atomic_smin_x2   vdst:bce42a:opt, vaddr:0212e3, vdata:9ad749:i64, saddr:a37373 offset13s sc0 nt sc1
```
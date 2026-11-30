<!-- Copyright Advanced Micro Devices, Inc. -->
<!-- SPDX-License-Identifier: MIT -->

# 10 Operand Types:
```
vdst:fa7dbd: Size: 1 dword:     v, a
vdst:0f48d1: Size: 2 dwords:    v, a
vdst:260aca: Size: 3 dwords:    v, a
vdst:180bef: Size: 4 dwords:    v, a
addr:f2b449: UNKOWN
data:be4895: UNKOWN
saddr:ce8216: UNKOWN
data:9ad749: UNKOWN
data:848ff7: UNKOWN
data:cfb402: UNKOWN
```
# 12 Operand Groups:
## vdst:[fa7dbd](https://llvm.org/docs/AMDGPU/gfx950_vdst_fa7dbd.html), addr:[f2b449](https://llvm.org/docs/AMDGPU/gfx950_addr_f2b449.html), saddr:[ce8216](https://llvm.org/docs/AMDGPU/gfx950_saddr_ce8216.html)  (16 Instructions)
* vdst: `Size: 1 dword: v, a`
* addr: `UNKOWN`
* saddr: `UNKOWN`
```
global_load_dword       vdst:fa7dbd, addr:f2b449, saddr:ce8216 
global_load_lds_dword   vdst:fa7dbd, addr:f2b449, saddr:ce8216 
global_load_lds_sbyte   vdst:fa7dbd, addr:f2b449, saddr:ce8216
global_load_lds_sshort  vdst:fa7dbd, addr:f2b449, saddr:ce8216
global_load_lds_ubyte   vdst:fa7dbd, addr:f2b449, saddr:ce8216
global_load_lds_ushort  vdst:fa7dbd, addr:f2b449, saddr:ce8216
global_load_sbyte       vdst:fa7dbd, addr:f2b449, saddr:ce8216
global_load_sbyte_d16   vdst:fa7dbd, addr:f2b449, saddr:ce8216
global_load_sbyte_d16_hi        vdst:fa7dbd, addr:f2b449, saddr:ce8216
global_load_short_d16   vdst:fa7dbd, addr:f2b449, saddr:ce8216
global_load_short_d16_hi        vdst:fa7dbd, addr:f2b449, saddr:ce8216
global_load_sshort      vdst:fa7dbd, addr:f2b449, saddr:ce8216
global_load_ubyte       vdst:fa7dbd, addr:f2b449, saddr:ce8216
global_load_ubyte_d16   vdst:fa7dbd, addr:f2b449, saddr:ce8216
global_load_ubyte_d16_hi        vdst:fa7dbd, addr:f2b449, saddr:ce8216
global_load_ushort      vdst:fa7dbd, addr:f2b449, saddr:ce8216
```

## vdst:[0f48d1](https://llvm.org/docs/AMDGPU/gfx950_vdst_0f48d1.html), addr:[f2b449](https://llvm.org/docs/AMDGPU/gfx950_addr_f2b449.html), saddr:[ce8216](https://llvm.org/docs/AMDGPU/gfx950_saddr_ce8216.html)  (1 Instructions)
* vdst: `Size: 2 dwords:        v, a`
* addr: `UNKOWN`
* saddr: `UNKOWN`
```
global_load_dwordx2     vdst:0f48d1, addr:f2b449, saddr:ce8216
```

## vdst:[260aca](https://llvm.org/docs/AMDGPU/gfx950_vdst_260aca.html), addr:[f2b449](https://llvm.org/docs/AMDGPU/gfx950_addr_f2b449.html), saddr:[ce8216](https://llvm.org/docs/AMDGPU/gfx950_saddr_ce8216.html)  (2 Instructions)
* vdst: `Size: 3 dwords:        v, a`
* addr: `UNKOWN`
* saddr: `UNKOWN`
```
global_load_dwordx3     vdst:260aca, addr:f2b449, saddr:ce8216
global_load_lds_dwordx3 vdst:260aca, addr:f2b449, saddr:ce8216
```

## vdst:[180bef](https://llvm.org/docs/AMDGPU/gfx950_vdst_180bef.html), addr:[f2b449](https://llvm.org/docs/AMDGPU/gfx950_addr_f2b449.html), saddr:[ce8216](https://llvm.org/docs/AMDGPU/gfx950_saddr_ce8216.html)  (2 Instructions)
* vdst: `Size: 4 dwords:        v, a`
* addr: `UNKOWN`
* saddr: `UNKOWN`
```
global_load_dwordx4     vdst:180bef, addr:f2b449, saddr:ce8216
global_load_lds_dwordx4 vdst:180bef, addr:f2b449, saddr:ce8216
```

## addr:[f2b449](https://llvm.org/docs/AMDGPU/gfx950_addr_f2b449.html), data:[be4895](https://llvm.org/docs/AMDGPU/gfx950_data_be4895.html), saddr:[ce8216](https://llvm.org/docs/AMDGPU/gfx950_saddr_ce8216.html)  (5 Instructions)
* addr: `UNKOWN`
* data: `UNKOWN`
* saddr: `UNKOWN`
```
global_store_byte       addr:f2b449, data:be4895, saddr:ce8216
global_store_byte_d16_hi        addr:f2b449, data:be4895, saddr:ce8216
global_store_dword      addr:f2b449, data:be4895, saddr:ce8216
global_store_short      addr:f2b449, data:be4895, saddr:ce8216
global_store_short_d16_hi       addr:f2b449, data:be4895, saddr:ce8216
```

## addr:[f2b449](https://llvm.org/docs/AMDGPU/gfx950_addr_f2b449.html), data:[9ad749](https://llvm.org/docs/AMDGPU/gfx950_data_9ad749.html), saddr:[ce8216](https://llvm.org/docs/AMDGPU/gfx950_saddr_ce8216.html)  (1 Instructions)
* addr: `UNKOWN`
* data: `UNKOWN`
* saddr: `UNKOWN`
```
global_store_dwordx2    addr:f2b449, data:9ad749, saddr:ce8216
```

## addr:[f2b449](https://llvm.org/docs/AMDGPU/gfx950_addr_f2b449.html), data:[cfb402](https://llvm.org/docs/AMDGPU/gfx950_data_cfb402.html), saddr:[ce8216](https://llvm.org/docs/AMDGPU/gfx950_saddr_ce8216.html)  (1 Instructions)
* addr: `UNKOWN`
* data: `UNKOWN`
* saddr: `UNKOWN`
```
global_store_dwordx3    addr:f2b449, data:cfb402, saddr:ce8216
```

## addr:[f2b449](https://llvm.org/docs/AMDGPU/gfx950_addr_f2b449.html), data:[848ff7](https://llvm.org/docs/AMDGPU/gfx950_data_848ff7.html), saddr:[ce8216](https://llvm.org/docs/AMDGPU/gfx950_saddr_ce8216.html)  (1 Instructions)
* addr: `UNKOWN`
* data: `UNKOWN`
* saddr: `UNKOWN`
```
global_store_dwordx4    addr:f2b449, data:848ff7, saddr:ce8216
```

## vdst:[fa7dbd](https://llvm.org/docs/AMDGPU/gfx950_vdst_fa7dbd.html), addr:[f2b449](https://llvm.org/docs/AMDGPU/gfx950_addr_f2b449.html), data:[be4895](https://llvm.org/docs/AMDGPU/gfx950_data_be4895.html), saddr:[ce8216](https://llvm.org/docs/AMDGPU/gfx950_saddr_ce8216.html)  (15 Instructions)
* vdst: `Size: 1 dword: v, a`
* addr: `UNKOWN`
* data: `UNKOWN`
* saddr: `UNKOWN`
```
global_atomic_add       vdst:fa7dbd, addr:f2b449, data:be4895, saddr:ce8216
global_atomic_add_f32   vdst:fa7dbd, addr:f2b449, data:be4895, saddr:ce8216
global_atomic_and       vdst:fa7dbd, addr:f2b449, data:be4895, saddr:ce8216
global_atomic_dec       vdst:fa7dbd, addr:f2b449, data:be4895, saddr:ce8216
global_atomic_inc       vdst:fa7dbd, addr:f2b449, data:be4895, saddr:ce8216
global_atomic_or        vdst:fa7dbd, addr:f2b449, data:be4895, saddr:ce8216
global_atomic_pk_add_bf16       vdst:fa7dbd, addr:f2b449, data:be4895, saddr:ce8216
global_atomic_pk_add_f16        vdst:fa7dbd, addr:f2b449, data:be4895, saddr:ce8216
global_atomic_smax      vdst:fa7dbd, addr:f2b449, data:be4895, saddr:ce8216
global_atomic_smin      vdst:fa7dbd, addr:f2b449, data:be4895, saddr:ce8216
global_atomic_sub       vdst:fa7dbd, addr:f2b449, data:be4895, saddr:ce8216
global_atomic_swap      vdst:fa7dbd, addr:f2b449, data:be4895, saddr:ce8216
global_atomic_umax      vdst:fa7dbd, addr:f2b449, data:be4895, saddr:ce8216
global_atomic_umin      vdst:fa7dbd, addr:f2b449, data:be4895, saddr:ce8216
global_atomic_xor       vdst:fa7dbd, addr:f2b449, data:be4895, saddr:ce8216
```

## vdst:[0f48d1](https://llvm.org/docs/AMDGPU/gfx950_vdst_0f48d1.html), addr:[f2b449](https://llvm.org/docs/AMDGPU/gfx950_addr_f2b449.html), data:[9ad749](https://llvm.org/docs/AMDGPU/gfx950_data_9ad749.html), saddr:[ce8216](https://llvm.org/docs/AMDGPU/gfx950_saddr_ce8216.html)  (15 Instructions)
* vdst: `Size: 2 dwords:        v, a`
* addr: `UNKOWN`
* data: `UNKOWN`
* saddr: `UNKOWN`
```
global_atomic_add_f64   vdst:0f48d1, addr:f2b449, data:9ad749, saddr:ce8216
global_atomic_add_x2    vdst:0f48d1, addr:f2b449, data:9ad749, saddr:ce8216
global_atomic_and_x2    vdst:0f48d1, addr:f2b449, data:9ad749, saddr:ce8216
global_atomic_dec_x2    vdst:0f48d1, addr:f2b449, data:9ad749, saddr:ce8216
global_atomic_inc_x2    vdst:0f48d1, addr:f2b449, data:9ad749, saddr:ce8216
global_atomic_max_f64   vdst:0f48d1, addr:f2b449, data:9ad749, saddr:ce8216
global_atomic_min_f64   vdst:0f48d1, addr:f2b449, data:9ad749, saddr:ce8216
global_atomic_or_x2     vdst:0f48d1, addr:f2b449, data:9ad749, saddr:ce8216
global_atomic_smax_x2   vdst:0f48d1, addr:f2b449, data:9ad749, saddr:ce8216
global_atomic_smin_x2   vdst:0f48d1, addr:f2b449, data:9ad749, saddr:ce8216
global_atomic_sub_x2    vdst:0f48d1, addr:f2b449, data:9ad749, saddr:ce8216
global_atomic_swap_x2   vdst:0f48d1, addr:f2b449, data:9ad749, saddr:ce8216
global_atomic_umax_x2   vdst:0f48d1, addr:f2b449, data:9ad749, saddr:ce8216
global_atomic_umin_x2   vdst:0f48d1, addr:f2b449, data:9ad749, saddr:ce8216
global_atomic_xor_x2    vdst:0f48d1, addr:f2b449, data:9ad749, saddr:ce8216
```

## vdst:[fa7dbd](https://llvm.org/docs/AMDGPU/gfx950_vdst_fa7dbd.html), addr:[f2b449](https://llvm.org/docs/AMDGPU/gfx950_addr_f2b449.html), data:[9ad749](https://llvm.org/docs/AMDGPU/gfx950_data_9ad749.html), saddr:[ce8216](https://llvm.org/docs/AMDGPU/gfx950_saddr_ce8216.html)  (1 Instructions)
* vdst: `Size: 1 dword: v, a`
* addr: `UNKOWN`
* data: `UNKOWN`
* saddr: `UNKOWN`
```
global_atomic_cmpswap   vdst:fa7dbd, addr:f2b449, data:9ad749, saddr:ce8216
```

## vdst:[0f48d1](https://llvm.org/docs/AMDGPU/gfx950_vdst_0f48d1.html), addr:[f2b449](https://llvm.org/docs/AMDGPU/gfx950_addr_f2b449.html), data:[848ff7](https://llvm.org/docs/AMDGPU/gfx950_data_848ff7.html), saddr:[ce8216](https://llvm.org/docs/AMDGPU/gfx950_saddr_ce8216.html)  (1 Instructions)
* vdst: `Size: 2 dwords:        v, a`
* addr: `UNKOWN`
* data: `UNKOWN`
* saddr: `UNKOWN`
```
global_atomic_cmpswap_x2        vdst:0f48d1, addr:f2b449, data:848ff7, saddr:ce8216
```
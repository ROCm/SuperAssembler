<!-- Copyright Advanced Micro Devices, Inc. -->
<!-- SPDX-License-Identifier: MIT -->

# 17 Operand Types:
```
probe: Other:   integer_number, absolute_expression
sdata:ba98a3: Size: 1 dword:    glc, s, flat_scratch, xnack_mask, vcc, ttmp
sdst:94342d: Size: 1 dword:     s, flat_scratch, xnack_mask, vcc, ttmp
sdata:595c25: Size: 1 dword:    s, flat_scratch, xnack_mask, vcc, ttmp
soffset:8a17c8: Size: 1 dword:  simm21, offset21s, s, flat_scratch, xnack_mask, vcc, ttmp, m0, simm21
soffset:02ec85: Size: 1 dword:  uimm20, offset20u, s, flat_scratch, xnack_mask, vcc, ttmp, m0, uimm20
sdst:3bc700: Size: 16 dwords:   s, ttmp
sbase:0cd545: Size: 2 dwords:   flat_scratch, s, flat_scratch, xnack_mask, vcc, ttmp
sdata:45d924: Size: 2 dwords:   glc, s, flat_scratch, xnack_mask, vcc, ttmp
sbase:044055: Size: 2 dwords:   s, flat_scratch, xnack_mask, vcc, ttmp
sdst:718cc4: Size: 2 dwords:    s, flat_scratch, xnack_mask, vcc, ttmp
sdata:e9f591: Size: 2 dwords:   s, flat_scratch, xnack_mask, vcc, ttmp
sdata:c1aec6: Size: 4 dwords:   glc, s, ttmp
sbase:b0aa25: Size: 4 dwords:   s, ttmp
sdst:0804b1: Size: 4 dwords:    s, ttmp
sdata:7cbd60: Size: 4 dwords:   s, ttmp
sdst:362c37: Size: 8 dwords:    s, ttmp
```
# 37 Operand Groups:
##   (4 Instructions)
```
s_dcache_inv     
s_dcache_inv_vol
s_dcache_wb
s_dcache_wb_vol
```

## sdst:[718cc4:b64](https://llvm.org/docs/AMDGPU/gfx940_sdst_718cc4.html)  (2 Instructions)
* sdst: `Size: 2 dwords:        s, flat_scratch, xnack_mask, vcc, ttmp`
```
s_memrealtime   sdst:718cc4:b64
s_memtime       sdst:718cc4:b64
```

## sbase:[044055](https://llvm.org/docs/AMDGPU/gfx940_sbase_044055.html), soffset:[8a17c8](https://llvm.org/docs/AMDGPU/gfx940_soffset_8a17c8.html) [offset21s](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-smem-offset21s) (2 Instructions)
* sbase: `Size: 2 dwords:       s, flat_scratch, xnack_mask, vcc, ttmp`
* soffset: `Size: 1 dword:      simm21, offset21s, s, flat_scratch, xnack_mask, vcc, ttmp, m0, simm21`
```
s_dcache_discard        sbase:044055, soffset:8a17c8 offset21s
s_dcache_discard_x2     sbase:044055, soffset:8a17c8 offset21s
```

## probe:[None](https://llvm.org/docs/AMDGPU/gfx940_probe.html), sbase:[044055](https://llvm.org/docs/AMDGPU/gfx940_sbase_044055.html), soffset:[8a17c8](https://llvm.org/docs/AMDGPU/gfx940_soffset_8a17c8.html) [offset21s](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-smem-offset21s) (1 Instructions)
* probe: `Other:        integer_number, absolute_expression`
* sbase: `Size: 2 dwords:       s, flat_scratch, xnack_mask, vcc, ttmp`
* soffset: `Size: 1 dword:      simm21, offset21s, s, flat_scratch, xnack_mask, vcc, ttmp, m0, simm21`
```
s_atc_probe     probe, sbase:044055, soffset:8a17c8 offset21s
```

## probe:[None](https://llvm.org/docs/AMDGPU/gfx940_probe.html), sbase:[b0aa25](https://llvm.org/docs/AMDGPU/gfx940_sbase_b0aa25.html), soffset:[02ec85](https://llvm.org/docs/AMDGPU/gfx940_soffset_02ec85.html) [offset20u](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-smem-offset20u) (1 Instructions)
* probe: `Other:        integer_number, absolute_expression`
* sbase: `Size: 4 dwords:       s, ttmp`
* soffset: `Size: 1 dword:      uimm20, offset20u, s, flat_scratch, xnack_mask, vcc, ttmp, m0, uimm20`
```
s_atc_probe_buffer      probe, sbase:b0aa25, soffset:02ec85 offset20u
```

## sdata:[ba98a3](https://llvm.org/docs/AMDGPU/gfx940_sdata_ba98a3.html), sbase:[044055](https://llvm.org/docs/AMDGPU/gfx940_sbase_044055.html), soffset:[8a17c8](https://llvm.org/docs/AMDGPU/gfx940_soffset_8a17c8.html) [offset21s](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-smem-offset21s), [glc](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-glc) (6 Instructions)
* sdata: `Size: 1 dword:        glc, s, flat_scratch, xnack_mask, vcc, ttmp`
* sbase: `Size: 2 dwords:       s, flat_scratch, xnack_mask, vcc, ttmp`
* soffset: `Size: 1 dword:      simm21, offset21s, s, flat_scratch, xnack_mask, vcc, ttmp, m0, simm21`
```
s_atomic_add    sdata:ba98a3, sbase:044055, soffset:8a17c8 offset21s glc
s_atomic_and    sdata:ba98a3, sbase:044055, soffset:8a17c8 offset21s glc
s_atomic_or     sdata:ba98a3, sbase:044055, soffset:8a17c8 offset21s glc
s_atomic_sub    sdata:ba98a3, sbase:044055, soffset:8a17c8 offset21s glc
s_atomic_swap   sdata:ba98a3, sbase:044055, soffset:8a17c8 offset21s glc
s_atomic_xor    sdata:ba98a3, sbase:044055, soffset:8a17c8 offset21s glc
```

## sdata:[45d924](https://llvm.org/docs/AMDGPU/gfx940_sdata_45d924.html), sbase:[044055](https://llvm.org/docs/AMDGPU/gfx940_sbase_044055.html), soffset:[8a17c8](https://llvm.org/docs/AMDGPU/gfx940_soffset_8a17c8.html) [offset21s](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-smem-offset21s), [glc](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-glc) (6 Instructions)
* sdata: `Size: 2 dwords:       glc, s, flat_scratch, xnack_mask, vcc, ttmp`
* sbase: `Size: 2 dwords:       s, flat_scratch, xnack_mask, vcc, ttmp`
* soffset: `Size: 1 dword:      simm21, offset21s, s, flat_scratch, xnack_mask, vcc, ttmp, m0, simm21`
```
s_atomic_add_x2 sdata:45d924, sbase:044055, soffset:8a17c8 offset21s glc
s_atomic_and_x2 sdata:45d924, sbase:044055, soffset:8a17c8 offset21s glc
s_atomic_or_x2  sdata:45d924, sbase:044055, soffset:8a17c8 offset21s glc
s_atomic_sub_x2 sdata:45d924, sbase:044055, soffset:8a17c8 offset21s glc
s_atomic_swap_x2        sdata:45d924, sbase:044055, soffset:8a17c8 offset21s glc
s_atomic_xor_x2 sdata:45d924, sbase:044055, soffset:8a17c8 offset21s glc
```

## sdata:[45d924:dst](https://llvm.org/docs/AMDGPU/gfx940_sdata_45d924.html), sbase:[044055](https://llvm.org/docs/AMDGPU/gfx940_sbase_044055.html), soffset:[8a17c8](https://llvm.org/docs/AMDGPU/gfx940_soffset_8a17c8.html) [offset21s](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-smem-offset21s), [glc](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-glc) (7 Instructions)
* sdata: `Size: 2 dwords:       glc, s, flat_scratch, xnack_mask, vcc, ttmp`
* sbase: `Size: 2 dwords:       s, flat_scratch, xnack_mask, vcc, ttmp`
* soffset: `Size: 1 dword:      simm21, offset21s, s, flat_scratch, xnack_mask, vcc, ttmp, m0, simm21`
```
s_atomic_cmpswap        sdata:45d924:dst, sbase:044055, soffset:8a17c8 offset21s glc
s_atomic_dec_x2 sdata:45d924:dst, sbase:044055, soffset:8a17c8 offset21s glc
s_atomic_inc_x2 sdata:45d924:dst, sbase:044055, soffset:8a17c8 offset21s glc
s_atomic_smax_x2        sdata:45d924:dst, sbase:044055, soffset:8a17c8 offset21s glc
s_atomic_smin_x2        sdata:45d924:dst, sbase:044055, soffset:8a17c8 offset21s glc
s_atomic_umax_x2        sdata:45d924:dst, sbase:044055, soffset:8a17c8 offset21s glc
s_atomic_umin_x2        sdata:45d924:dst, sbase:044055, soffset:8a17c8 offset21s glc
```

## sdata:[c1aec6:dst](https://llvm.org/docs/AMDGPU/gfx940_sdata_c1aec6.html), sbase:[044055](https://llvm.org/docs/AMDGPU/gfx940_sbase_044055.html), soffset:[8a17c8](https://llvm.org/docs/AMDGPU/gfx940_soffset_8a17c8.html) [offset21s](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-smem-offset21s), [glc](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-glc) (1 Instructions)
* sdata: `Size: 4 dwords:       glc, s, ttmp`
* sbase: `Size: 2 dwords:       s, flat_scratch, xnack_mask, vcc, ttmp`
* soffset: `Size: 1 dword:      simm21, offset21s, s, flat_scratch, xnack_mask, vcc, ttmp, m0, simm21`
```
s_atomic_cmpswap_x2     sdata:c1aec6:dst, sbase:044055, soffset:8a17c8 offset21s glc
```

## sdata:[ba98a3:dst](https://llvm.org/docs/AMDGPU/gfx940_sdata_ba98a3.html), sbase:[044055](https://llvm.org/docs/AMDGPU/gfx940_sbase_044055.html), soffset:[8a17c8](https://llvm.org/docs/AMDGPU/gfx940_soffset_8a17c8.html) [offset21s](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-smem-offset21s), [glc](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-glc) (6 Instructions)
* sdata: `Size: 1 dword:        glc, s, flat_scratch, xnack_mask, vcc, ttmp`
* sbase: `Size: 2 dwords:       s, flat_scratch, xnack_mask, vcc, ttmp`
* soffset: `Size: 1 dword:      simm21, offset21s, s, flat_scratch, xnack_mask, vcc, ttmp, m0, simm21`
```
s_atomic_dec    sdata:ba98a3:dst, sbase:044055, soffset:8a17c8 offset21s glc
s_atomic_inc    sdata:ba98a3:dst, sbase:044055, soffset:8a17c8 offset21s glc
s_atomic_smax   sdata:ba98a3:dst, sbase:044055, soffset:8a17c8 offset21s glc
s_atomic_smin   sdata:ba98a3:dst, sbase:044055, soffset:8a17c8 offset21s glc
s_atomic_umax   sdata:ba98a3:dst, sbase:044055, soffset:8a17c8 offset21s glc
s_atomic_umin   sdata:ba98a3:dst, sbase:044055, soffset:8a17c8 offset21s glc
```

## sdata:[ba98a3](https://llvm.org/docs/AMDGPU/gfx940_sdata_ba98a3.html), sbase:[b0aa25](https://llvm.org/docs/AMDGPU/gfx940_sbase_b0aa25.html), soffset:[02ec85](https://llvm.org/docs/AMDGPU/gfx940_soffset_02ec85.html) [offset20u](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-smem-offset20u), [glc](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-glc) (6 Instructions)
* sdata: `Size: 1 dword:        glc, s, flat_scratch, xnack_mask, vcc, ttmp`
* sbase: `Size: 4 dwords:       s, ttmp`
* soffset: `Size: 1 dword:      uimm20, offset20u, s, flat_scratch, xnack_mask, vcc, ttmp, m0, uimm20`
```
s_buffer_atomic_add     sdata:ba98a3, sbase:b0aa25, soffset:02ec85 offset20u glc
s_buffer_atomic_and     sdata:ba98a3, sbase:b0aa25, soffset:02ec85 offset20u glc
s_buffer_atomic_or      sdata:ba98a3, sbase:b0aa25, soffset:02ec85 offset20u glc
s_buffer_atomic_sub     sdata:ba98a3, sbase:b0aa25, soffset:02ec85 offset20u glc
s_buffer_atomic_swap    sdata:ba98a3, sbase:b0aa25, soffset:02ec85 offset20u glc
s_buffer_atomic_xor     sdata:ba98a3, sbase:b0aa25, soffset:02ec85 offset20u glc
```

## sdata:[45d924](https://llvm.org/docs/AMDGPU/gfx940_sdata_45d924.html), sbase:[b0aa25](https://llvm.org/docs/AMDGPU/gfx940_sbase_b0aa25.html), soffset:[02ec85](https://llvm.org/docs/AMDGPU/gfx940_soffset_02ec85.html) [offset20u](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-smem-offset20u), [glc](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-glc) (6 Instructions)
* sdata: `Size: 2 dwords:       glc, s, flat_scratch, xnack_mask, vcc, ttmp`
* sbase: `Size: 4 dwords:       s, ttmp`
* soffset: `Size: 1 dword:      uimm20, offset20u, s, flat_scratch, xnack_mask, vcc, ttmp, m0, uimm20`
```
s_buffer_atomic_add_x2  sdata:45d924, sbase:b0aa25, soffset:02ec85 offset20u glc
s_buffer_atomic_and_x2  sdata:45d924, sbase:b0aa25, soffset:02ec85 offset20u glc
s_buffer_atomic_or_x2   sdata:45d924, sbase:b0aa25, soffset:02ec85 offset20u glc
s_buffer_atomic_sub_x2  sdata:45d924, sbase:b0aa25, soffset:02ec85 offset20u glc
s_buffer_atomic_swap_x2 sdata:45d924, sbase:b0aa25, soffset:02ec85 offset20u glc
s_buffer_atomic_xor_x2  sdata:45d924, sbase:b0aa25, soffset:02ec85 offset20u glc
```

## sdata:[45d924:dst](https://llvm.org/docs/AMDGPU/gfx940_sdata_45d924.html), sbase:[b0aa25](https://llvm.org/docs/AMDGPU/gfx940_sbase_b0aa25.html), soffset:[02ec85](https://llvm.org/docs/AMDGPU/gfx940_soffset_02ec85.html) [offset20u](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-smem-offset20u), [glc](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-glc) (7 Instructions)
* sdata: `Size: 2 dwords:       glc, s, flat_scratch, xnack_mask, vcc, ttmp`
* sbase: `Size: 4 dwords:       s, ttmp`
* soffset: `Size: 1 dword:      uimm20, offset20u, s, flat_scratch, xnack_mask, vcc, ttmp, m0, uimm20`
```
s_buffer_atomic_cmpswap sdata:45d924:dst, sbase:b0aa25, soffset:02ec85 offset20u glc
s_buffer_atomic_dec_x2  sdata:45d924:dst, sbase:b0aa25, soffset:02ec85 offset20u glc
s_buffer_atomic_inc_x2  sdata:45d924:dst, sbase:b0aa25, soffset:02ec85 offset20u glc
s_buffer_atomic_smax_x2 sdata:45d924:dst, sbase:b0aa25, soffset:02ec85 offset20u glc
s_buffer_atomic_smin_x2 sdata:45d924:dst, sbase:b0aa25, soffset:02ec85 offset20u glc
s_buffer_atomic_umax_x2 sdata:45d924:dst, sbase:b0aa25, soffset:02ec85 offset20u glc
s_buffer_atomic_umin_x2 sdata:45d924:dst, sbase:b0aa25, soffset:02ec85 offset20u glc
```

## sdata:[c1aec6:dst](https://llvm.org/docs/AMDGPU/gfx940_sdata_c1aec6.html), sbase:[b0aa25](https://llvm.org/docs/AMDGPU/gfx940_sbase_b0aa25.html), soffset:[02ec85](https://llvm.org/docs/AMDGPU/gfx940_soffset_02ec85.html) [offset20u](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-smem-offset20u), [glc](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-glc) (1 Instructions)
* sdata: `Size: 4 dwords:       glc, s, ttmp`
* sbase: `Size: 4 dwords:       s, ttmp`
* soffset: `Size: 1 dword:      uimm20, offset20u, s, flat_scratch, xnack_mask, vcc, ttmp, m0, uimm20`
```
s_buffer_atomic_cmpswap_x2      sdata:c1aec6:dst, sbase:b0aa25, soffset:02ec85 offset20u glc
```

## sdata:[ba98a3:dst](https://llvm.org/docs/AMDGPU/gfx940_sdata_ba98a3.html), sbase:[b0aa25](https://llvm.org/docs/AMDGPU/gfx940_sbase_b0aa25.html), soffset:[02ec85](https://llvm.org/docs/AMDGPU/gfx940_soffset_02ec85.html) [offset20u](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-smem-offset20u), [glc](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-glc) (6 Instructions)
* sdata: `Size: 1 dword:        glc, s, flat_scratch, xnack_mask, vcc, ttmp`
* sbase: `Size: 4 dwords:       s, ttmp`
* soffset: `Size: 1 dword:      uimm20, offset20u, s, flat_scratch, xnack_mask, vcc, ttmp, m0, uimm20`
```
s_buffer_atomic_dec     sdata:ba98a3:dst, sbase:b0aa25, soffset:02ec85 offset20u glc
s_buffer_atomic_inc     sdata:ba98a3:dst, sbase:b0aa25, soffset:02ec85 offset20u glc
s_buffer_atomic_smax    sdata:ba98a3:dst, sbase:b0aa25, soffset:02ec85 offset20u glc
s_buffer_atomic_smin    sdata:ba98a3:dst, sbase:b0aa25, soffset:02ec85 offset20u glc
s_buffer_atomic_umax    sdata:ba98a3:dst, sbase:b0aa25, soffset:02ec85 offset20u glc
s_buffer_atomic_umin    sdata:ba98a3:dst, sbase:b0aa25, soffset:02ec85 offset20u glc
```

## sdst:[94342d](https://llvm.org/docs/AMDGPU/gfx940_sdst_94342d.html), sbase:[b0aa25](https://llvm.org/docs/AMDGPU/gfx940_sbase_b0aa25.html), soffset:[02ec85](https://llvm.org/docs/AMDGPU/gfx940_soffset_02ec85.html) [offset20u](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-smem-offset20u), [glc](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-glc) (1 Instructions)
* sdst: `Size: 1 dword: s, flat_scratch, xnack_mask, vcc, ttmp`
* sbase: `Size: 4 dwords:       s, ttmp`
* soffset: `Size: 1 dword:      uimm20, offset20u, s, flat_scratch, xnack_mask, vcc, ttmp, m0, uimm20`
```
s_buffer_load_dword     sdst:94342d, sbase:b0aa25, soffset:02ec85 offset20u glc
```

## sdst:[3bc700](https://llvm.org/docs/AMDGPU/gfx940_sdst_3bc700.html), sbase:[b0aa25](https://llvm.org/docs/AMDGPU/gfx940_sbase_b0aa25.html), soffset:[02ec85](https://llvm.org/docs/AMDGPU/gfx940_soffset_02ec85.html) [offset20u](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-smem-offset20u), [glc](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-glc) (1 Instructions)
* sdst: `Size: 16 dwords:       s, ttmp`
* sbase: `Size: 4 dwords:       s, ttmp`
* soffset: `Size: 1 dword:      uimm20, offset20u, s, flat_scratch, xnack_mask, vcc, ttmp, m0, uimm20`
```
s_buffer_load_dwordx16  sdst:3bc700, sbase:b0aa25, soffset:02ec85 offset20u glc
```

## sdst:[718cc4](https://llvm.org/docs/AMDGPU/gfx940_sdst_718cc4.html), sbase:[b0aa25](https://llvm.org/docs/AMDGPU/gfx940_sbase_b0aa25.html), soffset:[02ec85](https://llvm.org/docs/AMDGPU/gfx940_soffset_02ec85.html) [offset20u](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-smem-offset20u), [glc](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-glc) (1 Instructions)
* sdst: `Size: 2 dwords:        s, flat_scratch, xnack_mask, vcc, ttmp`
* sbase: `Size: 4 dwords:       s, ttmp`
* soffset: `Size: 1 dword:      uimm20, offset20u, s, flat_scratch, xnack_mask, vcc, ttmp, m0, uimm20`
```
s_buffer_load_dwordx2   sdst:718cc4, sbase:b0aa25, soffset:02ec85 offset20u glc
```

## sdst:[0804b1](https://llvm.org/docs/AMDGPU/gfx940_sdst_0804b1.html), sbase:[b0aa25](https://llvm.org/docs/AMDGPU/gfx940_sbase_b0aa25.html), soffset:[02ec85](https://llvm.org/docs/AMDGPU/gfx940_soffset_02ec85.html) [offset20u](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-smem-offset20u), [glc](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-glc) (1 Instructions)
* sdst: `Size: 4 dwords:        s, ttmp`
* sbase: `Size: 4 dwords:       s, ttmp`
* soffset: `Size: 1 dword:      uimm20, offset20u, s, flat_scratch, xnack_mask, vcc, ttmp, m0, uimm20`
```
s_buffer_load_dwordx4   sdst:0804b1, sbase:b0aa25, soffset:02ec85 offset20u glc
```

## sdst:[362c37](https://llvm.org/docs/AMDGPU/gfx940_sdst_362c37.html), sbase:[b0aa25](https://llvm.org/docs/AMDGPU/gfx940_sbase_b0aa25.html), soffset:[02ec85](https://llvm.org/docs/AMDGPU/gfx940_soffset_02ec85.html) [offset20u](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-smem-offset20u), [glc](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-glc) (1 Instructions)
* sdst: `Size: 8 dwords:        s, ttmp`
* sbase: `Size: 4 dwords:       s, ttmp`
* soffset: `Size: 1 dword:      uimm20, offset20u, s, flat_scratch, xnack_mask, vcc, ttmp, m0, uimm20`
```
s_buffer_load_dwordx8   sdst:362c37, sbase:b0aa25, soffset:02ec85 offset20u glc
```

## sdata:[595c25](https://llvm.org/docs/AMDGPU/gfx940_sdata_595c25.html), sbase:[b0aa25](https://llvm.org/docs/AMDGPU/gfx940_sbase_b0aa25.html), soffset:[02ec85](https://llvm.org/docs/AMDGPU/gfx940_soffset_02ec85.html) [offset20u](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-smem-offset20u), [glc](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-glc) (1 Instructions)
* sdata: `Size: 1 dword:        s, flat_scratch, xnack_mask, vcc, ttmp`
* sbase: `Size: 4 dwords:       s, ttmp`
* soffset: `Size: 1 dword:      uimm20, offset20u, s, flat_scratch, xnack_mask, vcc, ttmp, m0, uimm20`
```
s_buffer_store_dword    sdata:595c25, sbase:b0aa25, soffset:02ec85 offset20u glc
```

## sdata:[e9f591](https://llvm.org/docs/AMDGPU/gfx940_sdata_e9f591.html), sbase:[b0aa25](https://llvm.org/docs/AMDGPU/gfx940_sbase_b0aa25.html), soffset:[02ec85](https://llvm.org/docs/AMDGPU/gfx940_soffset_02ec85.html) [offset20u](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-smem-offset20u), [glc](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-glc) (1 Instructions)
* sdata: `Size: 2 dwords:       s, flat_scratch, xnack_mask, vcc, ttmp`
* sbase: `Size: 4 dwords:       s, ttmp`
* soffset: `Size: 1 dword:      uimm20, offset20u, s, flat_scratch, xnack_mask, vcc, ttmp, m0, uimm20`
```
s_buffer_store_dwordx2  sdata:e9f591, sbase:b0aa25, soffset:02ec85 offset20u glc
```

## sdata:[7cbd60](https://llvm.org/docs/AMDGPU/gfx940_sdata_7cbd60.html), sbase:[b0aa25](https://llvm.org/docs/AMDGPU/gfx940_sbase_b0aa25.html), soffset:[02ec85](https://llvm.org/docs/AMDGPU/gfx940_soffset_02ec85.html) [offset20u](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-smem-offset20u), [glc](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-glc) (1 Instructions)
* sdata: `Size: 4 dwords:       s, ttmp`
* sbase: `Size: 4 dwords:       s, ttmp`
* soffset: `Size: 1 dword:      uimm20, offset20u, s, flat_scratch, xnack_mask, vcc, ttmp, m0, uimm20`
```
s_buffer_store_dwordx4  sdata:7cbd60, sbase:b0aa25, soffset:02ec85 offset20u glc
```

## sdst:[94342d](https://llvm.org/docs/AMDGPU/gfx940_sdst_94342d.html), sbase:[044055](https://llvm.org/docs/AMDGPU/gfx940_sbase_044055.html), soffset:[8a17c8](https://llvm.org/docs/AMDGPU/gfx940_soffset_8a17c8.html) [offset21s](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-smem-offset21s), [glc](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-glc) (1 Instructions)
* sdst: `Size: 1 dword: s, flat_scratch, xnack_mask, vcc, ttmp`
* sbase: `Size: 2 dwords:       s, flat_scratch, xnack_mask, vcc, ttmp`
* soffset: `Size: 1 dword:      simm21, offset21s, s, flat_scratch, xnack_mask, vcc, ttmp, m0, simm21`
```
s_load_dword    sdst:94342d, sbase:044055, soffset:8a17c8 offset21s glc
```

## sdst:[3bc700](https://llvm.org/docs/AMDGPU/gfx940_sdst_3bc700.html), sbase:[044055](https://llvm.org/docs/AMDGPU/gfx940_sbase_044055.html), soffset:[8a17c8](https://llvm.org/docs/AMDGPU/gfx940_soffset_8a17c8.html) [offset21s](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-smem-offset21s), [glc](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-glc) (1 Instructions)
* sdst: `Size: 16 dwords:       s, ttmp`
* sbase: `Size: 2 dwords:       s, flat_scratch, xnack_mask, vcc, ttmp`
* soffset: `Size: 1 dword:      simm21, offset21s, s, flat_scratch, xnack_mask, vcc, ttmp, m0, simm21`
```
s_load_dwordx16 sdst:3bc700, sbase:044055, soffset:8a17c8 offset21s glc
```

## sdst:[718cc4](https://llvm.org/docs/AMDGPU/gfx940_sdst_718cc4.html), sbase:[044055](https://llvm.org/docs/AMDGPU/gfx940_sbase_044055.html), soffset:[8a17c8](https://llvm.org/docs/AMDGPU/gfx940_soffset_8a17c8.html) [offset21s](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-smem-offset21s), [glc](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-glc) (1 Instructions)
* sdst: `Size: 2 dwords:        s, flat_scratch, xnack_mask, vcc, ttmp`
* sbase: `Size: 2 dwords:       s, flat_scratch, xnack_mask, vcc, ttmp`
* soffset: `Size: 1 dword:      simm21, offset21s, s, flat_scratch, xnack_mask, vcc, ttmp, m0, simm21`
```
s_load_dwordx2  sdst:718cc4, sbase:044055, soffset:8a17c8 offset21s glc
```

## sdst:[0804b1](https://llvm.org/docs/AMDGPU/gfx940_sdst_0804b1.html), sbase:[044055](https://llvm.org/docs/AMDGPU/gfx940_sbase_044055.html), soffset:[8a17c8](https://llvm.org/docs/AMDGPU/gfx940_soffset_8a17c8.html) [offset21s](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-smem-offset21s), [glc](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-glc) (1 Instructions)
* sdst: `Size: 4 dwords:        s, ttmp`
* sbase: `Size: 2 dwords:       s, flat_scratch, xnack_mask, vcc, ttmp`
* soffset: `Size: 1 dword:      simm21, offset21s, s, flat_scratch, xnack_mask, vcc, ttmp, m0, simm21`
```
s_load_dwordx4  sdst:0804b1, sbase:044055, soffset:8a17c8 offset21s glc
```

## sdst:[362c37](https://llvm.org/docs/AMDGPU/gfx940_sdst_362c37.html), sbase:[044055](https://llvm.org/docs/AMDGPU/gfx940_sbase_044055.html), soffset:[8a17c8](https://llvm.org/docs/AMDGPU/gfx940_soffset_8a17c8.html) [offset21s](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-smem-offset21s), [glc](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-glc) (1 Instructions)
* sdst: `Size: 8 dwords:        s, ttmp`
* sbase: `Size: 2 dwords:       s, flat_scratch, xnack_mask, vcc, ttmp`
* soffset: `Size: 1 dword:      simm21, offset21s, s, flat_scratch, xnack_mask, vcc, ttmp, m0, simm21`
```
s_load_dwordx8  sdst:362c37, sbase:044055, soffset:8a17c8 offset21s glc
```

## sdst:[94342d](https://llvm.org/docs/AMDGPU/gfx940_sdst_94342d.html), sbase:[0cd545](https://llvm.org/docs/AMDGPU/gfx940_sbase_0cd545.html), soffset:[8a17c8](https://llvm.org/docs/AMDGPU/gfx940_soffset_8a17c8.html) [offset21s](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-smem-offset21s), [glc](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-glc) (1 Instructions)
* sdst: `Size: 1 dword: s, flat_scratch, xnack_mask, vcc, ttmp`
* sbase: `Size: 2 dwords:       flat_scratch, s, flat_scratch, xnack_mask, vcc, ttmp`
* soffset: `Size: 1 dword:      simm21, offset21s, s, flat_scratch, xnack_mask, vcc, ttmp, m0, simm21`
```
s_scratch_load_dword    sdst:94342d, sbase:0cd545, soffset:8a17c8 offset21s glc
```

## sdst:[718cc4](https://llvm.org/docs/AMDGPU/gfx940_sdst_718cc4.html), sbase:[0cd545](https://llvm.org/docs/AMDGPU/gfx940_sbase_0cd545.html), soffset:[8a17c8](https://llvm.org/docs/AMDGPU/gfx940_soffset_8a17c8.html) [offset21s](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-smem-offset21s), [glc](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-glc) (1 Instructions)
* sdst: `Size: 2 dwords:        s, flat_scratch, xnack_mask, vcc, ttmp`
* sbase: `Size: 2 dwords:       flat_scratch, s, flat_scratch, xnack_mask, vcc, ttmp`
* soffset: `Size: 1 dword:      simm21, offset21s, s, flat_scratch, xnack_mask, vcc, ttmp, m0, simm21`
```
s_scratch_load_dwordx2  sdst:718cc4, sbase:0cd545, soffset:8a17c8 offset21s glc
```

## sdst:[0804b1](https://llvm.org/docs/AMDGPU/gfx940_sdst_0804b1.html), sbase:[0cd545](https://llvm.org/docs/AMDGPU/gfx940_sbase_0cd545.html), soffset:[8a17c8](https://llvm.org/docs/AMDGPU/gfx940_soffset_8a17c8.html) [offset21s](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-smem-offset21s), [glc](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-glc) (1 Instructions)
* sdst: `Size: 4 dwords:        s, ttmp`
* sbase: `Size: 2 dwords:       flat_scratch, s, flat_scratch, xnack_mask, vcc, ttmp`
* soffset: `Size: 1 dword:      simm21, offset21s, s, flat_scratch, xnack_mask, vcc, ttmp, m0, simm21`
```
s_scratch_load_dwordx4  sdst:0804b1, sbase:0cd545, soffset:8a17c8 offset21s glc
```

## sdata:[595c25](https://llvm.org/docs/AMDGPU/gfx940_sdata_595c25.html), sbase:[0cd545](https://llvm.org/docs/AMDGPU/gfx940_sbase_0cd545.html), soffset:[8a17c8](https://llvm.org/docs/AMDGPU/gfx940_soffset_8a17c8.html) [offset21s](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-smem-offset21s), [glc](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-glc) (1 Instructions)
* sdata: `Size: 1 dword:        s, flat_scratch, xnack_mask, vcc, ttmp`
* sbase: `Size: 2 dwords:       flat_scratch, s, flat_scratch, xnack_mask, vcc, ttmp`
* soffset: `Size: 1 dword:      simm21, offset21s, s, flat_scratch, xnack_mask, vcc, ttmp, m0, simm21`
```
s_scratch_store_dword   sdata:595c25, sbase:0cd545, soffset:8a17c8 offset21s glc
```

## sdata:[e9f591](https://llvm.org/docs/AMDGPU/gfx940_sdata_e9f591.html), sbase:[0cd545](https://llvm.org/docs/AMDGPU/gfx940_sbase_0cd545.html), soffset:[8a17c8](https://llvm.org/docs/AMDGPU/gfx940_soffset_8a17c8.html) [offset21s](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-smem-offset21s), [glc](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-glc) (1 Instructions)
* sdata: `Size: 2 dwords:       s, flat_scratch, xnack_mask, vcc, ttmp`
* sbase: `Size: 2 dwords:       flat_scratch, s, flat_scratch, xnack_mask, vcc, ttmp`
* soffset: `Size: 1 dword:      simm21, offset21s, s, flat_scratch, xnack_mask, vcc, ttmp, m0, simm21`
```
s_scratch_store_dwordx2 sdata:e9f591, sbase:0cd545, soffset:8a17c8 offset21s glc
```

## sdata:[7cbd60](https://llvm.org/docs/AMDGPU/gfx940_sdata_7cbd60.html), sbase:[0cd545](https://llvm.org/docs/AMDGPU/gfx940_sbase_0cd545.html), soffset:[8a17c8](https://llvm.org/docs/AMDGPU/gfx940_soffset_8a17c8.html) [offset21s](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-smem-offset21s), [glc](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-glc) (1 Instructions)
* sdata: `Size: 4 dwords:       s, ttmp`
* sbase: `Size: 2 dwords:       flat_scratch, s, flat_scratch, xnack_mask, vcc, ttmp`
* soffset: `Size: 1 dword:      simm21, offset21s, s, flat_scratch, xnack_mask, vcc, ttmp, m0, simm21`
```
s_scratch_store_dwordx4 sdata:7cbd60, sbase:0cd545, soffset:8a17c8 offset21s glc
```

## sdata:[595c25](https://llvm.org/docs/AMDGPU/gfx940_sdata_595c25.html), sbase:[044055](https://llvm.org/docs/AMDGPU/gfx940_sbase_044055.html), soffset:[8a17c8](https://llvm.org/docs/AMDGPU/gfx940_soffset_8a17c8.html) [offset21s](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-smem-offset21s), [glc](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-glc) (1 Instructions)
* sdata: `Size: 1 dword:        s, flat_scratch, xnack_mask, vcc, ttmp`
* sbase: `Size: 2 dwords:       s, flat_scratch, xnack_mask, vcc, ttmp`
* soffset: `Size: 1 dword:      simm21, offset21s, s, flat_scratch, xnack_mask, vcc, ttmp, m0, simm21`
```
s_store_dword   sdata:595c25, sbase:044055, soffset:8a17c8 offset21s glc
```

## sdata:[e9f591](https://llvm.org/docs/AMDGPU/gfx940_sdata_e9f591.html), sbase:[044055](https://llvm.org/docs/AMDGPU/gfx940_sbase_044055.html), soffset:[8a17c8](https://llvm.org/docs/AMDGPU/gfx940_soffset_8a17c8.html) [offset21s](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-smem-offset21s), [glc](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-glc) (1 Instructions)
* sdata: `Size: 2 dwords:       s, flat_scratch, xnack_mask, vcc, ttmp`
* sbase: `Size: 2 dwords:       s, flat_scratch, xnack_mask, vcc, ttmp`
* soffset: `Size: 1 dword:      simm21, offset21s, s, flat_scratch, xnack_mask, vcc, ttmp, m0, simm21`
```
s_store_dwordx2 sdata:e9f591, sbase:044055, soffset:8a17c8 offset21s glc
```

## sdata:[7cbd60](https://llvm.org/docs/AMDGPU/gfx940_sdata_7cbd60.html), sbase:[044055](https://llvm.org/docs/AMDGPU/gfx940_sbase_044055.html), soffset:[8a17c8](https://llvm.org/docs/AMDGPU/gfx940_soffset_8a17c8.html) [offset21s](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-smem-offset21s), [glc](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-glc) (1 Instructions)
* sdata: `Size: 4 dwords:       s, ttmp`
* sbase: `Size: 2 dwords:       s, flat_scratch, xnack_mask, vcc, ttmp`
* soffset: `Size: 1 dword:      simm21, offset21s, s, flat_scratch, xnack_mask, vcc, ttmp, m0, simm21`
```
s_store_dwordx4 sdata:7cbd60, sbase:044055, soffset:8a17c8 offset21s glc
```
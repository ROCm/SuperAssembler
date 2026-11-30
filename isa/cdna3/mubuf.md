<!-- Copyright Advanced Micro Devices, Inc. -->
<!-- SPDX-License-Identifier: MIT -->

# 15 Operand Types:
```
vaddr:b73dc0: Size: 0, 1 or 2 dwords. Size is controlled by modifiers : offen, idxen, idxen, offen, off, v, off
vdst:5258b4: Size: 1 dword:     lds, v, a
soffset:4318ca: Size: 1 dword:  s, flat_scratch, xnack_mask, vcc, ttmp, m0, exec, vccz, execz, scc, constant
vdata:314509: Size: 1 dword:    sc0, v, a
vdst:d0c0cb: Size: 1 dword:     v, a
vdata:be4895: Size: 1 dword:    v, a
vdata:275367: Size: 2 dwords:   sc0, v, a
vdst:d8236e: Size: 2 dwords:    v, a
vdata:9ad749: Size: 2 dwords:   v, a
vdst:e2898f: Size: 3 dwords:    v, a
vdata:cfb402: Size: 3 dwords:   v, a
srsrc: Size: 4 dwords:  s, ttmp
vdata:22b375: Size: 4 dwords:   sc0, v, a
vdst:a32035: Size: 4 dwords:    v, a
vdata:848ff7: Size: 4 dwords:   v, a
```
# 15 Operand Groups:
##   (2 Instructions)
```
buffer_inv       
buffer_wbl2      
```

## vdata:[314509](https://llvm.org/docs/AMDGPU/gfx940_vdata_314509.html), vaddr:[b73dc0](https://llvm.org/docs/AMDGPU/gfx940_vaddr_b73dc0.html), srsrc:[None](https://llvm.org/docs/AMDGPU/gfx940_srsrc.html), soffset:[4318ca](https://llvm.org/docs/AMDGPU/gfx940_soffset_4318ca.html) [idxen](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-idxen), [offen](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-offen), [offset12](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-buf-offset12), [sc0](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-sc0), [nt](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-nt), [sc1](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-sc1) (8 Instructions)
* vdata: `Size: 1 dword:        sc0, v, a`
* vaddr: `Size: 0, 1 or 2 dwords. Size is controlled by modifiers :     offen, idxen, idxen, offen, off, v, off`
* srsrc: `Size: 4 dwords:       s, ttmp`
* soffset: `Size: 1 dword:      s, flat_scratch, xnack_mask, vcc, ttmp, m0, exec, vccz, execz, scc, constant`
```
buffer_atomic_add       vdata:314509, vaddr:b73dc0, srsrc, soffset:4318ca idxen offen offset12 sc0 nt sc1
buffer_atomic_add_f32   vdata:314509, vaddr:b73dc0, srsrc, soffset:4318ca idxen offen offset12 sc0 nt sc1
buffer_atomic_and       vdata:314509, vaddr:b73dc0, srsrc, soffset:4318ca idxen offen offset12 sc0 nt sc1
buffer_atomic_or        vdata:314509, vaddr:b73dc0, srsrc, soffset:4318ca idxen offen offset12 sc0 nt sc1
buffer_atomic_pk_add_f16        vdata:314509, vaddr:b73dc0, srsrc, soffset:4318ca idxen offen offset12 sc0 nt sc1
buffer_atomic_sub       vdata:314509, vaddr:b73dc0, srsrc, soffset:4318ca idxen offen offset12 sc0 nt sc1
buffer_atomic_swap      vdata:314509, vaddr:b73dc0, srsrc, soffset:4318ca idxen offen offset12 sc0 nt sc1
buffer_atomic_xor       vdata:314509, vaddr:b73dc0, srsrc, soffset:4318ca idxen offen offset12 sc0 nt sc1
```

## vdata:[275367](https://llvm.org/docs/AMDGPU/gfx940_vdata_275367.html), vaddr:[b73dc0](https://llvm.org/docs/AMDGPU/gfx940_vaddr_b73dc0.html), srsrc:[None](https://llvm.org/docs/AMDGPU/gfx940_srsrc.html), soffset:[4318ca](https://llvm.org/docs/AMDGPU/gfx940_soffset_4318ca.html) [idxen](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-idxen), [offen](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-offen), [offset12](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-buf-offset12), [sc0](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-sc0), [nt](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-nt), [sc1](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-sc1) (9 Instructions)
* vdata: `Size: 2 dwords:       sc0, v, a`
* vaddr: `Size: 0, 1 or 2 dwords. Size is controlled by modifiers :     offen, idxen, idxen, offen, off, v, off`
* srsrc: `Size: 4 dwords:       s, ttmp`
* soffset: `Size: 1 dword:      s, flat_scratch, xnack_mask, vcc, ttmp, m0, exec, vccz, execz, scc, constant`
```
buffer_atomic_add_f64   vdata:275367, vaddr:b73dc0, srsrc, soffset:4318ca idxen offen offset12 sc0 nt sc1
buffer_atomic_add_x2    vdata:275367, vaddr:b73dc0, srsrc, soffset:4318ca idxen offen offset12 sc0 nt sc1
buffer_atomic_and_x2    vdata:275367, vaddr:b73dc0, srsrc, soffset:4318ca idxen offen offset12 sc0 nt sc1
buffer_atomic_max_f64   vdata:275367, vaddr:b73dc0, srsrc, soffset:4318ca idxen offen offset12 sc0 nt sc1
buffer_atomic_min_f64   vdata:275367, vaddr:b73dc0, srsrc, soffset:4318ca idxen offen offset12 sc0 nt sc1
buffer_atomic_or_x2     vdata:275367, vaddr:b73dc0, srsrc, soffset:4318ca idxen offen offset12 sc0 nt sc1
buffer_atomic_sub_x2    vdata:275367, vaddr:b73dc0, srsrc, soffset:4318ca idxen offen offset12 sc0 nt sc1
buffer_atomic_swap_x2   vdata:275367, vaddr:b73dc0, srsrc, soffset:4318ca idxen offen offset12 sc0 nt sc1
buffer_atomic_xor_x2    vdata:275367, vaddr:b73dc0, srsrc, soffset:4318ca idxen offen offset12 sc0 nt sc1
```

## vdata:[275367:dst](https://llvm.org/docs/AMDGPU/gfx940_vdata_275367.html), vaddr:[b73dc0](https://llvm.org/docs/AMDGPU/gfx940_vaddr_b73dc0.html), srsrc:[None](https://llvm.org/docs/AMDGPU/gfx940_srsrc.html), soffset:[4318ca](https://llvm.org/docs/AMDGPU/gfx940_soffset_4318ca.html) [idxen](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-idxen), [offen](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-offen), [offset12](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-buf-offset12), [sc0](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-sc0), [nt](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-nt), [sc1](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-sc1) (7 Instructions)
* vdata: `Size: 2 dwords:       sc0, v, a`
* vaddr: `Size: 0, 1 or 2 dwords. Size is controlled by modifiers :     offen, idxen, idxen, offen, off, v, off`
* srsrc: `Size: 4 dwords:       s, ttmp`
* soffset: `Size: 1 dword:      s, flat_scratch, xnack_mask, vcc, ttmp, m0, exec, vccz, execz, scc, constant`
```
buffer_atomic_cmpswap   vdata:275367:dst, vaddr:b73dc0, srsrc, soffset:4318ca idxen offen offset12 sc0 nt sc1
buffer_atomic_dec_x2    vdata:275367:dst, vaddr:b73dc0, srsrc, soffset:4318ca idxen offen offset12 sc0 nt sc1
buffer_atomic_inc_x2    vdata:275367:dst, vaddr:b73dc0, srsrc, soffset:4318ca idxen offen offset12 sc0 nt sc1
buffer_atomic_smax_x2   vdata:275367:dst, vaddr:b73dc0, srsrc, soffset:4318ca idxen offen offset12 sc0 nt sc1
buffer_atomic_smin_x2   vdata:275367:dst, vaddr:b73dc0, srsrc, soffset:4318ca idxen offen offset12 sc0 nt sc1
buffer_atomic_umax_x2   vdata:275367:dst, vaddr:b73dc0, srsrc, soffset:4318ca idxen offen offset12 sc0 nt sc1
buffer_atomic_umin_x2   vdata:275367:dst, vaddr:b73dc0, srsrc, soffset:4318ca idxen offen offset12 sc0 nt sc1
```

## vdata:[22b375:dst](https://llvm.org/docs/AMDGPU/gfx940_vdata_22b375.html), vaddr:[b73dc0](https://llvm.org/docs/AMDGPU/gfx940_vaddr_b73dc0.html), srsrc:[None](https://llvm.org/docs/AMDGPU/gfx940_srsrc.html), soffset:[4318ca](https://llvm.org/docs/AMDGPU/gfx940_soffset_4318ca.html) [idxen](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-idxen), [offen](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-offen), [offset12](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-buf-offset12), [sc0](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-sc0), [nt](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-nt), [sc1](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-sc1) (1 Instructions)
* vdata: `Size: 4 dwords:       sc0, v, a`
* vaddr: `Size: 0, 1 or 2 dwords. Size is controlled by modifiers :     offen, idxen, idxen, offen, off, v, off`
* srsrc: `Size: 4 dwords:       s, ttmp`
* soffset: `Size: 1 dword:      s, flat_scratch, xnack_mask, vcc, ttmp, m0, exec, vccz, execz, scc, constant`
```
buffer_atomic_cmpswap_x2        vdata:22b375:dst, vaddr:b73dc0, srsrc, soffset:4318ca idxen offen offset12 sc0 nt sc1
```

## vdata:[314509:dst](https://llvm.org/docs/AMDGPU/gfx940_vdata_314509.html), vaddr:[b73dc0](https://llvm.org/docs/AMDGPU/gfx940_vaddr_b73dc0.html), srsrc:[None](https://llvm.org/docs/AMDGPU/gfx940_srsrc.html), soffset:[4318ca](https://llvm.org/docs/AMDGPU/gfx940_soffset_4318ca.html) [idxen](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-idxen), [offen](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-offen), [offset12](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-buf-offset12), [sc0](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-sc0), [nt](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-nt), [sc1](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-sc1) (6 Instructions)
* vdata: `Size: 1 dword:        sc0, v, a`
* vaddr: `Size: 0, 1 or 2 dwords. Size is controlled by modifiers :     offen, idxen, idxen, offen, off, v, off`
* srsrc: `Size: 4 dwords:       s, ttmp`
* soffset: `Size: 1 dword:      s, flat_scratch, xnack_mask, vcc, ttmp, m0, exec, vccz, execz, scc, constant`
```
buffer_atomic_dec       vdata:314509:dst, vaddr:b73dc0, srsrc, soffset:4318ca idxen offen offset12 sc0 nt sc1
buffer_atomic_inc       vdata:314509:dst, vaddr:b73dc0, srsrc, soffset:4318ca idxen offen offset12 sc0 nt sc1
buffer_atomic_smax      vdata:314509:dst, vaddr:b73dc0, srsrc, soffset:4318ca idxen offen offset12 sc0 nt sc1
buffer_atomic_smin      vdata:314509:dst, vaddr:b73dc0, srsrc, soffset:4318ca idxen offen offset12 sc0 nt sc1
buffer_atomic_umax      vdata:314509:dst, vaddr:b73dc0, srsrc, soffset:4318ca idxen offen offset12 sc0 nt sc1
buffer_atomic_umin      vdata:314509:dst, vaddr:b73dc0, srsrc, soffset:4318ca idxen offen offset12 sc0 nt sc1
```

## vdst:[5258b4](https://llvm.org/docs/AMDGPU/gfx940_vdst_5258b4.html), vaddr:[b73dc0](https://llvm.org/docs/AMDGPU/gfx940_vaddr_b73dc0.html), srsrc:[None](https://llvm.org/docs/AMDGPU/gfx940_srsrc.html), soffset:[4318ca](https://llvm.org/docs/AMDGPU/gfx940_soffset_4318ca.html) [idxen](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-idxen), [offen](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-offen), [offset12](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-buf-offset12), [sc0](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-sc0), [nt](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-nt), [sc1](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-sc1), [lds](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-lds) (6 Instructions)
* vdst: `Size: 1 dword: lds, v, a`
* vaddr: `Size: 0, 1 or 2 dwords. Size is controlled by modifiers :     offen, idxen, idxen, offen, off, v, off`
* srsrc: `Size: 4 dwords:       s, ttmp`
* soffset: `Size: 1 dword:      s, flat_scratch, xnack_mask, vcc, ttmp, m0, exec, vccz, execz, scc, constant`
```
buffer_load_dword       vdst:5258b4, vaddr:b73dc0, srsrc, soffset:4318ca idxen offen offset12 sc0 nt sc1 lds
buffer_load_format_x    vdst:5258b4, vaddr:b73dc0, srsrc, soffset:4318ca idxen offen offset12 sc0 nt sc1 lds
buffer_load_sbyte       vdst:5258b4, vaddr:b73dc0, srsrc, soffset:4318ca idxen offen offset12 sc0 nt sc1 lds
buffer_load_sshort      vdst:5258b4, vaddr:b73dc0, srsrc, soffset:4318ca idxen offen offset12 sc0 nt sc1 lds
buffer_load_ubyte       vdst:5258b4, vaddr:b73dc0, srsrc, soffset:4318ca idxen offen offset12 sc0 nt sc1 lds
buffer_load_ushort      vdst:5258b4, vaddr:b73dc0, srsrc, soffset:4318ca idxen offen offset12 sc0 nt sc1 lds
```

## vdst:[d8236e](https://llvm.org/docs/AMDGPU/gfx940_vdst_d8236e.html), vaddr:[b73dc0](https://llvm.org/docs/AMDGPU/gfx940_vaddr_b73dc0.html), srsrc:[None](https://llvm.org/docs/AMDGPU/gfx940_srsrc.html), soffset:[4318ca](https://llvm.org/docs/AMDGPU/gfx940_soffset_4318ca.html) [idxen](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-idxen), [offen](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-offen), [offset12](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-buf-offset12), [sc0](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-sc0), [nt](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-nt), [sc1](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-sc1) (4 Instructions) 
* vdst: `Size: 2 dwords:        v, a`
* vaddr: `Size: 0, 1 or 2 dwords. Size is controlled by modifiers :     offen, idxen, idxen, offen, off, v, off`
* srsrc: `Size: 4 dwords:       s, ttmp`
* soffset: `Size: 1 dword:      s, flat_scratch, xnack_mask, vcc, ttmp, m0, exec, vccz, execz, scc, constant`
```
buffer_load_dwordx2     vdst:d8236e, vaddr:b73dc0, srsrc, soffset:4318ca idxen offen offset12 sc0 nt sc1
buffer_load_format_d16_xyz      vdst:d8236e, vaddr:b73dc0, srsrc, soffset:4318ca idxen offen offset12 sc0 nt sc1
buffer_load_format_d16_xyzw     vdst:d8236e, vaddr:b73dc0, srsrc, soffset:4318ca idxen offen offset12 sc0 nt sc1
buffer_load_format_xy   vdst:d8236e, vaddr:b73dc0, srsrc, soffset:4318ca idxen offen offset12 sc0 nt sc1
```

## vdst:[e2898f](https://llvm.org/docs/AMDGPU/gfx940_vdst_e2898f.html), vaddr:[b73dc0](https://llvm.org/docs/AMDGPU/gfx940_vaddr_b73dc0.html), srsrc:[None](https://llvm.org/docs/AMDGPU/gfx940_srsrc.html), soffset:[4318ca](https://llvm.org/docs/AMDGPU/gfx940_soffset_4318ca.html) [idxen](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-idxen), [offen](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-offen), [offset12](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-buf-offset12), [sc0](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-sc0), [nt](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-nt), [sc1](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-sc1) (2 Instructions) 
* vdst: `Size: 3 dwords:        v, a`
* vaddr: `Size: 0, 1 or 2 dwords. Size is controlled by modifiers :     offen, idxen, idxen, offen, off, v, off`
* srsrc: `Size: 4 dwords:       s, ttmp`
* soffset: `Size: 1 dword:      s, flat_scratch, xnack_mask, vcc, ttmp, m0, exec, vccz, execz, scc, constant`
```
buffer_load_dwordx3     vdst:e2898f, vaddr:b73dc0, srsrc, soffset:4318ca idxen offen offset12 sc0 nt sc1
buffer_load_format_xyz  vdst:e2898f, vaddr:b73dc0, srsrc, soffset:4318ca idxen offen offset12 sc0 nt sc1
```

## vdst:[a32035](https://llvm.org/docs/AMDGPU/gfx940_vdst_a32035.html), vaddr:[b73dc0](https://llvm.org/docs/AMDGPU/gfx940_vaddr_b73dc0.html), srsrc:[None](https://llvm.org/docs/AMDGPU/gfx940_srsrc.html), soffset:[4318ca](https://llvm.org/docs/AMDGPU/gfx940_soffset_4318ca.html) [idxen](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-idxen), [offen](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-offen), [offset12](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-buf-offset12), [sc0](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-sc0), [nt](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-nt), [sc1](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-sc1) (2 Instructions) 
* vdst: `Size: 4 dwords:        v, a`
* vaddr: `Size: 0, 1 or 2 dwords. Size is controlled by modifiers :     offen, idxen, idxen, offen, off, v, off`
* srsrc: `Size: 4 dwords:       s, ttmp`
* soffset: `Size: 1 dword:      s, flat_scratch, xnack_mask, vcc, ttmp, m0, exec, vccz, execz, scc, constant`
```
buffer_load_dwordx4     vdst:a32035, vaddr:b73dc0, srsrc, soffset:4318ca idxen offen offset12 sc0 nt sc1
buffer_load_format_xyzw vdst:a32035, vaddr:b73dc0, srsrc, soffset:4318ca idxen offen offset12 sc0 nt sc1
```

## vdst:[d0c0cb](https://llvm.org/docs/AMDGPU/gfx940_vdst_d0c0cb.html), vaddr:[b73dc0](https://llvm.org/docs/AMDGPU/gfx940_vaddr_b73dc0.html), srsrc:[None](https://llvm.org/docs/AMDGPU/gfx940_srsrc.html), soffset:[4318ca](https://llvm.org/docs/AMDGPU/gfx940_soffset_4318ca.html) [idxen](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-idxen), [offen](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-offen), [offset12](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-buf-offset12), [sc0](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-sc0), [nt](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-nt), [sc1](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-sc1) (9 Instructions) 
* vdst: `Size: 1 dword: v, a`
* vaddr: `Size: 0, 1 or 2 dwords. Size is controlled by modifiers :     offen, idxen, idxen, offen, off, v, off`
* srsrc: `Size: 4 dwords:       s, ttmp`
* soffset: `Size: 1 dword:      s, flat_scratch, xnack_mask, vcc, ttmp, m0, exec, vccz, execz, scc, constant`
```
buffer_load_format_d16_hi_x     vdst:d0c0cb, vaddr:b73dc0, srsrc, soffset:4318ca idxen offen offset12 sc0 nt sc1
buffer_load_format_d16_x        vdst:d0c0cb, vaddr:b73dc0, srsrc, soffset:4318ca idxen offen offset12 sc0 nt sc1
buffer_load_format_d16_xy       vdst:d0c0cb, vaddr:b73dc0, srsrc, soffset:4318ca idxen offen offset12 sc0 nt sc1
buffer_load_sbyte_d16   vdst:d0c0cb, vaddr:b73dc0, srsrc, soffset:4318ca idxen offen offset12 sc0 nt sc1
buffer_load_sbyte_d16_hi        vdst:d0c0cb, vaddr:b73dc0, srsrc, soffset:4318ca idxen offen offset12 sc0 nt sc1
buffer_load_short_d16   vdst:d0c0cb, vaddr:b73dc0, srsrc, soffset:4318ca idxen offen offset12 sc0 nt sc1
buffer_load_short_d16_hi        vdst:d0c0cb, vaddr:b73dc0, srsrc, soffset:4318ca idxen offen offset12 sc0 nt sc1
buffer_load_ubyte_d16   vdst:d0c0cb, vaddr:b73dc0, srsrc, soffset:4318ca idxen offen offset12 sc0 nt sc1
buffer_load_ubyte_d16_hi        vdst:d0c0cb, vaddr:b73dc0, srsrc, soffset:4318ca idxen offen offset12 sc0 nt sc1
```

## vdata:[be4895](https://llvm.org/docs/AMDGPU/gfx940_vdata_be4895.html), vaddr:[b73dc0](https://llvm.org/docs/AMDGPU/gfx940_vaddr_b73dc0.html), srsrc:[None](https://llvm.org/docs/AMDGPU/gfx940_srsrc.html), soffset:[4318ca](https://llvm.org/docs/AMDGPU/gfx940_soffset_4318ca.html) [idxen](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-idxen), [offen](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-offen), [offset12](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-buf-offset12), [sc0](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-sc0), [nt](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-nt), [sc1](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-sc1) (9 Instructions)
* vdata: `Size: 1 dword:        v, a`
* vaddr: `Size: 0, 1 or 2 dwords. Size is controlled by modifiers :     offen, idxen, idxen, offen, off, v, off`
* srsrc: `Size: 4 dwords:       s, ttmp`
* soffset: `Size: 1 dword:      s, flat_scratch, xnack_mask, vcc, ttmp, m0, exec, vccz, execz, scc, constant`
```
buffer_store_byte       vdata:be4895, vaddr:b73dc0, srsrc, soffset:4318ca idxen offen offset12 sc0 nt sc1
buffer_store_byte_d16_hi        vdata:be4895, vaddr:b73dc0, srsrc, soffset:4318ca idxen offen offset12 sc0 nt sc1
buffer_store_dword      vdata:be4895, vaddr:b73dc0, srsrc, soffset:4318ca idxen offen offset12 sc0 nt sc1
buffer_store_format_d16_hi_x    vdata:be4895, vaddr:b73dc0, srsrc, soffset:4318ca idxen offen offset12 sc0 nt sc1
buffer_store_format_d16_x       vdata:be4895, vaddr:b73dc0, srsrc, soffset:4318ca idxen offen offset12 sc0 nt sc1
buffer_store_format_d16_xy      vdata:be4895, vaddr:b73dc0, srsrc, soffset:4318ca idxen offen offset12 sc0 nt sc1
buffer_store_format_x   vdata:be4895, vaddr:b73dc0, srsrc, soffset:4318ca idxen offen offset12 sc0 nt sc1
buffer_store_short      vdata:be4895, vaddr:b73dc0, srsrc, soffset:4318ca idxen offen offset12 sc0 nt sc1
buffer_store_short_d16_hi       vdata:be4895, vaddr:b73dc0, srsrc, soffset:4318ca idxen offen offset12 sc0 nt sc1
```

## vdata:[9ad749](https://llvm.org/docs/AMDGPU/gfx940_vdata_9ad749.html), vaddr:[b73dc0](https://llvm.org/docs/AMDGPU/gfx940_vaddr_b73dc0.html), srsrc:[None](https://llvm.org/docs/AMDGPU/gfx940_srsrc.html), soffset:[4318ca](https://llvm.org/docs/AMDGPU/gfx940_soffset_4318ca.html) [idxen](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-idxen), [offen](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-offen), [offset12](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-buf-offset12), [sc0](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-sc0), [nt](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-nt), [sc1](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-sc1) (4 Instructions)
* vdata: `Size: 2 dwords:       v, a`
* vaddr: `Size: 0, 1 or 2 dwords. Size is controlled by modifiers :     offen, idxen, idxen, offen, off, v, off`
* srsrc: `Size: 4 dwords:       s, ttmp`
* soffset: `Size: 1 dword:      s, flat_scratch, xnack_mask, vcc, ttmp, m0, exec, vccz, execz, scc, constant`
```
buffer_store_dwordx2    vdata:9ad749, vaddr:b73dc0, srsrc, soffset:4318ca idxen offen offset12 sc0 nt sc1
buffer_store_format_d16_xyz     vdata:9ad749, vaddr:b73dc0, srsrc, soffset:4318ca idxen offen offset12 sc0 nt sc1
buffer_store_format_d16_xyzw    vdata:9ad749, vaddr:b73dc0, srsrc, soffset:4318ca idxen offen offset12 sc0 nt sc1
buffer_store_format_xy  vdata:9ad749, vaddr:b73dc0, srsrc, soffset:4318ca idxen offen offset12 sc0 nt sc1
```

## vdata:[cfb402](https://llvm.org/docs/AMDGPU/gfx940_vdata_cfb402.html), vaddr:[b73dc0](https://llvm.org/docs/AMDGPU/gfx940_vaddr_b73dc0.html), srsrc:[None](https://llvm.org/docs/AMDGPU/gfx940_srsrc.html), soffset:[4318ca](https://llvm.org/docs/AMDGPU/gfx940_soffset_4318ca.html) [idxen](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-idxen), [offen](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-offen), [offset12](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-buf-offset12), [sc0](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-sc0), [nt](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-nt), [sc1](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-sc1) (2 Instructions)
* vdata: `Size: 3 dwords:       v, a`
* vaddr: `Size: 0, 1 or 2 dwords. Size is controlled by modifiers :     offen, idxen, idxen, offen, off, v, off`
* srsrc: `Size: 4 dwords:       s, ttmp`
* soffset: `Size: 1 dword:      s, flat_scratch, xnack_mask, vcc, ttmp, m0, exec, vccz, execz, scc, constant`
```
buffer_store_dwordx3    vdata:cfb402, vaddr:b73dc0, srsrc, soffset:4318ca idxen offen offset12 sc0 nt sc1
buffer_store_format_xyz vdata:cfb402, vaddr:b73dc0, srsrc, soffset:4318ca idxen offen offset12 sc0 nt sc1
```

## vdata:[848ff7](https://llvm.org/docs/AMDGPU/gfx940_vdata_848ff7.html), vaddr:[b73dc0](https://llvm.org/docs/AMDGPU/gfx940_vaddr_b73dc0.html), srsrc:[None](https://llvm.org/docs/AMDGPU/gfx940_srsrc.html), soffset:[4318ca](https://llvm.org/docs/AMDGPU/gfx940_soffset_4318ca.html) [idxen](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-idxen), [offen](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-offen), [offset12](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-buf-offset12), [sc0](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-sc0), [nt](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-nt), [sc1](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-sc1) (2 Instructions)
* vdata: `Size: 4 dwords:       v, a`
* vaddr: `Size: 0, 1 or 2 dwords. Size is controlled by modifiers :     offen, idxen, idxen, offen, off, v, off`
* srsrc: `Size: 4 dwords:       s, ttmp`
* soffset: `Size: 1 dword:      s, flat_scratch, xnack_mask, vcc, ttmp, m0, exec, vccz, execz, scc, constant`
```
buffer_store_dwordx4    vdata:848ff7, vaddr:b73dc0, srsrc, soffset:4318ca idxen offen offset12 sc0 nt sc1
buffer_store_format_xyzw        vdata:848ff7, vaddr:b73dc0, srsrc, soffset:4318ca idxen offen offset12 sc0 nt sc1
```
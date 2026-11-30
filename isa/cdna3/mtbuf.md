<!-- Copyright Advanced Micro Devices, Inc. -->
<!-- SPDX-License-Identifier: MIT -->

# 11 Operand Types:
```
vaddr:b73dc0: Size: 0, 1 or 2 dwords. Size is controlled by modifiers : offen, idxen, idxen, offen, off, v, off
soffset:4318ca: Size: 1 dword:  s, flat_scratch, xnack_mask, vcc, ttmp, m0, exec, vccz, execz, scc, constant
vdst:d0c0cb: Size: 1 dword:     v, a
vdata:be4895: Size: 1 dword:    v, a
vdst:d8236e: Size: 2 dwords:    v, a
vdata:9ad749: Size: 2 dwords:   v, a
vdst:e2898f: Size: 3 dwords:    v, a
vdata:cfb402: Size: 3 dwords:   v, a
srsrc: Size: 4 dwords:  s, ttmp
vdst:a32035: Size: 4 dwords:    v, a
vdata:848ff7: Size: 4 dwords:   v, a
```
# 8 Operand Groups:
## vdst:[d0c0cb](https://llvm.org/docs/AMDGPU/gfx940_vdst_d0c0cb.html), vaddr:[b73dc0](https://llvm.org/docs/AMDGPU/gfx940_vaddr_b73dc0.html), srsrc:[None](https://llvm.org/docs/AMDGPU/gfx940_srsrc.html), soffset:[4318ca](https://llvm.org/docs/AMDGPU/gfx940_soffset_4318ca.html) [fmt](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-fmt), [idxen](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-idxen), [offen](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-offen), [offset12](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-buf-offset12), [sc0](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-sc0), [nt](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-nt), [sc1](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-sc1) (3 Instructions)
* vdst: `Size: 1 dword: v, a`
* vaddr: `Size: 0, 1 or 2 dwords. Size is controlled by modifiers :     offen, idxen, idxen, offen, off, v, off`
* srsrc: `Size: 4 dwords:       s, ttmp`
* soffset: `Size: 1 dword:      s, flat_scratch, xnack_mask, vcc, ttmp, m0, exec, vccz, execz, scc, constant`
```
tbuffer_load_format_d16_x       vdst:d0c0cb, vaddr:b73dc0, srsrc, soffset:4318ca fmt idxen offen offset12 sc0 nt sc1
tbuffer_load_format_d16_xy      vdst:d0c0cb, vaddr:b73dc0, srsrc, soffset:4318ca fmt idxen offen offset12 sc0 nt sc1
tbuffer_load_format_x   vdst:d0c0cb, vaddr:b73dc0, srsrc, soffset:4318ca fmt idxen offen offset12 sc0 nt sc1
```

## vdst:[d8236e](https://llvm.org/docs/AMDGPU/gfx940_vdst_d8236e.html), vaddr:[b73dc0](https://llvm.org/docs/AMDGPU/gfx940_vaddr_b73dc0.html), srsrc:[None](https://llvm.org/docs/AMDGPU/gfx940_srsrc.html), soffset:[4318ca](https://llvm.org/docs/AMDGPU/gfx940_soffset_4318ca.html) [fmt](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-fmt), [idxen](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-idxen), [offen](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-offen), [offset12](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-buf-offset12), [sc0](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-sc0), [nt](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-nt), [sc1](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-sc1) (3 Instructions)
* vdst: `Size: 2 dwords:        v, a`
* vaddr: `Size: 0, 1 or 2 dwords. Size is controlled by modifiers :     offen, idxen, idxen, offen, off, v, off`
* srsrc: `Size: 4 dwords:       s, ttmp`
* soffset: `Size: 1 dword:      s, flat_scratch, xnack_mask, vcc, ttmp, m0, exec, vccz, execz, scc, constant`
```
tbuffer_load_format_d16_xyz     vdst:d8236e, vaddr:b73dc0, srsrc, soffset:4318ca fmt idxen offen offset12 sc0 nt sc1
tbuffer_load_format_d16_xyzw    vdst:d8236e, vaddr:b73dc0, srsrc, soffset:4318ca fmt idxen offen offset12 sc0 nt sc1
tbuffer_load_format_xy  vdst:d8236e, vaddr:b73dc0, srsrc, soffset:4318ca fmt idxen offen offset12 sc0 nt sc1
```

## vdst:[e2898f](https://llvm.org/docs/AMDGPU/gfx940_vdst_e2898f.html), vaddr:[b73dc0](https://llvm.org/docs/AMDGPU/gfx940_vaddr_b73dc0.html), srsrc:[None](https://llvm.org/docs/AMDGPU/gfx940_srsrc.html), soffset:[4318ca](https://llvm.org/docs/AMDGPU/gfx940_soffset_4318ca.html) [fmt](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-fmt), [idxen](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-idxen), [offen](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-offen), [offset12](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-buf-offset12), [sc0](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-sc0), [nt](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-nt), [sc1](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-sc1) (1 Instructions)
* vdst: `Size: 3 dwords:        v, a`
* vaddr: `Size: 0, 1 or 2 dwords. Size is controlled by modifiers :     offen, idxen, idxen, offen, off, v, off`
* srsrc: `Size: 4 dwords:       s, ttmp`
* soffset: `Size: 1 dword:      s, flat_scratch, xnack_mask, vcc, ttmp, m0, exec, vccz, execz, scc, constant`
```
tbuffer_load_format_xyz vdst:e2898f, vaddr:b73dc0, srsrc, soffset:4318ca fmt idxen offen offset12 sc0 nt sc1
```

## vdst:[a32035](https://llvm.org/docs/AMDGPU/gfx940_vdst_a32035.html), vaddr:[b73dc0](https://llvm.org/docs/AMDGPU/gfx940_vaddr_b73dc0.html), srsrc:[None](https://llvm.org/docs/AMDGPU/gfx940_srsrc.html), soffset:[4318ca](https://llvm.org/docs/AMDGPU/gfx940_soffset_4318ca.html) [fmt](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-fmt), [idxen](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-idxen), [offen](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-offen), [offset12](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-buf-offset12), [sc0](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-sc0), [nt](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-nt), [sc1](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-sc1) (1 Instructions)
* vdst: `Size: 4 dwords:        v, a`
* vaddr: `Size: 0, 1 or 2 dwords. Size is controlled by modifiers :     offen, idxen, idxen, offen, off, v, off`
* srsrc: `Size: 4 dwords:       s, ttmp`
* soffset: `Size: 1 dword:      s, flat_scratch, xnack_mask, vcc, ttmp, m0, exec, vccz, execz, scc, constant`
```
tbuffer_load_format_xyzw        vdst:a32035, vaddr:b73dc0, srsrc, soffset:4318ca fmt idxen offen offset12 sc0 nt sc1
```

## vdata:[be4895](https://llvm.org/docs/AMDGPU/gfx940_vdata_be4895.html), vaddr:[b73dc0](https://llvm.org/docs/AMDGPU/gfx940_vaddr_b73dc0.html), srsrc:[None](https://llvm.org/docs/AMDGPU/gfx940_srsrc.html), soffset:[4318ca](https://llvm.org/docs/AMDGPU/gfx940_soffset_4318ca.html) [fmt](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-fmt), [idxen](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-idxen), [offen](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-offen), [offset12](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-buf-offset12), [sc0](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-sc0), [nt](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-nt), [sc1](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-sc1) (3 Instructions)
* vdata: `Size: 1 dword:        v, a`
* vaddr: `Size: 0, 1 or 2 dwords. Size is controlled by modifiers :     offen, idxen, idxen, offen, off, v, off`
* srsrc: `Size: 4 dwords:       s, ttmp`
* soffset: `Size: 1 dword:      s, flat_scratch, xnack_mask, vcc, ttmp, m0, exec, vccz, execz, scc, constant`
```
tbuffer_store_format_d16_x      vdata:be4895, vaddr:b73dc0, srsrc, soffset:4318ca fmt idxen offen offset12 sc0 nt sc1
tbuffer_store_format_d16_xy     vdata:be4895, vaddr:b73dc0, srsrc, soffset:4318ca fmt idxen offen offset12 sc0 nt sc1
tbuffer_store_format_x  vdata:be4895, vaddr:b73dc0, srsrc, soffset:4318ca fmt idxen offen offset12 sc0 nt sc1
```

## vdata:[9ad749](https://llvm.org/docs/AMDGPU/gfx940_vdata_9ad749.html), vaddr:[b73dc0](https://llvm.org/docs/AMDGPU/gfx940_vaddr_b73dc0.html), srsrc:[None](https://llvm.org/docs/AMDGPU/gfx940_srsrc.html), soffset:[4318ca](https://llvm.org/docs/AMDGPU/gfx940_soffset_4318ca.html) [fmt](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-fmt), [idxen](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-idxen), [offen](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-offen), [offset12](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-buf-offset12), [sc0](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-sc0), [nt](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-nt), [sc1](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-sc1) (3 Instructions)
* vdata: `Size: 2 dwords:       v, a`
* vaddr: `Size: 0, 1 or 2 dwords. Size is controlled by modifiers :     offen, idxen, idxen, offen, off, v, off`
* srsrc: `Size: 4 dwords:       s, ttmp`
* soffset: `Size: 1 dword:      s, flat_scratch, xnack_mask, vcc, ttmp, m0, exec, vccz, execz, scc, constant`
```
tbuffer_store_format_d16_xyz    vdata:9ad749, vaddr:b73dc0, srsrc, soffset:4318ca fmt idxen offen offset12 sc0 nt sc1
tbuffer_store_format_d16_xyzw   vdata:9ad749, vaddr:b73dc0, srsrc, soffset:4318ca fmt idxen offen offset12 sc0 nt sc1
tbuffer_store_format_xy vdata:9ad749, vaddr:b73dc0, srsrc, soffset:4318ca fmt idxen offen offset12 sc0 nt sc1
```

## vdata:[cfb402](https://llvm.org/docs/AMDGPU/gfx940_vdata_cfb402.html), vaddr:[b73dc0](https://llvm.org/docs/AMDGPU/gfx940_vaddr_b73dc0.html), srsrc:[None](https://llvm.org/docs/AMDGPU/gfx940_srsrc.html), soffset:[4318ca](https://llvm.org/docs/AMDGPU/gfx940_soffset_4318ca.html) [fmt](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-fmt), [idxen](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-idxen), [offen](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-offen), [offset12](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-buf-offset12), [sc0](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-sc0), [nt](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-nt), [sc1](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-sc1) (1 Instructions)
* vdata: `Size: 3 dwords:       v, a`
* vaddr: `Size: 0, 1 or 2 dwords. Size is controlled by modifiers :     offen, idxen, idxen, offen, off, v, off`
* srsrc: `Size: 4 dwords:       s, ttmp`
* soffset: `Size: 1 dword:      s, flat_scratch, xnack_mask, vcc, ttmp, m0, exec, vccz, execz, scc, constant`
```
tbuffer_store_format_xyz        vdata:cfb402, vaddr:b73dc0, srsrc, soffset:4318ca fmt idxen offen offset12 sc0 nt sc1
```

## vdata:[848ff7](https://llvm.org/docs/AMDGPU/gfx940_vdata_848ff7.html), vaddr:[b73dc0](https://llvm.org/docs/AMDGPU/gfx940_vaddr_b73dc0.html), srsrc:[None](https://llvm.org/docs/AMDGPU/gfx940_srsrc.html), soffset:[4318ca](https://llvm.org/docs/AMDGPU/gfx940_soffset_4318ca.html) [fmt](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-fmt), [idxen](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-idxen), [offen](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-offen), [offset12](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-buf-offset12), [sc0](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-sc0), [nt](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-nt), [sc1](https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-sc1) (1 Instructions)
* vdata: `Size: 4 dwords:       v, a`
* vaddr: `Size: 0, 1 or 2 dwords. Size is controlled by modifiers :     offen, idxen, idxen, offen, off, v, off`
* srsrc: `Size: 4 dwords:       s, ttmp`
* soffset: `Size: 1 dword:      s, flat_scratch, xnack_mask, vcc, ttmp, m0, exec, vccz, execz, scc, constant`
```
tbuffer_store_format_xyzw       vdata:848ff7, vaddr:b73dc0, srsrc, soffset:4318ca fmt idxen offen offset12 sc0 nt sc1
```
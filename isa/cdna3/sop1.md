<!-- Copyright Advanced Micro Devices, Inc. -->
<!-- SPDX-License-Identifier: MIT -->

# 8 Operand Types:
```
ssrc:595c25: Size: 1 dword:     s, flat_scratch, xnack_mask, vcc, ttmp
sdst:94342d: Size: 1 dword:     s, flat_scratch, xnack_mask, vcc, ttmp
sdst:06b266: Size: 1 dword:     s, flat_scratch, xnack_mask, vcc, ttmp, m0, exec
ssrc:c5d631: Size: 1 dword:     s, flat_scratch, xnack_mask, vcc, ttmp, m0, exec, vccz, execz, scc, constant, literal
sdst:718cc4: Size: 2 dwords:    s, flat_scratch, xnack_mask, vcc, ttmp
ssrc:e9f591: Size: 2 dwords:    s, flat_scratch, xnack_mask, vcc, ttmp
sdst:a319e6: Size: 2 dwords:    s, flat_scratch, xnack_mask, vcc, ttmp, exec
ssrc:aee59c: Size: 2 dwords:    s, flat_scratch, xnack_mask, vcc, ttmp, exec, vccz, execz, scc, constant, literal
```
# 13 Operand Groups:
## ssrc:[595c25](https://llvm.org/docs/AMDGPU/gfx940_ssrc_595c25.html) (1 Instructions)
* ssrc: `Size: 1 dword: s, flat_scratch, xnack_mask, vcc, ttmp`
```
s_cbranch_join  ssrc:595c25
```

## sdst:[a319e6](https://llvm.org/docs/AMDGPU/gfx940_sdst_a319e6.html) (1 Instructions)
* sdst: `Size: 2 dwords:        s, flat_scratch, xnack_mask, vcc, ttmp, exec`
```
s_getpc_b64     sdst:a319e6
```

## ssrc:[e9f591](https://llvm.org/docs/AMDGPU/gfx940_ssrc_e9f591.html) (2 Instructions)
* ssrc: `Size: 2 dwords:        s, flat_scratch, xnack_mask, vcc, ttmp`
```
s_rfe_b64       ssrc:e9f591
s_setpc_b64     ssrc:e9f591
```

## ssrc:[c5d631](https://llvm.org/docs/AMDGPU/gfx940_ssrc_c5d631.html) (1 Instructions)
* ssrc: `Size: 1 dword: s, flat_scratch, xnack_mask, vcc, ttmp, m0, exec, vccz, execz, scc, constant, literal`
```
s_set_gpr_idx_idx       ssrc:c5d631
```

## sdst:[06b266](https://llvm.org/docs/AMDGPU/gfx940_sdst_06b266.html), ssrc:[c5d631](https://llvm.org/docs/AMDGPU/gfx940_ssrc_c5d631.html) (17 Instructions)
* sdst: `Size: 1 dword: s, flat_scratch, xnack_mask, vcc, ttmp, m0, exec`
* ssrc: `Size: 1 dword: s, flat_scratch, xnack_mask, vcc, ttmp, m0, exec, vccz, execz, scc, constant, literal`
```
s_abs_i32       sdst:06b266, ssrc:c5d631
s_bcnt0_i32_b32 sdst:06b266, ssrc:c5d631
s_bcnt1_i32_b32 sdst:06b266, ssrc:c5d631
s_bitset0_b32   sdst:06b266, ssrc:c5d631
s_bitset1_b32   sdst:06b266, ssrc:c5d631
s_brev_b32      sdst:06b266, ssrc:c5d631
s_cmov_b32      sdst:06b266, ssrc:c5d631
s_ff0_i32_b32   sdst:06b266, ssrc:c5d631
s_ff1_i32_b32   sdst:06b266, ssrc:c5d631
s_flbit_i32     sdst:06b266, ssrc:c5d631
s_flbit_i32_b32 sdst:06b266, ssrc:c5d631
s_mov_b32       sdst:06b266, ssrc:c5d631
s_not_b32       sdst:06b266, ssrc:c5d631
s_quadmask_b32  sdst:06b266, ssrc:c5d631
s_sext_i32_i16  sdst:06b266, ssrc:c5d631
s_sext_i32_i8   sdst:06b266, ssrc:c5d631
s_wqm_b32       sdst:06b266, ssrc:c5d631
```

## sdst:[718cc4](https://llvm.org/docs/AMDGPU/gfx940_sdst_718cc4.html), ssrc:[aee59c](https://llvm.org/docs/AMDGPU/gfx940_ssrc_aee59c.html) (13 Instructions)
* sdst: `Size: 2 dwords:        s, flat_scratch, xnack_mask, vcc, ttmp`
* ssrc: `Size: 2 dwords:        s, flat_scratch, xnack_mask, vcc, ttmp, exec, vccz, execz, scc, constant, literal`
```
s_and_saveexec_b64      sdst:718cc4, ssrc:aee59c
s_andn1_saveexec_b64    sdst:718cc4, ssrc:aee59c
s_andn1_wrexec_b64      sdst:718cc4, ssrc:aee59c
s_andn2_saveexec_b64    sdst:718cc4, ssrc:aee59c
s_andn2_wrexec_b64      sdst:718cc4, ssrc:aee59c
s_movreld_b64   sdst:718cc4, ssrc:aee59c
s_nand_saveexec_b64     sdst:718cc4, ssrc:aee59c
s_nor_saveexec_b64      sdst:718cc4, ssrc:aee59c
s_or_saveexec_b64       sdst:718cc4, ssrc:aee59c
s_orn1_saveexec_b64     sdst:718cc4, ssrc:aee59c
s_orn2_saveexec_b64     sdst:718cc4, ssrc:aee59c
s_xnor_saveexec_b64     sdst:718cc4, ssrc:aee59c
s_xor_saveexec_b64      sdst:718cc4, ssrc:aee59c
```

## sdst:[06b266](https://llvm.org/docs/AMDGPU/gfx940_sdst_06b266.html), ssrc:[aee59c](https://llvm.org/docs/AMDGPU/gfx940_ssrc_aee59c.html) (6 Instructions)
* sdst: `Size: 1 dword: s, flat_scratch, xnack_mask, vcc, ttmp, m0, exec`
* ssrc: `Size: 2 dwords:        s, flat_scratch, xnack_mask, vcc, ttmp, exec, vccz, execz, scc, constant, literal`
```
s_bcnt0_i32_b64 sdst:06b266, ssrc:aee59c
s_bcnt1_i32_b64 sdst:06b266, ssrc:aee59c
s_ff0_i32_b64   sdst:06b266, ssrc:aee59c
s_ff1_i32_b64   sdst:06b266, ssrc:aee59c
s_flbit_i32_b64 sdst:06b266, ssrc:aee59c
s_flbit_i32_i64 sdst:06b266, ssrc:aee59c
```

## sdst:[a319e6](https://llvm.org/docs/AMDGPU/gfx940_sdst_a319e6.html), ssrc:[c5d631](https://llvm.org/docs/AMDGPU/gfx940_ssrc_c5d631.html) (1 Instructions)
* sdst: `Size: 2 dwords:        s, flat_scratch, xnack_mask, vcc, ttmp, exec`
* ssrc: `Size: 1 dword: s, flat_scratch, xnack_mask, vcc, ttmp, m0, exec, vccz, execz, scc, constant, literal`
```
s_bitreplicate_b64_b32  sdst:a319e6, ssrc:c5d631
```

## sdst:[a319e6](https://llvm.org/docs/AMDGPU/gfx940_sdst_a319e6.html), ssrc:[c5d631:b32](https://llvm.org/docs/AMDGPU/gfx940_ssrc_c5d631.html) (2 Instructions)
* sdst: `Size: 2 dwords:        s, flat_scratch, xnack_mask, vcc, ttmp, exec`
* ssrc: `Size: 1 dword: s, flat_scratch, xnack_mask, vcc, ttmp, m0, exec, vccz, execz, scc, constant, literal`
```
s_bitset0_b64   sdst:a319e6, ssrc:c5d631:b32
s_bitset1_b64   sdst:a319e6, ssrc:c5d631:b32
```

## sdst:[a319e6](https://llvm.org/docs/AMDGPU/gfx940_sdst_a319e6.html), ssrc:[aee59c](https://llvm.org/docs/AMDGPU/gfx940_ssrc_aee59c.html) (6 Instructions)
* sdst: `Size: 2 dwords:        s, flat_scratch, xnack_mask, vcc, ttmp, exec`
* ssrc: `Size: 2 dwords:        s, flat_scratch, xnack_mask, vcc, ttmp, exec, vccz, execz, scc, constant, literal`
```
s_brev_b64      sdst:a319e6, ssrc:aee59c
s_cmov_b64      sdst:a319e6, ssrc:aee59c
s_mov_b64       sdst:a319e6, ssrc:aee59c
s_not_b64       sdst:a319e6, ssrc:aee59c
s_quadmask_b64  sdst:a319e6, ssrc:aee59c
s_wqm_b64       sdst:a319e6, ssrc:aee59c
```

## sdst:[94342d](https://llvm.org/docs/AMDGPU/gfx940_sdst_94342d.html), ssrc:[c5d631](https://llvm.org/docs/AMDGPU/gfx940_ssrc_c5d631.html) (1 Instructions)
* sdst: `Size: 1 dword: s, flat_scratch, xnack_mask, vcc, ttmp`
* ssrc: `Size: 1 dword: s, flat_scratch, xnack_mask, vcc, ttmp, m0, exec, vccz, execz, scc, constant, literal`
```
s_movreld_b32   sdst:94342d, ssrc:c5d631
```

## sdst:[06b266](https://llvm.org/docs/AMDGPU/gfx940_sdst_06b266.html), ssrc:[595c25](https://llvm.org/docs/AMDGPU/gfx940_ssrc_595c25.html) (1 Instructions)
* sdst: `Size: 1 dword: s, flat_scratch, xnack_mask, vcc, ttmp, m0, exec`
* ssrc: `Size: 1 dword: s, flat_scratch, xnack_mask, vcc, ttmp`
```
s_movrels_b32   sdst:06b266, ssrc:595c25
```

## sdst:[a319e6](https://llvm.org/docs/AMDGPU/gfx940_sdst_a319e6.html), ssrc:[e9f591](https://llvm.org/docs/AMDGPU/gfx940_ssrc_e9f591.html) (2 Instructions)
* sdst: `Size: 2 dwords:        s, flat_scratch, xnack_mask, vcc, ttmp, exec`
* ssrc: `Size: 2 dwords:        s, flat_scratch, xnack_mask, vcc, ttmp`
```
s_movrels_b64   sdst:a319e6, ssrc:e9f591
s_swappc_b64    sdst:a319e6, ssrc:e9f591
```
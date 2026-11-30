# Copyright Advanced Micro Devices, Inc.
# SPDX-License-Identifier: MIT

/opt/rocm/llvm/bin/llvm-mc --triple=amdgcn-amd-amdhsa --mcpu=gfx950 --show-encoding cdna4_vop3_opsel.s > cdna4_vop3_opsel_enc.s 2>&1
#/opt/rocm/llvm/bin/llvm-mc --triple=amdgcn-amd-amdhsa --mcpu=gfx950 --show-inst --show-encoding cdna4_vop3_opsel.s > cdna4_vop3_opsel_enc.s

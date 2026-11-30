# Copyright Advanced Micro Devices, Inc.
# SPDX-License-Identifier: MIT

from superasm.gen.cdna3_isa import *
from superasm.gen.cdna3_regs import s, m0, v2, v3, v4

WORK_GROUP_SIZE_X: int = 64
WORK_GROUP_X_BYTE_STRIDE: int = WORK_GROUP_SIZE_X * 4

@kernel(workgroup_size=WORK_GROUP_SIZE_X, dbg_options=DbgOptions.EmitStackComments)
def vector_add_mubuf_add_tid(func: Function):
    kargprt = s[0:1]
    blockID_x = s[2]
    s_A = s[4:7]
    s_B = s[8:11]
    s_C = s[12:15]
    func.ld_srsrc("mubuf_a", s_A, kargprt)
    func.ld_srsrc("mubuf_b", s_B, kargprt)
    func.ld_srsrc("mubuf_c", s_C, kargprt)

    # m0 = bx * 64 threads * 4 bytes per elem
    s_mul_i32(m0, blockID_x, WORK_GROUP_X_BYTE_STRIDE)

    s_waitcnt(lgkmcnt(0))

    # srsrc.NumRecords = floats
    # srsrc.Stride = sizeof(float)
    # ADDR = srsrc.Base + m0 (blockID_x*256) + TID * srsrc.Stride

    buffer_load_dword(v2, OFF, s_A, m0)
    buffer_load_dword(v3, OFF, s_B, m0)

    s_waitcnt(vmcnt(0))

    v_add_f32(v4, v2, v3)
    buffer_store_dword(v4, OFF, s_C, m0)

    s_endpgm()
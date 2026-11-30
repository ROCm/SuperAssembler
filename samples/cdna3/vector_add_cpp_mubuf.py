# Copyright Advanced Micro Devices, Inc.
# SPDX-License-Identifier: MIT

from superasm.gen.cdna3_isa import *

# encoding samples
# https://github.com/llvm/llvm-project/tree/main/llvm/test/MC/AMDGPU
WORK_GROUP_SIZE_X: int = 64

@kernel(workgroup_size=WORK_GROUP_SIZE_X, dbg_options=DbgOptions.Non)
def vector_add_cpp_mubuf(func: Function):
    s = sregs(102)
    v = vregs(256)
    m0: M0 = M0()
    
    WORK_GROUP_X_BYTE_STRIDE: int = WORK_GROUP_SIZE_X * 4 # element sizeof(float)

    offset_a: int = func.arg_srsrc("a")
    offset_b: int = func.arg_srsrc("b")
    offset_c: int = func.arg_srsrc("c")
    
    mubuf_a: SRegs = s[4:7]
    mubuf_b: SRegs = s[8:11]
    mubuf_c: SRegs = s[12:15]

    blockID_x: SReg = s[2] # first sgpr free after kernargs ptr assigned by SPI
    threadID_x: VReg = v[0]

    s_load_dwordx4(mubuf_a, s[0:1], soffset=offset_a)
    s_load_dwordx4(mubuf_b, s[0:1], soffset=offset_b)
    s_load_dwordx4(mubuf_c, s[0:1], soffset=offset_c)
    #s_load_dwordx4(mubuf_b, s[0:1], offset=offset_b) TODO: an immediate offset may be specified using either uimm20 operand or offset20u modifier, but not both.

    blockOffset = m0
    threadOffset = v[1]
    # m0 = bx * 64 threads * 4 bytes per elem
    s_mul_i32(m0, blockID_x, WORK_GROUP_X_BYTE_STRIDE)
    # v1 = m0 (block_offest) + threadID.x * 4 bytes per element
    v_lshl_add_u32(v[1], threadID_x, 2, m0)

    s_waitcnt(lgkmcnt(0)) # wait for s_load_dwordx4

    # buffer_load_dword    vdst, vaddr, srsrc, soffset (idxen offen offset:12 glc slc lds)
    # ADDR = srsrc.Base + baseOffset(sgrp/s_offset) + Ioffset(instr immediate) + Voffset(vgpr/vaddr) + srsrc.Stride * (Vindex + TID)

    # srsrc.NumRecords = floats*sizeof(floats)
    # Out of Range if: (InstOffset + (OffEN ? vgpr_offset : 0)) >= NumRecords :: Used when: AddTID==0 && SWizzleEn==0 && IdxEn==0 
    # ADDR = srsrc.Base + Voffset(v1=threadID_x*4 + blockID_x*256)

    a = v[2]
    b = v[3]
    c = v[4]

    buffer_load_dword(vdst=a, vaddr=threadOffset, srsrc=mubuf_a, offen=1)
    buffer_load_dword(vdst=b, vaddr=threadOffset, srsrc=mubuf_b, offen=1)

    s_waitcnt(vmcnt(0))

    v_add_f32(c, a, b)

    buffer_store_dword(vdata=c, vaddr=threadOffset, srsrc=mubuf_c, soffset=0, offen=1)
    
    s_endpgm()
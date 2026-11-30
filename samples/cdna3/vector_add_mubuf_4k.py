# Copyright Advanced Micro Devices, Inc.
# SPDX-License-Identifier: MIT

from superasm.gen.cdna3_isa import *

WORK_GROUP_SIZE_X: int = 64
WORK_GROUP_X_BYTE_STRIDE: int = WORK_GROUP_SIZE_X * 4 * 16 # 4 * sizeof(fp32x4)

@kernel(workgroup_size=WORK_GROUP_SIZE_X, dbg_options=DbgOptions.EmitStackComments)
def vector_add_mubuf_4k(func: Function):
    s = sregs(102)
    v = vregs(256)
    m0: M0 = M0()
    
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

    blockOffset = m0
    threadOffset = v[1]
    # m0 = bx * wg-size * sizeof(fp32x4) * 4
    s_mul_i32(blockOffset, blockID_x, WORK_GROUP_X_BYTE_STRIDE)
    # v1 =  m0 (blockOffset) + threadID.x * 16 bytes per element
    v_lshl_add_u32(threadOffset, threadID_x, 4, blockOffset)

    s_waitcnt(lgkmcnt(0)) # wait for kernel args / mubuf resources descriptors

    a: VRegs = v[2:17] # 16 NOTE that a and b here are not RegFiles so non-inclusive range end!
    b: VRegs = v[18:33] # 16

    INST_OFFSET_STRIDE: int = WORK_GROUP_SIZE_X * 16 # 64 * 16 = 1024

    for i in range(8): # issue all 8 loads
        vdst: VRegs = a if i % 2 == 0 else b # even a, odd b
        srsrc: SRegs = mubuf_a if i % 2 == 0 else mubuf_b
        start: int = (i // 2) * 4
        ioffset = (i // 2) * INST_OFFSET_STRIDE
        # ADDR = srsrc.Base + Voffset(blockStride + threadID.x * 16) + Ioffset (0, 1k, 2k, 3k)
        buffer_load_dwordx4(vdst=vdst[start:start+4], vaddr=threadOffset, srsrc=srsrc, offen=1, offset12=ioffset)

    s_waitcnt(vmcnt(4)) # wait for first half of loads to complete

    # reuse a as target
    for inst in range(4):
        i: int = inst * 2
        v_pk_add_f32(vdst=a[i:i+2], src0=a[i:i+2], src1=b[i:i+2])

    s_waitcnt(vmcnt(0)) # wait for second half of loads to complete

    for inst in range(4):
        i: int = 8 + inst * 2
        v_pk_add_f32(vdst=a[i:i+2], src0=a[i:i+2], src1=b[i:i+2])

    for inst in range(4):
        start: int = inst * 4
        buffer_store_dwordx4(vdata=a[start:start+4], vaddr=threadOffset, srsrc=mubuf_c, soffset=0, offen=1, offset12=inst*INST_OFFSET_STRIDE)
    
    s_endpgm()
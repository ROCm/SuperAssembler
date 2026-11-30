# Copyright Advanced Micro Devices, Inc.
# SPDX-License-Identifier: MIT

from superasm.gen.cdna3_isa import *
from superasm.kerneldesc import *

WORK_GROUP_SIZE_X: int = 64
@kernel(dbg_options=DbgOptions.Non)
def vector_add_global_load(func: Function):
    s = sregs(102)
    v = vregs(256)
    exec: Exec = Exec()
    vcc: Vcc = Vcc()
    
    offset_a: int = func.add_arg("a", ValueKindV3.GlobalBuffer, size=8, address_space=AddressSpaceV3.Global, is_const=True)
    offset_b: int = func.add_arg("b", ValueKindV3.GlobalBuffer, size=8, address_space=AddressSpaceV3.Global, is_const=True)
    offset_c: int = func.add_arg("c", ValueKindV3.GlobalBuffer, size=8, address_space=AddressSpaceV3.Global, is_const=False)
    offset_N: int = func.add_arg("num", ValueKindV3.ByValue, size=4)

    # SGPR allocation
    ptr_karg    = s[0:1]
    blockID_x   = s[2]
    ptr_A       = s[4:5]
    ptr_B       = s[6:7]
    ptr_C       = s[8:9]
    N           = s[10]
    save_exec   = s[12:13]

    # VGPR
    threadID_x = v[0]
    thread_offset = v[2:3]
    to_lsb = thread_offset[0]
    to_msb = thread_offset[1]

    # TODO 
    addr_a = v[4:5]
    addr_b = v[6:7]
    a = v[10]
    b = v[11]
    addr_c = v[12:13]
    c = v[14]

    def ld_kargs():
        s_load_dwordx2(ptr_A, ptr_karg, offset_a)
        s_load_dwordx2(ptr_B, ptr_karg, offset_b)
        s_load_dwordx2(ptr_C, ptr_karg, offset_c)
        s_load_dword(N, ptr_karg, offset_N)

        s_waitcnt(lgkmcnt(0))

    def preamble():
        ld_kargs()

        # v2 = WORK_GROUP_SIZE_X * blockID_x
        v_mul_u32_u24_e64(to_lsb, to_iconst(WORK_GROUP_SIZE_X), blockID_x)
        # v2 = (WORK_GROUP_SIZE_X * blockID_x) + threadID_x
        v_add_u32(to_lsb, to_lsb, threadID_x) # LSB
        v_mov_b32(to_msb, 0) # MSB

    preamble() 

    # store current exec mask
    s_mov_b64(save_exec, exec)
    v_cmpx_lt_u32_e64(vcc, to_lsb, N) # (enable lanes where v2<N) 
    s_cbranch_execz("exit") # if no lane is active in exec, goto exit

    # v[4:5] = idx * sizeof(float) + ptr_A
    # v[4:5] = (v[2:3] << 2) + ptr_A
    v_lshl_add_u64(v[4:5], v[2:3], 2, ptr_A)
    global_load_dword(v[10], v[4:5], OFF, nt=1)

    v_lshl_add_u64(v[6:7], v[2:3], 2, ptr_B)
    global_load_dword(v[11], v[6:7], OFF, nt=1)

    v_lshl_add_u64(v[12:13], v[2:3], 2, ptr_C)

    # wait for loads to complete
    s_waitcnt(vmcnt(0))

    v_add_f32(v[14], v[10], v[11])
    global_store_dword(v[12:13], v[14], OFF)

    # restore exec mask
    s_mov_b64(exec, save_exec)

    label("exit")
    s_endpgm()
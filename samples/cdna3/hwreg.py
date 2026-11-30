# Copyright Advanced Micro Devices, Inc.
# SPDX-License-Identifier: MIT

from superasm.gen.cdna3_isa import *
from superasm.std.cdna3.lib import STD, lgkmcnt_hwreg
from superasm.std.gpr_allocator import SGprAllocator, VGprAllocator, sgpr_alloc, vgpr_alloc
from typing import NamedTuple, Callable

# encoding samples
# https://github.com/llvm/llvm-project/tree/main/llvm/test/MC/AMDGPU
# https://github.com/llvm/llvm-project/blob/main/llvm/docs/AMDGPU/gfx940_hwreg.rst
# https://github.com/llvm/llvm-project/blob/e0293fc7a55aa880d1bb67d31775bdbe85c672d1/llvm/test/MC/AMDGPU/gfx9_asm_sopk.s#L517

class HwRegTest(NamedTuple):
    name: str
    expected: int

@kernel_ret(dbg_options=DbgOptions.EmitStackComments)
def hwreg_test(func: Function) -> list[HwRegTest]:
    tests: list[HwRegTest] = list()

    offset_result: int = func.arg_ptr64("TestResults")
    offset_rwbuf: int = func.arg_srsrc("InOutMubuf")
    offset_rwptr: int = func.arg_ptr64("InOutMubuf_base")
    offset_ticks: int = func.arg_ptr64("Ticks")

    s: SGprAllocator = sgpr_alloc()
    v: VGprAllocator = vgpr_alloc()

    kargprt: SRegs = s.alloc(2)
    test_result_ptr: SRegs = s.alloc(2)
    rw_mubuf: SRegs = s.alloc(4, align=4)
    rw_prt: SRegs = s.alloc(2) 
    stmp: SRegs = s.alloc(2)
    ticks_ptr: SRegs = s.alloc(2)

    tid = v.alloc()
    vaddr = v.alloc()
    v_lshlrev_b32(vaddr, 2, tid) # vaddr = tid * 4

    s_outbuffer: list[SReg] = list()

    def LGKM(sdst: SReg):
        s_getreg_b32(sdst, lgkmcnt_hwreg())
    def VM(sdst: SReg):
        STD.get_vmcnt(sdst=sdst, stmp32=stmp[0])

    def test(name: str, expected: int, read_reg: Callable[[SReg], Any], dst: SReg | None = None):
        # store result values to intermediate s_outbuffer array
        sdst: SReg = dst or s.alloc()
        read_reg(sdst)
        s_outbuffer.append(sdst)
        tests.append(HwRegTest(name, expected))

    s_load_dwordx2(test_result_ptr, kargprt, soffset=offset_result)
    s_load_dwordx4(rw_mubuf, kargprt, soffset=offset_rwbuf)
    s_load_dwordx2(rw_prt, kargprt, soffset=offset_rwptr)
    s_load_dwordx2(ticks_ptr, kargprt, soffset=offset_ticks)

    s_waitcnt(lgkmcnt(0))

    ticks_begin: SRegs = s.alloc(2)
    ticks_end: SRegs = s.alloc(2)
    ticks_diff: SRegs = s.alloc(2)

    STD.get_memrealtime(ticks_begin)

    # BEGIN VMCNT TESTS:

    ld1 = buffer_load_dwordx4(vdst=v.alloc(4), vaddr=vaddr, srsrc=rw_mubuf, offen=1)
    ld2 = buffer_load_dwordx4(vdst=v.alloc(4), vaddr=vaddr, srsrc=rw_mubuf, offen=1, offset12=64*4*4)
    test("2x_buffer_load_dwordx4", expected=2, read_reg=VM)

    s_waitcnt(vmcnt(1)) # ld1 ready
    test("1x_buffer_load_dwordx4", expected=1, read_reg=VM)

    s_waitcnt(vmcnt(0))

    buffer_store_dword(ld1[0], vaddr=vaddr, srsrc=rw_mubuf, offen=1, offset12=64*4*4)
    test("1x_buffer_store_dword", expected=1, read_reg=VM)

    s_waitcnt(lgkmcnt(0) & vmcnt(0)) # wait for all mem transactions

    # BEGIN LGKMCNT TESTS:

    # "LGKM_CNT is incremented by 1 for every fetch of a single Dword."
    # "LGKM_CNT is decremented by an equal amount when each instruction completes."
    
    dst_4x_s_load_dword: SReg = s.alloc()
    dst_1x_s_load_dwordx2: SReg = s.alloc()
    dst_1x_s_load_dwordx4: SReg = s.alloc()

    # NOTE: s_load latency is low and we might not be able to poll the value of lgkmcnt
    dwordcnt: int = 3 # max 15!
    with s.alloc(dwordcnt) as stmp_ld:
        for i, dst in enumerate(stmp_ld):
            s_load_dword(dst, rw_prt, soffset=i*4)

    test("4x_s_load_dword", expected=dwordcnt, read_reg=LGKM, dst=dst_4x_s_load_dword)

    s_waitcnt(lgkmcnt(0))

    # "LGKM_CNT is incremented by 2 for every fetch of two or more Dwords.""
    with s.alloc(2, align=2) as stmp2:
        s_load_dwordx2(stmp2, rw_prt, soffset=0)
    test("1x_s_load_dwordx2", expected=2, read_reg=LGKM, dst=dst_1x_s_load_dwordx2)

    s_waitcnt(lgkmcnt(0))

    # Test that s_load_dwordx2 AND s_load_dwordx4 both increment by 2 (and any x > 2)
    with s.alloc(4, align=4) as stmp4:
        s_load_dwordx4(stmp4, rw_prt, soffset=4*4)
    test("1x_s_load_dwordx4", expected=2, read_reg=LGKM, dst=dst_1x_s_load_dwordx4)

    #### STORE RESULTS OF TESTS:

    for i, out in enumerate(s_outbuffer):
        s_store_dword(sdata=out, sbase=test_result_ptr, soffset=i*4)

    s_waitcnt(lgkmcnt(0) & vmcnt(0))

    STD.get_memrealtime(ticks_end)
    STD.s_sub_u64(ticks_diff, ticks_end, ticks_begin)
    s_store_dwordx2(sdata=ticks_diff, sbase=ticks_ptr, soffset=0)

    s_waitcnt(lgkmcnt(0))

    STD.scalar_writeback() # write back L0
    s_endpgm()

    return tests

    ## TODO: FLAT sample:
    # Since the data for a FLAT load can come from either LDS or the texture cache, and because these units have
    # different latencies, there is a potential race condition with respect to the VM_CNT and LGKM_CNT counters.
    # Because of this, the only sensible S_WAITCNT value to use after FLAT instructions is zero.
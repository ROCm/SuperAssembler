# Copyright Advanced Micro Devices, Inc.
# SPDX-License-Identifier: MIT

# Data hazards that the hardware does not resolve. Two instructions need a s_nop or independent instruction in between them to wait for the values to settle correctly.
# Every kernel does this:
#   setup. Most kernels write a stale value to the register that the 1st instruction writes
#   1st instruction
#   s_nop(I, wait_states)
#   2nd instruction
#   store the result
# test_a_hazard runs a kernel with 0 wait states. It passes if a value is wrong. Then the hazard is real on this GPU.
# test_b_fixed runs a kernel with the wait states of its @hazard. It fails if a value is wrong.
# test_carry_in_needs_no_wait_states and test_agpr_src_c_needs_no_wait_states run a pair that is no hazard with 0 wait states. They fail if a value is wrong.
# rocjitsu does not model these hazards, so test_a_hazard needs hardware. tests/run_hazards.py runs every kernel with 0, 1, 2, ... wait states.
#
# s_nop N is N + 1 wait states. N has 4 bits in the spec ("Insert 0..15 wait states based on SIMM16[3:0]") and in LLVM (getSNopBits).
# So more than 16 wait states need two s_nop. Only the dgemm_16x16_* kernels need more: 17 to 19.
#
# An s_nop(15) after the 2nd instruction is a safeguard against an unrelated hazard between two other instructions of the kernel.
# The comment next to it names the two instructions and the kernel that tests this hazard.
# In some kernels out_address_per_lane(I) follows the setup. Its instructions are then the wait states between a VALU of the setup and the 1st or 2nd instruction that reads its result.
# The kernels with arch="gfx950" only run on gfx950.

import pytest

pytestmark = pytest.mark.arch("gfx9")

from typing import Any, Callable, NamedTuple
import ctypes
import json
import struct

from superasm.regs import SReg, SRegs, VReg, VRegs, AccRegs
from superasm.gen.cdna3_isa import lgkmcnt, HwReg, HwRegId, Select, DstUnused
from superasm.gen.cdna3_regs import exec, exec_lo, vcc, vcc_lo, vccz, m0
from superasm.std.cdna3.mubuf import mubuf_host, u32_from_bufsrd
from superasm.std.lds_allocator import Lds
from superasm.rtc.hip_utils import hip_check, hip, DeviceArray, get_arch, RUNNING_ON_ROCJITSU

from superasm.experimental.kernel_builder import CDNA3Kernel, CDNA4Kernel
from superasm.experimental.pytest_utils import PyTestCache, PyTestFunction

type Kernel = CDNA3Kernel | CDNA4Kernel # CDNA4Kernel on gfx950, else CDNA3Kernel

class Hazard(NamedTuple):
    kernel: Callable[[Kernel, int], Any] # kernel(I, wait_states)
    wait_states: int # wait states that fix the hazard
    expected: list[int] # the u32 values that every wave stores
    count_from: str # source of wait_states: "spec", "LLVM" (GCNHazardRecognizer.cpp) or "assumed"
    arch: str # the kernel only runs on a GPU arch with this prefix
    rocjitsu: bool # False if rocjitsu stores other values than the hardware

HAZARDS: list[Hazard] = []

def hazard(wait_states: int, expected: list[int], count_from: str = "spec", arch: str = "gfx9", rocjitsu: bool = True) -> Callable[[Callable[[Kernel, int], Any]], Callable[[Kernel, int], Any]]:
    def register(kernel: Callable[[Kernel, int], Any]) -> Callable[[Kernel, int], Any]:
        HAZARDS.append(Hazard(kernel, wait_states, expected, count_from, arch, rocjitsu))
        return kernel
    return register

ARCH: str | None = get_arch()
NUM_WAVES: int = 2 if RUNNING_ON_ROCJITSU else 1024 # one wave per block
RUNS: int = 1 if RUNNING_ON_ROCJITSU else 8 # a hazard does not always show in the first run

STALE: int = 0xBAD0_BAD0
FRESH: int = 0x600D_600D
assert STALE != FRESH

VSKIP: HwReg = HwReg(HwRegId.Mode, 28, 1)

def s_nop(I: Kernel, wait_states: int) -> None:
    """Emits wait_states wait states, 0 or more. One s_nop instruction is at most 16 wait states."""
    while wait_states > 0:
        I.s_nop(min(wait_states, 16) - 1)
        wait_states -= 16

def out_address_per_wave(I: Kernel) -> tuple[SRegs, SReg]:
    """Returns out_ptr and the byte offset of out[wave], for one u32 per wave."""
    out_ptr: SRegs = I.s.alloc(2, align=2)
    out_offset: SReg = I.s.alloc()
    I.function.ld_ptr64("out_ptr", sdst=out_ptr, kargptr=I.kargptr)
    I.s_waitcnt(lgkmcnt(0))
    I.s_lshl_b32(out_offset, I.bid[0], 2)
    return out_ptr, out_offset

def out_address_per_lane(I: Kernel, dwords: int = 1) -> tuple[SRegs, VReg]:
    """Returns out_ptr and the byte offset of out[wave][lane], for 1, 2, 4, 8 or 16 u32 per lane."""
    out_ptr: SRegs = I.s.alloc(2, align=2)
    out_offset: VReg = I.v.alloc()
    I.function.ld_ptr64("out_ptr", sdst=out_ptr, kargptr=I.kargptr)
    I.s_waitcnt(lgkmcnt(0))
    I.v_mov_b32(out_offset, I.bid[0])
    I.v_lshlrev_b32(out_offset, 6, out_offset) # wave * 64
    I.v_add_u32(out_offset, I.tid[0], out_offset) # + lane
    I.v_lshlrev_b32(out_offset, {1: 2, 2: 3, 4: 4, 8: 5, 16: 6}[dwords], out_offset) # * bytes per lane
    return out_ptr, out_offset

def store_wave(I: Kernel, out_ptr: SRegs, out_offset: SReg, sdata: SReg) -> None:
    """out[wave] = sdata"""
    I.s_store_dword(sdata, out_ptr, out_offset)
    I.s_waitcnt(lgkmcnt(0))
    I.std.scalar_writeback()

# ===========================================================================
# SALU, VALU and VMEM hazards
# ===========================================================================

@hazard(wait_states=2, expected=[1])
def setvskip_then_getreg_mode(I: Kernel, wait_states: int) -> None:
    """SET_VSKIP, then S_GETREG MODE. 2 wait states. VSKIP is MODE[28], it is 0 when the kernel starts."""
    out_ptr, out_offset = out_address_per_wave(I)
    result: SReg = I.s.alloc()
    I.s_setvskip(1, 0) # 1st: VSKIP = 1
    s_nop(I, wait_states)
    I.s_getreg_b32(result, VSKIP) # 2nd
    I.s_setvskip(0, 0)
    store_wave(I, out_ptr, out_offset, result)
    I.s_endpgm()

@hazard(wait_states=2, expected=[STALE] * 64)
def setreg_vskip_then_vector_op(I: Kernel, wait_states: int) -> None:
    """S_SETREG MODE.vskip, then any vector op. 2 wait states. The vector op must be skipped."""
    out_ptr, out_offset = out_address_per_lane(I)
    result: VReg = I.v.alloc()
    I.v_mov_b32(result, STALE)
    I.s_setreg_imm32_b32(VSKIP, 1) # 1st: skip all vector instructions
    s_nop(I, wait_states)
    I.v_mov_b32(result, FRESH) # 2nd: the wave skips it, result stays STALE
    I.s_setvskip(0, 0) # VSKIP = 0: the store is a vector instruction too
    I.global_store_dword(out_offset, result, out_ptr)
    I.s_endpgm()

@hazard(wait_states=5, expected=[0] * 64, count_from="assumed")
def valu_writes_vcc_then_valu_reads_vccz(I: Kernel, wait_states: int) -> None:
    """VALU sets VCC or EXEC, then VALU uses EXECZ or VCCZ as a data source. LLVM has no check for it. 5 wait states are assumed."""
    out_ptr, out_offset = out_address_per_lane(I)
    result: VReg = I.v.alloc()
    I.s_mov_b64(vcc, 0) # stale: VCCZ = 1
    I.v_cmp_eq_u32(vcc, I.tid[0], I.tid[0]) # 1st: VCC = all lanes, VCCZ = 0
    s_nop(I, wait_states)
    I.v_mov_b32(result, vccz) # 2nd: result = VCCZ
    I.global_store_dword(out_offset, result, out_ptr)
    I.s_endpgm()

@hazard(wait_states=4, expected=[9], count_from="LLVM")
def valu_writes_sgpr_then_readlane_lane_select(I: Kernel, wait_states: int) -> None:
    """VALU writes SGPR/VCC, then V_{READ,WRITE}LANE uses it as the lane select. 4 wait states, from LLVM."""
    out_ptr, out_offset = out_address_per_wave(I)
    lane_select: SReg = I.s.alloc()
    result: SReg = I.s.alloc()
    nine: VReg = I.v.alloc()
    I.v_mov_b32(nine, 9)
    I.s_mov_b32(lane_select, 5) # stale: lane 5
    I.v_readfirstlane_b32(lane_select, nine) # 1st: VALU writes lane_select = 9
    s_nop(I, wait_states)
    I.v_readlane_b32(result, I.tid[0], lane_select) # 2nd: result = lane id of lane 9
    store_wave(I, out_ptr, out_offset, result)
    I.s_endpgm()

@hazard(wait_states=4, expected=[0x4000_0000] * 64) # 2.0
def valu_writes_vcc_then_div_fmas(I: Kernel, wait_states: int) -> None:
    """VALU writes VCC, then V_DIV_FMAS. 4 wait states. v_div_fmas scales its result in the lanes that are set in VCC."""
    out_ptr, out_offset = out_address_per_lane(I)
    one: VReg = I.v.alloc()
    result: VReg = I.v.alloc()
    I.v_mov_b32(one, 1.0)
    I.s_mov_b64(vcc, -1) # stale: all lanes scale
    I.v_cmp_ne_u32(vcc, I.tid[0], I.tid[0]) # 1st: VCC = 0
    s_nop(I, wait_states)
    I.v_div_fmas_f32(result, one, one, one) # 2nd: result = fma(1, 1, 1) = 2.0 = 0x40000000, not scaled
    I.global_store_dword(out_offset, result, out_ptr)
    I.s_endpgm()

@hazard(wait_states=2, expected=[STALE, STALE + 1, STALE + 2, STALE + 3] * 64)
def wide_store_then_valu_writes_store_data(I: Kernel, wait_states: int) -> None:
    """Store of more than two dwords, then VALU writes the VGPRs that hold the store data. 2 wait states. STALE is the correct value here: the store comes first."""
    out_ptr, out_offset = out_address_per_lane(I, dwords=4)
    data: VRegs = I.v.alloc(4)
    for i in range(4):
        I.v_mov_b32(data[i], STALE + i)
    I.global_store_dwordx4(out_offset, data, out_ptr) # 1st
    s_nop(I, wait_states)
    for i in reversed(range(4)):
        I.v_mov_b32(data[i], FRESH) # 2nd
    I.s_endpgm()

@hazard(wait_states=5, expected=[FRESH] * 64)
def valu_writes_sgpr_then_vmem_reads_it(I: Kernel, wait_states: int) -> None:
    """VALU writes SGPR, then VMEM reads that SGPR. 5 wait states. The SGPR is num_records of the buffer resource of the store. With the stale num_records = 0 the store is out of range and writes nothing."""
    out_ptr, out_offset = out_address_per_lane(I)
    out_bytes: int = NUM_WAVES * 64 * 4
    srd_flags: tuple[int, int, int, int] = u32_from_bufsrd(mubuf_host(base=0, num_records=out_bytes))
    out_srd: SRegs = I.s.alloc(4, align=4)
    num_records: VReg = I.v.alloc()
    data: VReg = I.v.alloc()
    I.s_mov_b32(out_srd[0], out_ptr[0])
    I.s_or_b32(out_srd[1], out_ptr[1], srd_flags[1])
    I.s_mov_b32(out_srd[3], srd_flags[3])
    I.v_mov_b32(num_records, out_bytes)
    I.v_mov_b32(data, FRESH)
    I.s_mov_b32(out_srd[2], 0) # stale: num_records = 0
    I.v_readfirstlane_b32(out_srd[2], num_records) # 1st: VALU writes num_records
    s_nop(I, wait_states)
    I.buffer_store_dword(data, out_offset, out_srd, 0, offen=1) # 2nd: out[wave][lane] = FRESH
    I.s_endpgm()

@hazard(wait_states=2, expected=[lane ^ 1 for lane in range(64)])
def valu_writes_vgpr_then_dpp_reads_it(I: Kernel, wait_states: int) -> None:
    """VALU writes VGPR, then VALU DPP reads that VGPR. 2 wait states."""
    src: VReg = I.v.alloc()
    result: VReg = I.v.alloc()
    I.v_mov_b32(src, STALE)
    out_ptr, out_offset = out_address_per_lane(I)
    I.v_mov_b32(src, I.tid[0]) # 1st: src = lane id
    s_nop(I, wait_states)
    I.v_mov_b32_dpp(result, src, quad_perm=(1, 0, 3, 2), row_mask=0xF, bank_mask=0xF) # 2nd: result = src of the lane next to it
    I.global_store_dword(out_offset, result, out_ptr)
    I.s_endpgm()

@hazard(wait_states=5, expected=[STALE] * 64, rocjitsu=False)
def valu_writes_exec_then_dpp(I: Kernel, wait_states: int) -> None:
    """VALU writes EXEC, then VALU DPP op. 5 wait states. ALU does not forward EXEC to DPP. A DPP op only writes a lane if the lane and its source lane are in EXEC. rocjitsu also reads lanes that are not in EXEC."""
    out_ptr, out_offset = out_address_per_lane(I)
    odd: VReg = I.v.alloc()
    result: VReg = I.v.alloc()
    I.v_and_b32(odd, 1, I.tid[0])
    I.v_mov_b32(result, STALE)
    I.v_cmpx_eq_u32(vcc, 0, odd) # 1st: EXEC = the even lanes
    s_nop(I, wait_states)
    I.v_mov_b32_dpp(result, I.tid[0], quad_perm=(1, 0, 3, 2), row_mask=0xF, bank_mask=0xF) # 2nd: writes no lane. The source of an even lane is the odd lane next to it
    I.s_mov_b64(exec, -1)
    I.global_store_dword(out_offset, result, out_ptr)
    I.s_endpgm()

@hazard(wait_states=1, expected=[0x0000_FFFF] * 64)
def vcc_by_name_then_vcc_by_sgpr_number(I: Kernel, wait_states: int) -> None:
    """Mixed use of VCC, alias vs SGPR#: VALU writes VCC, then VALU reads VCC as a constant. 1 wait state. The dependency check does not see that both are the same register."""
    out_ptr, out_offset = out_address_per_lane(I)
    result: VReg = I.v.alloc()
    I.s_mov_b64(vcc, 0) # stale
    I.v_cmp_gt_u32(vcc, 16, I.tid[0]) # 1st: VCC is the implied destination of v_cmp. VCC = lanes 0..15
    s_nop(I, wait_states)
    I.v_mov_b32(result, vcc_lo) # 2nd: reads VCC by its SGPR number, as a source operand
    I.global_store_dword(out_offset, result, out_ptr)
    I.s_endpgm()

@hazard(wait_states=1, expected=list(range(64)), count_from="LLVM")
def salu_writes_m0_then_lds_addtid(I: Kernel, wait_states: int) -> None:
    """SALU writes M0, then LDS "add-TID" instruction. 1 wait state, from LLVM."""
    out_ptr, out_offset = out_address_per_lane(I)
    lds: Lds = I.lds.alloc(element_size=4, elements=128)
    lds_offset: VReg = I.v.alloc()
    lane_plus_64: VReg = I.v.alloc()
    result: VReg = I.v.alloc()
    I.v_lshlrev_b32(lds_offset, 2, I.tid[0])
    I.v_add_u32(lane_plus_64, 64, I.tid[0])
    I.ds_write_b32(lds_offset, I.tid[0], lds[0]) # lds[lane] = lane
    I.ds_write_b32(lds_offset, lane_plus_64, lds[64]) # lds[64 + lane] = 64 + lane
    I.s_waitcnt(lgkmcnt(0))
    I.s_mov_b32(m0, lds[64]) # stale
    I.s_mov_b32(m0, lds[0]) # 1st
    s_nop(I, wait_states)
    I.ds_read_addtid_b32(result, 0) # 2nd: result = LDS[M0 + lane * 4]
    I.s_waitcnt(lgkmcnt(0))
    I.global_store_dword(out_offset, result, out_ptr)
    I.s_endpgm()

@hazard(wait_states=1, expected=[FRESH])
def salu_writes_m0_then_movrel(I: Kernel, wait_states: int) -> None:
    """SALU writes M0, then S_MOVEREL. 1 wait state."""
    out_ptr, out_offset = out_address_per_wave(I)
    src: SRegs = I.s.alloc(2)
    result: SReg = I.s.alloc()
    I.s_mov_b32(src[0], FRESH)
    I.s_mov_b32(src[1], STALE)
    I.s_mov_b32(m0, 1) # stale: M0 = 1 selects src[1]
    I.s_mov_b32(m0, 0) # 1st
    s_nop(I, wait_states)
    I.s_movrels_b32(result, src[0]) # 2nd: result = SGPR[src[0] + M0]
    store_wave(I, out_ptr, out_offset, result)
    I.s_endpgm()

@hazard(wait_states=2, expected=[0x0000_FFFF] * 16 + [STALE] * 48)
def cmpx_then_valu_reads_exec(I: Kernel, wait_states: int) -> None:
    """v_cmpx, then VALU reads EXEC as a constant. 2 wait states."""
    out_ptr, out_offset = out_address_per_lane(I)
    result: VReg = I.v.alloc()
    I.v_mov_b32(result, STALE)
    I.v_cmpx_gt_u32(vcc, 16, I.tid[0]) # 1st: EXEC = lanes 0..15
    s_nop(I, wait_states)
    I.v_mov_b32(result, exec_lo) # 2nd: the lanes 0..15 get exec_lo = 0x0000ffff
    I.s_mov_b64(exec, -1)
    I.global_store_dword(out_offset, result, out_ptr)
    I.s_endpgm()

@hazard(wait_states=4, expected=[32], count_from="LLVM")
def cmpx_then_readfirstlane(I: Kernel, wait_states: int) -> None:
    """v_cmpx, then v_readlane, v_readfirstlane or v_writelane. 4 wait states, from LLVM."""
    out_ptr, out_offset = out_address_per_wave(I)
    result: SReg = I.s.alloc()
    I.v_cmpx_le_u32(vcc, 32, I.tid[0]) # 1st: EXEC = lanes 32..63
    s_nop(I, wait_states)
    I.v_readfirstlane_b32(result, I.tid[0]) # 2nd: result = lane id of the first lane in EXEC
    I.s_mov_b64(exec, -1)
    store_wave(I, out_ptr, out_offset, result)
    I.s_endpgm()

@hazard(wait_states=1, expected=[9])
def valu_writes_vgpr_then_readlane_reads_it(I: Kernel, wait_states: int) -> None:
    """VALU writes VGPRn, then v_readlane vsrc0 reads VGPRn. 1 wait state."""
    out_ptr, out_offset = out_address_per_wave(I)
    result: SReg = I.s.alloc()
    src: VReg = I.v.alloc()
    I.v_mov_b32(src, STALE)
    I.v_mov_b32(src, I.tid[0]) # 1st: src = lane id
    s_nop(I, wait_states)
    I.v_readlane_b32(result, src, 9) # 2nd: result = src of lane 9
    store_wave(I, out_ptr, out_offset, result)
    I.s_endpgm()

@hazard(wait_states=1, expected=[0x1234_0000] * 64)
def sdwa_dst_sel_then_valu_reads_result(I: Kernel, wait_states: int) -> None:
    """VALU op with OPSEL or SDWA that changes the bit position of the result, then VALU op consumes the result. 1 wait state."""
    out_ptr, out_offset = out_address_per_lane(I)
    src: VReg = I.v.alloc()
    shifted: VReg = I.v.alloc()
    result: VReg = I.v.alloc()
    I.v_mov_b32(src, 0x1234)
    I.v_mov_b32(shifted, STALE)
    I.v_mov_b32_sdwa(shifted, src, dst_sel=Select.WORD_1, dst_unused=DstUnused.UNUSED_PAD, src0_sel=Select.WORD_0) # 1st: shifted[31:16] = src[15:0]
    s_nop(I, wait_states)
    I.v_mov_b32(result, shifted) # 2nd
    I.global_store_dword(out_offset, result, out_ptr)
    I.s_endpgm()

@hazard(wait_states=1, expected=[0x3E80_0000] * 64, count_from="LLVM") # 0.25
def trans_op_then_valu_reads_result(I: Kernel, wait_states: int) -> None:
    """VALU Trans op, then non-trans VALU op consumes the result. 1 wait state, from LLVM."""
    out_ptr, out_offset = out_address_per_lane(I)
    four: VReg = I.v.alloc()
    rcp: VReg = I.v.alloc()
    result: VReg = I.v.alloc()
    I.v_mov_b32(four, 4.0)
    I.v_mov_b32(rcp, STALE)
    I.v_rcp_f32(rcp, four) # 1st: rcp = 0.25 = 0x3e800000
    s_nop(I, wait_states)
    I.v_mov_b32(result, rcp) # 2nd
    I.global_store_dword(out_offset, result, out_ptr)
    I.s_endpgm()

# v_permlane32_swap_b32 a, b swaps the lanes 0..31 of b with the lanes 32..63 of a. Before the swap a = lane id and b = 100 + lane id.
# A lane stores its a and its b next to each other.
PERMLANE_A: list[int] = [lane if lane < 32 else 100 + lane - 32 for lane in range(64)]
PERMLANE_B: list[int] = [32 + lane if lane < 32 else 100 + lane for lane in range(64)]
PERMLANE_AB: list[int] = [ab[lane] for lane in range(64) for ab in (PERMLANE_A, PERMLANE_B)]
# gfx950 swaps nothing with EXEC = lanes 0..15
PERMLANE_AB_EXEC: list[int] = [value for lane in range(64) for value in (lane, 100 + lane)]

@hazard(wait_states=4, expected=PERMLANE_AB_EXEC, arch="gfx950", rocjitsu=False)
def cmpx_then_permlane(I: Kernel, wait_states: int) -> None:
    """CDNA4: V_CMPX (writes exec), then V_PERMLANE*. 4 wait states. The pseudocode of v_permlane32_swap in the spec has no EXEC. On gfx950 a and b do not change with EXEC = lanes 0..15. rocjitsu swaps b[0..15]."""
    assert isinstance(I, CDNA4Kernel)
    a: VReg = I.v.alloc()
    b: VReg = I.v.alloc()
    I.v_mov_b32(a, I.tid[0])
    I.v_add_u32(b, 100, I.tid[0])
    out_ptr, out_offset = out_address_per_lane(I, dwords=2)
    I.v_cmpx_gt_u32(vcc, 16, I.tid[0]) # 1st: EXEC = lanes 0..15
    s_nop(I, wait_states)
    I.v_permlane32_swap_b32(a, b) # 2nd: swaps nothing
    I.s_mov_b64(exec, -1)
    I.global_store_dword(out_offset, a, out_ptr)
    I.global_store_dword(out_offset, b, out_ptr, 4)
    I.s_endpgm()

@hazard(wait_states=2, expected=PERMLANE_AB, arch="gfx950")
def valu_writes_vgpr_then_permlane_reads_it(I: Kernel, wait_states: int) -> None:
    """CDNA4: VALU writes vdst, then V_PERMLANE* reads vdst. 2 wait states."""
    assert isinstance(I, CDNA4Kernel)
    a: VReg = I.v.alloc()
    b: VReg = I.v.alloc()
    I.v_mov_b32(a, I.tid[0])
    I.v_mov_b32(b, STALE)
    out_ptr, out_offset = out_address_per_lane(I, dwords=2)
    I.v_add_u32(b, 100, I.tid[0]) # 1st
    s_nop(I, wait_states)
    I.v_permlane32_swap_b32(a, b) # 2nd
    I.global_store_dword(out_offset, a, out_ptr)
    I.global_store_dword(out_offset, b, out_ptr, 4)
    I.s_endpgm()

# ===========================================================================
# Dot product (DLop) and MFMA hazards
# ===========================================================================
# In most kernels the 1st instruction is a dot product (DLop) or an MFMA. The wait states after an MFMA depend on its kind and its number of passes:
#   XDL, v_mfma_f32_16x16x16_f16, 4 passes: D = C + 16 * a * b
#   XDL, v_mfma_f32_4x4x4_16b_f16, 2 passes: D = C + 4 * a * b
#   XDL, v_mfma_f32_32x32x8_f16, 8 passes, D is 16 registers: D = C + 8 * a * b
#   SGEMM, v_mfma_f32_4x4x1_16b_f32, 2 passes: D = C + a * b
#   SGEMM, v_mfma_f32_16x16x4_f32, 8 passes, D is 4 registers: D = C + 4 * a * b
#   SGEMM, v_mfma_f32_16x16x1_4b_f32, 8 passes, D is 16 registers: D = C + a * b
#   DGEMM, v_mfma_f64_4x4x4_4b_f64, 4 passes: D = C + 4 * a * b
#   DGEMM, v_mfma_f64_16x16x4_f64, 8 passes, on gfx950 16 passes: D = C + 4 * a * b
# In these kernels all elements of a matrix have the same value. So every element of D is the value above.
# A f64 matrix has the low dwords in the even registers and the high dwords in the odd registers. Every low dword here is 0.
# If the 2nd instruction is an MFMA, an s_nop(15) follows it before the store. The MFMA already read its sources, so the s_nop(15) does not change its result.
# A kernel stores every register that can get a wrong value, not only one.
# If the 2nd instruction reads the result of an MFMA and is
#   a VALU: one VALU reads each register of the result, the last register first
#   an MFMA that reads the result as SrcA or SrcB: SrcA and SrcB are the last and the first register
# For an XDL with 4 or 8 passes LLVM has one wait state more for gfx950 than for gfx942.
GFX950: bool = ARCH == "gfx950"
F16_ONES: int = 0x3C00_3C00 # two f16 1.0

def f32(value: float) -> int:
    """The bits of a f32."""
    return struct.unpack("<I", struct.pack("<f", value))[0]

def f64_hi(value: float) -> int:
    """The high dword of a f64."""
    return struct.unpack("<Q", struct.pack("<d", value))[0] >> 32

@hazard(wait_states=2, expected=[f32(4.0)] * 4 * 64)
def valu_writes_vgpr_then_mfma_reads_it(I: Kernel, wait_states: int) -> None:
    """Non-DLop VALU writes VGPR, then V_MFMA* reads it. 2 wait states."""
    a: VReg = I.v.alloc()
    d: VRegs = I.v.alloc(4, align=4)
    I.v_mov_b32(a, 0) # stale
    out_ptr, out_offset = out_address_per_lane(I, dwords=4)
    I.v_mov_b32(a, 1.0) # 1st
    s_nop(I, wait_states)
    I.v_mfma_f32_16x16x4_f32(d, a, a, 0) # 2nd: d = 4 * a * a = 4.0
    I.s_nop(15) # unrelated hazard: SGEMM writes d, then the store reads d. Tested by sgemm_then_vmem_reads_result
    I.global_store_dwordx4(out_offset, d, out_ptr)
    I.s_endpgm()

@hazard(wait_states=3, expected=[4] * 64)
def dot_then_same_dot_reads_src_ab(I: Kernel, wait_states: int) -> None:
    """DLop writes VGPR, then the same DLop reads it as SrcA or SrcB. 3 wait states. v_dot4_u32_u8 d, a, b, c is d = c + the sum of the 4 byte products of a and b."""
    out_ptr, out_offset = out_address_per_lane(I)
    ones: VReg = I.v.alloc() # 4 bytes of 1
    dot: VReg = I.v.alloc()
    result: VReg = I.v.alloc()
    I.v_mov_b32(ones, 0x0101_0101)
    I.v_mov_b32(dot, 0x0202_0202) # stale
    I.v_dot4_u32_u8(dot, ones, ones, 0) # 1st: dot = 4
    s_nop(I, wait_states)
    I.v_dot4_u32_u8(result, dot, ones, 0) # 2nd: result = 4 * 1 + 0 + 0 + 0 = 4. With the stale dot it is 8
    I.global_store_dword(out_offset, result, out_ptr)
    I.s_endpgm()

@hazard(wait_states=3, expected=[4] * 64)
def dot_then_valu_reads_result(I: Kernel, wait_states: int) -> None:
    """DLop writes VGPR, then any other opcode reads it. 3 wait states. Here a VALU reads it."""
    out_ptr, out_offset = out_address_per_lane(I)
    ones: VReg = I.v.alloc() # 4 bytes of 1
    dot: VReg = I.v.alloc()
    result: VReg = I.v.alloc()
    I.v_mov_b32(ones, 0x0101_0101)
    I.v_mov_b32(dot, STALE)
    I.v_dot4_u32_u8(dot, ones, ones, 0) # 1st: dot = 4
    s_nop(I, wait_states)
    I.v_mov_b32(result, dot) # 2nd
    I.global_store_dword(out_offset, result, out_ptr)
    I.s_endpgm()

@hazard(wait_states=8 if GFX950 else 7, expected=[f32(16.0)] * 4 * 64, count_from="LLVM" if GFX950 else "spec")
def xdl_then_valu_reads_result(I: Kernel, wait_states: int) -> None:
    """XDL writes VGPR, then VALU reads it. passes + 3 wait states, on gfx950 passes + 4."""
    out_ptr, out_offset = out_address_per_lane(I, dwords=4)
    ones: VRegs = I.v.alloc(2, align=2)
    d: VRegs = I.v.alloc(4, align=4)
    result: VRegs = I.v.alloc(4)
    I.std.init_regs(ones, F16_ONES)
    I.std.init_regs(d, STALE)
    I.v_mfma_f32_16x16x16_f16(d, ones, ones, 0) # 1st: 4 passes, d = 16.0
    s_nop(I, wait_states)
    for i in reversed(range(4)):
        I.v_mov_b32(result[i], d[i]) # 2nd: the last register first
    I.global_store_dwordx4(out_offset, result, out_ptr)
    I.s_endpgm()

@hazard(wait_states=8 if GFX950 else 7, expected=[f32(16.0)] * 4 * 64, count_from="LLVM")
def xdl_then_accvgpr_read_reads_result(I: Kernel, wait_states: int) -> None:
    """XDL writes AccVGPR, then v_accvgpr_read_b32 reads it. LLVM has passes + 3 wait states, on gfx950 passes + 4. The spec has passes + 3 for a VGPR and does not name the AccVGPR."""
    out_ptr, out_offset = out_address_per_lane(I, dwords=4)
    ones: VRegs = I.v.alloc(2, align=2)
    d: AccRegs = I.a.alloc(4, align=4)
    result: VRegs = I.v.alloc(4)
    I.std.init_regs(ones, 0x3F80_3F80) # two bf16 1.0
    I.std.init_regs(result, STALE)
    for i in range(4):
        I.v_accvgpr_write_b32(d[i], result[i]) # stale
    I.v_mfma_f32_16x16x16_bf16(d, ones, ones, 0) # 1st: 4 passes, d = 16.0
    s_nop(I, wait_states)
    for i in reversed(range(4)):
        I.v_accvgpr_read_b32(result[i], d[i]) # 2nd: the last register first
    I.global_store_dwordx4(out_offset, result, out_ptr)
    I.s_endpgm()

@hazard(wait_states=8 if GFX950 else 7, expected=[f32(16.0)] * 4 * 64, count_from="LLVM" if GFX950 else "spec")
def xdl_then_vmem_reads_result(I: Kernel, wait_states: int) -> None:
    """XDL writes VGPR, then VM, LDS or FLAT reads it. passes + 3 wait states, on gfx950 passes + 4."""
    out_ptr, out_offset = out_address_per_lane(I, dwords=4)
    ones: VRegs = I.v.alloc(2, align=2)
    d: VRegs = I.v.alloc(4, align=4)
    I.std.init_regs(ones, F16_ONES)
    I.std.init_regs(d, STALE)
    I.v_mfma_f32_16x16x16_f16(d, ones, ones, 0) # 1st: 4 passes, d = 16.0
    s_nop(I, wait_states)
    I.global_store_dwordx4(out_offset, d, out_ptr) # 2nd
    I.s_endpgm()

@hazard(wait_states=12 if GFX950 else 11, expected=[f32(8.0)] * 16 * 64, count_from="LLVM" if GFX950 else "spec")
def xdl_8_passes_then_vmem_reads_result(I: Kernel, wait_states: int) -> None:
    """XDL with 8 passes writes VGPR, then VM, LDS or FLAT reads it. passes + 3 wait states, on gfx950 passes + 4."""
    out_ptr, out_offset = out_address_per_lane(I, dwords=16)
    ones: VRegs = I.v.alloc(2, align=2)
    d: VRegs = I.v.alloc(16, align=16)
    I.std.init_regs(ones, F16_ONES)
    I.std.init_regs(d, STALE)
    I.v_mfma_f32_32x32x8_f16(d, ones, ones, 0) # 1st: 8 passes, d = 8.0
    s_nop(I, wait_states)
    for i in reversed(range(0, 16, 4)):
        I.global_store_dwordx4(out_offset, d[i : i + 4], out_ptr, i * 4) # 2nd: the last 4 registers first
    I.s_endpgm()

@hazard(wait_states=8 if GFX950 else 7, expected=[FRESH] * 4 * 64, count_from="LLVM" if GFX950 else "spec")
def xdl_then_valu_writes_result(I: Kernel, wait_states: int) -> None:
    """XDL writes VGPR, then VALU writes it (WAW). passes + 3 wait states, on gfx950 passes + 4. The second write must win."""
    out_ptr, out_offset = out_address_per_lane(I, dwords=4)
    ones: VRegs = I.v.alloc(2, align=2)
    d: VRegs = I.v.alloc(4, align=4)
    I.std.init_regs(ones, F16_ONES)
    I.std.init_regs(d, STALE)
    I.v_mfma_f32_16x16x16_f16(d, ones, ones, 0) # 1st: 4 passes, d = 16.0
    s_nop(I, wait_states)
    for i in reversed(range(4)):
        I.v_mov_b32(d[i], FRESH) # 2nd: the last register first
    I.s_nop(15) # unrelated hazard: XDL writes d, then the store reads d. Tested by xdl_then_vmem_reads_result
    I.global_store_dwordx4(out_offset, d, out_ptr)
    I.s_endpgm()

@hazard(wait_states=8 if GFX950 else 7, expected=[f32(256.0)] * 4 * 64, count_from="LLVM" if GFX950 else "spec")
def xdl_then_mfma_reads_src_ab(I: Kernel, wait_states: int) -> None:
    """XDL writes VGPR, then V_MFMA reads it as SrcA or SrcB. passes + 3 wait states, on gfx950 passes + 4."""
    ones: VRegs = I.v.alloc(2, align=2)
    d1: VRegs = I.v.alloc(4, align=4)
    d2: VRegs = I.v.alloc(4, align=4)
    I.std.init_regs(ones, F16_ONES)
    I.std.init_regs(d1, 0) # stale
    out_ptr, out_offset = out_address_per_lane(I, dwords=4)
    I.v_mfma_f32_16x16x16_f16(d1, ones, ones, 0) # 1st: 4 passes, d1 = 16.0
    s_nop(I, wait_states)
    I.v_mfma_f32_4x4x1_16b_f32(d2, d1[3], d1[0], 0) # 2nd: SrcA and SrcB are the last and the first register of d1. d2 = 16.0 * 16.0
    I.s_nop(15) # unrelated hazard: SGEMM writes d2, then the store reads d2. Tested by sgemm_then_vmem_reads_result
    I.global_store_dwordx4(out_offset, d2, out_ptr)
    I.s_endpgm()

@hazard(wait_states=6 if GFX950 else 5, expected=[f32(32.0), f32(32.0), f32(16.0), f32(16.0)] * 64, count_from="LLVM" if GFX950 else "spec")
def xdl_then_xdl_reads_src_c_overlapped(I: Kernel, wait_states: int) -> None:
    """XDL writes VGPR, then XDL reads it as SrcC that overlaps but is not exactly the same. passes + 1 wait states, on gfx950 passes + 2."""
    ones: VRegs = I.v.alloc(2, align=2)
    c: VRegs = I.v.alloc(6, align=4) # the 1st MFMA writes c[0..3], the 2nd reads c[2..5] as in the LLVM test
    d: VRegs = I.v.alloc(4, align=4)
    I.std.init_regs(ones, F16_ONES)
    I.std.init_regs(c, 0) # stale
    out_ptr, out_offset = out_address_per_lane(I, dwords=4)
    I.v_mfma_f32_16x16x16_f16(c[0:4], ones, ones, 0) # 1st: 4 passes, c[0..3] = 16.0
    s_nop(I, wait_states)
    I.v_mfma_f32_16x16x16_f16(d, ones, ones, c[2:6]) # 2nd: SrcC = c[2..5] = 16.0, 16.0, 0.0, 0.0. d = SrcC + 16.0
    I.s_nop(15) # unrelated hazard: XDL writes d, then the store reads d. Tested by xdl_then_vmem_reads_result
    I.global_store_dwordx4(out_offset, d, out_ptr)
    I.s_endpgm()

@hazard(wait_states=2, expected=[f32(8.0)] * 4 * 64)
def xdl_2_passes_then_same_xdl_reads_src_c(I: Kernel, wait_states: int) -> None:
    """XDL with 2 passes writes VGPR, then the same XDL reads exactly the same VGPRs as SrcC. 2 wait states. More than 2 passes need no wait states."""
    ones: VRegs = I.v.alloc(2, align=2)
    d: VRegs = I.v.alloc(4, align=4)
    I.std.init_regs(ones, F16_ONES)
    I.std.init_regs(d, 0) # stale
    out_ptr, out_offset = out_address_per_lane(I, dwords=4)
    I.v_mfma_f32_4x4x4_16b_f16(d, ones, ones, d) # 1st: 2 passes, d = 0.0 + 4.0
    s_nop(I, wait_states)
    I.v_mfma_f32_4x4x4_16b_f16(d, ones, ones, d) # 2nd: d = 4.0 + 4.0
    I.s_nop(15) # unrelated hazard: XDL writes d, then the store reads d. Tested by xdl_then_vmem_reads_result
    I.global_store_dwordx4(out_offset, d, out_ptr)
    I.s_endpgm()

@hazard(wait_states=10, expected=[f32(1.0)] * 16 * 64)
def sgemm_then_valu_reads_result(I: Kernel, wait_states: int) -> None:
    """SGEMM writes VGPR, then VALU reads it. passes + 2 wait states."""
    out_ptr, out_offset = out_address_per_lane(I, dwords=16)
    one: VReg = I.v.alloc()
    d: VRegs = I.v.alloc(16, align=16)
    result: VRegs = I.v.alloc(16)
    I.v_mov_b32(one, 1.0)
    I.std.init_regs(d, STALE)
    I.v_mfma_f32_16x16x1_4b_f32(d, one, one, 0) # 1st: 8 passes, d = 1.0
    s_nop(I, wait_states)
    for i in reversed(range(16)):
        I.v_mov_b32(result[i], d[i]) # 2nd: the last register first
    for i in range(0, 16, 4):
        I.global_store_dwordx4(out_offset, result[i : i + 4], out_ptr, i * 4)
    I.s_endpgm()

@hazard(wait_states=10, expected=[f32(4.0)] * 4 * 64)
def sgemm_then_vmem_reads_result(I: Kernel, wait_states: int) -> None:
    """SGEMM writes VGPR, then VM, LDS or FLAT reads it. passes + 2 wait states."""
    out_ptr, out_offset = out_address_per_lane(I, dwords=4)
    one: VReg = I.v.alloc()
    d: VRegs = I.v.alloc(4, align=4)
    I.v_mov_b32(one, 1.0)
    I.std.init_regs(d, STALE)
    I.v_mfma_f32_16x16x4_f32(d, one, one, 0) # 1st: 8 passes, d = 4.0
    s_nop(I, wait_states)
    I.global_store_dwordx4(out_offset, d, out_ptr) # 2nd
    I.s_endpgm()

@hazard(wait_states=10, expected=[f32(1.0)] * 4 * 64)
def sgemm_then_mfma_reads_src_ab(I: Kernel, wait_states: int) -> None:
    """SGEMM writes VGPR, then V_MFMA reads it as SrcA or SrcB. passes + 2 wait states."""
    one: VReg = I.v.alloc()
    d1: VRegs = I.v.alloc(16, align=16)
    d2: VRegs = I.v.alloc(4, align=4)
    I.v_mov_b32(one, 1.0)
    I.v_mov_b32(d1[0], 0) # stale
    I.v_mov_b32(d1[15], 0)
    out_ptr, out_offset = out_address_per_lane(I, dwords=4)
    I.v_mfma_f32_16x16x1_4b_f32(d1, one, one, 0) # 1st: 8 passes, d1 = 1.0
    s_nop(I, wait_states)
    I.v_mfma_f32_4x4x1_16b_f32(d2, d1[15], d1[0], 0) # 2nd: SrcA and SrcB are the last and the first register of d1. d2 = 1.0 * 1.0
    I.s_nop(15) # unrelated hazard: SGEMM writes d2, then the store reads d2. Tested by sgemm_then_vmem_reads_result
    I.global_store_dwordx4(out_offset, d2, out_ptr)
    I.s_endpgm()

@hazard(wait_states=8, expected=[f32(2.0)] * 4 * 64)
def sgemm_then_sgemm_reads_src_c_overlapped(I: Kernel, wait_states: int) -> None:
    """SGEMM writes VGPR, then SGEMM or DGEMM reads it as SrcC that overlaps. One wait state per pass of the 1st: 8."""
    one: VReg = I.v.alloc()
    c: VRegs = I.v.alloc(16, align=16)
    d: VRegs = I.v.alloc(4, align=4)
    I.v_mov_b32(one, 1.0)
    I.std.init_regs(c[12:16], 0) # stale
    out_ptr, out_offset = out_address_per_lane(I, dwords=4)
    I.v_mfma_f32_16x16x1_4b_f32(c, one, one, 0) # 1st: 8 passes, c = 1.0
    s_nop(I, wait_states)
    I.v_mfma_f32_4x4x1_16b_f32(d, one, one, c[12:16]) # 2nd: 2 passes, SrcC is the last 4 registers of c. d = c + 1.0 = 2.0
    I.s_nop(15) # unrelated hazard: SGEMM writes d, then the store reads d. Tested by sgemm_then_vmem_reads_result
    I.global_store_dwordx4(out_offset, d, out_ptr)
    I.s_endpgm()

@hazard(wait_states=6, expected=[0, f64_hi(4.0)] * 64)
def dgemm_4x4_then_valu_reads_result(I: Kernel, wait_states: int) -> None:
    """V_MFMA_4x4x4_F64 writes VGPR, then VALU reads it. 6 wait states."""
    out_ptr, out_offset = out_address_per_lane(I, dwords=2)
    one: VRegs = I.v.alloc(2, align=2)
    d: VRegs = I.v.alloc(2, align=2)
    result: VRegs = I.v.alloc(2)
    I.std.init_regs(one, [0, f64_hi(1.0)])
    I.std.init_regs(d, STALE)
    I.v_mfma_f64_4x4x4_4b_f64(d, one, one, 0) # 1st: d = 4.0
    s_nop(I, wait_states)
    for i in reversed(range(2)):
        I.v_mov_b32(result[i], d[i]) # 2nd: the last register first
    I.global_store_dwordx2(out_offset, result, out_ptr)
    I.s_endpgm()

@hazard(wait_states=9, expected=[0, f64_hi(4.0)] * 64)
def dgemm_4x4_then_vmem_reads_result(I: Kernel, wait_states: int) -> None:
    """V_MFMA_4x4x4_F64 writes VGPR, then VM, LDS or FLAT reads it. 9 wait states."""
    out_ptr, out_offset = out_address_per_lane(I, dwords=2)
    one: VRegs = I.v.alloc(2, align=2)
    d: VRegs = I.v.alloc(2, align=2)
    I.std.init_regs(one, [0, f64_hi(1.0)])
    I.std.init_regs(d, STALE)
    I.v_mfma_f64_4x4x4_4b_f64(d, one, one, 0) # 1st: d = 4.0
    s_nop(I, wait_states)
    I.global_store_dwordx2(out_offset, d, out_ptr) # 2nd
    I.s_endpgm()

@hazard(wait_states=4, expected=[0, f64_hi(8.0)] * 64)
def dgemm_4x4_then_same_dgemm_reads_src_c(I: Kernel, wait_states: int) -> None:
    """V_MFMA_4x4x4_F64 writes VGPR, then V_MFMA_4x4x4_F64 reads exactly the same VGPRs as SrcC. 4 wait states."""
    one: VRegs = I.v.alloc(2, align=2)
    d: VRegs = I.v.alloc(2, align=2)
    I.std.init_regs(one, [0, f64_hi(1.0)])
    I.std.init_regs(d, 0) # stale
    out_ptr, out_offset = out_address_per_lane(I, dwords=2)
    I.v_mfma_f64_4x4x4_4b_f64(d, one, one, d) # 1st: d = 0.0 + 4.0
    s_nop(I, wait_states)
    I.v_mfma_f64_4x4x4_4b_f64(d, one, one, d) # 2nd: d = 4.0 + 4.0
    I.s_nop(15) # unrelated hazard: V_MFMA_4x4x4_F64 writes d, then the store reads d. Tested by dgemm_4x4_then_vmem_reads_result
    I.global_store_dwordx2(out_offset, d, out_ptr)
    I.s_endpgm()

@hazard(wait_states=4, expected=([0, f64_hi(8.0)] + [0, f64_hi(4.0)] * 3) * 64)
def dgemm_4x4_then_dgemm_reads_src_c_overlapped(I: Kernel, wait_states: int) -> None:
    """V_MFMA_4x4x4_F64 writes VGPR, then SGEMM or DGEMM reads it as SrcC that overlaps. 4 wait states."""
    one: VRegs = I.v.alloc(2, align=2)
    c: VRegs = I.v.alloc(8, align=8) # the 1st MFMA writes c[0..1]
    d: VRegs = I.v.alloc(8, align=8)
    I.std.init_regs(one, [0, f64_hi(1.0)])
    I.std.init_regs(c, 0) # stale
    out_ptr, out_offset = out_address_per_lane(I, dwords=8)
    I.v_mfma_f64_4x4x4_4b_f64(c[0:2], one, one, 0) # 1st: c[0..1] = 4.0
    s_nop(I, wait_states)
    I.v_mfma_f64_16x16x4_f64(d, one, one, c) # 2nd: d = c + 4.0, so d[0..1] = 8.0 and d[2..7] = 4.0
    I.s_nop(15) # unrelated hazard: V_MFMA_16x16x4_F64 writes d, then the store reads d, 18 wait states. Tested by dgemm_16x16_then_vmem_reads_result
    I.s_nop(15)
    for i in range(0, 8, 4):
        I.global_store_dwordx4(out_offset, d[i : i + 4], out_ptr, i * 4)
    I.s_endpgm()

@hazard(wait_states=6, expected=[0, f64_hi(16.0)] * 64)
def dgemm_4x4_then_mfma_reads_src_ab(I: Kernel, wait_states: int) -> None:
    """V_MFMA_4x4x4_F64 writes VGPR, then V_MFMA reads it as SrcA or SrcB. 6 wait states."""
    one: VRegs = I.v.alloc(2, align=2)
    d1: VRegs = I.v.alloc(2, align=2)
    d2: VRegs = I.v.alloc(2, align=2)
    I.std.init_regs(one, [0, f64_hi(1.0)])
    I.std.init_regs(d1, 0) # stale
    out_ptr, out_offset = out_address_per_lane(I, dwords=2)
    I.v_mfma_f64_4x4x4_4b_f64(d1, one, one, 0) # 1st: d1 = 4.0
    s_nop(I, wait_states)
    I.v_mfma_f64_4x4x4_4b_f64(d2, d1, one, 0) # 2nd: d2 = 4 * d1 * 1.0 = 16.0
    I.s_nop(15) # unrelated hazard: V_MFMA_4x4x4_F64 writes d2, then the store reads d2. Tested by dgemm_4x4_then_vmem_reads_result
    I.global_store_dwordx2(out_offset, d2, out_ptr)
    I.s_endpgm()

@hazard(wait_states=19 if GFX950 else 11, expected=[0, f64_hi(4.0)] * 4 * 64, count_from="LLVM" if GFX950 else "spec")
def dgemm_16x16_then_valu_reads_result(I: Kernel, wait_states: int) -> None:
    """V_MFMA_16x16x4_F64 writes VGPR, then VALU reads it. 11 wait states, on gfx950 19 from LLVM."""
    out_ptr, out_offset = out_address_per_lane(I, dwords=8)
    one: VRegs = I.v.alloc(2, align=2)
    d: VRegs = I.v.alloc(8, align=8)
    result: VRegs = I.v.alloc(8)
    I.std.init_regs(one, [0, f64_hi(1.0)])
    I.std.init_regs(d, STALE)
    I.v_mfma_f64_16x16x4_f64(d, one, one, 0) # 1st: d = 4.0
    s_nop(I, wait_states)
    for i in reversed(range(8)):
        I.v_mov_b32(result[i], d[i]) # 2nd: the last register first
    for i in range(0, 8, 4):
        I.global_store_dwordx4(out_offset, result[i : i + 4], out_ptr, i * 4)
    I.s_endpgm()

@hazard(wait_states=18, expected=[0, f64_hi(4.0)] * 4 * 64)
def dgemm_16x16_then_vmem_reads_result(I: Kernel, wait_states: int) -> None:
    """V_MFMA_16x16x4_F64 writes VGPR, then VM, LDS or FLAT reads it. 18 wait states."""
    out_ptr, out_offset = out_address_per_lane(I, dwords=8)
    one: VRegs = I.v.alloc(2, align=2)
    d: VRegs = I.v.alloc(8, align=8)
    I.std.init_regs(one, [0, f64_hi(1.0)])
    I.std.init_regs(d, STALE)
    I.v_mfma_f64_16x16x4_f64(d, one, one, 0) # 1st: d = 4.0
    s_nop(I, wait_states)
    I.global_store_dwordx4(out_offset, d[4:8], out_ptr, 16) # 2nd: the last 4 registers first
    I.global_store_dwordx4(out_offset, d[0:4], out_ptr)
    I.s_endpgm()

@hazard(wait_states=17 if GFX950 else 9, expected=[0, f64_hi(8.0)] * 64)
def dgemm_16x16_then_dgemm_reads_src_c_overlapped(I: Kernel, wait_states: int) -> None:
    """V_MFMA_16x16x4_F64 writes VGPR, then SGEMM or DGEMM reads it as SrcC that overlaps but is not exactly the same. 9 wait states, on gfx950 17."""
    one: VRegs = I.v.alloc(2, align=2)
    c: VRegs = I.v.alloc(8, align=8)
    d: VRegs = I.v.alloc(2, align=2)
    I.std.init_regs(one, [0, f64_hi(1.0)])
    I.std.init_regs(c[6:8], 0) # stale
    out_ptr, out_offset = out_address_per_lane(I, dwords=2)
    I.v_mfma_f64_16x16x4_f64(c, one, one, 0) # 1st: c = 4.0
    s_nop(I, wait_states)
    I.v_mfma_f64_4x4x4_4b_f64(d, one, one, c[6:8]) # 2nd: SrcC is the last qword of c. d = c + 4.0 = 8.0
    I.s_nop(15) # unrelated hazard: V_MFMA_4x4x4_F64 writes d, then the store reads d. Tested by dgemm_4x4_then_vmem_reads_result
    I.global_store_dwordx2(out_offset, d, out_ptr)
    I.s_endpgm()

@hazard(wait_states=19 if GFX950 else 11, expected=[0, f64_hi(64.0)] * 64)
def dgemm_16x16_then_mfma_reads_src_ab(I: Kernel, wait_states: int) -> None:
    """V_MFMA_16x16x4_F64 writes VGPR, then V_MFMA reads it as SrcA or SrcB. 11 wait states, on gfx950 19."""
    one: VRegs = I.v.alloc(2, align=2)
    d1: VRegs = I.v.alloc(8, align=8)
    d2: VRegs = I.v.alloc(2, align=2)
    I.std.init_regs(one, [0, f64_hi(1.0)])
    for i in (0, 1, 6, 7):
        I.v_mov_b32(d1[i], 0) # stale
    out_ptr, out_offset = out_address_per_lane(I, dwords=2)
    I.v_mfma_f64_16x16x4_f64(d1, one, one, 0) # 1st: d1 = 4.0
    s_nop(I, wait_states)
    I.v_mfma_f64_4x4x4_4b_f64(d2, d1[6:8], d1[0:2], 0) # 2nd: SrcA and SrcB are the last and the first qword of d1. d2 = 4 * 4.0 * 4.0
    I.s_nop(15) # unrelated hazard: V_MFMA_4x4x4_F64 writes d2, then the store reads d2. Tested by dgemm_4x4_then_vmem_reads_result
    I.global_store_dwordx2(out_offset, d2, out_ptr)
    I.s_endpgm()

@hazard(wait_states=4, expected=[f32(8.0)] * 4 * 64, rocjitsu=False)
def cmpx_then_mfma(I: Kernel, wait_states: int) -> None:
    """V_CMPX writes EXEC, then V_MFMA. 4 wait states. The spec says that an MFMA ignores EXEC. On gfx942 and gfx950 it writes all lanes, but the result is 8.0 with EXEC = lanes 0..31. rocjitsu stores 16.0."""
    out_ptr, out_offset = out_address_per_lane(I, dwords=4)
    ones: VRegs = I.v.alloc(2, align=2)
    d: VRegs = I.v.alloc(4, align=4)
    I.std.init_regs(ones, F16_ONES)
    I.std.init_regs(d, STALE)
    I.v_cmpx_gt_u32(vcc, 32, I.tid[0]) # 1st: EXEC = lanes 0..31
    s_nop(I, wait_states)
    I.v_mfma_f32_16x16x16_f16(d, ones, ones, 0) # 2nd: d = 8.0. With the stale EXEC it is 16.0
    I.s_nop(15) # unrelated hazard: XDL writes d, then the store reads d. Tested by xdl_then_vmem_reads_result
    I.s_mov_b64(exec, -1)
    I.global_store_dwordx4(out_offset, d, out_ptr)
    I.s_endpgm()

# ===========================================================================
# Tests
# ===========================================================================
_KERNEL_CACHE: PyTestCache = PyTestCache()

def run_hazard(hazard: Hazard, wait_states: int, log_path: str | None = None) -> int:
    """Runs the kernel RUNS times with NUM_WAVES waves. Prints the result and appends it to log_path. Returns the number of waves with a wrong value."""
    name: str = f"{hazard.kernel.__name__}_{wait_states}"
    func: PyTestFunction
    if ARCH == "gfx950":
        func = _KERNEL_CACHE.cdna4(func_name=name, build=lambda I: hazard.kernel(I, wait_states))
    else:
        func = _KERNEL_CACHE.cdna3(func_name=name, build=lambda I: hazard.kernel(I, wait_states))

    per_wave: int = len(hazard.expected)
    dwords: int = max(per_wave // 64, 1) # u32 per lane. A kernel that stores per wave has one u32
    host_out: ctypes.Array[ctypes.c_uint32] = (ctypes.c_uint32 * (NUM_WAVES * per_wave))()
    ka_out: DeviceArray = hip_check(hip.hipMalloc(ctypes.sizeof(host_out)))
    wrong_waves_per_run: list[int] = [] # waves with at least one wrong value
    wrong_values: dict[str, int] = {} # "value instead of the expected value": how often
    wrong_lanes: set[int] = set()
    wrong_dwords: set[int] = set() # index of the u32 in its lane
    for _ in range(RUNS):
        hip_check(hip.hipMemsetD8(ka_out, 0xFF, ctypes.sizeof(host_out))) # no kernel expects 0xffffffff, so a missing store is a wrong value
        func((NUM_WAVES, 1, 1), (64, 1, 1), ka_out)
        hip_check(hip.hipMemcpy(ctypes.addressof(host_out), ka_out, ctypes.sizeof(host_out), hip.hipMemcpyKind.hipMemcpyDeviceToHost))
        values: list[int] = list(host_out)
        wrong_at: list[int] = []
        if values != hazard.expected * NUM_WAVES:
            wrong_at = [i for i, value in enumerate(values) if value != hazard.expected[i % per_wave]]
        for i in wrong_at:
            wrong_value: str = f"{values[i]:#010x} instead of {hazard.expected[i % per_wave]:#010x}"
            wrong_values[wrong_value] = wrong_values.get(wrong_value, 0) + 1
            wrong_lanes.add(i % per_wave // dwords)
            wrong_dwords.add(i % dwords)
        wrong_waves_per_run.append(len({i // per_wave for i in wrong_at}))
    hip_check(hip.hipFree(ka_out))

    result: dict[str, str | int | dict[str, int] | list[int]] = {
        "hazard": hazard.kernel.__name__,
        "wait_states": wait_states,
        "waves_per_run": NUM_WAVES,
        "wrong_waves_per_run": wrong_waves_per_run,
        "wrong_values": dict(sorted(wrong_values.items(), key=lambda item: -item[1])[:8]), # the 8 most frequent
        "wrong_lanes": sorted(wrong_lanes),
        "wrong_dwords": sorted(wrong_dwords),
    }
    print(json.dumps(result))
    if log_path != None:
        with open(log_path, "a", encoding="utf-8") as log:
            log.write(json.dumps(result) + "\n")
    return sum(wrong_waves_per_run)

HAZARD_PARAMS: list[object] = [pytest.param(hazard, id=hazard.kernel.__name__, marks=pytest.mark.arch(hazard.arch)) for hazard in HAZARDS]

@pytest.mark.skipif(RUNNING_ON_ROCJITSU, reason="rocjitsu does not model wait state hazards")
@pytest.mark.parametrize("hazard", HAZARD_PARAMS)
def test_a_hazard(hazard: Hazard) -> None:
    """A value is wrong without wait states. So the hazard is real on this GPU."""
    assert run_hazard(hazard, 0) > 0, "all values are right without wait states, the hazard did not show up"

@pytest.mark.parametrize("hazard", HAZARD_PARAMS)
def test_b_fixed(hazard: Hazard) -> None:
    """With the wait states of its @hazard all values are right."""
    if RUNNING_ON_ROCJITSU and not hazard.rocjitsu:
        pytest.skip("rocjitsu stores other values than the hardware")
    assert run_hazard(hazard, hazard.wait_states) == 0

# ===========================================================================
# No hazard
# ===========================================================================

def valu_writes_vcc_then_valu_reads_carry_in_no_hazard(I: Kernel, wait_states: int) -> None:
    """VALU writes VCC as carry-out, then VALU reads VCC as carry-in. The spec has 0 wait states for a carry-in. LLVM has 2 for every VALU that reads VCC.
    StdLib.v_add_u64, v_add_u64_u32, v_sub_u64 and v_sub_u64_u32 emit a carry-out and its carry-in with no instruction in between."""
    out_ptr, out_offset = out_address_per_lane(I)
    low: VReg = I.v.alloc()
    result: VReg = I.v.alloc()
    I.v_mov_b32(result, 0)
    I.s_mov_b64(vcc, 0) # stale: no carry
    I.v_add_co_u32(low, vcc, -1, I.tid[0]) # 1st: 0xffffffff + lane id. VCC = carry in the lanes 1..63
    s_nop(I, wait_states)
    I.v_addc_co_u32(result, vcc, 0, result, vcc) # 2nd: result = 0 + 0 + carry
    I.global_store_dword(out_offset, result, out_ptr)
    I.s_endpgm()

def test_carry_in_needs_no_wait_states() -> None:
    """All values are right without wait states. If this test fails, the carry-in is a hazard on this GPU, and the four StdLib functions need wait states between their two instructions."""
    no_hazard: Hazard = Hazard(valu_writes_vcc_then_valu_reads_carry_in_no_hazard, 0, [0] + [1] * 63, "spec", "gfx9", True)
    assert run_hazard(no_hazard, 0) == 0

def valu_writes_agpr_then_mfma_reads_src_c_no_hazard(I: Kernel, wait_states: int) -> None:
    """Non-DLop VALU writes AccVGPR, then V_MFMA* reads it as SrcC. LLVM has 2 wait states. The spec has 2 for a VGPR and does not name the AccVGPR."""
    a: VReg = I.v.alloc()
    c: AccRegs = I.a.alloc(4, align=4)
    d: AccRegs = I.a.alloc(4, align=4)
    I.v_mov_b32(a, 1.0)
    for i in range(4):
        I.v_accvgpr_write_b32(c[i], 0) # stale
    out_ptr, out_offset = out_address_per_lane(I, dwords=4)
    for i in range(4):
        I.v_accvgpr_write_b32(c[i], a) # 1st: c = 1.0
    s_nop(I, wait_states)
    I.v_mfma_f32_16x16x4_f32(d, a, a, c) # 2nd: d = 4 * a * a + c = 5.0. With the stale c it is 4.0
    I.s_nop(15) # unrelated hazard: SGEMM writes d, then the store reads d. Tested by sgemm_then_vmem_reads_result
    I.global_store_dwordx4(out_offset, d, out_ptr)
    I.s_endpgm()

def test_agpr_src_c_needs_no_wait_states() -> None:
    """All values are right without wait states. If this test fails, a VALU that writes an AccVGPR is a hazard on this GPU when an MFMA reads the AccVGPR as SrcC right after it."""
    no_hazard: Hazard = Hazard(valu_writes_agpr_then_mfma_reads_src_c_no_hazard, 0, [f32(5.0)] * 4 * 64, "assumed", "gfx9", True)
    assert run_hazard(no_hazard, 0) == 0

# Copyright Advanced Micro Devices, Inc.
# SPDX-License-Identifier: MIT

import pytest

pytestmark = pytest.mark.arch("gfx9")

from typing import Any, Sequence, Callable
import ctypes

from superasm.std.cdna3.lib import StdLib
from superasm.std.cdna3.lib import vmcnt_hwreg_lo, vmcnt_hwreg_hi, lgkmcnt_hwreg, expcnt_hwreg
from superasm.std.cdna3.lib import wave_hwreg, simd_hwreg, pipe_hwreg, cu_hwreg, sh_hwreg, se_hwreg, tg_hwreg, vm_hwreg, queue_hwreg, state_hwreg, me_hwreg
from superasm.regs import SReg, SRegs, VReg, VRegs
from superasm.gen.cdna3_isa import lgkmcnt, vmcnt, HwReg, HwRegId
from superasm.gen.cdna3_regs import exec
from superasm.rtc.hip_utils import hip_check, hip, DeviceArray, get_CUs, get_XCCs, RUNNING_ON_ROCJITSU

from superasm.experimental.kernel_builder import CDNA3Kernel
from superasm.experimental.pytest_utils import PyTestCache

U32_MASK    = 0xFFFF_FFFF
U32_MAX     = 0xFFFF_FFFF
U64_MASK    = 0xFFFF_FFFF_FFFF_FFFF
U64_MAX     = 0xFFFF_FFFF_FFFF_FFFF

# ---------------------------------------------------------------------------
# Reference model (ground truth) — wraparound two's-complement semantics
# ---------------------------------------------------------------------------
def ref_add_u64(a: int, b: int) -> int: # a is u64; b is u64
    return (a + b) & U64_MASK
def ref_add_u64_u32(a: int, b: int) -> int: # a is u64; b is u32
    return (a + (b & U32_MASK)) & U64_MASK
def ref_sub_u64(a: int, b: int) -> int: # a is u64; b is u64
    return (a - b) & U64_MASK
def ref_sub_u64_u32(a: int, b: int) -> int: # a is u64; b is u32
    return (a - (b & U32_MASK)) & U64_MASK

# ---------------------------------------------------------------------------
# Edge-case operand sets
# ---------------------------------------------------------------------------
# 64-bit values chosen to exercise carry/borrow boundaries.
U64_VALUES = [
    0x0000_0000_0000_0000,   # zero
    0x0000_0000_0000_0001,   # one
    0x0000_0000_FFFF_FFFF,   # max low dword, zero high  (carry boundary)
    0x0000_0001_0000_0000,   # 1 in high dword only
    0x0000_0000_FFFF_FFFE,
    0xFFFF_FFFF_0000_0000,   # max high, zero low
    0xFFFF_FFFF_FFFF_FFFF,   # max u64
    0x1234_5678_9ABC_DEF0,   # arbitrary
    0x8000_0000_0000_0000,   # sign bit
    0x7FFF_FFFF_FFFF_FFFF,
]

U32_VALUES = [
    0x0000_0000,             # zero
    0x0000_0001,             # one
    0x0000_FFFF,
    0xFFFF_FFFF,             # max u32
    0x8000_0000,
    0x1234_5678,
]

_KERNEL_CACHE: PyTestCache = PyTestCache()

def _scalar_3op_test(name: str, ka_sdst, ka_src0, ka_src1, fn: Callable[[StdLib, Any, Any, Any], Any]):
    sdst_size: int = ctypes.sizeof(ka_sdst) // 4
    src0_size: int = ctypes.sizeof(ka_src0) // 4
    src1_size: int = ctypes.sizeof(ka_src1) // 4

    def kernel(I: CDNA3Kernel):
        def ld_size(name: str, sdst: Sequence[SReg]):
            match len(sdst):
                case 1:
                    I.function.ld_int32(name, sdst[0], I.kargptr)
                case 2:
                    I.function.ld_int64(name, sdst[:2], I.kargptr)

        with I.s.alloc([sdst_size, src0_size, src1_size, 2], align=2, array=True) as (sdst, a, b, result_ptr):
            def st_size(sdst: Sequence[SReg]):
                match len(sdst):
                    case 1:
                        I.s_store_dword(sdata=sdst[0], sbase=result_ptr, soffset=0)
                    case 2:
                        I.s_store_dwordx2(sdata=sdst[:2], sbase=result_ptr, soffset=0)

            I.function.ld_ptr64("result_ptr", result_ptr, kargptr=I.kargptr)
            ld_size("a", a)
            ld_size("b", b)
            I.s_waitcnt(lgkmcnt(0))

            def take(reg: Sequence[SReg]) -> Sequence[SReg] | SReg:
                return reg[0] if len(reg) == 1 else reg

            fn(I.std, take(sdst), take(a), take(b))

            st_size(sdst)
            I.s_waitcnt(lgkmcnt(0))
            I.std.scalar_writeback()
            I.s_endpgm()
    
    ka_gpu_result_ptr = hip_check(hip.hipMalloc(ctypes.sizeof(ka_sdst)))
    _KERNEL_CACHE.cdna3(func_name=name, build=kernel)((1, 1, 1), (64, 1, 1), ka_gpu_result_ptr, ka_src0, ka_src1)

    host_ka_sdst_obj = type(ka_sdst)()
    dst_byte_size: int = ctypes.sizeof(host_ka_sdst_obj)
    hip_check(hip.hipMemcpy(ctypes.addressof(host_ka_sdst_obj), ka_gpu_result_ptr, dst_byte_size, hip.hipMemcpyKind.hipMemcpyDeviceToHost))
    hip_check(hip.hipFree(ka_gpu_result_ptr))

    assert ka_sdst.value == host_ka_sdst_obj.value

# ===========================================================================
# s_add_u64 (u64 + u64)
# ===========================================================================
class TestSAddU64:
    @pytest.mark.parametrize("a", U64_VALUES)
    @pytest.mark.parametrize("b", U64_VALUES)
    def test_matrix(self, a, b):
        _scalar_3op_test(
        "test_s_add_u64",
        ka_sdst=ctypes.c_uint64(ref_add_u64(a, b)),
        ka_src0=ctypes.c_uint64(a),
        ka_src1=ctypes.c_uint64(b),
        fn=lambda std, sdst, src0, src1: std.s_add_u64(sdst, src0, src1))

# ===========================================================================
# s_add_u64_u32 (u64 + u32)
# ===========================================================================
class TestSAddU64U32:
    @pytest.mark.parametrize("a", U64_VALUES)
    @pytest.mark.parametrize("b", U32_VALUES)
    def test_matrix(self, a, b):
        _scalar_3op_test(
        "test_s_add_u64_u32",
        ka_sdst=ctypes.c_uint64(ref_add_u64_u32(a, b)),
        ka_src0=ctypes.c_uint64(a),
        ka_src1=ctypes.c_uint32(b),
        fn=lambda std, sdst, src0, src1: std.s_add_u64_u32(sdst, src0, src1))

# ===========================================================================
# s_sub_u64 (u64 - u64)
# ===========================================================================
class TestSSubU64:
    @pytest.mark.parametrize("a", U64_VALUES)
    @pytest.mark.parametrize("b", U64_VALUES)
    def test_matrix(self, a, b):
        _scalar_3op_test(
        "test_s_sub_u64",
        ka_sdst=ctypes.c_uint64(ref_sub_u64(a, b)),
        ka_src0=ctypes.c_uint64(a),
        ka_src1=ctypes.c_uint64(b),
        fn=lambda std, sdst, src0, src1: std.s_sub_u64(sdst, src0, src1))

# ===========================================================================
# s_sub_u64_u32 (u64 - u32)
# ===========================================================================
class TestSSubU64U32:
    @pytest.mark.parametrize("a", U64_VALUES)
    @pytest.mark.parametrize("b", U32_VALUES)
    def test_matrix(self, a, b):
        _scalar_3op_test(
        "test_s_sub_u64_u32",
        ka_sdst=ctypes.c_uint64(ref_sub_u64_u32(a, b)),
        ka_src0=ctypes.c_uint64(a),
        ka_src1=ctypes.c_uint32(b),
        fn=lambda std, sdst, src0, src1: std.s_sub_u64_u32(sdst, src0, src1))

# ===========================================================================
# lane_id64 / lane_id32 / active_lane_cnt64 / active_lane_cnt32
# ===========================================================================
# all lanes, even lanes, lower half, upper half, first and last lane, lanes 31 and 32
EXEC_MASKS: list[int] = [
    U64_MAX,
    0x5555_5555_5555_5555,
    0x0000_0000_FFFF_FFFF,
    0xFFFF_FFFF_0000_0000,
    0x8000_0000_0000_0001,
    0x0000_0001_8000_0000,
]

def _vdst_per_lane(name: str, fn: Callable[[StdLib, VReg], Any], exec_mask: int = U64_MAX) -> list[int]:
    """Runs fn(std, vdst) in one wave with exec_mask and returns vdst of all 64 lanes. Lanes that are off in exec_mask return U32_MAX."""
    def kernel(I: CDNA3Kernel) -> None:
        out_ptr: SRegs = I.s.alloc(2, align=2)
        s_exec_mask: SRegs = I.s.alloc(2, align=2)
        I.function.ld_ptr64("out_ptr", sdst=out_ptr, kargptr=I.kargptr)
        I.function.ld_int64("exec_mask", sdst=s_exec_mask, kargptr=I.kargptr)
        I.s_waitcnt(lgkmcnt(0))

        vaddr: VReg = I.v.alloc()
        vdst: VReg = I.v.alloc()
        I.v_lshlrev_b32(vaddr, 2, I.tid[0]) # vaddr = tid*4
        I.s_mov_b64(exec, s_exec_mask)
        fn(I.std, vdst)
        I.global_store_dword(vaddr, vdst, out_ptr) # out[tid] = vdst, lanes that are off don't store
        I.s_endpgm()

    host_out: ctypes.Array[ctypes.c_uint32] = (ctypes.c_uint32 * 64)()
    ka_out: DeviceArray = hip_check(hip.hipMalloc(ctypes.sizeof(host_out)))
    hip_check(hip.hipMemsetD8(ka_out, 0xFF, ctypes.sizeof(host_out)))
    _KERNEL_CACHE.cdna3(func_name=name, build=kernel)((1, 1, 1), (64, 1, 1), ka_out, ctypes.c_uint64(exec_mask))
    hip_check(hip.hipMemcpy(ctypes.addressof(host_out), ka_out, ctypes.sizeof(host_out), hip.hipMemcpyKind.hipMemcpyDeviceToHost))
    hip_check(hip.hipFree(ka_out))
    return list(host_out)

def test_lane_id64() -> None:
    assert _vdst_per_lane("test_lane_id64", StdLib.lane_id64) == list(range(64))

def test_lane_id32() -> None:
    # CDNA3 and CDNA4 waves have 64 lanes. v_mbcnt_lo only counts the lanes 0..31, so the lanes 32..63 get 32
    assert _vdst_per_lane("test_lane_id32", StdLib.lane_id32) == [min(lane, 32) for lane in range(64)]

@pytest.mark.parametrize("exec_mask", EXEC_MASKS)
def test_active_lane_cnt64(exec_mask: int) -> None:
    vdst: list[int] = _vdst_per_lane("test_active_lane_cnt64", StdLib.active_lane_cnt64, exec_mask)
    for lane in range(64):
        active_below: int = (exec_mask & ((1 << lane) - 1)).bit_count() # active lanes below this lane
        expected: int = active_below if exec_mask & (1 << lane) else U32_MAX
        assert vdst[lane] == expected, f"lane {lane} exec {exec_mask:#x}: {vdst[lane]} expected {expected}"

@pytest.mark.parametrize("exec_mask", EXEC_MASKS)
def test_active_lane_cnt32(exec_mask: int) -> None:
    vdst: list[int] = _vdst_per_lane("test_active_lane_cnt32", StdLib.active_lane_cnt32, exec_mask)
    for lane in range(64):
        active_below: int = (exec_mask & U32_MASK & ((1 << lane) - 1)).bit_count() # active lanes below this lane, only the lanes 0..31 are counted
        expected: int = active_below if exec_mask & (1 << lane) else U32_MAX
        assert vdst[lane] == expected, f"lane {lane} exec {exec_mask:#x}: {vdst[lane]} expected {expected}"

# ===========================================================================
# v_add_u64 / v_add_u64_u32 / v_sub_u64 / v_sub_u64_u32
# ===========================================================================
# One value per lane. Lane i computes VECTOR_A_U64[i] +/- VECTOR_B_U64[i], or VECTOR_A_U64[i] +/- VECTOR_B_U32[i] for the u32 variants.
# The rows of the three lists line up, the comment of a row in VECTOR_A_U64 names the case its 4 lanes cover.
VECTOR_A_U64: list[int] = [
    0x0000_0000_0000_0000, 0x0000_0000_0000_0000, 0x0000_0000_0000_0001, 0x0000_0000_0000_0001, # zero and one
    0xFFFF_FFFF_FFFF_FFFF, 0x0000_0000_0000_0000, 0xFFFF_FFFF_FFFF_FFFF, 0xFFFF_FFFF_FFFF_FFFF, # max u64
    0x0000_0000_FFFF_FFFF, 0x0000_0000_0000_0001, 0x0000_0000_FFFF_FFFF, 0x0000_0000_8000_0000, # add carries out of the low dword
    0x0000_0000_FFFF_FFFE, 0x0000_0000_7FFF_FFFF, 0x0000_0000_FFFF_FFFF, 0x0000_0000_8000_0000, # add fills the low dword, no carry
    0x0000_0001_0000_0000, 0x0000_0001_0000_0000, 0x0000_0001_0000_0000, 0x0000_0002_0000_0000, # sub borrows from the high dword
    0x0000_FFFF_FFFF_FFFF, 0xFFFF_FFFE_FFFF_FFFF, 0x7FFF_FFFF_FFFF_FFFF, 0xFFFF_FFFF_0000_0000, # add carry runs through the high dword
    0x0000_0001_0000_0000, 0xFFFF_FFFF_0000_0000, 0x8000_0000_0000_0000, 0xFFFF_FFFF_0000_0000, # only the high dword is set
    0x8000_0000_0000_0000, 0x7FFF_FFFF_FFFF_FFFF, 0x8000_0000_0000_0000, 0x7FFF_FFFF_FFFF_FFFF, # sign bit
    0x0000_0000_0000_0001, 0x0000_0000_0000_0000, 0x0000_0000_0000_0000, 0x1234_5678_9ABC_DEF0, # a < b, sub wraps below 0
    0xAAAA_AAAA_AAAA_AAAA, 0x5555_5555_5555_5555, 0xAAAA_AAAA_AAAA_AAAA, 0x5555_5555_5555_5555, # alternating bits
    0xFFFF_FFFF_0000_0001, 0x0000_0000_FFFF_FFFF, 0x0000_FFFF_FFFF_0000, 0xFFFF_0000_0000_FFFF, # ones on one side of the dword border, or across it
    0x0000_0000_4000_0000, 0x0000_0001_0000_0000, 0x0000_0000_8000_0000, 0x8000_0000_0000_0000, # single bits next to the dword border
    0xFFFF_FFFF_FFFF_FFFF, 0xFFFF_FFFF_FFFF_FFFE, 0x0000_0001_FFFF_FFFF, 0xFFFF_FFFF_8000_0000, # add carries into and out of the high dword
    0x0000_0000_0000_0002, 0x0000_0000_0000_0003, 0x0000_0000_0000_0064, 0x0000_0000_0001_0000, # small values
    0x1234_5678_9ABC_DEF0, 0xFEDC_BA98_7654_3210, 0xDEAD_BEEF_CAFE_BABE, 0x0123_4567_89AB_CDEF, # arbitrary
    0x0000_00FF_FFFF_FFFF, 0x8000_0000_8000_0000, 0x1234_5678_9ABC_DEF0, 0xFFFF_FFFF_FFFF_FFFE, # b equal to a, or to the low dword of a
]

VECTOR_B_U64: list[int] = [
    0x0000_0000_0000_0000, 0x0000_0000_0000_0001, 0x0000_0000_0000_0000, 0x0000_0000_0000_0001,
    0x0000_0000_0000_0000, 0xFFFF_FFFF_FFFF_FFFF, 0x0000_0000_0000_0001, 0xFFFF_FFFF_FFFF_FFFF,
    0x0000_0000_0000_0001, 0x0000_0000_FFFF_FFFF, 0x0000_0000_FFFF_FFFF, 0x0000_0000_8000_0000,
    0x0000_0000_0000_0001, 0x0000_0000_8000_0000, 0x0000_0000_0000_0000, 0x0000_0000_7FFF_FFFF,
    0x0000_0000_0000_0001, 0x0000_0000_FFFF_FFFF, 0x0000_0001_0000_0001, 0x0000_0001_0000_0001,
    0x0000_0000_0000_0001, 0x0000_0000_0000_0001, 0x0000_0000_0000_0001, 0x0000_0001_0000_0000,
    0x0000_0001_0000_0000, 0xFFFF_FFFF_0000_0000, 0x8000_0000_0000_0000, 0x0000_0000_FFFF_FFFF,
    0x0000_0000_0000_0001, 0x7FFF_FFFF_FFFF_FFFF, 0x7FFF_FFFF_FFFF_FFFF, 0x8000_0000_0000_0000,
    0x0000_0000_0000_0002, 0x0000_0001_0000_0000, 0x8000_0000_0000_0000, 0x1234_5678_9ABC_DEF1,
    0x5555_5555_5555_5555, 0x5555_5555_5555_5555, 0xAAAA_AAAA_AAAA_AAAA, 0xAAAA_AAAA_AAAA_AAAB,
    0x0000_0000_FFFF_FFFF, 0xFFFF_FFFF_0000_0000, 0x0000_0000_0001_0000, 0x0000_FFFF_FFFF_0001,
    0x0000_0000_C000_0000, 0x0000_0000_8000_0000, 0x0000_0001_0000_0000, 0x4000_0000_0000_0000,
    0x0000_0000_0000_0002, 0x0000_0000_0000_0002, 0xFFFF_FFFE_0000_0001, 0x0000_0000_8000_0000,
    0x0000_0000_0000_0003, 0x0000_0000_0000_0002, 0x0000_0000_0000_0001, 0x0000_0000_0000_FFFF,
    0xFEDC_BA98_7654_3210, 0x1234_5678_9ABC_DEF0, 0x0123_4567_89AB_CDEF, 0xDEAD_BEEF_CAFE_BABE,
    0x0000_00FF_FFFF_FFFF, 0x8000_0000_8000_0000, 0x1234_5678_9ABC_DEF0, 0xFFFF_FFFF_FFFF_FFFE,
]

VECTOR_B_U32: list[int] = [
    0x0000_0000, 0x0000_0001, 0x0000_0000, 0x0000_0001,
    0x0000_0000, 0xFFFF_FFFF, 0x0000_0001, 0xFFFF_FFFF,
    0x0000_0001, 0xFFFF_FFFF, 0xFFFF_FFFF, 0x8000_0000,
    0x0000_0001, 0x8000_0000, 0x0000_0000, 0x7FFF_FFFF,
    0x0000_0001, 0xFFFF_FFFF, 0x8000_0000, 0x0000_0001,
    0x0000_0001, 0x0000_0001, 0x0000_0001, 0xFFFF_FFFF,
    0x0000_0000, 0x0000_0001, 0xFFFF_FFFF, 0x8000_0000,
    0x0000_0001, 0x8000_0000, 0x7FFF_FFFF, 0xFFFF_FFFF,
    0x0000_0002, 0x7FFF_FFFF, 0x8000_0000, 0x9ABC_DEF1,
    0x5555_5555, 0x5555_5555, 0xAAAA_AAAA, 0xAAAA_AAAB,
    0xFFFF_FFFF, 0x0000_0002, 0x0001_0000, 0xFFFF_0001,
    0xC000_0000, 0x4000_0000, 0x0000_0001, 0x8000_0000,
    0x0000_0002, 0x0000_0002, 0xFFFF_FFFF, 0x8000_0000,
    0x0000_0003, 0x0000_0002, 0x0000_0001, 0x0000_FFFF,
    0x7654_3210, 0x9ABC_DEF0, 0x89AB_CDEF, 0xCAFE_BABE,
    0xFFFF_FFFF, 0x8000_0000, 0x9ABC_DEF0, 0xFFFF_FFFE,
]

def _vector_3op_test(name: str, expected: list[int], a: list[int], b: list[int], fn: Callable[[StdLib, VRegs, VRegs, VRegs], Any]) -> None:
    """Runs fn(std, vdst, v_a, v_b) in one wave. Lane i loads the u64 values a[i] and b[i] into v_a and v_b and its vdst must be expected[i]."""
    assert len(expected) == len(a) == len(b) == 64

    def kernel(I: CDNA3Kernel) -> None:
        out_ptr: SRegs = I.s.alloc(2, align=2)
        a_ptr: SRegs = I.s.alloc(2, align=2)
        b_ptr: SRegs = I.s.alloc(2, align=2)
        I.function.ld_ptr64("out_ptr", sdst=out_ptr, kargptr=I.kargptr)
        I.function.ld_ptr64_const("a_ptr", sdst=a_ptr, kargptr=I.kargptr)
        I.function.ld_ptr64_const("b_ptr", sdst=b_ptr, kargptr=I.kargptr)
        I.s_waitcnt(lgkmcnt(0))

        vaddr: VReg = I.v.alloc()
        vdst: VRegs = I.v.alloc(2, align=2)
        v_a: VRegs = I.v.alloc(2, align=2)
        v_b: VRegs = I.v.alloc(2, align=2)
        I.v_lshlrev_b32(vaddr, 3, I.tid[0]) # vaddr = tid*8
        I.global_load_dwordx2(v_a, vaddr, a_ptr) # v_a = a[tid]
        I.global_load_dwordx2(v_b, vaddr, b_ptr) # v_b = b[tid]
        I.s_waitcnt(vmcnt(0))
        fn(I.std, vdst, v_a, v_b)
        I.global_store_dwordx2(vaddr, vdst, out_ptr) # out[tid] = vdst
        I.s_endpgm()

    host_a: ctypes.Array[ctypes.c_uint64] = (ctypes.c_uint64 * 64)(*a)
    host_b: ctypes.Array[ctypes.c_uint64] = (ctypes.c_uint64 * 64)(*b)
    host_out: ctypes.Array[ctypes.c_uint64] = (ctypes.c_uint64 * 64)()
    num_bytes: int = ctypes.sizeof(host_out)
    ka_a: DeviceArray = hip_check(hip.hipMalloc(num_bytes))
    ka_b: DeviceArray = hip_check(hip.hipMalloc(num_bytes))
    ka_out: DeviceArray = hip_check(hip.hipMalloc(num_bytes))
    hip_check(hip.hipMemcpy(ka_a, ctypes.addressof(host_a), num_bytes, hip.hipMemcpyKind.hipMemcpyHostToDevice))
    hip_check(hip.hipMemcpy(ka_b, ctypes.addressof(host_b), num_bytes, hip.hipMemcpyKind.hipMemcpyHostToDevice))

    _KERNEL_CACHE.cdna3(func_name=name, build=kernel)((1, 1, 1), (64, 1, 1), ka_out, ka_a, ka_b)

    hip_check(hip.hipMemcpy(ctypes.addressof(host_out), ka_out, num_bytes, hip.hipMemcpyKind.hipMemcpyDeviceToHost))
    hip_check(hip.hipFree(ka_a))
    hip_check(hip.hipFree(ka_b))
    hip_check(hip.hipFree(ka_out))

    for lane in range(64):
        assert host_out[lane] == expected[lane], f"lane {lane}: a {a[lane]:#x} b {b[lane]:#x}: {host_out[lane]:#x} expected {expected[lane]:#x}"

def test_v_add_u64() -> None:
    expected: list[int] = [ref_add_u64(a, b) for a, b in zip(VECTOR_A_U64, VECTOR_B_U64)]
    _vector_3op_test("test_v_add_u64", expected, VECTOR_A_U64, VECTOR_B_U64, lambda std, vdst, src0, src1: std.v_add_u64(vdst, src0, src1))

def test_v_add_u64_u32() -> None:
    expected: list[int] = [ref_add_u64_u32(a, b) for a, b in zip(VECTOR_A_U64, VECTOR_B_U32)]
    _vector_3op_test("test_v_add_u64_u32", expected, VECTOR_A_U64, VECTOR_B_U32, lambda std, vdst, src0, src1: std.v_add_u64_u32(vdst, src0, src1[0])) # b is u32, src1[0]

def test_v_sub_u64() -> None:
    expected: list[int] = [ref_sub_u64(a, b) for a, b in zip(VECTOR_A_U64, VECTOR_B_U64)]
    _vector_3op_test("test_v_sub_u64", expected, VECTOR_A_U64, VECTOR_B_U64, lambda std, vdst, src0, src1: std.v_sub_u64(vdst, src0, src1))

def test_v_sub_u64_u32() -> None:
    expected: list[int] = [ref_sub_u64_u32(a, b) for a, b in zip(VECTOR_A_U64, VECTOR_B_U32)]
    _vector_3op_test("test_v_sub_u64_u32", expected, VECTOR_A_U64, VECTOR_B_U32, lambda std, vdst, src0, src1: std.v_sub_u64_u32(vdst, src0, src1[0])) # b is u32, src1[0]

# ===========================================================================
# uint_div (u32 / u32)
# ===========================================================================
# uint_div estimates the quotient with a float reciprocal and corrects it at most twice (Rodeheffer, "Software Integer Division").
# x close to 0xFFFF_FFFF with y = 0x1_0001 or y = 2**k - 1 needs both corrections. y = 0 is not defined.
DIV_X: list[int] = [0, 1, 0x7FFF_FFFF, 0x8000_0000, 0xFFFF_FFFE, 0xFFFF_FFFF, 0x1234_5678]
DIV_Y: list[int] = [1, 2, 3, 0xFFFF, 0x1_0001, 0x1FF_FFFF, 0x7FFF_FFFF, 0x8000_0000, 0x8000_0001, 0xFFFF_FFFE, 0xFFFF_FFFF]

@pytest.mark.parametrize("x", DIV_X)
@pytest.mark.parametrize("y", DIV_Y)
def test_uint_div(x: int, y: int) -> None:
    def kernel(I: CDNA3Kernel) -> None:
        out_ptr: SRegs = I.s.alloc(2, align=2)
        s_x: SReg = I.s.alloc()
        s_y: SReg = I.s.alloc()
        I.function.ld_ptr64("out_ptr", sdst=out_ptr, kargptr=I.kargptr)
        I.function.ld_int32("x", sdst=s_x, kargptr=I.kargptr)
        I.function.ld_int32("y", sdst=s_y, kargptr=I.kargptr)
        I.s_waitcnt(lgkmcnt(0))

        quotient: SReg = I.s.alloc()
        stmp: SReg = I.s.alloc()
        vtmp4: VRegs = I.v.alloc(4, align=2)
        I.std.uint_div(quotient, s_x, s_y, stmp, vtmp4)
        I.s_store_dword(quotient, out_ptr, 0)
        I.s_waitcnt(lgkmcnt(0))
        I.std.scalar_writeback()
        I.s_endpgm()

    host_out: ctypes.c_uint32 = ctypes.c_uint32(0)
    ka_out: DeviceArray = hip_check(hip.hipMalloc(ctypes.sizeof(host_out)))
    _KERNEL_CACHE.cdna3(func_name="test_uint_div", build=kernel)((1, 1, 1), (64, 1, 1), ka_out, ctypes.c_uint32(x), ctypes.c_uint32(y))
    hip_check(hip.hipMemcpy(ctypes.addressof(host_out), ka_out, ctypes.sizeof(host_out), hip.hipMemcpyKind.hipMemcpyDeviceToHost))
    hip_check(hip.hipFree(ka_out))

    assert host_out.value == x // y, f"{x:#x} / {y:#x}: {host_out.value:#x} expected {x // y:#x}"

# ===========================================================================
# IB_STS counters: get_vmcnt / get_lgkmcnt / get_exptcnt
# ===========================================================================
# CDNA3 and CDNA4 spec 5.8, Table 20: VM_CNT is IB_STS 23:22 and 3:0, LGKM_CNT is 11:8. CDNA3 also has EXP_CNT in 6:4, it is unused on CDNA4.
def ref_vm_cnt(ib_sts: int) -> int:
    return ((ib_sts >> 22) & 0x3) << 4 | (ib_sts & 0xF)
def ref_lgkm_cnt(ib_sts: int) -> int:
    return (ib_sts >> 8) & 0xF

def test_ib_sts_hwreg() -> None:
    assert vmcnt_hwreg_lo().eval() == "hwreg(HW_REG_IB_STS, 0, 4)"
    assert vmcnt_hwreg_hi().eval() == "hwreg(HW_REG_IB_STS, 22, 2)"
    assert expcnt_hwreg().eval() == "hwreg(HW_REG_IB_STS, 4, 3)"
    assert lgkmcnt_hwreg().eval() == "hwreg(HW_REG_IB_STS, 8, 4)"

def _ib_sts_cnt(name: str, issue: Callable[[CDNA3Kernel, SRegs], Any], get_cnt: Callable[[StdLib, SReg, SReg], Any]) -> list[int]:
    """Reads a counter with get_cnt(std, sdst, stmp) before issue(I, out_ptr), right after it and after s_waitcnt of 0.
    Returns [idle, IB_STS before pending, pending, IB_STS after pending, done]. Both IB_STS are the whole register."""
    def kernel(I: CDNA3Kernel) -> None:
        out_ptr: SRegs = I.s.alloc(2, align=2)
        I.function.ld_ptr64("out_ptr", sdst=out_ptr, kargptr=I.kargptr)
        I.s_waitcnt(lgkmcnt(0))

        idle: SReg = I.s.alloc()
        ib_sts_before: SReg = I.s.alloc()
        pending: SReg = I.s.alloc()
        ib_sts_after: SReg = I.s.alloc()
        done: SReg = I.s.alloc()
        stmp: SReg = I.s.alloc()

        get_cnt(I.std, idle, stmp)
        issue(I, out_ptr)
        I.s_getreg_b32(ib_sts_before, HwReg(HwRegId.IbSTS))
        get_cnt(I.std, pending, stmp)
        I.s_getreg_b32(ib_sts_after, HwReg(HwRegId.IbSTS))
        I.s_waitcnt(lgkmcnt(0) & vmcnt(0))
        get_cnt(I.std, done, stmp)

        for i, sdata in enumerate([idle, ib_sts_before, pending, ib_sts_after, done]):
            I.s_store_dword(sdata, out_ptr, i*4)
        I.s_waitcnt(lgkmcnt(0))
        I.std.scalar_writeback()
        I.s_endpgm()

    host_out: ctypes.Array[ctypes.c_uint32] = (ctypes.c_uint32 * 5)()
    ka_out: DeviceArray = hip_check(hip.hipMalloc(ctypes.sizeof(host_out)))
    hip_check(hip.hipMemsetD8(ka_out, 0xFF, ctypes.sizeof(host_out)))
    _KERNEL_CACHE.cdna3(func_name=name, build=kernel)((1, 1, 1), (64, 1, 1), ka_out)
    hip_check(hip.hipMemcpy(ctypes.addressof(host_out), ka_out, ctypes.sizeof(host_out), hip.hipMemcpyKind.hipMemcpyDeviceToHost))
    hip_check(hip.hipFree(ka_out))
    return list(host_out)

# a counter only goes up when an instruction is issued, so between the two IB_STS reads it can only go down:
# ref(IB_STS after) <= pending <= ref(IB_STS before) <= issued instructions

@pytest.mark.parametrize("num_loads", [1, 15, 16, 40, 63])
def test_get_vmcnt(num_loads: int) -> None:
    def issue(I: CDNA3Kernel, out_ptr: SRegs) -> None:
        vaddr: VReg = I.v.alloc()
        vdst: VRegs = I.v.alloc(num_loads, array=True)
        I.v_mov_b32(vaddr, 0)
        for i in range(num_loads):
            I.global_load_dword(vdst[i], vaddr, out_ptr) # every lane loads out[0], VM_CNT += 1

    idle, ib_sts_before, pending, ib_sts_after, done = _ib_sts_cnt(f"test_get_vmcnt_{num_loads}", issue, lambda std, sdst, stmp: std.get_vmcnt(sdst, stmp))
    before: int = ref_vm_cnt(ib_sts_before)
    after: int = ref_vm_cnt(ib_sts_after)
    assert idle == 0 # no VMEM instruction issued yet
    assert pending <= before <= num_loads
    if before >> 4 == after >> 4: # get_vmcnt is only exact if VM_CNT[5:4] does not change between its two reads
        assert after <= pending
    assert done == 0 # s_waitcnt(vmcnt(0))

@pytest.mark.parametrize("num_loads", [1, 8, 14])
def test_get_lgkmcnt(num_loads: int) -> None:
    assert num_loads < 15 # lgkmcnt is 4bit
    def issue(I: CDNA3Kernel, out_ptr: SRegs) -> None:
        sdst: SRegs = I.s.alloc(num_loads, array=True)
        for i in range(num_loads):
            I.s_load_dword(sdst[i], out_ptr, 0) # LGKM_CNT += 1 for a one dword scalar load

    idle, ib_sts_before, pending, ib_sts_after, done = _ib_sts_cnt(f"test_get_lgkmcnt_{num_loads}", issue, lambda std, sdst, stmp: std.get_lgkmcnt(sdst))
    assert idle == 0 # after s_waitcnt(lgkmcnt(0))
    assert ref_lgkm_cnt(ib_sts_after) <= pending <= ref_lgkm_cnt(ib_sts_before) <= num_loads
    assert done == 0 # s_waitcnt(lgkmcnt(0))

@pytest.mark.arch("gfx942") # EXP_CNT is unused on CDNA4
def test_get_exptcnt() -> None:
    # EXP_CNT only counts GDS instructions. Pending scalar and vector loads next to it in IB_STS must not show up
    def issue(I: CDNA3Kernel, out_ptr: SRegs) -> None:
        sdst: SRegs = I.s.alloc(14, array=True)
        vaddr: VReg = I.v.alloc()
        vdst: VRegs = I.v.alloc(15, array=True)
        I.v_mov_b32(vaddr, 0)
        for i in range(15):
            I.global_load_dword(vdst[i], vaddr, out_ptr) # VM_CNT += 1
        for i in range(14):
            I.s_load_dword(sdst[i], out_ptr, 0) # LGKM_CNT += 1

    idle, _, pending, _, done = _ib_sts_cnt("test_get_exptcnt", issue, lambda std, sdst, stmp: std.get_exptcnt(sdst))
    assert idle == 0
    assert pending == 0
    assert done == 0

# ===========================================================================
# xcc_id
# ===========================================================================
def test_xcc_id() -> None:
    """One block per CU stores the ID of the XCC it runs on. There can't be more IDs than XCCs."""
    def kernel(I: CDNA3Kernel) -> None:
        out_ptr: SRegs = I.s.alloc(2, align=2)
        I.function.ld_ptr64("out_ptr", sdst=out_ptr, kargptr=I.kargptr)
        I.s_waitcnt(lgkmcnt(0))

        sdst: SReg = I.s.alloc()
        soffset: SReg = I.s.alloc()
        I.std.xcc_id(sdst)
        I.s_lshl_b32(soffset, I.bid[0], 2)
        I.s_store_dword(sdst, out_ptr, soffset) # out[block] = xcc_id
        I.s_waitcnt(lgkmcnt(0))
        I.std.scalar_writeback()
        I.s_endpgm()

    num_blocks: int = get_CUs()
    host_out: ctypes.Array[ctypes.c_uint32] = (ctypes.c_uint32 * num_blocks)()
    ka_out: DeviceArray = hip_check(hip.hipMalloc(ctypes.sizeof(host_out)))
    hip_check(hip.hipMemsetD8(ka_out, 0xFF, ctypes.sizeof(host_out)))
    _KERNEL_CACHE.cdna3(func_name="test_xcc_id", build=kernel)((num_blocks, 1, 1), (64, 1, 1), ka_out)
    hip_check(hip.hipMemcpy(ctypes.addressof(host_out), ka_out, ctypes.sizeof(host_out), hip.hipMemcpyKind.hipMemcpyDeviceToHost))
    hip_check(hip.hipFree(ka_out))

    xcc_ids: set[int] = set(host_out)
    num_xccs: int = get_XCCs()
    assert len(xcc_ids) <= num_xccs, f"{len(xcc_ids)} IDs on {num_xccs} XCCs: {sorted(xcc_ids)}"
    if num_xccs > 1:
        assert len(xcc_ids) > 1, f"all {num_blocks} blocks report XCC_ID {xcc_ids}" # the blocks are spread over the XCCs

# ===========================================================================
# HW_ID fields: wave_id / simd_id / pipe_id / cu_id / sh_id / se_id / tg_id / vm_id / queue_id / state_id / me_id
# ===========================================================================
# CDNA3 and CDNA4 spec 3.12, Table 6: field, StdLib helper, hwreg helper, offset, size
type HwIdField = tuple[str, Callable[[StdLib, SReg], Any], Callable[[], HwReg], int, int]
HW_ID_FIELDS: list[HwIdField] = [
    ("WAVE_ID",  StdLib.wave_id,  wave_hwreg,   0, 4),
    ("SIMD_ID",  StdLib.simd_id,  simd_hwreg,   4, 2),
    ("PIPE_ID",  StdLib.pipe_id,  pipe_hwreg,   6, 2),
    ("CU_ID",    StdLib.cu_id,    cu_hwreg,     8, 4),
    ("SH_ID",    StdLib.sh_id,    sh_hwreg,    12, 1),
    ("SE_ID",    StdLib.se_id,    se_hwreg,    13, 3),
    ("TG_ID",    StdLib.tg_id,    tg_hwreg,    16, 4),
    ("VM_ID",    StdLib.vm_id,    vm_hwreg,    20, 4),
    ("QUEUE_ID", StdLib.queue_id, queue_hwreg, 24, 3),
    ("STATE_ID", StdLib.state_id, state_hwreg, 27, 3),
    ("ME_ID",    StdLib.me_id,    me_hwreg,    30, 2),
]

def test_hw_id_hwreg() -> None:
    next_offset: int = 0
    for name, _, hwreg, offset, size in HW_ID_FIELDS:
        assert hwreg().eval() == f"hwreg(HW_REG_HW_ID, {offset}, {size})", name
        assert offset == next_offset, f"gap or overlap before {name}"
        next_offset += size
    assert next_offset == 32 # the fields cover the whole register

def _hw_id_per_block(name: str, fields: list[HwIdField], ref_hwreg: HwReg) -> list[list[int]]:
    """Runs one wave per CU that reads the fields one by one with the StdLib helpers and then ref_hwreg, one read that covers all of them, as the reference.
    Returns per block the field values followed by the reference value."""
    dwords_per_block: int = len(fields) + 1
    assert dwords_per_block < 15 # pending s_store_dword, lgkmcnt is 4bit

    def kernel(I: CDNA3Kernel) -> None:
        out_ptr: SRegs = I.s.alloc(2, align=2)
        I.function.ld_ptr64("out_ptr", sdst=out_ptr, kargptr=I.kargptr)
        I.s_waitcnt(lgkmcnt(0))

        sdst: SReg = I.s.alloc()
        I.s_mul_i32(sdst, I.bid[0], dwords_per_block*4)
        I.std.s_add_u64_u32(out_ptr, out_ptr, sdst) # out_ptr += block * bytes per block

        for i, (_, fn, _, _, _) in enumerate(fields):
            fn(I.std, sdst)
            I.s_store_dword(sdst, out_ptr, i*4)
        I.s_getreg_b32(sdst, ref_hwreg)
        I.s_store_dword(sdst, out_ptr, len(fields)*4)
        I.s_waitcnt(lgkmcnt(0))
        I.std.scalar_writeback()
        I.s_endpgm()

    num_blocks: int = get_CUs()
    host_out: ctypes.Array[ctypes.c_uint32] = (ctypes.c_uint32 * (num_blocks * dwords_per_block))()
    ka_out: DeviceArray = hip_check(hip.hipMalloc(ctypes.sizeof(host_out)))
    hip_check(hip.hipMemsetD8(ka_out, 0xFF, ctypes.sizeof(host_out)))
    _KERNEL_CACHE.cdna3(func_name=name, build=kernel)((num_blocks, 1, 1), (64, 1, 1), ka_out)
    hip_check(hip.hipMemcpy(ctypes.addressof(host_out), ka_out, ctypes.sizeof(host_out), hip.hipMemcpyKind.hipMemcpyDeviceToHost))
    hip_check(hip.hipFree(ka_out))
    return [host_out[block*dwords_per_block:(block + 1)*dwords_per_block] for block in range(num_blocks)]

@pytest.mark.skipif(RUNNING_ON_ROCJITSU, reason="rocjitsu can't read the whole HW_ID register")
@pytest.mark.parametrize("field", HW_ID_FIELDS, ids=[name for name, _, _, _, _ in HW_ID_FIELDS])
def test_hw_id_field(field: HwIdField) -> None:
    """The field read with its helper has to match its bits of the whole register."""
    name, _, _, offset, size = field
    for block, (value, hw_id) in enumerate(_hw_id_per_block(f"test_hw_id_field_{name}", [field], HwReg(HwRegId.HwId))):
        expected: int = (hw_id >> offset) & ((1 << size) - 1)
        assert value == expected, f"block {block} {name}: {value:#x} expected {expected:#x}, HW_ID {hw_id:#x}"

# the two ranges of HW_ID that rocjitsu can read: {SIMD_ID, WAVE_ID} and {SE_ID, SH_ID, CU_ID}
@pytest.mark.parametrize("first, last", [("WAVE_ID", "SIMD_ID"), ("CU_ID", "SE_ID")])
def test_hw_id_fields(first: str, last: str) -> None:
    """The fields first..last read one by one have to match one read of all of them."""
    names: list[str] = [name for name, _, _, _, _ in HW_ID_FIELDS]
    fields: list[HwIdField] = HW_ID_FIELDS[names.index(first):names.index(last) + 1]
    offset: int = fields[0][3]
    size: int = sum(field_size for _, _, _, _, field_size in fields)

    cu_ids: set[int] = set()
    for block, values in enumerate(_hw_id_per_block(f"test_hw_id_fields_{first}_{last}", fields, HwReg(HwRegId.HwId, offset, size))):
        concat: int = 0
        for (name, _, _, field_offset, _), value in zip(fields, values):
            if name == "CU_ID":
                cu_ids.add(value)
            concat |= value << (field_offset - offset)
        assert concat == values[-1], f"block {block}: fields {concat:#x} read at once {values[-1]:#x}"

    if cu_ids:
        assert len(cu_ids) > 1, f"all blocks report CU_ID {cu_ids}" # the blocks are spread over the CUs

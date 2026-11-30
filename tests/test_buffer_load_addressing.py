# Copyright Advanced Micro Devices, Inc.
# SPDX-License-Identifier: MIT

import pytest

pytestmark = pytest.mark.arch("gfx9")

from typing import Callable
from samples.cdna3.buffer_load_addressing import buffer_load_addressing, Result, ResultType
from superasm.gen.cdna3_isa import lgkmcnt, OFF
from superasm.rtc.hip_utils import hip_check, get_CUs, RUNNING_ON_ROCJITSU
from superasm.rtc.hip_utils import hip, DeviceArray
from superasm.std.cdna3.mubuf import mubuf_host, BufSrd, AddTID
from superasm.experimental.kernel_executer import CDNA3Executer
from superasm.experimental.pytest_utils import PyTestCache, PyTestFunction

import ctypes

# https://github.com/ROCm/rocm-systems/blob/develop/emulation/rocjitsu/lib/rocjitsu/src/rocjitsu/isa/arch/amdgpu/shared/addr_calc_buffer.h#L48

def _addr(idxen: bool, offen: bool, add_tid: bool, base: int, stride: int, soffset: int, vindex: Callable[[int], int], voffset: Callable[[int], int], ioffset: int = 0) -> list[int]:
    return [base + soffset + ioffset + (voffset(tid) if offen else 0) + ((vindex(tid) if idxen else 0) + (tid if add_tid else 0))*stride for tid in range(64)]

def _addr_masked(idxen: bool, offen: bool, add_tid: bool, base: int, stride: int, soffset: int, vindex: Callable[[int], int], voffset: Callable[[int], int], ioffset: int = 0) -> list[int]:
    return [base + soffset + ioffset + (((voffset(tid) if offen else 0) + ((vindex(tid) if idxen else 0) + (tid if add_tid else 0))*stride) & 0xFFFFFFFF) for tid in range(64)]

def _oob(addr: list[int], lane: int) -> list[int]:
    oob_addr: list[int] = addr[:lane] + [0] * (64-lane)
    assert len(oob_addr) == 64
    return oob_addr

def _check_results(result: Result, ref_addr: list[int], buffer_load_ref: list[int] | None = None):
    vaddr_global_load: list[int] = list(result.vaddr_global_load)
    vdst_global_load: list[int] = list(result.vdst_global_load)
    vdst_buffer_load: list[int] = list(result.vdst_buffer_load)
    assert len(vaddr_global_load) == 64
    assert len(vdst_global_load) == 64
    assert len(vdst_buffer_load) == 64

    vaddr_global_load_divergent: int = 0
    vdst_global_load_divergent: int = 0
    vdst_buffer_load_divergent: int = 0

    if buffer_load_ref == None:
        buffer_load_ref = ref_addr

    assert len(ref_addr) == 64
    assert len(buffer_load_ref) == 64

    for lane in range(64):
        if vaddr_global_load[lane] != ref_addr[lane]:
            print(f"vaddr_global_load[{lane}] != ref_addr[{lane}]: {vaddr_global_load[lane]:#x}|{vaddr_global_load[lane]} != {ref_addr[lane]:#x}|{ref_addr[lane]}: diff {vaddr_global_load[lane]-ref_addr[lane]}")
            vaddr_global_load_divergent += 1
        if vdst_global_load[lane] != ref_addr[lane]:
            print(f"vdst_global_load[{lane}] != ref_addr[{lane}]: {vdst_global_load[lane]:#x}|{vdst_global_load[lane]} != {ref_addr[lane]:#x}|{ref_addr[lane]}: diff {vdst_global_load[lane]-ref_addr[lane]}")
            vdst_global_load_divergent += 1
        if vdst_buffer_load[lane] != buffer_load_ref[lane]:
            print(f"vdst_buffer_load[{lane}] != buffer_load_ref[{lane}]: {vdst_buffer_load[lane]:#x}|{vdst_buffer_load[lane]} != {buffer_load_ref[lane]:#x}|{buffer_load_ref[lane]}: diff {vdst_buffer_load[lane]-buffer_load_ref[lane]}")
            vdst_buffer_load_divergent += 1
            #assert result.lane == lane

    assert vaddr_global_load_divergent == 0, "vaddr_global_load diverged"
    assert vdst_global_load_divergent == 0, "vdst_global_load diverged"
    assert vdst_buffer_load_divergent == 0, "vdst_buffer_load diverged"

import pytest

class SharedState:
    def __init__(self) -> None:
        self.boundary = 4*1024*1024*1024
        self.buffer_size_bytes: int = 5*1024*1024*1024
        self.kernels: PyTestCache = PyTestCache()

    def init_addr_buffer(self):
        # we allocate a buffer bigger than 4GiB to exeed 32bit per-lane addressing, let say 5GiB
        self.ka_buffer_ptr64: DeviceArray = hip_check(hip.hipMalloc(self.buffer_size_bytes))
        self.buffer_ptr64: int = int(self.ka_buffer_ptr64)
        self.boundary_ptr64: int = self.buffer_ptr64 + self.boundary
        print(f"buffer_ptr64 {self.buffer_ptr64:#x} boundary_ptr64 {self.boundary_ptr64:#x}")

        def check_result(addr: int):
            u64value: ctypes.c_uint64 = ctypes.c_uint64(0)
            hip_check(hip.hipMemcpy(
                ctypes.addressof(u64value), addr,
                ctypes.sizeof(u64value),
                hip.hipMemcpyKind.hipMemcpyDeviceToHost))
            assert u64value.value == addr, f"slot @ {addr:#x} holds {u64value.value:#x}, expected {addr:#x}"

        # small inline kernel to populate ka_buffer_ptr64 with its own address
        mubuf_stride_int: int = ctypes.sizeof(ctypes.c_uint64)
        num_bytes_per_wave: int = 64 * mubuf_stride_int
        # round the CU count down to a power of two, so it divides the buffer:
        #   gfx942: 304 CUs, bit_length 9 -> 1 << 8 = 256 blocks
        #   gfx950: 256 CUs, bit_length 9 -> 1 << 8 = 256 blocks
        num_blocks: int = 1 << (get_CUs().bit_length() - 1)
        assert self.buffer_size_bytes % num_blocks == 0
        assert self.buffer_size_bytes % num_bytes_per_wave == 0
        num_bytes_per_dispatch: int = self.buffer_size_bytes // num_blocks

        assert num_bytes_per_dispatch % num_bytes_per_wave == 0, f"per-CU span {num_bytes_per_dispatch} not divisible by wave step {num_bytes_per_wave} -> buffer will have gaps"
        assert num_bytes_per_dispatch <= 0xFFFFFFFF

        with CDNA3Executer(grid=(num_blocks, 1, 1), block=(64, 1, 1), args=[self.ka_buffer_ptr64]) as I:
            buffer_ptr64_start = I.s.alloc(2, align=2)
            buffer_ptr64_block_end = I.s.alloc(2)
            I.function.ld_ptr64("buffer_ptr64_start", buffer_ptr64_start, kargptr=I.kargptr)
            I.s_waitcnt(lgkmcnt(0))
            cu = I.bid[0]

            with I.s.alloc(2) as block_offset: # u64(u32 x u32) + u64 => u64 buffer_ptr64_start block offset
                I.s_mul_i32(block_offset[0], cu, num_bytes_per_dispatch)
                I.s_mul_hi_u32(block_offset[1], cu, num_bytes_per_dispatch)
                I.std.s_add_u64(buffer_ptr64_start, buffer_ptr64_start, block_offset) # buffer_ptr64_start += block * num_bytes_per_block
                I.std.s_add_u64_u32(buffer_ptr64_block_end, buffer_ptr64_start, num_bytes_per_dispatch)

            with I.v.alloc([1, 2]) as (tid_bytes, vaddr):
                I.v_mul_u32_u24(tid_bytes[0], mubuf_stride_int, I.tid[0]) # tid_bytes = tid * 8Byte
                loop = I.label("loop")
                I.v_mov_b64(vaddr, buffer_ptr64_start)
                I.std.v_add_u64_u32(vaddr, vaddr, tid_bytes[0]) # vaddr = buffer_ptr64_start + tid_bytes
                I.global_store_dwordx2(vaddr=vaddr, vdata=vaddr, saddr=OFF)
                I.std.s_add_u64_u32(buffer_ptr64_start, buffer_ptr64_start, num_bytes_per_wave)
                I.s_cmp_eq_u64(buffer_ptr64_start, buffer_ptr64_block_end)
                I.s_cbranch_scc0(loop)

            I.s_endpgm()

        check_result(self.buffer_ptr64)
        check_result(self.buffer_ptr64 + 8)
        check_result(self.buffer_ptr64 + 16)
        check_result(self.buffer_ptr64 + 32)
        check_result(self.buffer_ptr64 + 512) # 1 wave
        check_result(self.buffer_ptr64 + 8 * 1024)
        check_result(self.buffer_ptr64 + 2*1024*1024*1024 + 1024) # somewhere half way
        check_result(self.buffer_ptr64 + 4*1024*1024*1024 + 8) # 32bit/4GiB border
        check_result(self.buffer_ptr64 + 5*1024*1024*1024 - 8) # last addr

    def free_buffer(self):
        hip_check(hip.hipFree(self.ka_buffer_ptr64))

@pytest.fixture(scope="session")
def shared():
    shared: SharedState = SharedState()
    shared.init_addr_buffer()
    yield shared
    shared.free_buffer()

def run_test_mubuf_load(cache: PyTestCache, ka_buffer_ptr64: DeviceArray, idxen: bool, offen: bool, vindex_as_tid: bool, voffset_as_tid_x_bytes:bool, num_records: int, voffset: int, vindex: int, soffset:int, stride: int, add_tid: bool = False) -> tuple[ResultType, Result, list[int]]:
    assert not (vindex_as_tid and vindex != 0)
    assert not (voffset_as_tid_x_bytes and voffset != 0)

    kernel_name: str = "buffer_load_addressing"
    if idxen:
        kernel_name += "_idxen"
    if offen:
        kernel_name += "_offen"
    if vindex_as_tid:
        kernel_name += "_vindex_as_tid"
    if voffset_as_tid_x_bytes:
        kernel_name += "_voffset_as_tid_x_bytes"
    if add_tid:
        kernel_name += "_add_tid"

    func: PyTestFunction = cache.add_kernel(kernel_name, buffer_load_addressing, vindex_as_tid=vindex_as_tid, voffset_as_tid_x_bytes=voffset_as_tid_x_bytes, idxen=1 if idxen else 0, offen=1 if offen else 0, add_tid=add_tid)

    ka_voffset: ctypes.c_uint32 = ctypes.c_uint32(voffset)
    ka_vindex: ctypes.c_uint32 = ctypes.c_uint32(vindex)
    ka_soffset: ctypes.c_uint32 = ctypes.c_uint32(soffset)
    ka_mubuf_stride: ctypes.c_uint32 = ctypes.c_uint32(stride)

    # ADDR = srsrc.Base + baseOffset(s_offset) + Ioffset + Voffset + srsrc.Stride * (Vindex + TID)
    # num_records: In units of: (inst_idxen == 1) ? Bytes : Stride
    ka_mubuf: BufSrd = mubuf_host(base=int(ka_buffer_ptr64), num_records=num_records, stride=stride, add_tid=AddTID.Enable if add_tid else AddTID.Disable)
    print(f"SQ_RSRC_BUF: {bytes(ka_mubuf).hex()}")

    calculated_addr: list[int] = _addr(
        idxen=idxen, offen=offen, add_tid=add_tid,
        base=int(ka_buffer_ptr64), stride=stride, soffset=soffset,
        vindex=lambda tid: tid if vindex_as_tid else vindex,
        voffset=lambda tid: tid*8 if voffset_as_tid_x_bytes else voffset)

    try:
        result_size_bytes: int = ctypes.sizeof(Result)
        ka_result_ptr64 = hip_check(hip.hipMalloc(result_size_bytes))
        hip_check(hip.hipMemsetD8(ka_result_ptr64, 0, result_size_bytes))

        func((1, 1, 1), (64, 1, 1),
            ka_voffset,
            ka_vindex,
            ka_mubuf_stride,
            ka_soffset,
            ka_mubuf,
            ka_buffer_ptr64,
            ka_result_ptr64
            )
        hip_check(hip.hipDeviceSynchronize())

        host_result: Result = Result()
        hip_check(hip.hipMemcpy(
            ctypes.addressof(host_result), ka_result_ptr64,
            result_size_bytes,
            hip.hipMemcpyKind.hipMemcpyDeviceToHost))
        result_type: ResultType = ResultType(host_result.type)
        print(f"{kernel_name} idxen {idxen} offen {offen} vindex_as_tid {vindex_as_tid} voffset_as_tid_x_bytes {voffset_as_tid_x_bytes} voffset {voffset} vindex {vindex} soffset {soffset} stride {stride} add_tid {add_tid} result: {result_type}")
        print(f"ka_buffer_ptr64\t {int(ka_buffer_ptr64):#x} [{int(ka_buffer_ptr64)}]")

        hip_check(hip.hipFree(ka_result_ptr64))
        ka_result_ptr64 = None

        assert result_type != ResultType.InvalidLaunch, "Invalid launch"

        print(f"{kernel_name} result: VOffset {host_result.VOffset} VIndex {host_result.VIndex} lane {host_result.lane} VCC {host_result.VCC:#x}:")

        return (result_type, host_result, calculated_addr)
    except RuntimeError as re:
        pytest.fail(f"Failure {type(re).__name__} raised: {re}")
    except Exception as ge:
        pytest.fail(f"Unexpected {type(ge).__name__} raised: {ge}")


"""
Private (Scratch) Buffer:
    Used when: AddTID==1 && IdxEn==0
    For this buffer, there is no range checking.
Raw Buffer:
    Used when: AddTID==0 && SWizzleEn==0 && IdxEn==0
    Out of Range if: (InstOffset + (OffEN ? vgpr_offset : 0)) >= NumRecords
Structured Buffer:
    Used when: AddTID==0 && Stride!=0 && IdxEn==1
    Out of Range if: Index(vgpr) >= NumRecords

num_records: In units of: (inst_idxen == 1) ? Bytes : Stride
const_stride:
    Stride of the record in bytes (0 to 16,383 bytes, or 0 to 262,143 bytes).
    Normally 14 bits, but is extended to 18-bits when:
    const_add_tid_enable = true used with MUBUF instructions which are not format types (or cache invalidate/WB).
    This is extension intended for use with scratch (private) buffers.
"""

def test_mubuf_load_idxen_offen_oob(shared: SharedState):
    # test num_records OoB behavior: cut off last quater of the wave
    # NOTE FW: this behavior contradicts the docs where 'num_records: In units of: (inst_idxen == 1) ? Bytes : Stride' the kernel has idxen==1, so it should be bytes
    # Though it's clear the unit is Strides (unit of VIndex), which makes sense: Out of Range if: Index(vgpr) >= NumRecords (StructuredBuffer)
    result_type, result, addr = run_test_mubuf_load(shared.kernels, ka_buffer_ptr64=shared.ka_buffer_ptr64, idxen=True, offen=True, vindex_as_tid=True, voffset_as_tid_x_bytes=False, num_records=48, voffset=0, vindex=0, soffset=0, stride=8)
    assert result_type == ResultType.DivergentLoadResult
    assert result.lane == 48
    _check_results(result, addr, _oob(addr, 48))

def test_mubuf_load_offen_oob(shared: SharedState):
    # test num_records OoB behavior: offen=1
    # ADDR = srsrc.Base + Voffset(tid*8) + srsrc.Stride * (0)
    result_type, result, addr = run_test_mubuf_load(shared.kernels, ka_buffer_ptr64=shared.ka_buffer_ptr64, idxen=False, offen=True, vindex_as_tid=False, voffset_as_tid_x_bytes=True, num_records=50*8, voffset=0, vindex=0, soffset=0, stride=0)
    assert result_type == ResultType.DivergentLoadResult
    assert result.lane == 50
    _check_results(result, addr, _oob(addr, 50))

def test_mubuf_load_idxen_offen_vindex_as_tid(shared: SharedState):
    # ADDR = srsrc.Base + Voffset(0) + srsrc.Stride(8) * Vindex(tid)
    result_type, result, addr = run_test_mubuf_load(shared.kernels, ka_buffer_ptr64=shared.ka_buffer_ptr64, idxen=True, offen=True, vindex_as_tid=True, voffset_as_tid_x_bytes=False, num_records=0xFFFFFFFF, voffset=0, vindex=0, soffset=0, stride=8)
    assert result_type == ResultType.Success
    _check_results(result, addr)

def test_mubuf_load_idxen_offen_vindex_as_tid_oob(shared: SharedState):
    # ADDR = srsrc.Base + Voffset(0) + srsrc.Stride(8) * Vindex(tid)
    result_type, result, addr = run_test_mubuf_load(shared.kernels, ka_buffer_ptr64=shared.ka_buffer_ptr64, idxen=True, offen=True, vindex_as_tid=True, voffset_as_tid_x_bytes=False, num_records=3, voffset=0, vindex=0, soffset=0, stride=8)
    assert result_type == ResultType.DivergentLoadResult
    assert result.lane == 3
    _check_results(result, addr, _oob(addr, 3))

def test_mubuf_load_idxen_offen_vindex_as_tid_soffset(shared: SharedState):
    # ADDR = srsrc.Base + Soffset(64*8) + Voffset(0) + srsrc.Stride(8) * Vindex(tid)
    result_type, result, addr = run_test_mubuf_load(shared.kernels, ka_buffer_ptr64=shared.ka_buffer_ptr64, idxen=True, offen=True, vindex_as_tid=True, voffset_as_tid_x_bytes=False, num_records=0xFFFFFFFF, voffset=0, vindex=0, soffset=64*8, stride=8)
    assert result_type == ResultType.Success
    _check_results(result, addr)

def test_mubuf_load_idxen_offen_vindex_as_tid_soffset_oob(shared: SharedState):
    # ADDR = srsrc.Base + Soffset(64*8) + Voffset(0) + srsrc.Stride(8) * Vindex(tid)
    result_type, result, addr = run_test_mubuf_load(shared.kernels, ka_buffer_ptr64=shared.ka_buffer_ptr64, idxen=True, offen=True, vindex_as_tid=True, voffset_as_tid_x_bytes=False, num_records=4, voffset=0, vindex=0, soffset=64*8, stride=8)
    assert result_type == ResultType.DivergentLoadResult
    assert result.lane == 4
    _check_results(result, addr, _oob(addr, 4))

def test_mubuf_load_idxen_offen_voffset_as_tid_x_bytes(shared: SharedState):
    # ADDR = srsrc.Base + Soffset(0) + Voffset(tid*8) + srsrc.Stride(8) * Vindex(0)
    result_type, result, addr = run_test_mubuf_load(shared.kernels, ka_buffer_ptr64=shared.ka_buffer_ptr64, idxen=True, offen=True, vindex_as_tid=False, voffset_as_tid_x_bytes=True, num_records=0xFFFFFFFF, voffset=0, vindex=0, soffset=0, stride=8)
    assert result_type == ResultType.Success
    _check_results(result, addr)

def test_mubuf_load_idxen_offen_voffset_as_tid_x_bytes_obb(shared: SharedState):
    # ADDR = srsrc.Base + Soffset(0) + Voffset(tid*8) + srsrc.Stride(8) * Vindex(7)
    result_type, result, addr = run_test_mubuf_load(shared.kernels, ka_buffer_ptr64=shared.ka_buffer_ptr64, idxen=True, offen=True, vindex_as_tid=False, voffset_as_tid_x_bytes=True, num_records=6, voffset=0, vindex=7, soffset=0, stride=8)
    assert result_type == ResultType.DivergentLoadResult
    assert result.lane == 0
    _check_results(result, addr, [0] * 64)

def test_mubuf_load_idxen_offen_14bit_stride(shared: SharedState):
    # large stride, but not max
    # ADDR = srsrc.Base + Voffset(tid*8) + srsrc.Stride(12*1024) * Vindex(1024)
    stride_14bit: int = 12*1024
    assert stride_14bit < 0x3fff
    result_type, result, addr = run_test_mubuf_load(shared.kernels, ka_buffer_ptr64=shared.ka_buffer_ptr64, idxen=True, offen=True, vindex_as_tid=False, voffset_as_tid_x_bytes=True, num_records=shared.buffer_size_bytes//stride_14bit, voffset=0, vindex=1024, soffset=0, stride=stride_14bit)
    assert result_type == ResultType.Success
    _check_results(result, addr)

def test_mubuf_load_idxen_offen_14bit_stride_max(shared: SharedState):
    # ADDR = srsrc.Base + Voffset(tid*8) + srsrc.Stride(0x3fff) * Vindex(1024)
    stride_14bit: int = (1 << 14) - 1
    assert stride_14bit == 0x3fff
    result_type, result, addr = run_test_mubuf_load(shared.kernels, ka_buffer_ptr64=shared.ka_buffer_ptr64, idxen=True, offen=True, vindex_as_tid=False, voffset_as_tid_x_bytes=True, num_records=shared.buffer_size_bytes//stride_14bit, voffset=0, vindex=1024, soffset=0, stride=stride_14bit)
    assert result_type == ResultType.Success
    _check_results(result, addr)

@pytest.mark.skipif(RUNNING_ON_ROCJITSU, reason="Fails on rocjitsu")
def test_mubuf_load_idxen_offen_32bit_vaddr_cutoff_vindex_as_tid(shared: SharedState):
    # Structured Buffer:
    #   Used when: AddTID==0 && Stride!=0 && IdxEn==1
    #   Out of Range if: Index(vgpr) >= NumRecords
    voffset: int = shared.boundary-8*32
    masked_addr: list[int] = _addr_masked(idxen=True, offen=True, add_tid=False, base=int(shared.ka_buffer_ptr64), stride=8, soffset=0, vindex=lambda tid: tid, voffset=lambda tid: voffset)
    # show that buffer_load_dword clamps 'Voffset + srsrc.Stride * (Vindex + TID)' to num_records bits (32)
    # ADDR = srsrc.Base + Voffset(4*1024*1024*1024-8*32) + srsrc.Stride(8) * Vindex(tid)
    # half divergent:base + tid*8 + 4*1024*1024*1024-8*32 => asserting lane is 64/2 == 32
    result_type, result, addr = run_test_mubuf_load(shared.kernels, ka_buffer_ptr64=shared.ka_buffer_ptr64, idxen=True, offen=True, vindex_as_tid=True, voffset_as_tid_x_bytes=False, num_records=0xFFFFFFFF, voffset=voffset, vindex=0, soffset=0, stride=8)
    assert result_type == ResultType.DivergentLoadResult
    _check_results(result, addr, masked_addr)
    assert result.lane == 32
    assert result.vaddr_global_load[32] == shared.boundary_ptr64
    assert shared.boundary_ptr64 == addr[32]
    assert result.vdst_buffer_load[32] == shared.buffer_ptr64

@pytest.mark.skipif(RUNNING_ON_ROCJITSU, reason="Fails on rocjitsu")
def test_mubuf_load_idxen_offen_32bit_vaddr_cutoff_voffset_as_tid_x_bytes(shared: SharedState):
    # Structured Buffer:
    #   Used when: AddTID==0 && Stride!=0 && IdxEn==1
    #   Out of Range if: Index(vgpr) >= NumRecords
    half_vindex_wave_boundary: int = (shared.boundary//8) - 29
    masked_addr: list[int] = _addr_masked(idxen=True, offen=True, add_tid=False, base=int(shared.ka_buffer_ptr64), stride=8, soffset=0, vindex=lambda tid: half_vindex_wave_boundary, voffset=lambda tid: tid*8)
    # NOTE: we set num_records=0xFFFFFFFF, so vindex is not capped / oob, so instead this tess shows that address where the offset component execeeds 32bit are masked and don't trigger OoB in this StructuredBuffer config
    # ADDR = srsrc.Base + Voffset(tid*8) + srsrc.Stride(8) * Vindex(boundary//8 - 29)
    result_type, result, addr = run_test_mubuf_load(shared.kernels, ka_buffer_ptr64=shared.ka_buffer_ptr64, idxen=True, offen=True, vindex_as_tid=False, voffset_as_tid_x_bytes=True, num_records=0xFFFFFFFF, voffset=0, vindex=half_vindex_wave_boundary, soffset=0, stride=8)
    assert result_type == ResultType.DivergentLoadResult
    _check_results(result, addr, masked_addr)
    assert result.lane == 29
    assert result.vdst_buffer_load[28] == shared.boundary_ptr64 - 8
    assert result.vaddr_global_load[29] == shared.boundary_ptr64

def test_mubuf_load_idxen_offen_32bit_vaddr_boundary_voffset_as_tid_x_bytes(shared: SharedState):
    # ADDR = srsrc.Base + Voffset(tid*8) + srsrc.Stride * Vindex(boundary//8 - 64) Vindex is in units of 8bytes
    last_vindex_wave_boundary: int = shared.boundary//8 - 64
    result_type, result, addr = run_test_mubuf_load(shared.kernels, ka_buffer_ptr64=shared.ka_buffer_ptr64, idxen=True, offen=True, vindex_as_tid=False, voffset_as_tid_x_bytes=True, num_records=0xFFFFFFFF, voffset=0, vindex=last_vindex_wave_boundary, soffset=0, stride=8)
    assert result_type == ResultType.Success
    _check_results(result, addr)

def test_mubuf_load_idxen_offen_32bit_vaddr_boundary_voffset(shared: SharedState):
    # last 32 bit addr: base + tid*8 + 4*1024*1024-8*64 (1 whole wave before boundary)
    result_type, result, addr = run_test_mubuf_load(shared.kernels, ka_buffer_ptr64=shared.ka_buffer_ptr64, idxen=True, offen=True, vindex_as_tid=True, voffset_as_tid_x_bytes=False, num_records=0xFFFFFFFF, voffset=shared.boundary-8*64, vindex=0, soffset=0, stride=8)
    assert result_type == ResultType.Success
    _check_results(result, addr)

def test_mubuf_load_offen_voffset_as_tid_x_bytes_18bit_stride_add_tid(shared: SharedState):
    # show that 18bit strides are supported
    # NOTE This is extension intended for use with scratch (private) buffers. => Used when: AddTID==1 && IdxEn==0. For this buffer, there is no range checking.
    # ADDR = srsrc.Base + Voffset(tid*8) + srsrc.Stride * (0 + TID)
    stride_18bit: int = 32 * 1024
    assert stride_18bit > 0x3fff # pick a stride greater 14bit, but not 0x3ffff, thats not multiple of 8!
    result_type, result, addr = run_test_mubuf_load(shared.kernels, ka_buffer_ptr64=shared.ka_buffer_ptr64, idxen=False, offen=True, vindex_as_tid=False, voffset_as_tid_x_bytes=True, num_records=0, voffset=0, vindex=0, soffset=0, stride=stride_18bit, add_tid=True)
    assert result_type == ResultType.Success
    _check_results(result, addr)
    assert result.VCC == 0

# NOTE FW: it seems add_tid_enable only works with idxen=0, need to clarify.
def test_mubuf_load_idxen_offen_voffset_as_tid_x_bytes_18bit_stride_add_tid(shared: SharedState):
    # Private (Scratch) Buffer:
    #     Used when: AddTID==1 && IdxEn==0
    #     For this buffer, there is no range checking.
    # Raw Buffer:
    #     Used when: AddTID==0 && SWizzleEn==0 && IdxEn==0
    #     Out of Range if: (InstOffset + (OffEN ? vgpr_offset : 0)) >= NumRecords
    # Structured Buffer:
    #     Used when: AddTID==0 && Stride!=0 && IdxEn==1
    #     Out of Range if: Index(vgpr) >= NumRecords

    stride: int = 32*1024
    vindex: int = 0
    # NOTE FW: we simulate addressing happening in HW, when add_tid=1, idxen must be 0, here we just swap them
    masked_addr: list[int] = _addr_masked(idxen=True, offen=True, add_tid=False, base=int(shared.ka_buffer_ptr64), stride=stride, soffset=0, vindex=lambda tid: vindex, voffset=lambda tid: tid*8)

    # test 18bit stride with add_tid and constant vindex, no oob
    # ADDR = srsrc.Base + Voffset(tid*8) + srsrc.Stride(32*1024) * (Vindex(vindex) + TID)
    result_type, result, addr = run_test_mubuf_load(shared.kernels, ka_buffer_ptr64=shared.ka_buffer_ptr64, idxen=True, offen=True, vindex_as_tid=False, voffset_as_tid_x_bytes=True, num_records=0xFFFFFFFF, voffset=0, vindex=vindex, soffset=0, stride=stride, add_tid=True)
    _check_results(result, addr, masked_addr)
    assert result_type == ResultType.DivergentLoadResult
    assert list(result.vdst_global_load) == addr
    assert list(result.vdst_buffer_load) == masked_addr

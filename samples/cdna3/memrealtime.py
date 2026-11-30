# Copyright Advanced Micro Devices, Inc.
# SPDX-License-Identifier: MIT

"""Times two regions of a kernel with s_memrealtime. The host reads the ticks of every wave.

python3 -m samples.cdna3.memrealtime
"""

import ctypes
import time
from statistics import median
from typing import Final

from superasm.gen.cdna3_isa import CDNA3, Function, kernel, lgkmcnt
from superasm.regs import SReg, SRegs, VReg, VRegs
from superasm.rtc.build_utils import build_kernel_func
from superasm.rtc.hip_utils import RUNNING_ON_ROCJITSU, DeviceArray, hip, hip_check, ticks_to_seconds
from superasm.std.cdna3.lib import StdLib
from superasm.std.gpr_allocator import SGprAllocator, VGprAllocator, sgpr_alloc, vgpr_alloc
from superasm.std.lds_allocator import Lds, LdsAllocator

WORKGROUP_SIZE: Final[int] = 256
WAVES_PER_BLOCK: Final[int] = WORKGROUP_SIZE // 64
READS: Final[int] = 8 # LDS reads per loop iteration

@kernel(workgroup_size=WORKGROUP_SIZE)
def memrealtime_regions(func: Function, iterations: int) -> None:
    """out[wave][region] = ticks (u64) of the wave in the region, wave = block * WAVES_PER_BLOCK + wave in block.

    Both regions read the same READS dwords from LDS, iterations times.
    Region 0 waits after every read. Region 1 waits once after all READS reads."""
    assert READS < 0xF, "region 1 has READS pending ds_read_b32. LGKM_CNT has 4 bits, its largest value is 0xf"
    I: CDNA3 = CDNA3(func)
    std: StdLib = StdLib(func)
    s: SGprAllocator = sgpr_alloc()
    v: VGprAllocator = vgpr_alloc()
    lds: LdsAllocator = LdsAllocator(size=64 * 1024, banks=32)

    # set by the ABI
    kargptr: SRegs = s.alloc(2, align=2, name="kargptr")
    bid_x: SReg = s.alloc(name="bid_x")
    tid: VReg = v.alloc(name="tid")

    # out_ptr = &out[wave]
    out_ptr: SRegs = s.alloc(2, align=2, name="out_ptr")
    wave: SReg = s.alloc(name="wave")
    s_tmp: SReg = s.alloc(name="s_tmp")
    func.ld_ptr64("out", out_ptr, kargptr)
    I.s_waitcnt(lgkmcnt(0))
    I.v_readfirstlane_b32(wave, tid) # tid of lane 0 is 64 * wave in block
    I.s_lshr_b32(wave, wave, 6)
    I.s_mul_i32(s_tmp, bid_x, WAVES_PER_BLOCK)
    I.s_add_u32(wave, wave, s_tmp)
    I.s_mul_i32(wave, wave, 16) # a wave has two u64 in out
    std.s_add_u64_u32(out_ptr, out_ptr, wave)

    data: Lds = lds.alloc(element_size=4, elements=READS * WORKGROUP_SIZE, name="data")
    lds_addr: VReg = v.alloc(name="lds_addr") # every thread reads its own dwords
    values: VRegs = v.alloc(READS, name="values")
    counter: SReg = s.alloc(name="counter")
    I.v_lshlrev_b32(lds_addr, 2, tid)

    def wait_per_read() -> None:
        I.s_mov_b32(counter, iterations)
        I.label("wait_per_read")
        for i in range(READS):
            I.ds_read_b32(values[i], lds_addr, data[i * WORKGROUP_SIZE])
            I.s_waitcnt(lgkmcnt(0))
        I.s_sub_u32(counter, counter, 1)
        I.s_cmp_gt_u32(counter, 0)
        I.s_cbranch_scc1("wait_per_read")

    def wait_once() -> None:
        I.s_mov_b32(counter, iterations)
        I.label("wait_once")
        for i in range(READS):
            I.ds_read_b32(values[i], lds_addr, data[i * WORKGROUP_SIZE])
        I.s_waitcnt(lgkmcnt(0))
        I.s_sub_u32(counter, counter, 1)
        I.s_cmp_gt_u32(counter, 0)
        I.s_cbranch_scc1("wait_once")

    begin: SRegs = s.alloc(2, align=2, name="begin")
    end: SRegs = s.alloc(2, align=2, name="end")
    ticks_0: SRegs = s.alloc(2, align=2, name="ticks_0")
    ticks_1: SRegs = s.alloc(2, align=2, name="ticks_1")
    std.memrealtime_region(ticks_0, begin, end, wait_per_read)
    std.memrealtime_region(ticks_1, begin, end, wait_once)

    I.s_store_dwordx2(ticks_0, out_ptr, 0)
    I.s_store_dwordx2(ticks_1, out_ptr, 8)
    I.s_waitcnt(lgkmcnt(0))
    std.scalar_writeback() # without it the host does not see the scalar stores

    func.set_lds_size(lds.max_allocated)
    I.s_endpgm()

def launch_memrealtime_regions(blocks: int, iterations: int) -> None:
    waves: int = blocks * WAVES_PER_BLOCK
    host_out = (ctypes.c_uint64 * (waves * 2))()
    gpu_out: DeviceArray = hip_check(hip.hipMalloc(ctypes.sizeof(host_out)))
    hip_check(hip.hipMemsetD8(gpu_out, 0, ctypes.sizeof(host_out)))
    _module, func = build_kernel_func(memrealtime_regions, iterations=iterations)
    start: float = time.perf_counter()
    func((blocks, 1, 1), (WORKGROUP_SIZE, 1, 1), gpu_out)
    hip_check(hip.hipDeviceSynchronize())
    launch_seconds: float = time.perf_counter() - start
    hip_check(hip.hipMemcpy(ctypes.addressof(host_out), gpu_out, ctypes.sizeof(host_out), hip.hipMemcpyKind.hipMemcpyDeviceToHost))
    hip_check(hip.hipFree(gpu_out))

    for region, name in enumerate(("wait per read", "wait once")):
        ticks: list[int] = list(host_out)[region::2] # one value per wave
        assert min(ticks) > 0, "a wave did not store its ticks, out_ptr is wrong"
        assert ticks_to_seconds(max(ticks)) < launch_seconds, "a region cannot take longer than the launch"
        ns_per_read: float = ticks_to_seconds(int(median(ticks))) * 1e9 / (iterations * READS)
        print(f"{name}: median {int(median(ticks))} ticks, min {min(ticks)}, max {max(ticks)}, {ns_per_read:.2f} ns per read")

if __name__ == "__main__":
    launch_memrealtime_regions(blocks=2 if RUNNING_ON_ROCJITSU else 1024, iterations=16 if RUNNING_ON_ROCJITSU else 4096)

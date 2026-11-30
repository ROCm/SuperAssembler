# Copyright Advanced Micro Devices, Inc.
# SPDX-License-Identifier: MIT

# Use this script together with 'Python + ROCgdb' compound launch.json config:
# Make sure your kernel is built using DbgOptions.EmitDwarfDebugLineInfo.
# Start debugging, then wait for the PID being printed on the console.
# Copy it to the 'pidToAttach' "Enter the process PID to attach to" prompt.
# Wait for both debuggers to attach. Then first in Python Debugger step through codegen phase.
# Then set breakpoint at superasm kernel instruction and switch to rocgdb to debug the kernel.

# VSCode/rocgdb watch helpers:
# print 64bit hex value from two sgprs: (unsigned long long)(unsigned)$s16<<32|(unsigned)$s17,x
# print 64bit int value from two vgprs at lane 0: (unsigned long long)(unsigned)$v4[0]<<32|(unsigned)$v5[0]
# ROCgdb:
# print LDS contents: -exec x/4xw local#0x400 at addr 0x400 4 words
# x/64uw local#0x0        unsigned decimal
# x/64dw local#0x0        signed decimal
# x/64fw local#0x0        float32
# x/64tw local#0x0        binary
# x/64ow local#0x0        octal

import sys
from pathlib import Path

WORKSPACE_ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(WORKSPACE_ROOT))

# Here follows some sample code that you can change to your own:
def buffer_init_sample():
    from superasm.rtc.hip_utils import hip_check, get_CUs
    from superasm.rtc.hip_utils import hip # type: ignore
    from superasm.gen.cdna3_isa import lgkmcnt, OFF
    from superasm.debuginfo import DbgOptions
    from superasm.experimental.kernel_executer import CDNA3Executer
    import ctypes

    # we allocate a buffer bigger than 4GiB to exeed 32bit per-lane addressing, let say 5GiB
    buffer_size_bytes: int = 5*1024*1024*1024
    ka_buffer_ptr64_start = hip_check(hip.hipMalloc(buffer_size_bytes))
    mubuf_stride_int: int = ctypes.sizeof(ctypes.c_uint64)

    # small inline kernel to populate ka_buffer_ptr64 with its own address
    num_bytes_per_wave: int = 64 * mubuf_stride_int
    num_CUs: int = get_CUs()
    assert buffer_size_bytes % num_CUs == 0
    assert buffer_size_bytes % num_bytes_per_wave == 0
    num_bytes_per_dispatch: int = buffer_size_bytes // num_CUs

    assert num_bytes_per_dispatch % num_bytes_per_wave == 0, f"per-CU span {num_bytes_per_dispatch} not divisible by wave step {num_bytes_per_wave} -> buffer will have gaps"
    assert num_bytes_per_dispatch <= 0xFFFFFFFF

    with CDNA3Executer(grid=(num_CUs, 1, 1), block=(64, 1, 1), args=[ka_buffer_ptr64_start], dbg_options=DbgOptions.EmitDwarfDebugLineInfo | DbgOptions.EmitStackComments) as I:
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

    hip_check(hip.hipFree(ka_buffer_ptr64_start))

def mubuf_test():
    from tests.test_buffer_load_addressing import SharedState, test_mubuf_load_idxen_offen_voffset_as_tid_x_bytes_18bit_stride_add_tid
    shared: SharedState = SharedState()
    shared.init_addr_buffer()
    test_mubuf_load_idxen_offen_voffset_as_tid_x_bytes_18bit_stride_add_tid(shared)
    shared.free_buffer()

def lds_identity_test():
    from tests.test_lds_addressing import SharedState, test_identity_1wv, LDSConfig
    shared: SharedState = SharedState(LDSConfig.cdna4())
    test_identity_1wv(shared_cdna4=shared, exec_mask=0xFFFF_FFFF_FFFF_FFFF, poison=0xCDCDCDCD)
    test_identity_1wv(shared_cdna4=shared, exec_mask=0xF0F0_11FF_1100_FFFF, poison=0xDEADBEEF)
    shared.free()

def lds_independent_dispatch_test():
    from tests.test_lds_addressing import SharedState, test_lds_independent_dispatch_leaves_stale_lds_data, LDSConfig
    shared: SharedState = SharedState(LDSConfig.cdna4())
    test_lds_independent_dispatch_leaves_stale_lds_data(shared_cdna4=shared, full_cu=False, wait_for_stores=False)
    test_lds_independent_dispatch_leaves_stale_lds_data(shared_cdna4=shared, full_cu=True, wait_for_stores=False)
    shared.free()

def lds_buffer_load_4wv():
    from tests.test_lds_addressing import SharedState, test_buffer_load_to_lds_4wv, LDSConfig
    shared: SharedState = SharedState(LDSConfig.cdna4())
    test_buffer_load_to_lds_4wv(shared, full_cu=False)
    test_buffer_load_to_lds_4wv(shared, full_cu=True)
    shared.free()

def resource_tracking():
    from samples.cdna4.resource_tracking import resouce_tracking_sample
    resouce_tracking_sample(publish_to_viewer=True)

if __name__ == '__main__':
    from os import getpid, getppid
    from time import sleep

    print(f"debug.py pid {getpid()} ppid {getppid()}, waiting 10sec...")

    sleep(10)

    # Your code here:
    buffer_init_sample()

    mubuf_test()

    lds_identity_test()

    lds_independent_dispatch_test()

    lds_buffer_load_4wv()

    resource_tracking()

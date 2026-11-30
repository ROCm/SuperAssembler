# Copyright Advanced Micro Devices, Inc.
# SPDX-License-Identifier: MIT

import ctypes
import math
import pytest
import array
import random

pytestmark = pytest.mark.arch("gfx9")

from superasm.rtc.build_utils import build_kernel_func
from superasm.rtc.hip_utils import hip_check, hip
from superasm.std.cdna3.mubuf import AddTID, mubuf_host

from samples.cdna3.vector_add_global_load import vector_add_global_load
from samples.cdna3.vector_add_mubuf_4k import vector_add_mubuf_4k
from samples.cdna3.vector_add_cpp_mubuf import vector_add_cpp_mubuf
from samples.cdna3.vector_add_mubuf_add_tid import vector_add_mubuf_add_tid

def ceildiv(n: int, d: int) -> int:
    return (n + d - 1) // d

NUM_ELEMENTS: int = 10 * 1024

def test_vector_add_cpp_mubuf():
    module, func = build_kernel_func(vector_add_cpp_mubuf)
    threads: int = 64 # 1-wave
    blocks: int = ceildiv(NUM_ELEMENTS, threads)

    host_a = array.array("f",[random.random() for i in range(0,NUM_ELEMENTS)])
    host_b = array.array("f",[random.random() for i in range(0,NUM_ELEMENTS)])
    host_c = array.array("f",[float(i) for i in range(0,NUM_ELEMENTS)]) # just init with anything
    num_bytes: int = host_a.itemsize * NUM_ELEMENTS # num_records
    gpu_a = hip_check(hip.hipMalloc(num_bytes))
    gpu_b = hip_check(hip.hipMalloc(num_bytes))
    gpu_c = hip_check(hip.hipMalloc(num_bytes))

    hip_check(hip.hipMemcpy(gpu_a,host_a,num_bytes,hip.hipMemcpyKind.hipMemcpyHostToDevice))
    hip_check(hip.hipMemcpy(gpu_b,host_b,num_bytes,hip.hipMemcpyKind.hipMemcpyHostToDevice))

    mubuf_a = mubuf_host(int(gpu_a), num_records=num_bytes)
    mubuf_b = mubuf_host(int(gpu_b), num_records=num_bytes)
    mubuf_c = mubuf_host(int(gpu_c), num_records=num_bytes)

    func((blocks, 1, 1), (threads, 1, 1), mubuf_a, mubuf_b, mubuf_c)

    hip_check(hip.hipDeviceSynchronize())
    hip_check(hip.hipMemcpy(host_c,gpu_c,num_bytes,hip.hipMemcpyKind.hipMemcpyDeviceToHost))

    hip_check(hip.hipFree(gpu_a))
    hip_check(hip.hipFree(gpu_b))
    hip_check(hip.hipFree(gpu_c))

    invalid: int = 0
    for i, c in enumerate(host_c):
        expected: float = host_a[i] + host_b[i]
        if not math.isclose(c,expected,rel_tol=1e-6):
            invalid+=1
            if invalid < 5:
                print(f"vector_add_cpp_mubuf[{i}] mismatch {c} expected {expected}")
    
    print(f"vector_add_cpp_mubuf has {NUM_ELEMENTS-invalid}/{NUM_ELEMENTS} valid elements")
    assert invalid == 0, "Invalid results"

def test_vector_add_global_load():
    module, func = build_kernel_func(vector_add_global_load)
    threads: int = 64
    blocks: int = ceildiv(NUM_ELEMENTS, threads)

    host_a = array.array("f",[random.random() for i in range(0,NUM_ELEMENTS)])
    host_b = array.array("f",[random.random() for i in range(0,NUM_ELEMENTS)])
    host_c = array.array("f",[float(i) for i in range(0,NUM_ELEMENTS)]) # just init with anything
    num_bytes: int = host_a.itemsize * NUM_ELEMENTS # num_records
    gpu_a = hip_check(hip.hipMalloc(num_bytes))
    gpu_b = hip_check(hip.hipMalloc(num_bytes))
    gpu_c = hip_check(hip.hipMalloc(num_bytes))

    hip_check(hip.hipMemcpy(gpu_a,host_a,num_bytes,hip.hipMemcpyKind.hipMemcpyHostToDevice))
    hip_check(hip.hipMemcpy(gpu_b,host_b,num_bytes,hip.hipMemcpyKind.hipMemcpyHostToDevice))

    func((blocks, 1, 1), (threads, 1, 1), gpu_a, gpu_b, gpu_c, ctypes.c_uint32(NUM_ELEMENTS))

    hip_check(hip.hipDeviceSynchronize())
    hip_check(hip.hipMemcpy(host_c,gpu_c,num_bytes,hip.hipMemcpyKind.hipMemcpyDeviceToHost))

    hip_check(hip.hipFree(gpu_a))
    hip_check(hip.hipFree(gpu_b))
    hip_check(hip.hipFree(gpu_c))

    invalid: int = 0
    for i, c in enumerate(host_c):
        expected: float = host_a[i] + host_b[i]
        if not math.isclose(c,expected,rel_tol=1e-6):
            invalid+=1
            if invalid < 5:
                print(f"vector_add_global_load[{i}] mismatch {c} expected {expected}")

    print(f"vector_add_global_load has {NUM_ELEMENTS-invalid}/{NUM_ELEMENTS} valid elements")
    assert invalid == 0, "Invalid results"

def test_vector_add_mubuf_4k():
    module, func = build_kernel_func(vector_add_mubuf_4k)

    host_a = array.array("f",[random.random() for i in range(0,NUM_ELEMENTS)])
    host_b = array.array("f",[random.random() for i in range(0,NUM_ELEMENTS)])
    host_c = array.array("f",[float(i) for i in range(0,NUM_ELEMENTS)]) # just init with anything
    num_bytes: int = host_a.itemsize * NUM_ELEMENTS # num_records
    gpu_a = hip_check(hip.hipMalloc(num_bytes))
    gpu_b = hip_check(hip.hipMalloc(num_bytes))
    gpu_c = hip_check(hip.hipMalloc(num_bytes))

    hip_check(hip.hipMemcpy(gpu_a,host_a,num_bytes,hip.hipMemcpyKind.hipMemcpyHostToDevice))
    hip_check(hip.hipMemcpy(gpu_b,host_b,num_bytes,hip.hipMemcpyKind.hipMemcpyHostToDevice))

    fp32x4_stride: int = 4 * host_a.itemsize
    assert fp32x4_stride == 16

    mubuf_a = mubuf_host(int(gpu_a), num_records=num_bytes)
    mubuf_b = mubuf_host(int(gpu_b), num_records=num_bytes)
    mubuf_c = mubuf_host(int(gpu_c), num_records=num_bytes)

    threads: int = 64 # 1-wave
    bytes_per_wave: int = threads * fp32x4_stride * 4 # 4 * buffer_load_dwordx4 per buffer
    blocks: int = ceildiv(num_bytes, bytes_per_wave)

    func((blocks, 1, 1), (threads, 1, 1), mubuf_a, mubuf_b, mubuf_c)

    hip_check(hip.hipDeviceSynchronize())
    hip_check(hip.hipMemcpy(host_c,gpu_c,num_bytes,hip.hipMemcpyKind.hipMemcpyDeviceToHost))

    hip_check(hip.hipFree(gpu_a))
    hip_check(hip.hipFree(gpu_b))
    hip_check(hip.hipFree(gpu_c))

    invalid: int = 0
    for i, c in enumerate(host_c):
        expected: float = host_a[i] + host_b[i]
        if not math.isclose(c,expected,rel_tol=1e-6):
            invalid+=1
            if invalid < 5:
                print(f"vector_add_mubuf_4k[{i}] mismatch {c} expected {expected}")

    print(f"vector_add_mubuf_4k has {NUM_ELEMENTS-invalid}/{NUM_ELEMENTS} valid elements")
    assert invalid == 0, "Invalid results"

def test_vector_add_mubuf_add_tid():
    module, func = build_kernel_func(vector_add_mubuf_add_tid)

    host_a = array.array("f",[random.random() for i in range(0,NUM_ELEMENTS)])
    host_b = array.array("f",[random.random() for i in range(0,NUM_ELEMENTS)])
    host_c = array.array("f",[float(i) for i in range(0,NUM_ELEMENTS)]) # just init with anything
    num_bytes: int = host_a.itemsize * NUM_ELEMENTS # num_records
    gpu_a = hip_check(hip.hipMalloc(num_bytes))
    gpu_b = hip_check(hip.hipMalloc(num_bytes))
    gpu_c = hip_check(hip.hipMalloc(num_bytes))

    assert host_a.itemsize == 4

    hip_check(hip.hipMemcpy(gpu_a,host_a,num_bytes,hip.hipMemcpyKind.hipMemcpyHostToDevice))
    hip_check(hip.hipMemcpy(gpu_b,host_b,num_bytes,hip.hipMemcpyKind.hipMemcpyHostToDevice))

    mubuf_a = mubuf_host(int(gpu_a), num_records=NUM_ELEMENTS, stride=4, add_tid=AddTID.Enable)
    mubuf_b = mubuf_host(int(gpu_b), num_records=NUM_ELEMENTS, stride=4, add_tid=AddTID.Enable)
    mubuf_c = mubuf_host(int(gpu_c), num_records=NUM_ELEMENTS, stride=4, add_tid=AddTID.Enable)

    threads: int = 64 # 1-wave
    blocks: int = ceildiv(NUM_ELEMENTS, threads)
    
    func((blocks, 1, 1), (threads, 1, 1), mubuf_a, mubuf_b, mubuf_c)

    hip_check(hip.hipDeviceSynchronize())
    hip_check(hip.hipMemcpy(host_c,gpu_c,num_bytes,hip.hipMemcpyKind.hipMemcpyDeviceToHost))

    hip_check(hip.hipFree(gpu_a))
    hip_check(hip.hipFree(gpu_b))
    hip_check(hip.hipFree(gpu_c))

    invalid: int = 0
    for i, c in enumerate(host_c):
        expected: float = host_a[i] + host_b[i]
        if not math.isclose(c,expected,rel_tol=1e-6):
            invalid+=1
            if invalid < 5:
                print(f"vector_add_mubuf_add_tid[{i}] mismatch {c} expected {expected}")

    print(f"vector_add_mubuf_add_tid has {NUM_ELEMENTS-invalid}/{NUM_ELEMENTS} valid elements")
    assert invalid == 0, "Invalid results"
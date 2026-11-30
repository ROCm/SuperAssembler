# Copyright Advanced Micro Devices, Inc.
# SPDX-License-Identifier: MIT

import ctypes
from typing import Any, Callable

import numpy as np
import ml_dtypes

from .cdna3.vector_add_cpp_mubuf import vector_add_cpp_mubuf
from .cdna3.vector_add_global_load import vector_add_global_load
from .cdna3.vector_add_mubuf_4k import vector_add_mubuf_4k
from .cdna3.hwreg import hwreg_test
from .cdna3.naive_fp32_gemm import naive_fp32_gemm
from .cdna3.read_lds import read_lds
from .cdna3.write_lds import write_dword_index_xor_valu_lds, write_b32_lds
from .cdna4.hazard import WORKGROUP_SIZE as HAZARD_WORKGROUP_SIZE, hazard, hazard_fixed

from superasm.rtc.hip_utils import hip_check, bench, ticks_to_seconds, get_CUs, get_arch, get_XCCs, RUNNING_ON_ROCJITSU
from superasm.rtc.hip_utils import hip, DeviceArray
from superasm.rtc.build_utils import build_kernel_file, build_kernel_func
from superasm.std.cdna3.mubuf import mubuf_host

NUM_XCC = get_XCCs()
NUM_CU = get_CUs()
NUM_ELEMENTS: int = 10 * 1024 if RUNNING_ON_ROCJITSU else 256 * 1024 * 1024

RNG: np.random.Generator = np.random.default_rng(0)

def ceildiv(n: int, d: int) -> int:
    return (n + d - 1) // d

# GB = 1,000,000,000 bytes, not GiB/s!
def gb_per_sec(bytes: int, duration_ms: float) -> float:
    gb: float = bytes / 1e9
    sec: float = duration_ms / 1e3
    gbps: float = gb / sec
    return  gbps

def gflops(flop_count: int, duration_ms: float) -> float:
    duration_sec: float = duration_ms / 1000.0
    gflops: float = (flop_count / 1e9) / duration_sec # 1 GFLOP = 10^9 FLOP
    return gflops

def count_flops_gemm(m: int, n: int, k: int) -> int:
    return 2 * m * n * k

def count_flops_vector_add(n: int) -> int:
    return n  # One addition per element

def count_flops_dot_product(n: int) -> int:
    return 2 * n - 1  # n multiplications + (n-1) additions

def count_flops_fma(n: int) -> int:
    return 2 * n  # FMA counts as 2 operations

def count_bytes_gemm(m: int, n: int, k: int, itemsize: int, beta: bool = False, out_itemsize: int | None = None) -> int:
    """
    Minimum (compulsory) DRAM traffic for C = alpha*A@B + beta*C.

    A: m*k, B: k*n read once; C: m*n written, and also READ when beta != 0.
    Ignores cache reuse and any tile re-reads -- this is the ideal lower bound
    """
    out_itemsize = itemsize if out_itemsize is None else out_itemsize
    reads: int = (m * k + k * n) * itemsize + (m * n * out_itemsize if beta else 0)
    writes: int = m * n * out_itemsize
    return reads + writes

def report_bench(callable: Callable[[], Any], name: str, bytes_count: int, flops_count: int, warmup: int = 3, rounds: int = 7):
    results = bench(callable, warmup=warmup, rounds=rounds)
    gb: float = bytes_count / 1e9
    for ms,value_type in zip(results, ("avg", "median", "min", "max")):
        gbps: float = gb_per_sec(bytes=bytes_count, duration_ms=ms) if bytes_count else 0.0
        flops: float = gflops(flop_count=flops_count, duration_ms=ms) if flops_count > 0 else 0.0
        print(f"{name}: {value_type}\t{ms:.2f}ms\t{gbps:.2f}GB/s\t{flops:.2f}GFLOP/s\t{gb:.4f}GB")

def linear_diff(result: np.ndarray, expected: np.ndarray, name: str):
    bad: np.ndarray = np.flatnonzero(result != expected)
    if bad.size:
        print(f"{name}: {bad.size}/{expected.size} mismatches, first 5:")
        for i in bad[:5]:
            i = int(i)
            print(f"\t[{i}] got {result[i]!r} expected {expected[i]!r}")
    print(f"{name} has {expected.size - bad.size}/{expected.size} valid elements")

def cpu_v_mfma_f32_16x16x128_f8(A_f8: np.ndarray, B_f8: np.ndarray, mul_in_f8: bool = True) ->  np.ndarray:
    """ A 16x128 x B 128x16 float8_e4m3 = C 16x16 float32"""
    assert A_f8.dtype == ml_dtypes.float8_e4m3
    assert B_f8.dtype == ml_dtypes.float8_e4m3
    M, K = A_f8.shape
    K2, N = B_f8.shape
    assert K == K2
    assert M == 16 and N == 16 and K == 128 

    C = np.zeros((M, N), dtype=np.float32)
    A_dequant = A_f8.astype(np.float32)
    B_dequant = B_f8.astype(np.float32)

    for i in range(M):
        for j in range(N):
            acc_f32 = np.float32(0.0)
            for k in range(K):
                prod: np.float32 = A_dequant[i, k] * B_dequant[k, j]
                if mul_in_f8: # requantize
                    prod = prod.astype(ml_dtypes.float8_e4m3).astype(np.float32)
                acc_f32 += prod
            C[i, j] = acc_f32
    return C

def launch_hazard() -> None:
    """Launch the hazard kernel. Results are racy on purpose.

    Under ``mirage run --plugin race`` the plugin should report, in order:
    a VGPR RAW, a VGPR WAW, an SGPR RAW, an SGPR WAW, and an LDS RAW.
    """
    _module, func = build_kernel_func(hazard)
    threads: int = HAZARD_WORKGROUP_SIZE
    host_in: np.ndarray = np.arange(threads, dtype=np.uint32)
    num_bytes: int = int(host_in.nbytes)
    gpu_in = hip_check(hip.hipMalloc(num_bytes))
    gpu_out = hip_check(hip.hipMalloc(num_bytes))
    hip_check(hip.hipMemcpy(gpu_in, host_in, num_bytes, hip.hipMemcpyKind.hipMemcpyHostToDevice))
    in_srsrc = mubuf_host(int(gpu_in), num_records=num_bytes)

    func(
        (1, 1, 1),
        (threads, 1, 1),
        gpu_in,
        in_srsrc,
        gpu_out,
        ctypes.c_uint32(1),
        ctypes.c_uint32(2),
        ctypes.c_uint32(3),
    )
    hip_check(hip.hipDeviceSynchronize())

    hip_check(hip.hipFree(gpu_in))
    hip_check(hip.hipFree(gpu_out))
    print(
        "hazard: launched one workgroup of "
        f"{threads}. Race plugin should report VGPR RAW, VGPR WAW, "
        "SGPR RAW, SGPR WAW, and LDS RAW."
    )


def launch_hazard_fixed() -> None:
    """Launch hazard_fixed. out[i] is the other wave's thread id, i ^ 64."""
    _module, func = build_kernel_func(hazard_fixed)
    threads: int = HAZARD_WORKGROUP_SIZE
    host_in: np.ndarray = np.arange(threads, dtype=np.uint32)
    host_out: np.ndarray = np.empty(threads, dtype=np.uint32)
    num_bytes: int = int(host_in.nbytes)
    gpu_in = hip_check(hip.hipMalloc(num_bytes))
    gpu_out = hip_check(hip.hipMalloc(num_bytes))
    hip_check(hip.hipMemcpy(gpu_in, host_in, num_bytes, hip.hipMemcpyKind.hipMemcpyHostToDevice))
    in_srsrc = mubuf_host(int(gpu_in), num_records=num_bytes)

    func(
        (1, 1, 1),
        (threads, 1, 1),
        gpu_in,
        in_srsrc,
        gpu_out,
        ctypes.c_uint32(1),
        ctypes.c_uint32(2),
        ctypes.c_uint32(3),
    )
    hip_check(hip.hipDeviceSynchronize())
    hip_check(hip.hipMemcpy(host_out, gpu_out, num_bytes, hip.hipMemcpyKind.hipMemcpyDeviceToHost))

    hip_check(hip.hipFree(gpu_in))
    hip_check(hip.hipFree(gpu_out))
    expected: np.ndarray = np.arange(threads, dtype=np.uint32) ^ np.uint32(64)
    linear_diff(result=host_out, expected=expected, name="hazard_fixed")


def launch_hwreg_test():
    knl, tests = hwreg_test()
    module = build_kernel_file(knl)
    func = module.function(knl.first_symbol())
    threads: int = 64
    blocks: int = 1

    num_tests: int = len(tests)
    host_results: np.ndarray = np.zeros(num_tests, dtype=np.uint32)
    num_bytes: int = host_results.nbytes
    assert num_bytes == 4 * num_tests
    gpu_results = hip_check(hip.hipMalloc(num_bytes))
    host_ticks: ctypes.c_uint64 = ctypes.c_uint64(0)

    rw_buf_size: int = threads *4 * 4 * 2 # 2x buffer_load_dwordx4 = 4byte*4*2
    rw_buf = hip_check(hip.hipMalloc(rw_buf_size))
    io = mubuf_host(int(rw_buf), rw_buf_size)
    gpu_ticks = hip_check(hip.hipMalloc(ctypes.sizeof(ctypes.c_uint64)))

    func((blocks, 1, 1), (threads, 1, 1), gpu_results, io, rw_buf, gpu_ticks)

    hip_check(hip.hipDeviceSynchronize())
    hip_check(hip.hipMemcpy(host_results,gpu_results,num_bytes,hip.hipMemcpyKind.hipMemcpyDeviceToHost))

    host_ticks = ctypes.c_uint64(0)
    hip_check(
        hip.hipMemcpy(
            ctypes.addressof(host_ticks),
            gpu_ticks,
            ctypes.sizeof(ctypes.c_uint64),
            hip.hipMemcpyKind.hipMemcpyDeviceToHost,
        )
    )

    num_ticks: int = host_ticks.value
    tick_sec: float = ticks_to_seconds(num_ticks)

    print(f"GPU Ticks: {num_ticks} {tick_sec:.2f}s {tick_sec*1000.0:.2f}ms {tick_sec*1000000.0:.2f}us")

    hip_check(hip.hipFree(gpu_results))
    hip_check(hip.hipFree(rw_buf))
    hip_check(hip.hipFree(gpu_ticks))

    for i, test in enumerate(tests):
        actual: int = host_results[i]
        expected: int = test.expected
        print(f"{test.name}: result: {actual} expected: {expected} {"PASSED" if actual == expected else "FAILED"}")

def launch_vector_add_global_load():
    module, func = build_kernel_func(vector_add_global_load)
    threads: int = 64
    blocks: int = ceildiv(NUM_ELEMENTS, threads)

    host_a: np.ndarray = RNG.random(NUM_ELEMENTS, dtype=np.float32)
    host_b: np.ndarray = RNG.random(NUM_ELEMENTS, dtype=np.float32)
    host_c: np.ndarray = np.full(NUM_ELEMENTS, np.nan, dtype=np.float32)
    num_bytes: int = host_a.itemsize * NUM_ELEMENTS # num_records
    gpu_a = hip_check(hip.hipMalloc(num_bytes))
    gpu_b = hip_check(hip.hipMalloc(num_bytes))
    gpu_c = hip_check(hip.hipMalloc(num_bytes))

    hip_check(hip.hipMemcpy(gpu_a,host_a,num_bytes,hip.hipMemcpyKind.hipMemcpyHostToDevice))
    hip_check(hip.hipMemcpy(gpu_b,host_b,num_bytes,hip.hipMemcpyKind.hipMemcpyHostToDevice))
    def launch():
        func((blocks, 1, 1), (threads, 1, 1), gpu_a, gpu_b, gpu_c, ctypes.c_uint32(NUM_ELEMENTS))

    report_bench(launch, f"vector_add_global_load blocks {blocks}", bytes_count=num_bytes*3, flops_count=NUM_ELEMENTS)

    hip_check(hip.hipDeviceSynchronize())
    hip_check(hip.hipMemcpy(host_c,gpu_c,num_bytes,hip.hipMemcpyKind.hipMemcpyDeviceToHost))

    hip_check(hip.hipFree(gpu_a))
    hip_check(hip.hipFree(gpu_b))
    hip_check(hip.hipFree(gpu_c))

    linear_diff(result=host_c,expected=host_a + host_b, name="vector_add_global_load")

def launch_vector_add_cpp_mubuf():
    module, func = build_kernel_func(vector_add_cpp_mubuf)
    threads: int = 64 # 1-wave
    blocks: int = ceildiv(NUM_ELEMENTS, threads)

    host_a: np.ndarray = RNG.random(NUM_ELEMENTS, dtype=np.float32)
    host_b: np.ndarray = RNG.random(NUM_ELEMENTS, dtype=np.float32)
    host_c: np.ndarray = np.full(NUM_ELEMENTS, np.nan, dtype=np.float32)
    num_bytes: int = host_a.itemsize * NUM_ELEMENTS # num_records
    gpu_a = hip_check(hip.hipMalloc(num_bytes))
    gpu_b = hip_check(hip.hipMalloc(num_bytes))
    gpu_c = hip_check(hip.hipMalloc(num_bytes))

    hip_check(hip.hipMemcpy(gpu_a,host_a,num_bytes,hip.hipMemcpyKind.hipMemcpyHostToDevice))
    hip_check(hip.hipMemcpy(gpu_b,host_b,num_bytes,hip.hipMemcpyKind.hipMemcpyHostToDevice))

    mubuf_a = mubuf_host(int(gpu_a), num_records=num_bytes)
    #print(gpu_b)
    mubuf_b = mubuf_host(int(gpu_b), num_records=num_bytes)
    #print(gpu_c)
    mubuf_c = mubuf_host(int(gpu_c), num_records=num_bytes)

    def launch():
        func((blocks, 1, 1), (threads, 1, 1), mubuf_a, mubuf_b, mubuf_c)

    report_bench(launch, f"vector_add_cpp_mubuf blocks {blocks}", bytes_count=num_bytes*3, flops_count=NUM_ELEMENTS)

    hip_check(hip.hipDeviceSynchronize())
    hip_check(hip.hipMemcpy(host_c,gpu_c,num_bytes,hip.hipMemcpyKind.hipMemcpyDeviceToHost))

    hip_check(hip.hipFree(gpu_a))
    hip_check(hip.hipFree(gpu_b))
    hip_check(hip.hipFree(gpu_c))

    linear_diff(result=host_c,expected=host_a + host_b, name="vector_add_cpp_mubuf")

def launch_vector_add_mubuf_4k():
    module, func = build_kernel_func(vector_add_mubuf_4k)

    host_a: np.ndarray = RNG.random(NUM_ELEMENTS, dtype=np.float32)
    host_b: np.ndarray = RNG.random(NUM_ELEMENTS, dtype=np.float32)
    host_c: np.ndarray = np.full(NUM_ELEMENTS, np.nan, dtype=np.float32)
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

    def launch():
        func((blocks, 1, 1), (threads, 1, 1), mubuf_a, mubuf_b, mubuf_c)

    report_bench(launch, f"vector_add_mubuf_4k blocks {blocks}", bytes_count=num_bytes*3, flops_count=NUM_ELEMENTS)

    hip_check(hip.hipDeviceSynchronize())
    hip_check(hip.hipMemcpy(host_c,gpu_c,num_bytes,hip.hipMemcpyKind.hipMemcpyDeviceToHost))

    hip_check(hip.hipFree(gpu_a))
    hip_check(hip.hipFree(gpu_b))
    hip_check(hip.hipFree(gpu_c))

    linear_diff(result=host_c,expected=host_a + host_b, name="vector_add_mubuf_4k")

def launch_naive_fp32_gemm():
    M: int = 64 if RUNNING_ON_ROCJITSU else 64 * 16
    N: int = 64 if RUNNING_ON_ROCJITSU else 64 * 16
    K: int = 64 if RUNNING_ON_ROCJITSU else 64 * 16
    host_a: np.ndarray = np.random.randn(M, K).astype(np.float32)
    host_b: np.ndarray = np.random.randn(K, N).astype(np.float32)
    host_c: np.ndarray = np.zeros((M, N), dtype=np.float32)
    host_cref: np.ndarray = host_a @ host_b

    a_bytes: int = host_a.nbytes
    b_bytes: int = host_b.nbytes
    c_bytes: int = host_c.nbytes

    gpu_a = hip_check(hip.hipMalloc(a_bytes))
    gpu_b = hip_check(hip.hipMalloc(b_bytes))
    gpu_c = hip_check(hip.hipMalloc(c_bytes))

    hip_check(hip.hipMemcpy(gpu_a, host_a, a_bytes, hip.hipMemcpyKind.hipMemcpyHostToDevice))
    hip_check(hip.hipMemcpy(gpu_b, host_b, b_bytes, hip.hipMemcpyKind.hipMemcpyHostToDevice))

    mubuf_a = mubuf_host(int(gpu_a), num_records=a_bytes)
    mubuf_b = mubuf_host(int(gpu_b), num_records=b_bytes)
    mubuf_c = mubuf_host(int(gpu_c), num_records=c_bytes)

    BLOCK_X: int = 8
    BLOCK_Y: int = 8
    module, func = build_kernel_func(naive_fp32_gemm, BLOCK_X=BLOCK_X, BLOCK_Y=BLOCK_Y)

    grid: tuple[int, int, int] = (ceildiv(N, BLOCK_X), ceildiv(M, BLOCK_Y), 1)
    block: tuple[int, int, int] = (BLOCK_X, BLOCK_Y, 1)  # 2D block mirrors the tile shape; HIP computes total_threads=BLOCK_X*BLOCK_Y

    def launch():
        func(grid, block, mubuf_a, mubuf_b, mubuf_c, ctypes.c_int32(M), ctypes.c_int32(N), ctypes.c_int32(K))

    report_bench(launch, f"naive_fp32_gemm grid {grid}", bytes_count=count_bytes_gemm(M, N, K, 4), flops_count=count_flops_gemm(M, N, K))

    hip_check(hip.hipDeviceSynchronize())
    hip_check(hip.hipMemcpy(host_c, gpu_c, c_bytes, hip.hipMemcpyKind.hipMemcpyDeviceToHost))

    hip_check(hip.hipFree(gpu_a))
    hip_check(hip.hipFree(gpu_b))
    hip_check(hip.hipFree(gpu_c))

    if not np.allclose(host_c, host_cref, rtol=1e-4, atol=1e-4):
        diff = np.abs(host_c - host_cref)
        idx = np.unravel_index(np.argmax(diff), diff.shape)
        print(f"max diff at {idx}: got={host_c[idx]:.6f} ref={host_cref[idx]:.6f}")
        bad = np.argwhere(~np.isclose(host_c, host_cref, rtol=1e-4, atol=1e-4))
        print(f"mismatched elements: {len(bad)}/{host_c.size}")
        print("first 5 mismatches (row,col): got -> ref")
        for r, c in bad[:5]:
            print(f"  C[{r},{c}] = {host_c[r,c]:.6f}  ref = {host_cref[r,c]:.6f}")
    else:
        print("naive_fp32_gemm: ALL VALID")

def launch_lds_read_write(cu_override: int | None = None):
    """if you select cu_override < CUs of target, SQ does not guarantee the blocks are dispatched to the same physical CUs so we will see failures"""
    CUs: int = cu_override or get_CUs()
    arch: str = get_arch() or "gfx950"
    lds_size: int = 160*1024 if "gfx950" in arch else 64*1024

    print(f"launch_lds_read_write(cu_override={cu_override}): {CUs} CUs {arch} {lds_size}B LDS")

    dwords_per_cu: int = (lds_size // 4)
    total_dwords: int = dwords_per_cu * CUs
    ka_lds_1wv: DeviceArray = hip_check(hip.hipMalloc(lds_size*CUs))
    hip_check(hip.hipMemsetD32(ka_lds_1wv, 0, total_dwords)) # init out buffer to 0

    write_module, write_bulk = build_kernel_func(write_b32_lds, lds_size=lds_size)
    def launch_bulk_write():
        write_bulk((get_CUs(), 1, 1), (64, 1, 1), ctypes.c_uint32(0xDEADBEEF))

    report_bench(launch_bulk_write, f"write_b32_lds{lds_size}B: blocks {get_CUs()}", bytes_count=lds_size*get_CUs(), flops_count=0)

    initial_value: int = 0xFAB1FAB1
    write_module, write_indexed = build_kernel_func(write_dword_index_xor_valu_lds, lds_size=lds_size)
    def launch_indexed_write():
        write_indexed((CUs, 1, 1), (64, 1, 1), ctypes.c_uint32(initial_value))

    report_bench(launch_indexed_write, f"write_dword_index_lds{lds_size}B: blocks {CUs}", bytes_count=lds_size*CUs, flops_count=0)

    host_out: np.ndarray = np.empty(total_dwords, dtype=np.uint32)
    want: np.ndarray = np.arange(total_dwords, dtype=np.uint32) ^ np.uint32(initial_value)

    for use_agprs in [False, True]:
        for wait_for_stores in [True, False]:
            read_module, read = build_kernel_func(read_lds, lds_size=lds_size, use_accvgprs=use_agprs, wait_for_stores=wait_for_stores)

            def launch_read():
                read((CUs, 1, 1), (64, 1, 1), ka_lds_1wv)

            report_bench(launch_read, f"read_lds {lds_size*CUs}B use_agprs {use_agprs} wait_for_stores {wait_for_stores}: blocks {CUs}", bytes_count=lds_size*CUs, flops_count=0)
            hip_check(hip.hipDeviceSynchronize())

            print(f"hip.hipMemcpy({host_out.ctypes.data_as(ctypes.c_void_p)}, {ka_lds_1wv}, {lds_size*CUs}, hip.hipMemcpyKind.hipMemcpyDeviceToHost) ...")
            hip_check(hip.hipMemcpy(host_out, ka_lds_1wv, lds_size*CUs, hip.hipMemcpyKind.hipMemcpyDeviceToHost))
            print(f"hip.hipMemcpy({host_out.ctypes.data_as(ctypes.c_void_p)}, {ka_lds_1wv}, {lds_size*CUs}, hip.hipMemcpyKind.hipMemcpyDeviceToHost) done")

            bad: np.ndarray = np.flatnonzero(host_out != want)
            print("np.flatnonzero(host_out != want) done")

            if bad.size > 0:
                print(
                    f"{bad.size}/{total_dwords} divergent LDS dwords; "
                    f"first at block/CU {bad[0] // dwords_per_cu} dword {bad[0]:#x}: ")
                bad_blocks = np.unique(bad // dwords_per_cu)          # which blocks failed
                for block in bad_blocks:
                    bad_i: int = int(bad[bad // dwords_per_cu == block][0])  # first bad dword in this block
                    bad_res: int = host_out[bad_i]
                    bad_recovered: int = bad_res ^ initial_value
                    expected: int = want[bad_i]
                    expected_recovered: int = expected ^ initial_value
                    expected_recovered_block: int = expected_recovered // dwords_per_cu
                    bad_block_i: int = bad_i // dwords_per_cu
                    bad_recovered_block: int = bad_recovered // dwords_per_cu
                    print (
                        f"{bad_res:#x} != {expected:#x} block {bad_block_i}: {bad_recovered_block} vs {expected_recovered_block}",
                        f"(recovered index {bad_recovered} vs {expected_recovered})",
                        ("<<<< stale" if bad_res == 0xDEADBEEF else ""))
            else:
                print(f"read_lds_{lds_size} use_agprs {use_agprs} wait_for_stores {wait_for_stores}: ALL VALID")

    hip_check(hip.hipFree(ka_lds_1wv))

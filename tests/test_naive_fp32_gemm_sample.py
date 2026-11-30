# Copyright Advanced Micro Devices, Inc.
# SPDX-License-Identifier: MIT

import ctypes

import numpy as np
import pytest

pytestmark = pytest.mark.arch("gfx9")

def ceildiv(n: int, d: int) -> int:
    return (n + d - 1) // d

def test_naive_fp32_gemm():
    from superasm.rtc.build_utils import build_kernel_func
    from superasm.rtc.hip_utils import hip, hip_check
    from superasm.std.cdna3.mubuf import mubuf_host
    from samples.cdna3.naive_fp32_gemm import naive_fp32_gemm

    M: int = 64
    N: int = 64
    K: int = 64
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

    func(grid, block, mubuf_a, mubuf_b, mubuf_c, ctypes.c_int32(M), ctypes.c_int32(N), ctypes.c_int32(K))

    hip_check(hip.hipDeviceSynchronize())
    hip_check(hip.hipMemcpy(host_c, gpu_c, c_bytes, hip.hipMemcpyKind.hipMemcpyDeviceToHost))

    hip_check(hip.hipFree(gpu_a))
    hip_check(hip.hipFree(gpu_b))
    hip_check(hip.hipFree(gpu_c))

    all_close: bool = np.allclose(host_c, host_cref, rtol=1e-4, atol=1e-4)

    if not all_close:
        diff = np.abs(host_c - host_cref)
        idx = np.unravel_index(np.argmax(diff), diff.shape)
        print(f"max diff at {idx}: got={host_c[idx]:.6f} ref={host_cref[idx]:.6f}")
        bad = np.argwhere(~np.isclose(host_c, host_cref, rtol=1e-4, atol=1e-4))
        print(f"mismatched elements: {len(bad)}/{host_c.size}")
        print("first 5 mismatches (row,col): got -> ref")
        for r, c in bad[:5]:
            print(f"  C[{r},{c}] = {host_c[r,c]:.6f}  ref = {host_cref[r,c]:.6f}")
    
    assert all_close, "Invalid results"

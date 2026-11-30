# Copyright Advanced Micro Devices, Inc.
# SPDX-License-Identifier: MIT

"""Launches the GEMM kernels and checks C against numpy.

naive_fp32_gemm        samples/cdna3/naive_fp32_gemm.py   one element of C per thread. No LDS
gemm_tile_lds          samples/cdna3/gemm_tile.py         one column of accumulators per thread. All k columns of the A tile are in LDS
gemm_tile_prefetch     samples/cdna3/gemm_tile.py         tile_m x tile_n accumulators per thread. LDS holds the A tile in chunks. The operands of later products load between the fma
gemm_tile_wmma_gfx11   samples/rdna3_5/gemm_tile.py       WMMA. A workgroup of several waves keeps the tiles of A and B in LDS. The memory instructions are between the WMMA. Takes B transposed
gemm_tile_mfma_cdna4   samples/cdna4/gemm_tile.py         MFMA with FP8 inputs. C is BF16. As gemm_tile_wmma_gfx11, with two chunks in LDS. A buffer_load with lds=1 copies the tiles to LDS
gemm_fp8_8w            samples/cdna3/gemm_fp8_8w.py       MFMA with FP8 inputs. C is BF16. Takes B transposed
gemm_fp8_4w            samples/cdna4/gemm_fp8_4w.py       MFMA with FP8 inputs. C is BF16. A workgroup of 4 waves with a tile of 256 x 256. Takes B transposed

gemm_tile_lds and gemm_tile_prefetch run on gfx9 and gfx11. naive_fp32_gemm needs gfx9, gemm_tile_wmma_gfx11 needs gfx11, gemm_tile_mfma_cdna4 and gemm_fp8_4w need gfx950, gemm_fp8_8w needs gfx942 or gfx950.

python3 -m samples.gemm_tile --kernel gemm_tile_prefetch
python3 -m samples.gemm_tile --sweep   # every kernel with a few shapes. Prints a table with the times, TFLOP/s, GB/s and the errors
"""

import argparse
import ctypes
import time
from typing import Any, Callable, NamedTuple

import ml_dtypes
import numpy as np

from superasm.experimental.kernel_tracker import LDSConfig
from superasm.kernel import KernelFile
from superasm.rtc.build_utils import build_kernel_file
from superasm.rtc.hip_utils import RUNNING_ON_ROCJITSU, DeviceArray, bench, get_arch, hip, hip_check
from superasm.rtc.program import Module
from superasm.std.cdna3.mubuf import BufSrd, mubuf_host
from samples.cdna3.gemm_fp8_8w import gemm_fp8_8w
from samples.cdna3.gemm_tile import gemm_tile_lds, gemm_tile_prefetch
from samples.cdna3.naive_fp32_gemm import naive_fp32_gemm
from samples.cdna4.gemm_fp8_4w import gemm_fp8_4w
from samples.cdna4.gemm_tile import gemm_tile_mfma_cdna4
from samples.rdna3_5.gemm_tile import gemm_tile_wmma_gfx11

class GemmResult(NamedTuple):
    kernel: str
    config: str # tile and buffers
    m: int
    n: int
    k: int
    ms: float # the kernel, fastest round
    transpose_ms: float # numpy transposes B on the host. 0 if the kernel takes B as it is
    gflops: float # 2 * m * n * k / ms
    gflops_total: float # 2 * m * n * k / (ms + transpose_ms)
    gbs: float # GB the kernel loads and stores / ms
    error: float # largest |C - reference|
    of_bound: float # largest error / bound

def check_gemm(host_a: np.ndarray, host_b: np.ndarray, host_c: np.ndarray) -> tuple[float, float]:
    """Compares C with the product of numpy in fp32.
    Returns the largest error and the largest error / bound.

    A sum of k products in fp32 is off by at most gamma * sum(|a| * |b|), gamma = k * u / (1 - k * u), u = 2^-24.
    This is true for every order of the sum, with or without fma. So the kernel and numpy differ by at most twice that.
    A BF16 C has the upper 16 bits of the fp32, truncated or rounded. That changes the value by less than 2^-7 of it."""
    k: int = host_a.shape[1]
    a: np.ndarray = host_a.astype(np.float32) # f16 and FP8 convert to fp32
    b: np.ndarray = host_b.astype(np.float32)
    reference: np.ndarray = a @ b
    gamma: float = k * 2.0**-24 / (1.0 - k * 2.0**-24)
    bound: np.ndarray = 2.0 * gamma * (np.abs(a) @ np.abs(b))
    if host_c.dtype != np.float32:
        bound += 2.0**-7 * (np.abs(reference) + bound)
    error: np.ndarray = np.abs(host_c.astype(np.float32) - reference)
    wrong: np.ndarray = np.argwhere(~(error <= bound))
    for row, col in wrong[:8]:
        print(f"  C[{row}][{col}] = {host_c[row, col]}, expected {reference[row, col]} +- {bound[row, col]:.3e}")
    assert len(wrong) == 0, f"{len(wrong)} of {host_c.size} elements of C are wrong"
    print(f"max error {error.max():.3e}, {(error / bound).max():.1%} of the bound")
    return float(error.max()), float((error / bound).max())

def run_gemm(file: KernelFile, arch: str, grid: tuple[int, int, int], mem_bytes: int, m: int, n: int, k: int, rounds: int, config: str, arg: Callable[[DeviceArray, int, str], Any] = lambda ptr, size, arch: ptr, dtype: type = np.float32, c_dtype: type = np.float32, block: tuple[int, int, int] | None = None, dims: tuple[int, ...] = (), b_transposed: bool = False) -> GemmResult:
    """Builds the kernel, runs it with float inputs and checks C. Prints and returns the times and the errors.

    mem_bytes: bytes that the kernel loads from A and B and stores to C.
    config: the parameters of the kernel for the output.
    arg: converts a device pointer, a size in bytes and the arch to the kernel argument for a, b and c.
    dtype: type of A and B.
    c_dtype: type of C.
    block: default (threads of a workgroup, 1, 1).
    dims: int32 kernel arguments after a, b and c.
    b_transposed: the kernel argument b is B transposed. numpy transposes B on the host. The time of that is part of the total time."""
    name: str = file.first_symbol()
    if not arch.startswith("gfx9"): # the assembler accepts .amdhsa_accum_offset only for gfx90a+
        assert file.kernels[name].metadata.get("agpr_count", 0) == 0, f"{name} uses AccVGPRs, but targets {arch}"
        file.kernels[name].codeobject["amdhsa_kernel"].pop("amdhsa_accum_offset", None)
    module: Module = build_kernel_file(file, arch=arch)

    rng: np.random.Generator = np.random.default_rng(0)
    host_a: np.ndarray = rng.standard_normal((m, k), dtype=np.float32).astype(dtype)
    host_b: np.ndarray = rng.standard_normal((k, n), dtype=np.float32).astype(dtype)
    host_c: np.ndarray = np.full((m, n), np.nan, dtype=c_dtype) # an element that the kernel does not write stays NaN
    kernel_b: np.ndarray = host_b
    transpose_ms: float = 0.0
    if b_transposed:
        start: float = time.perf_counter()
        # numpy reads a column of B for a row of the result. If a row of B has a multiple of 4096 bytes, the elements of a column take the same set of the CPU cache.
        # A copy of B with rows of n + 64 elements does not have that
        padded: np.ndarray = np.empty((k, n + 64), dtype=dtype)
        padded[:, :n] = host_b
        kernel_b = np.ascontiguousarray(padded[:, :n].T)
        transpose_ms = (time.perf_counter() - start) * 1e3
    gpu_a: DeviceArray = hip_check(hip.hipMalloc(host_a.nbytes))
    gpu_b: DeviceArray = hip_check(hip.hipMalloc(host_b.nbytes))
    gpu_c: DeviceArray = hip_check(hip.hipMalloc(host_c.nbytes))
    block = block or (file.kernels[name].get_workgroup_size(), 1, 1)
    hip_check(hip.hipMemcpy(gpu_a, host_a, host_a.nbytes, hip.hipMemcpyKind.hipMemcpyHostToDevice))
    hip_check(hip.hipMemcpy(gpu_b, kernel_b, host_b.nbytes, hip.hipMemcpyKind.hipMemcpyHostToDevice))
    hip_check(hip.hipMemcpy(gpu_c, host_c, host_c.nbytes, hip.hipMemcpyKind.hipMemcpyHostToDevice))
    args: list[Any] = [arg(gpu_a, host_a.nbytes, arch), arg(gpu_b, host_b.nbytes, arch), arg(gpu_c, host_c.nbytes, arch)] + [ctypes.c_int32(dim) for dim in dims]
    ms: float = bench(lambda: module.function(name)(grid, block, *args), rounds=rounds)[2]
    hip_check(hip.hipMemcpy(host_c, gpu_c, host_c.nbytes, hip.hipMemcpyKind.hipMemcpyDeviceToHost))
    error, of_bound = check_gemm(host_a, host_b, host_c)
    hip_check(hip.hipFree(gpu_a))
    hip_check(hip.hipFree(gpu_b))
    hip_check(hip.hipFree(gpu_c))

    result: GemmResult = GemmResult(name, config, m, n, k, ms, transpose_ms, 2 * m * n * k / 1e6 / ms, 2 * m * n * k / 1e6 / (ms + transpose_ms), mem_bytes / 1e6 / ms, error, of_bound)
    transpose: str = f" + transpose {transpose_ms:.3f} ms" if b_transposed else ""
    with_transpose: str = f", {result.gflops_total / 1e3:.3f} TFLOP/s with the transpose" if b_transposed else ""
    print(f"{name} {arch} m={m} n={n} k={k} {config}: kernel {ms:.3f} ms{transpose} = {ms + transpose_ms:.3f} ms, {result.gflops / 1e3:.3f} TFLOP/s{with_transpose}, {result.gbs:.1f} GB/s loaded and stored")
    return result

def srsrc(ptr: DeviceArray, size: int, arch: str) -> BufSrd:
    """The buffer resource of a host allocation."""
    srd: BufSrd = mubuf_host(int(ptr), num_records=size)
    if arch.startswith("gfx11"):
        SQ_OOB_COMPLETE: int = 3 # OOB_SELECT: an access is in range if it ends within num_records bytes
        srd.reserved2 = SQ_OOB_COMPLETE
    return srd

def launch_naive_fp32_gemm(m: int, n: int, k: int, rounds: int = 1) -> GemmResult | None:
    """Builds naive_fp32_gemm for the GPU of this machine, runs it and checks C. Skips the kernel and returns None if the GPU is not gfx9."""
    arch: str = get_arch() or "gfx950"
    if not arch.startswith("gfx9"): # the assembler does not accept the operands of its v_cmpx_lt_u32_e64 for gfx11
        print(f"naive_fp32_gemm skipped: it needs gfx9, this GPU is {arch}")
        return None
    assert m % 8 == 0 and n % 8 == 0
    file: KernelFile = naive_fp32_gemm(None, None, 8, 8)
    mem_bytes: int = (2 * k + 1) * m * n * 4 # a thread loads a row of A and a column of B and stores an element of C
    return run_gemm(file, arch, (n // 8, m // 8, 1), mem_bytes, m, n, k, rounds, "block=8x8", srsrc, block=(8, 8, 1), dims=(m, n, k))

def launch_gemm_tile_lds(m: int, n: int, k: int, tile_m: int, row_padding: int = 256, workgroup_size: int = 256, trace_path: str = "gemm_tile_lds.jsonl", rounds: int = 1) -> GemmResult:
    """Builds gemm_tile_lds for the GPU of this machine, runs it and checks C."""
    assert m % tile_m == 0 and n % workgroup_size == 0
    arch: str = get_arch() or "gfx950"
    lds_config: LDSConfig = LDSConfig.cdna4() if arch == "gfx950" else LDSConfig.cdna3() # 160 KB, the others have 64 KB
    file: KernelFile = gemm_tile_lds(None, None, n, k, workgroup_size, tile_m, row_padding, lds_config, trace_path)
    mem_bytes: int = (n // workgroup_size * m * k + m // tile_m * k * n + m * n) * 4 # every column of workgroups loads A, every row of workgroups loads B. The kernel stores C once
    return run_gemm(file, arch, (n // workgroup_size, m // tile_m, 1), mem_bytes, m, n, k, rounds, f"workgroup_size={workgroup_size} tile_m={tile_m}")

def launch_gemm_tile_prefetch(m: int, n: int, k: int, tile_m: int, tile_n: int, k_chunk: int = 256, A_bufs: int = 1, B_bufs: int = 4, workgroup_size: int = 256, trace_path: str = "gemm_tile_prefetch.jsonl", rounds: int = 1) -> GemmResult:
    """Builds gemm_tile_prefetch for the GPU of this machine, runs it and checks C."""
    assert m % tile_m == 0 and n % (workgroup_size * tile_n) == 0
    arch: str = get_arch() or "gfx950"
    lds_config: LDSConfig = LDSConfig.cdna4() if arch == "gfx950" else LDSConfig.cdna3() # 160 KB, the others have 64 KB
    file: KernelFile = gemm_tile_prefetch(None, None, n, k, workgroup_size, tile_m, tile_n, k_chunk, A_bufs, B_bufs, lds_config, trace_path)
    mem_bytes: int = (n // (workgroup_size * tile_n) * m * k + m // tile_m * k * n + m * n) * 4 # as gemm_tile_lds
    return run_gemm(file, arch, (n // (workgroup_size * tile_n), m // tile_m, 1), mem_bytes, m, n, k, rounds, f"workgroup_size={workgroup_size} tile_m={tile_m} tile_n={tile_n} k_chunk={k_chunk} A_bufs={A_bufs} B_bufs={B_bufs}", srsrc)

def launch_gemm_tile_wmma_gfx11(m: int, n: int, k: int, tile_m: int = 64, tile_n: int = 64, waves_m: int = 4, waves_n: int = 2, k_chunk: int = 64, grid_x: int | None = None, trace_path: str = "gemm_tile_wmma_gfx11.jsonl", rounds: int = 1) -> GemmResult | None:
    """Builds gemm_tile_wmma_gfx11 for the GPU of this machine, runs it and checks C. Skips the kernel and returns None if the GPU is not gfx11 or the workgroup tiles do not fit m and n.

    grid_x: column tiles of a window, default: the largest power of two for which the window of B has at most 16 MB."""
    arch: str = get_arch() or "gfx950"
    if not arch.startswith("gfx11"):
        print(f"gemm_tile_wmma_gfx11 skipped: it needs gfx11, this GPU is {arch}")
        return None
    wg_m: int = waves_m * tile_m
    wg_n: int = waves_n * tile_n
    if grid_x == None:
        grid_x = n // wg_n
        while grid_x % 2 == 0 and grid_x * wg_n * k * 2 > 16 * 2**20:
            grid_x //= 2
    if m % wg_m != 0 or grid_x == 0 or n % (grid_x * wg_n) != 0:
        print(f"gemm_tile_wmma_gfx11 skipped: m must be a multiple of {wg_m} and n of {max(grid_x, 1) * wg_n}")
        return None
    file: KernelFile = gemm_tile_wmma_gfx11(None, None, n, k, tile_m, tile_n, waves_m, waves_n, k_chunk, grid_x, LDSConfig.cdna3(), trace_path)
    mem_bytes: int = (n // wg_n * m * k + m // wg_m * k * n) * 2 + m * n * 4 # as gemm_tile_lds. A and B are f16, C is fp32
    return run_gemm(file, arch, (grid_x, m // wg_m, n // (grid_x * wg_n)), mem_bytes, m, n, k, rounds, f"tile_m={tile_m} tile_n={tile_n} waves={waves_m}x{waves_n} k_chunk={k_chunk} grid_x={grid_x}", srsrc, np.float16, b_transposed=True)

def launch_gemm_tile_mfma_cdna4(m: int, n: int, k: int, tile_m: int = 128, tile_n: int = 128, waves_m: int = 2, waves_n: int = 2, k_chunk: int = 128, A_blocks: int | None = None, grid_x: int | None = None, trace_path: str = "gemm_tile_mfma_cdna4.jsonl", rounds: int = 1) -> GemmResult | None:
    """Builds gemm_tile_mfma_cdna4, runs it and checks C. Skips the kernel and returns None if the GPU is not gfx950, the tiles do not fit m, n and k, or the waves of a workgroup do not fit a CU.

    A_blocks: blocks of 16 rows of A that a wave has registers for, default: all blocks of its tile.
    grid_x: column tiles of a window, default: all of them."""
    arch: str = get_arch() or "gfx950"
    if arch != "gfx950":
        print(f"gemm_tile_mfma_cdna4 skipped: it needs gfx950, this GPU is {arch}")
        return None
    wg_m: int = waves_m * tile_m
    wg_n: int = waves_n * tile_n
    A_blocks = A_blocks or tile_m // 16
    grid_x = grid_x or n // wg_n
    if m % wg_m != 0 or n % (grid_x * wg_n) != 0 or k % k_chunk != 0:
        print(f"gemm_tile_mfma_cdna4 skipped: m must be a multiple of {wg_m}, n of {grid_x * wg_n} and k of {k_chunk}")
        return None
    file: KernelFile = gemm_tile_mfma_cdna4(None, None, n, k, tile_m, tile_n, waves_m, waves_n, k_chunk, A_blocks, grid_x, LDSConfig.cdna4(), trace_path)
    # All waves of a workgroup run on one CU. A CU has 4 SIMDs. A SIMD has 512 VGPRs for its waves, a wave takes them in units of 8. AccVGPRs count as VGPRs
    vgprs: int = file.kernels[file.first_symbol()].codeobject["amdhsa_kernel"]["amdhsa_next_free_vgpr"]
    waves_per_simd: int = (waves_m * waves_n + 3) // 4
    if waves_per_simd * ((vgprs + 7) // 8 * 8) > 512:
        print(f"gemm_tile_mfma_cdna4 skipped: {waves_m * waves_n} waves with {vgprs} VGPRs and AccVGPRs each do not fit a CU")
        return None
    mem_bytes: int = n // wg_n * m * k + m // wg_m * k * n + m * n * 2 # as gemm_tile_lds. A and B are FP8, C is BF16
    return run_gemm(file, arch, (grid_x, m // wg_m, n // (grid_x * wg_n)), mem_bytes, m, n, k, rounds, f"tile_m={tile_m} tile_n={tile_n} waves={waves_m}x{waves_n} k_chunk={k_chunk} A_blocks={A_blocks} grid_x={grid_x}", srsrc, ml_dtypes.float8_e4m3fn, ml_dtypes.bfloat16) # FP8 with bias 7, CDNA4 spec 7.3

def launch_gemm_fp8_8w(m: int, n: int, k: int, rounds: int = 1) -> GemmResult | None:
    """Builds gemm_fp8_8w, runs it and checks C. Skips the kernel and returns None if the GPU is not gfx942 or gfx950, or the tiles do not fit m, n and k."""
    arch: str = get_arch() or "gfx950"
    if arch not in ("gfx942", "gfx950"):
        print(f"gemm_fp8_8w skipped: it needs gfx942 or gfx950, this GPU is {arch}")
        return None
    if m % 256 != 0 or n % 256 != 0 or k % 128 != 0:
        print("gemm_fp8_8w skipped: m and n must be a multiple of 256 and k of 128")
        return None
    # the FP8 format has bias 8 on CDNA3 (spec 7.2) and bias 7 on CDNA4 (spec 7.3), Table 30 of both
    fp8: type = ml_dtypes.float8_e4m3fnuz if arch == "gfx942" else ml_dtypes.float8_e4m3fn
    file: KernelFile = gemm_fp8_8w(None, None)
    mem_bytes: int = n // 256 * m * k + m // 256 * k * n + m * n * 2 # as gemm_tile_lds. A and B are FP8, C is BF16
    return run_gemm(file, arch, (n // 256, m // 256, 1), mem_bytes, m, n, k, rounds, "tile 256x256 waves=2x4 k_chunk=128", dtype=fp8, c_dtype=ml_dtypes.bfloat16, dims=(m, k, n), b_transposed=True)

def launch_gemm_fp8_4w(m: int, n: int, k: int, rounds: int = 1) -> GemmResult | None:
    """Builds gemm_fp8_4w, runs it and checks C. Skips the kernel and returns None if the GPU is not gfx950 or the tiles do not fit m, n and k."""
    arch: str = get_arch() or "gfx950"
    if arch != "gfx950":
        print(f"gemm_fp8_4w skipped: it needs gfx950, this GPU is {arch}")
        return None
    if m % 1024 != 0 or n < 512 or n & (n - 1) != 0 or k % 128 != 0 or k < 256:
        print("gemm_fp8_4w skipped: m must be a multiple of 1024, n a power of two from 512 on and k a multiple of 128 from 256 on")
        return None
    file: KernelFile = gemm_fp8_4w(None, None, m, n, k)
    mem_bytes: int = n // 256 * m * k + m // 256 * k * n + m * n * 2 # as gemm_tile_lds. A and B are FP8, C is BF16
    return run_gemm(file, arch, (m // 256 * (n // 256), 1, 1), mem_bytes, m, n, k, rounds, "tile 256x256 waves=2x2 k_chunk=128", srsrc, ml_dtypes.float8_e4m3fn, ml_dtypes.bfloat16, b_transposed=True) # FP8 with bias 7, CDNA4 spec 7.3

def sweep(rounds: int) -> None:
    """Runs every kernel with a few shapes of the matrices. Then prints a table to compare them.
    With these shapes a kernel has many more workgroups than the GPU has CUs. A shape is skipped if A, B and C in fp32 do not fit the free memory of the GPU.

    kernel    ms of the kernel
    transp.   ms that numpy on the host takes to transpose B. gemm_tile_wmma_gfx11, gemm_fp8_8w and gemm_fp8_4w take B transposed
    total     kernel + transp.
    TFLOP/s   2 * m * n * k / kernel
    with tr.  2 * m * n * k / total
    GB/s      bytes that the kernel loads from A and B and stores to C / kernel. Most of it is B: every row of workgroups loads all of B. A larger tile loads less.
    error     largest |C - numpy in fp32|. Then the largest error / bound
    gemm_tile_lds keeps all k columns of its tile in LDS, so it only runs the shapes with k up to 1024.
    gemm_tile_wmma_gfx11 has f16 inputs, gemm_tile_mfma_cdna4, gemm_fp8_8w and gemm_fp8_4w have FP8 inputs. So their A and B are not the ones of the fp32 kernels."""
    shapes: list[tuple[int, int, int]] = [(32, 1024, 512)] if RUNNING_ON_ROCJITSU else [(8192, 8192, 8192), (9216, 8192, 8192), (18432, 16384, 4096)] # m, n, k
    gpu_free: int = hip_check(hip.hipMemGetInfo())[0] # bytes
    launched: list[GemmResult | None] = [] # None: the kernel does not run on this GPU
    for m, n, k in shapes:
        fp32_bytes: int = 4 * (m * k + k * n + m * n) # A, B and C
        if fp32_bytes > gpu_free:
            print(f"m={m} n={n} k={k} skipped: A, B and C in fp32 have {fp32_bytes / 2**30:.1f} GiB, the GPU has {gpu_free / 2**30:.1f} GiB free")
            continue
        launched.append(launch_naive_fp32_gemm(m, n, k, rounds=rounds))
        if k <= 1024:
            launched.append(launch_gemm_tile_lds(m, n, k, 4, rounds=rounds))
            launched.append(launch_gemm_tile_lds(m, n, k, 8, rounds=rounds))
        launched.append(launch_gemm_tile_prefetch(m, n, k, 16, 4, B_bufs=2, rounds=rounds))
        launched.append(launch_gemm_tile_prefetch(m, n, k, 32, 4, B_bufs=4, rounds=rounds))
        launched.append(launch_gemm_tile_wmma_gfx11(m, n, k, rounds=rounds))
        launched.append(launch_gemm_tile_mfma_cdna4(m, n, k, 128, 64, 2, 4, A_blocks=4, rounds=rounds))
        launched.append(launch_gemm_tile_mfma_cdna4(m, n, k, 128, 64, 2, 4, A_blocks=2, rounds=rounds))
        launched.append(launch_gemm_tile_mfma_cdna4(m, n, k, 192, 64, 2, 4, A_blocks=2, rounds=rounds))
        launched.append(launch_gemm_tile_mfma_cdna4(m, n, k, 64, 64, 4, 4, A_blocks=2, rounds=rounds))
        launched.append(launch_gemm_fp8_8w(m, n, k, rounds=rounds))
        launched.append(launch_gemm_fp8_4w(m, n, k, rounds=rounds))
    results: list[GemmResult] = [result for result in launched if result != None]

    print(f"\n{'m':>5} {'n':>5} {'k':>5}  {'kernel':<21}{'config':<80}{'kernel':>10}{'transp.':>10}{'total':>10}{'TFLOP/s':>9}{'with tr.':>9}{'GB/s':>8}{'error':>9}{'of bound':>10}")
    for i, result in enumerate(results):
        if i > 0 and (result.m, result.n, result.k) != (results[i - 1].m, results[i - 1].n, results[i - 1].k):
            print()
        print(f"{result.m:5d} {result.n:5d} {result.k:5d}  {result.kernel:<21}{result.config:<80}{result.ms:10.3f}{result.transpose_ms:10.3f}{result.ms + result.transpose_ms:10.3f}{result.gflops / 1e3:9.3f}{result.gflops_total / 1e3:9.3f}{result.gbs:8.1f}{result.error:9.1e}{result.of_bound:10.1%}")

if __name__ == "__main__":
    parser: argparse.ArgumentParser = argparse.ArgumentParser()
    parser.add_argument("--kernel", choices=("naive_fp32_gemm", "gemm_tile_lds", "gemm_tile_prefetch", "gemm_tile_wmma_gfx11", "gemm_tile_mfma_cdna4", "gemm_fp8_8w", "gemm_fp8_4w"), help="default: all that run on this GPU")
    parser.add_argument("--m", type=int, default=32 if RUNNING_ON_ROCJITSU else 4096)
    parser.add_argument("--n", type=int, default=1024 if RUNNING_ON_ROCJITSU else 4096)
    parser.add_argument("--k", type=int, default=512 if RUNNING_ON_ROCJITSU else 1024)
    parser.add_argument("--rounds", type=int, default=1 if RUNNING_ON_ROCJITSU else 20, help="the time of the fastest round is printed")
    parser.add_argument("--sweep", action="store_true", help="all kernels with a few shapes, then a table with the times, TFLOP/s, GB/s and the errors. Only uses --rounds")
    args: argparse.Namespace = parser.parse_args()
    if args.sweep:
        sweep(args.rounds)
    else:
        if args.kernel in (None, "naive_fp32_gemm"):
            launch_naive_fp32_gemm(args.m, args.n, args.k, rounds=args.rounds)
        if args.kernel in (None, "gemm_tile_lds"):
            launch_gemm_tile_lds(args.m, args.n, args.k, tile_m=8, rounds=args.rounds)
        if args.kernel in (None, "gemm_tile_prefetch"):
            launch_gemm_tile_prefetch(args.m, args.n, args.k, tile_m=32, tile_n=4, rounds=args.rounds)
        if args.kernel in (None, "gemm_tile_wmma_gfx11"):
            launch_gemm_tile_wmma_gfx11(args.m, args.n, args.k, rounds=args.rounds)
        if args.kernel in (None, "gemm_tile_mfma_cdna4"):
            launch_gemm_tile_mfma_cdna4(args.m, args.n, args.k, rounds=args.rounds)
        if args.kernel in (None, "gemm_fp8_8w"):
            launch_gemm_fp8_8w(args.m, args.n, args.k, rounds=args.rounds)
        if args.kernel in (None, "gemm_fp8_4w"):
            launch_gemm_fp8_4w(args.m, args.n, args.k, rounds=args.rounds)

# Copyright Advanced Micro Devices, Inc.
# SPDX-License-Identifier: MIT

if __name__ == '__main__':
    import time
    from samples.launch import launch_vector_add_cpp_mubuf
    from samples.launch import launch_vector_add_global_load
    from samples.launch import launch_vector_add_mubuf_4k
    from samples.launch import launch_naive_fp32_gemm
    from samples.launch import launch_hwreg_test
    from samples.launch import launch_lds_read_write
    from samples.launch import launch_hazard
    from samples.launch import launch_hazard_fixed
    from samples.cdna4.resource_tracking import resouce_tracking_sample
    from samples.gemm_tile import launch_gemm_tile_lds
    from samples.gemm_tile import launch_gemm_tile_prefetch
    from samples.gemm_tile import launch_gemm_tile_wmma_gfx11
    from samples.gemm_tile import launch_gemm_tile_mfma_cdna4
    from samples.gemm_tile import launch_gemm_fp8_8w
    from samples.gemm_tile import launch_gemm_fp8_4w
    from samples.cdna3.memrealtime import launch_memrealtime_regions
    from superasm.rtc.hip_utils import RUNNING_ON_ROCJITSU, get_arch

    begin: float = time.time()
    arch: str = get_arch() or ""
    gemm_size: int = 256 if RUNNING_ON_ROCJITSU else 1024

    if arch.startswith(("gfx9", "gfx11")):
        start: float = time.time()
        launch_gemm_tile_lds(m=16 if RUNNING_ON_ROCJITSU else gemm_size, n=gemm_size, k=gemm_size, tile_m=8)
        print(f"launch_gemm_tile_lds took {time.time()-start}s")

        start = time.time()
        launch_gemm_tile_prefetch(m=32 if RUNNING_ON_ROCJITSU else gemm_size, n=1024, k=gemm_size, tile_m=32, tile_n=4) # n is a multiple of workgroup_size * tile_n
        print(f"launch_gemm_tile_prefetch took {time.time()-start}s")

    if arch.startswith("gfx9"):
        start = time.time()
        launch_naive_fp32_gemm()
        print(f"launch_naive_fp32_gemm took {time.time()-start}s")

    if arch in ("gfx942", "gfx950"): # gemm_fp8_8w needs the FP8 MFMA
        start = time.time()
        launch_gemm_fp8_8w(m=gemm_size, n=gemm_size, k=gemm_size)
        print(f"launch_gemm_fp8_8w took {time.time()-start}s")

    if arch == "gfx950": # buffer_load_dwordx4 with lds=1 is CDNA4 only
        start = time.time()
        launch_gemm_tile_mfma_cdna4(m=gemm_size, n=gemm_size, k=gemm_size)
        print(f"launch_gemm_tile_mfma_cdna4 took {time.time()-start}s")

        start = time.time()
        launch_gemm_fp8_4w(m=1024, n=512 if RUNNING_ON_ROCJITSU else gemm_size, k=gemm_size) # m is a multiple of 1024, n is 512 or more
        print(f"launch_gemm_fp8_4w took {time.time()-start}s")

    if arch.startswith("gfx11"):
        start = time.time()
        launch_gemm_tile_wmma_gfx11(m=gemm_size, n=gemm_size, k=gemm_size)
        print(f"launch_gemm_tile_wmma_gfx11 took {time.time()-start}s")

    if arch.startswith("gfx9"):
        start = time.time()
        launch_hazard()
        print(f"launch_hazard took {time.time()-start}s")

        start = time.time()
        launch_hazard_fixed()
        print(f"launch_hazard_fixed took {time.time()-start}s")

        start = time.time()
        launch_memrealtime_regions(blocks=2 if RUNNING_ON_ROCJITSU else 1024, iterations=16 if RUNNING_ON_ROCJITSU else 4096)
        print(f"launch_memrealtime_regions took {time.time()-start}s")

        if arch == "gfx950": # buffer_load_dwordx4 with lds=1 is CDNA4 only
            start = time.time()
            resouce_tracking_sample(publish_to_viewer=False)
            print(f"resouce_tracking_sample took {time.time()-start}s")

        start = time.time()
        launch_hwreg_test()
        print(f"launch_memmcnt_test took {time.time()-start}s")

        if not RUNNING_ON_ROCJITSU: # rocjitsu does not keep the LDS of a CU between launches like hardware
            start = time.time()
            launch_lds_read_write(cu_override=None)
            print(f"launch_lds_read_write(cu_override=None) took {time.time()-start}s")

            start = time.time()
            launch_lds_read_write(cu_override=64)
            print(f"launch_lds_read_write(cu_override=64) took {time.time()-start}s")

        start = time.time()
        launch_vector_add_global_load()
        print(f"launch_vector_add_global_load took {time.time()-start}s")

        start = time.time()
        launch_vector_add_cpp_mubuf()
        print(f"launch_vector_add_cpp_mubuf took {time.time()-start}s")

        start = time.time()
        launch_vector_add_mubuf_4k()
        print(f"launch_vector_add_mubuf_4k took {time.time()-start}s")

    print(f"ALL SAMPLES EXECUTED IN {time.time()-begin}s")
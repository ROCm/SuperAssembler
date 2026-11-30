# Copyright Advanced Micro Devices, Inc.
# SPDX-License-Identifier: MIT

from typing import Final

from superasm.gen.cdna4_isa import kernel, CDNA4, Function, lgkmcnt, vmcnt_sat, vmcnt
from superasm.regs import VRegs, M0
from superasm.rtc.build_utils import build_kernel_func
from superasm.experimental.kernel_tracker import KernelTracker, LDSConfig, VMemConfig
from superasm.std.lds_allocator import LdsAllocator, Lds
from superasm.std.cdna3.mubuf import mubuf_host
from superasm.std.cdna3.lib import StdLib
from superasm.std.gpr_allocator import sgpr_alloc, vgpr_alloc
from superasm.rtc.hip_utils import hip_check
from superasm.rtc.hip_utils import hip
from superasm.rtc.hip_utils import DeviceArray
import numpy as np

def _f32_to_f16_rtz(x: np.ndarray) -> np.ndarray:
    """v_cvt_pkrtz_f16_f32 rounds toward zero; numpy's astype rounds to nearest.

    Only values whose magnitude grew under round-to-nearest need correcting, and
    for those the toward-zero neighbour is one ulp back.
    """
    nearest: np.ndarray = x.astype(np.float16)
    grew: np.ndarray = np.abs(nearest.astype(np.float32)) > np.abs(x)
    if not grew.any():
        return nearest
    toward_zero: np.ndarray = np.nextafter(nearest, np.zeros_like(nearest))
    return np.where(grew, toward_zero, nearest).astype(np.float16)


def _reference_output(
    host_a: np.ndarray, host_b: np.ndarray, host_c: np.ndarray
) -> np.ndarray:
    """out[n] = f16_rtz(A[n]) * B[n] + C[n], fused. """
    a_lds: np.ndarray = _f32_to_f16_rtz(host_a)
    fused: np.ndarray = (
        a_lds.astype(np.float32) * host_b.astype(np.float32) + host_c.astype(np.float32)
    )
    return fused.astype(np.float16)


def _verify_output(
    host_out: np.ndarray,
    host_a: np.ndarray,
    host_b: np.ndarray,
    host_c: np.ndarray,
) -> bool:
    expected: np.ndarray = _reference_output(host_a, host_b, host_c)

    unwritten: int = int(np.count_nonzero(np.isnan(host_out)))
    if unwritten:
        first: int = int(np.flatnonzero(np.isnan(host_out))[0])
        print(f"FAIL: {unwritten}/{host_out.size} never written, first at {first}")
        return False

    mismatch: np.ndarray = np.flatnonzero(
        host_out.view(np.uint16) != expected.view(np.uint16)
    )
    print(f"exact bit match: {host_out.size - mismatch.size}/{host_out.size}")

    if mismatch.size == 0:
        return True

    for n in mismatch[:8]:
        print(
            f"  [{n:5d}] got {host_out[n]:+.6f}  want {expected[n]:+.6f}  "
            f"(A={host_a[n]:+.6f}, B={host_b[n]:+.6f}, C={host_c[n]:+.6f})"
        )

    # scattered 1-ulp misses point at the rounding model, a structured pattern
    # at addressing -- check whether the values are at least in the right place
    ulp_only: bool = np.allclose(
        host_out.astype(np.float32),
        expected.astype(np.float32),
        rtol=2e-3,
        atol=2e-3,
    )
    print("rounding-model mismatch" if ulp_only else "ADDRESSING MISMATCH")
    return False

def resouce_tracking_sample(publish_to_viewer: bool):
    ldscfg = LDSConfig.cdna4()
    vmemcfg = VMemConfig.cdna4()

    num_floats: int = 64*64
    rng: np.random.Generator = np.random.default_rng(0)
    host_a: np.ndarray = rng.random(num_floats, dtype=np.float32)
    host_b: np.ndarray = rng.random(num_floats, dtype=np.float32).astype(np.float16)
    host_c: np.ndarray = rng.random(num_floats, dtype=np.float32).astype(np.float16)
    host_out: np.ndarray = np.full(num_floats, np.nan, dtype=np.float16)
    num_bytes_a: int = host_a.itemsize * num_floats # num_records
    num_bytes_b: int = host_b.itemsize * num_floats
    num_bytes_c: int = host_c.itemsize * num_floats
    num_bytes_out: int = host_out.itemsize * num_floats

    gpu_a: DeviceArray = hip_check(hip.hipMalloc(num_bytes_a))
    gpu_b: DeviceArray = hip_check(hip.hipMalloc(num_bytes_b))
    gpu_c: DeviceArray = hip_check(hip.hipMalloc(num_bytes_c))
    gpu_out: DeviceArray = hip_check(hip.hipMalloc(num_bytes_out))

    hip_check(hip.hipMemcpy(gpu_a, host_a, num_bytes_a, hip.hipMemcpyKind.hipMemcpyHostToDevice))
    hip_check(hip.hipMemcpy(gpu_b, host_b, num_bytes_b, hip.hipMemcpyKind.hipMemcpyHostToDevice))
    hip_check(hip.hipMemcpy(gpu_c, host_c, num_bytes_c, hip.hipMemcpyKind.hipMemcpyHostToDevice))
    # NaN-fill the output so unwritten elements are detectable
    hip_check(hip.hipMemcpy(gpu_out, host_out, num_bytes_out, hip.hipMemcpyKind.hipMemcpyHostToDevice))

    stride_a: int = 0
    stride_b: int = 0
    stride_c: int = 0

    srsrc_a = mubuf_host(int(gpu_a), num_records=num_bytes_a, stride=stride_a)
    srsrc_b = mubuf_host(int(gpu_b), num_records=num_bytes_b, stride=stride_b)
    srsrc_c = mubuf_host(int(gpu_c), num_records=num_bytes_c, stride=stride_c)

    @kernel(workgroup_size=64)
    def my_tracked_kernel_wv1(func: Function):
        """This is a fabricated example to show how hardware resources can be tracked using KernelTracker
        There is no meaningful computation happening here. Everything is arranged such that it fits into LDS for 1 wave.
        The kernel loads A fp32[] to vgprs, then converts those to fp16 and stores them to LDS[A]. A and B are also loaded to LDS.
        Then 8 fp16 elements per A,B and C are loaded, packed fma computed, and stored to gpu_c/s_ptr_out."""
        THREADS: Final[int] = func.get_workgroup_size()
        assert num_floats % THREADS == 0
        assert num_floats*3*2 <= ldscfg.size # A, B, C each num_floats fp16 elements

        I = CDNA4(func) # instruction recording context
        std = StdLib(func) # instruction macros
        # resource managers:
        s = sgpr_alloc()
        v = vgpr_alloc()
        lds = LdsAllocator(size=ldscfg.size, banks=ldscfg.banks)

        # create tracker and register resource managers
        T = KernelTracker(
            kernel_tag=func.get_name(),
            lds_config=ldscfg, # arch specific addressing mode
            vmem_config=vmemcfg, # arch specific addressing mode
            publish_to_viewer=publish_to_viewer, # publish_to_viewer=False for Agents, they don't need the GUI.
            diff_trace=True, # full trace or only diff per last event
            jsonl_trace_path=f"{func.get_name()}.jsonl" # target path for the instruction / resource trace
            ) 
        T.register_gpr_allocator(s)
        T.register_gpr_allocator(v)
        T.register_lds_allocator(lds)

        m0 = M0()
        I.s_mov_b32(m0, 0) # initialize m0
        m0_host: int = 0

        # initial kernel register state (ROCm Super Assembler's amdhsa_kernel metadata defaults)
        s_kargprt = s.alloc(2) # s[0:1]
        s_bid = s.alloc() # s[2] blockID_x
        v_tid = v.alloc() # v0

        # kernel arguments
        s_mubuf_a = s.alloc(4, align=4)
        s_mubuf_b = s.alloc(4, align=4)
        s_mubuf_c = s.alloc(4, align=4)
        s_ptr_out = s.alloc(2, align=2)

        func.ld_srsrc("A", sdst=s_mubuf_a, kargptr=s_kargprt)
        T.declare_mubuf("A", srsrc=srsrc_a, element_size=host_a.itemsize)

        func.ld_srsrc("B", sdst=s_mubuf_b, kargptr=s_kargprt)
        T.declare_mubuf("B", srsrc_b, element_size=host_b.itemsize)

        func.ld_srsrc("C", sdst=s_mubuf_c, kargptr=s_kargprt)
        T.declare_mubuf("C", srsrc=srsrc_c, element_size=host_c.itemsize)

        func.ld_ptr64("Out", sdst=s_ptr_out, kargptr=s_kargprt)
        T.declare_buffer("Out", base_ptr=int(gpu_out), size=num_bytes_out, stride=0, element_size=host_out.itemsize)

        I.s_waitcnt(lgkmcnt(0)) # wait for kernel arguments to be ready

        vaddr_a_dw4 = v.alloc()
        vaddr_a_dw4_host = [tid*host_a.itemsize*4 for tid in range(THREADS)]
        I.v_mul_u32_u24(vaddr_a_dw4, host_a.itemsize*4, v_tid)

        num_a_loads: int = num_bytes_a // (THREADS*4*4)
        pending_vm_loads: list[VRegs | int] = list()
        offset12_a: int = 0

        for i in range(num_a_loads):
            v_a_f32 = v.alloc(4, align=4, name=f"v_a_f32_{i}")
            I.buffer_load_dwordx4(vdst=v_a_f32, vaddr=vaddr_a_dw4, srsrc=s_mubuf_a, offset12=offset12_a, offen=1)
            T.buffer_load_dwordx4(vdst=v_a_f32, # same as real buffer_load_dword
                                  vaddr=vaddr_a_dw4_host, # expected voffset values for 1 wave. voffset = vaddr[0]. vaddr = (voffset, vindex) if offen=1 and idxen=1
                                  srsrc=srsrc_a, # host side BufSrd created with mubuf_host(int(gpu_a), num_records=num_bytes_a, stride=stride_a), identifier is inferred from the generated address
                                  offset12=offset12_a, # same as real buffer_load_dword
                                  offen=1) # same as real buffer_load_dword
            pending_vm_loads.append(v_a_f32)
            offset12_a += THREADS * 4*4 # dwordx4 per lane
            if offset12_a > vmemcfg.ioffset12_mask:
                I.v_add_u32(vaddr_a_dw4, offset12_a, vaddr_a_dw4)
                vaddr_a_dw4_host = [addr + offset12_a for addr in vaddr_a_dw4_host] # we also need to increment the tracking vaddr
                offset12_a = 0

        del offset12_a
        vaddr_a_dw4.free()
        del vaddr_a_dw4
        s_mubuf_a.free()
        del s_mubuf_a

        offset12_b: int = 0
        offset12_c: int = 0

        vaddr_a_dw2 = v.alloc()
        vaddr_a_dw2_host = [tid*4*2 for tid in range(THREADS)]
        I.v_mul_u32_u24(vaddr_a_dw2, host_a.itemsize*2, v_tid)
        vaddr_b_dw4 = v.alloc()
        vaddr_b_dw4_host = [tid*4*4 for tid in range(THREADS)]
        I.v_mul_u32_u24(vaddr_b_dw4, 4*4, v_tid)
        vaddr_c_dw4 = v.alloc()
        vaddr_c_dw4_host = [tid*4*4 for tid in range(THREADS)]
        I.v_mul_u32_u24(vaddr_c_dw4, 4*4, v_tid)

        lds_a: Lds = lds.alloc(element_size=2, elements=num_floats, name="A_f16")
        lds_b: Lds = lds.alloc(element_size=2, elements=num_floats, name="B_f16")
        lds_c: Lds = lds.alloc(element_size=2, elements=num_floats, name="C_f16")

        I.s_mov_b32(m0, lds_b.start)
        lds_a_elem: int = 0
        lds_b_elem: int = 0
        lds_c_elem: int = 0

        while pending_vm_loads:
            vdst_a = pending_vm_loads.pop(0) # pop oldest
            if isinstance(vdst_a, int):
                break # done with A loads

            I.s_waitcnt(vmcnt_sat(len(pending_vm_loads))) # -i ready
            I.v_cvt_pkrtz_f16_f32(vdst_a[0], vdst_a[0], vdst_a[1]) # first half
            I.v_cvt_pkrtz_f16_f32(vdst_a[1], vdst_a[2], vdst_a[3]) # second half
            I.ds_write_b64(vaddr_a_dw2, vdst_a[0:2], offset16=lds_a[lds_a_elem])
            T.ds_write_b64(vaddr_a_dw2_host, vdst_a[0:2], offset16=lds_a[lds_a_elem]) # log to tracker
            lds_a_elem += 4*THREADS # 4xfp16 per write

            # for B and C (4dword -> 8fp16) lets directly load to LDS for example purposes:
            # MEM_addr = srsrc.Base + IOffset(offset12) + Voffset(vaddr[0])
            # LDS_addr = M0(lds_b.start) + IOffset(offset12) + (TIDinWave * 16) [0..64] * element_size
            if lds_b_elem*lds_b.element_size < num_bytes_b:
                if lds_b_elem == 0:
                    I.s_mov_b32(m0, lds_b.start)
                    m0_host = lds_b.start
                I.buffer_load_dwordx4(vdst=None, vaddr=vaddr_b_dw4, srsrc=s_mubuf_b, offset12=offset12_b, offen=1, lds=1)
                T.buffer_load_dwordx4(vdst=None, vaddr=vaddr_b_dw4_host, srsrc=srsrc_b, offset12=offset12_b, offen=1, lds=1, m0=m0_host) # need to record m0 for LDS_addr calculation
                pending_vm_loads.append(lds_b[lds_b_elem]) # push sentinel
                lds_b_elem += 4*2*THREADS # 4dwords, each dword has to fp16 elements, 64 THREADS
                offset12_b += THREADS*4*4
                if offset12_b > vmemcfg.ioffset12_mask:
                    I.v_add_u32(vaddr_b_dw4, offset12_b, vaddr_b_dw4)
                    vaddr_b_dw4_host = [addr + offset12_b for addr in vaddr_b_dw4_host]
                    I.s_add_u32(m0, m0, offset12_b)
                    m0_host += offset12_b
                    offset12_b = 0
            elif lds_c_elem*lds_c.element_size < num_bytes_c:
                if lds_c_elem == 0: # done with emitting B loads, swap LDS_addr target to C
                    I.s_mov_b32(m0, lds_c.start)
                    m0_host = lds_c.start
                I.buffer_load_dwordx4(vdst=None, vaddr=vaddr_c_dw4, srsrc=s_mubuf_c, offset12=offset12_c, offen=1, lds=1)
                T.buffer_load_dwordx4(vdst=None, vaddr=vaddr_c_dw4_host, srsrc=srsrc_c, offset12=offset12_c, offen=1, lds=1, m0=m0_host) # need to record m0 for LDS_addr calculation
                pending_vm_loads.append(lds_c[lds_c_elem]) # push sentinel
                lds_c_elem += 4*2*THREADS # 4dwords, each dword has to fp16 elements, 64 THREADS
                offset12_c += THREADS*4*4
                if offset12_c > vmemcfg.ioffset12_mask:
                    I.v_add_u32(vaddr_c_dw4, offset12_c, vaddr_c_dw4)
                    vaddr_c_dw4_host = [addr + offset12_c for addr in vaddr_c_dw4_host]
                    I.s_add_u32(m0, m0, offset12_c)
                    m0_host += offset12_c
                    offset12_c = 0

            vdst_a.free()

        vaddr_a_dw2.free() # reclaim some unused registers
        vaddr_b_dw4.free()
        vaddr_c_dw4.free()
        del vaddr_a_dw2
        del vaddr_b_dw4
        del vaddr_c_dw4

        s_mubuf_b.free()
        del s_mubuf_b
        s_mubuf_c.free()
        del s_mubuf_c

        vaddr_out_dw4 = v.alloc()
        vaddr_out_dw4_host = [tid*4*4 for tid in range(THREADS)]
        I.v_mul_u32_u24(vaddr_out_dw4, 4*4, v_tid)

        pending_vm_loads.clear()
        I.s_waitcnt(lgkmcnt(0) & vmcnt(0)) # ds_write_b32 for A -> LDS done

        I.s_barrier() # only needed if we'd have multiple waves, then tracker API needs _wv suffix and vaddr, m0 etc. per wave.

        pending_ds_reads: list[VRegs] = list()
        
        f16_elems_per_wave: int = THREADS * (16//2) # ds_read_b128->16, 2bytes per elements
        num_r_fma_w: int = num_floats // f16_elems_per_wave
        delay: int = min(4, num_r_fma_w//4) # prefetch some elements from LDS

        offset12_store: int = 0
        ptr_out_host: int = int(gpu_out)
        for i in range(num_r_fma_w):
            elem: int = i * f16_elems_per_wave
            vdst_a = v.alloc(4, name=f"a_{elem}")
            vdst_b = v.alloc(4, name=f"b_{elem}")
            vdst_c = v.alloc(4, name=f"c_{elem}")

            I.ds_read_b128(vdst_a, vaddr=vaddr_out_dw4, offset16=lds_a[elem])
            T.ds_read_b128(vdst_a, vaddr=vaddr_out_dw4_host, offset16=lds_a[elem]) # log to tracker
            pending_ds_reads.append(vdst_a)
            I.ds_read_b128(vdst_b, vaddr=vaddr_out_dw4, offset16=lds_b[elem])
            T.ds_read_b128(vdst_b, vaddr=vaddr_out_dw4_host, offset16=lds_b[elem]) # log to tracker
            pending_ds_reads.append(vdst_b)
            I.ds_read_b128(vdst_c, vaddr=vaddr_out_dw4, offset16=lds_c[elem])
            T.ds_read_b128(vdst_c, vaddr=vaddr_out_dw4_host, offset16=lds_c[elem]) # log to tracker
            pending_ds_reads.append(vdst_c)

            if i <= delay:
                continue

            consume: int = 1 if i < num_r_fma_w - 1 else (len(pending_ds_reads) // 3) # consume tail on last round
            for j in range(consume):
                a: VRegs = pending_ds_reads.pop(0)
                b: VRegs = pending_ds_reads.pop(0)
                c: VRegs = pending_ds_reads.pop(0)
                lgkm: int = len(pending_ds_reads)
                I.s_waitcnt(lgkmcnt(lgkm)) # oldest a, b, c ready

                v_fma_dst: VRegs = v.alloc(4) # will pick one of the previous a/b/c allocations, avoids immediate reuse/WAR after global_store_dwordx4
                I.v_pk_fma_f16(v_fma_dst[0], a[0], b[0], c[0])
                I.v_pk_fma_f16(v_fma_dst[1], a[1], b[1], c[1])
                I.v_pk_fma_f16(v_fma_dst[2], a[2], b[2], c[2])
                I.v_pk_fma_f16(v_fma_dst[3], a[3], b[3], c[3])
                I.global_store_dwordx4(vaddr_out_dw4, v_fma_dst, saddr=s_ptr_out, offset13s=offset12_store)
                T.global_store_dwordx4(vaddr_out_dw4_host, v_fma_dst, saddr=ptr_out_host, offset13s=offset12_store) # log to tracker
                if j + 1 < consume: # the next iteration can get the registers of v_fma_dst again. Then its first v_pk_fma_f16 writes them
                    I.s_nop(0) # 2 wait states with the s_waitcnt, CDNA4 Table 11: global_store_dwordx4, then VALU writes the VGPRs of its data
                offset12_store += THREADS*4*4
                if offset12_store > vmemcfg.ioffset12_mask:
                    std.s_add_u64_u32(s_ptr_out, s_ptr_out, offset12_store)
                    ptr_out_host += offset12_store
                    offset12_store = 0

                a.free()
                b.free()
                c.free()
                v_fma_dst.free()

        assert len(pending_ds_reads) == 0
        assert ptr_out_host+offset12_store == int(gpu_out)+num_bytes_out
        I.s_endpgm()
        func.set_lds_size(lds.max_allocated)
        T.stop()

    module, func = build_kernel_func(my_tracked_kernel_wv1) # compile via hiprtc
    func((1, 1, 1), (64, 1, 1), srsrc_a, srsrc_b, srsrc_c, gpu_out) # launch on device 0

    hip_check(hip.hipDeviceSynchronize())
    hip_check(
        hip.hipMemcpy(
            host_out,
            gpu_out,
            num_bytes_out,
            hip.hipMemcpyKind.hipMemcpyDeviceToHost,
        )
    )

    # cleanup
    hip_check(hip.hipFree(gpu_a))
    hip_check(hip.hipFree(gpu_b))
    hip_check(hip.hipFree(gpu_c))
    hip_check(hip.hipFree(gpu_out))

    assert _verify_output(host_out, host_a, host_b, host_c)

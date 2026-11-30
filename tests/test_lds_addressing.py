# Copyright Advanced Micro Devices, Inc.
# SPDX-License-Identifier: MIT

import ctypes
from typing import Any, Callable, Final
import pytest

from superasm.debuginfo import DbgOptions
from superasm.experimental.addressing.lds import LDSConfig
from superasm.experimental.kernel_cache import signature_to_str
from superasm.kernel import kernel, Function

from superasm.std.cdna3.lib import StdLib
from superasm.std.cdna3.mubuf import mubuf_host
from superasm.std.gpr_allocator import sgpr_alloc, vgpr_alloc
from superasm.std.lds_allocator import LdsAllocator
from superasm.regs import SRegs, SReg, VReg, VRegs
from superasm.gen.cdna4_regs import exec, m0
from superasm.gen.cdna4_isa import CDNA4, lgkmcnt, vmcnt

def test_cdna3_config():
    # CDNA3: There are 64 kB memory per compute unit, segmented into 32 banks of 512 Dwords, each bank being 32bits
    # wide. Dwords are placed in the banks serially, but all banks can execute a store or load simultaneously. One
    # work-group can request up to 64 kB memory. Reads across wavefront are dispatched over four cycles in
    # waterfall
    cfg: LDSConfig = LDSConfig.cdna3()
    assert cfg.banks == 32
    assert cfg.segment_size == 512 * 4

def test_cdna4_config():
    # CDNA4: There are 160 kB memory per compute unit, segmented into 64 banks of 640 Dwords, each bank being 32bits
    # wide. Dwords are placed in the banks serially, but all banks can execute a store or load simultaneously. One
    # work-group can request up to 160 kB memory. Reads across wavefront are dispatched over four cycles in
    # waterfall
    cfg: LDSConfig = LDSConfig.cdna4()
    assert cfg.banks == 64
    assert cfg.segment_size == 640 * 4

# GPU TESTS

pytestmark = pytest.mark.usefixtures("requires_hiprtc")

from superasm.rtc.hip_utils import hip_check, get_arch, get_CUs
from superasm.rtc.hip_utils import hip, DeviceArray
from superasm.rtc.program import Stream
from superasm.experimental.kernel_builder import CDNA4Kernel
from superasm.experimental.pytest_utils import PyTestCache, PyTestFunction

GFX_ARCH: str | None = get_arch()
GFX942: bool = GFX_ARCH != None and "gfx942" in GFX_ARCH
GFX950: bool = GFX_ARCH != None and "gfx950" in GFX_ARCH

class SharedState:
    def __init__(self, cfg: LDSConfig) -> None:
        self.kernels: PyTestCache = PyTestCache()
        self.cfg: LDSConfig = cfg
        # kernel arguments
        self.ka_out: DeviceArray = hip_check(hip.hipMalloc(cfg.size))
        hip_check(hip.hipMemsetD8(self.ka_out, 0, cfg.size))

    def free(self):
        hip_check(hip.hipFree(self.ka_out))

@pytest.fixture(scope="session")
def shared_cdna4():
    shared: SharedState = SharedState(LDSConfig.cdna4())
    yield shared
    shared.free()

def knl_lds_identity_1wave_exec(lds_size: int) -> tuple[Callable[[CDNA4Kernel], Any], str]:
    def identity_1wv(I: CDNA4Kernel):
        out_ptr: SRegs = I.s.alloc(2, align=2)
        exec_mask: SRegs = I.s.alloc(2)
        init_data: SReg = I.s.alloc()
        I.function.ld_ptr64("out_ptr", sdst=out_ptr, kargptr=I.kargptr)
        I.function.ld_int64("exec_mask", sdst=exec_mask, kargptr=I.kargptr)
        I.function.ld_int32("init_data", sdst=init_data, kargptr=I.kargptr)

        I.s_waitcnt(lgkmcnt(0))
        assert lds_size % (64*4) == 0
        num_b32writes: int = lds_size // (64*4)

        lds = I.lds.alloc(64*4, num_b32writes) # need to allocate LDS for metadata via CDNA4Kernel / KernelBuilder

        # init with init_data
        with I.v.alloc() as vaddr, I.v.alloc() as vdata, I.s.alloc() as idx:
            I.s_mov_b32(idx, 0)
            I.v_lshlrev_b32(vaddr, 2, I.tid[0]) # vaddr = tid*4 [0..63]*4byte-per-dword

            I.label("loop_init")
            I.v_add_u32(vdata, init_data, vaddr)
            I.ds_write_b32(vaddr, vdata)
            I.v_add_u32(vaddr, 64*4, vaddr)
            I.s_add_u32(idx, idx, 1)
            I.s_cmp_lt_u32(idx, num_b32writes) # if idx < num_writes => loop
            I.s_cbranch_scc1("loop_init")

        I.s_waitcnt(lgkmcnt(0))

        # write masked LDS[vaddr] = vaddr
        with I.v.alloc() as vaddr, I.s.alloc() as idx:
            I.s_mov_b32(idx, 0)
            I.v_lshlrev_b32(vaddr, 2, I.tid[0]) # vaddr = tid*4 [0..63]*4byte-per-dword
            I.label("loop_write")
            I.s_mov_b64(exec, exec_mask)
            I.ds_write_b32(vaddr, vaddr)
            I.s_mov_b64(exec, -1)
            I.v_add_u32(vaddr, 64*4, vaddr)
            I.s_add_u32(idx, idx, 1)
            I.s_cmp_lt_u32(idx, num_b32writes) # if idx < num_writes => loop
            I.s_cbranch_scc1("loop_write")

        I.s_waitcnt(lgkmcnt(0))

        # read unmasked out_ptr[vaddr] = LDS[vaddr]
        with I.v.alloc() as vaddr, I.v.alloc() as vdst_data, I.s.alloc() as idx:
            I.s_mov_b32(idx, 0)
            I.v_lshlrev_b32(vaddr, 2, I.tid[0])
            I.label("loop_read")
            I.ds_read_b32(vdst_data, vaddr)
            I.s_add_u32(idx, idx, 1)
            I.s_waitcnt(lgkmcnt(0))
            I.global_store_dword(vaddr, vdata=vdst_data, saddr=out_ptr)
            I.v_add_u32(vaddr, 64*4, vaddr)
            I.s_cmp_lt_u32(idx, num_b32writes) # if idx < num_writes => loop
            I.s_cbranch_scc1("loop_read")

        I.s_endpgm()
    return identity_1wv, signature_to_str(knl_lds_identity_1wave_exec, lds_size)

@pytest.mark.arch("gfx9")
@pytest.mark.parametrize(
    "exec_mask,poison", [(0xFFFF_FFFF_FFFF_FFFF, 0xCDCDCDCD), (0xFFFF_FFFF_0000_FFFF, 0xFAFAFAFA), (0xF0F0_11FF_1100_FFFF, 0xDEADBEEF)]
)
def test_identity_1wv(shared_cdna4: SharedState, exec_mask: int, poison: int):
    lds_size: Final[int] = LDSConfig.cdna3().size if GFX942 else LDSConfig.cdna4().size
    build, name = knl_lds_identity_1wave_exec(lds_size)
    func: PyTestFunction = shared_cdna4.kernels.cdna4(name, build, dbg_options=DbgOptions.EmitDwarfDebugLineInfo)

    dwords: int = lds_size // 4

    hip_check(hip.hipMemsetD32(shared_cdna4.ka_out, 0, dwords))
    func((1,1,1), (64, 1, 1), shared_cdna4.ka_out, ctypes.c_uint64(exec_mask), ctypes.c_uint32(poison))

    hip_check(hip.hipDeviceSynchronize())
    host_out = (ctypes.c_uint32 * dwords)()
    hip_check(hip.hipMemcpy(ctypes.addressof(host_out), shared_cdna4.ka_out, lds_size, hip.hipMemcpyKind.hipMemcpyDeviceToHost))

    host_ints: list[int] = list(host_out)
    for i, addr in enumerate(host_ints):
        expected: int = i*4 # unmasked
        lane: int = i % 64
        if exec_mask & (1<<lane):
            assert addr == expected, f"Address mismatch: {addr} expected {expected} for dword {i} lane {lane} exec {exec_mask:#x}"
        else:
            progressive_poison: int = (poison + expected) & 0xFFFF_FFFF
            assert addr == progressive_poison, f"Address mismatch: {addr} expected {0} for dword {i} lane {lane} exec {exec_mask:#x}"

from samples.cdna3.write_lds import write_dword_index_xor_valu_lds, write_b32_lds
from samples.cdna3.read_lds import read_lds
import numpy as np

@pytest.mark.arch("gfx9")
@pytest.mark.parametrize("wait_for_stores", [True, False])
@pytest.mark.parametrize("full_cu", [False, True])
def test_lds_independent_dispatch_leaves_stale_lds_data(shared_cdna4: SharedState, full_cu: bool, wait_for_stores: bool):
    lds_size: Final[int] = LDSConfig.cdna3().size if GFX942 else LDSConfig.cdna4().size

    dbg_options: Final[DbgOptions] = DbgOptions.Non # DbgOptions.PrintEmittedInstToStdOut
    init = shared_cdna4.kernels.add_kernel(f"write_b32_lds{lds_size//1024}k.s", build=write_b32_lds, dbg_options=dbg_options, arch=GFX_ARCH, lds_size=lds_size)
    write = shared_cdna4.kernels.add_kernel(f"write_dword_index_xor_valu_lds{lds_size//1024}k_extract_hwid.s", build=write_dword_index_xor_valu_lds, dbg_options=dbg_options, arch=GFX_ARCH, lds_size=lds_size, extract_hwid=True)
    read = shared_cdna4.kernels.add_kernel(f"read_lds_{lds_size//1024}k_wait_for_stores_{wait_for_stores}_extract_hwid.s", build=read_lds, dbg_options=dbg_options, arch=GFX_ARCH, lds_size=lds_size, wait_for_stores=wait_for_stores, extract_hwid=True)
   
    CUs: Final[int] = get_CUs()
    num_blocks: Final[int] = CUs if full_cu else 1
    dwords_per_cu: Final[int] = (lds_size // 4)
    total_dwords: Final[int] = dwords_per_cu * num_blocks
    ka_lds_1wv: DeviceArray = hip_check(hip.hipMalloc(lds_size*num_blocks))
    hip_check(hip.hipMemsetD32(ka_lds_1wv, 0, total_dwords)) # init out buffer to 0

    # first init whole LDS for all CUs with constant value 0xDEADBEEF
    init((CUs,1,1), (64, 1, 1), ctypes.c_uint32(0xDEADBEEF))
    hip_check(hip.hipDeviceSynchronize())

    cu_mask: list[int] = [0x1] # CU 0 only
    mask_arr = (ctypes.c_uint32 * len(cu_mask))(*cu_mask)
    stream: Stream = hip_check(hip.hipExtStreamCreateWithCUMask(len(cu_mask), mask_arr))
    target_stream: Stream | None = stream if num_blocks == 1 else None # if we are not running on the full grid, we need to pin to the same CU

    init_value: Final[ctypes.c_uint32] = ctypes.c_uint32(0xFAFAFAFA)
    host_out: np.ndarray = np.empty(total_dwords, dtype=np.uint32)
    host_hwid_read: np.ndarray = np.empty(num_blocks*2, dtype=np.uint32) # hwid,xccid
    host_hwid_write: np.ndarray = np.empty(num_blocks*2, dtype=np.uint32) # hwid,xccid
    ka_hwid_out: DeviceArray = hip_check(hip.hipMalloc(8*num_blocks)) # 8byte, 2x u32 per block
    hip_check(hip.hipMemsetD32(ka_hwid_out, 0, num_blocks*2))

    # write (bid*(lds_size//4) + dword_addr) xor (int32 argument 'value') to whole LDS allocation via ds_write_b32
    write((num_blocks,1,1), (64, 1, 1), ka_hwid_out, init_value, stream=target_stream) # init CUs block
    hip_check(hip.hipStreamSynchronize(target_stream))
    hip_check(hip.hipMemcpy(host_hwid_write, ka_hwid_out, 8*num_blocks, hip.hipMemcpyKind.hipMemcpyDeviceToHost))
    print(f"{write.func.symbol} dispatch blocks*(hwid,xccid):")
    print(host_hwid_write)

    # read ka_lds_1wv[block] <- LDS
    read((num_blocks,1,1), (64, 1, 1), ka_lds_1wv, ka_hwid_out, stream=target_stream)
    hip_check(hip.hipStreamSynchronize(target_stream))
    hip_check(hip.hipMemcpy(host_hwid_read, ka_hwid_out, 8*num_blocks, hip.hipMemcpyKind.hipMemcpyDeviceToHost))
    hip_check(hip.hipMemcpy(host_out, ka_lds_1wv, lds_size*num_blocks, hip.hipMemcpyKind.hipMemcpyDeviceToHost))
    print(f"{read.func.symbol} dispatch blocks*(hwid,xccid):")
    print(host_hwid_read)

    host_hwid_read_pairs: np.ndarray = host_hwid_read.reshape(num_blocks, 2)
    host_hwid_write_pairs: np.ndarray = host_hwid_write.reshape(num_blocks, 2)

    bad_dispatch: np.ndarray = np.flatnonzero(
        np.any(host_hwid_read_pairs != host_hwid_write_pairs, axis=1)
    )
    print(f"Rescheduled dispatches: {bad_dispatch}")

    want: np.ndarray = np.arange(total_dwords, dtype=np.uint32) ^ np.uint32(init_value.value)
    bad: np.ndarray = np.flatnonzero(host_out != want)

    # cleanup before test assert
    hip_check(hip.hipFree(ka_hwid_out))
    hip_check(hip.hipFree(ka_lds_1wv))
    hip_check(hip.hipStreamDestroy(stream))

    if bad.size > 0:
        assert bad_dispatch.size > 0
        print(f"{bad.size}/{host_out.size} bad dwords, expecting {bad_dispatch.size} rescheduled blocks causing:")
        for k_value in bad[:8]:
            k = int(k_value)
            block: int = k // (lds_size // 4)
            print(f"  block {block} expected {want[k]:#x} from memory: got {host_out[k]:#x}, delta {int(host_out[k]) - int(want[k]):+#x})")

    bad_data_blocks: np.ndarray = np.unique(bad // np.int64(lds_size // 4))
    unexpected_bad_blocks: np.ndarray = np.setdiff1d(bad_data_blocks, bad_dispatch)
    print(f"bad_data_blocks: {bad_data_blocks}")
    print(f"unexpected_bad_blocks: {unexpected_bad_blocks}")

    # assert that data mismatches occure only exaclty at the blocks where waves were scheduled to different CU/XCC (hence getting different physical LDS than expected leading to reading other blocks data)
    assert unexpected_bad_blocks.size == 0, f"Data mismatches occurred in blocks without a dispatch-location mismatch: {unexpected_bad_blocks.tolist()}"

@kernel(workgroup_size=4*64)
def knl_4wv_buffer_load_to_lds(func: Function, lds_size: int, gfx950: bool, extract_hwid: bool = False):
    bytes_per_load_per_wave: Final[int] = 64*16 if gfx950 else 64*4 # buffer_load_dwordx4 vs buffer_load_dword CDNA4 supports dwordx4 direct to LDS load, CDNA3 only one dword.
    bytes_per_load: Final[int] = bytes_per_load_per_wave * 4 # waves at the same time
    total_num_loads: Final[int] = lds_size // bytes_per_load
    assert lds_size % bytes_per_load == 0

    s = sgpr_alloc()
    v = vgpr_alloc()
    lds = LdsAllocator(lds_size, banks=32) # not using banks here
    std = StdLib(func)

    s_kargptr: SRegs = s.alloc(2, align=2)
    assert s_kargptr[0].index == 0
    s_bid: SReg = s.alloc() # s2
    assert s_bid.index == 2
    s_wave_id: SReg = s.alloc() # s3
    s_soffset: SReg = s.alloc() # s4
    s_block_offset: SReg = s.alloc() # s5
    s_mubuf_in: SRegs = s.alloc(4, align=4)
    s_out_ptr: SRegs = s.alloc(2, align=2)
    s_hwid_out_ptr: SRegs = s.alloc(2, align=2)
    
    v_tid: VReg = v.alloc() # [0..255]
    assert v_tid.index == 0 # v0
    v_wave_id: VReg = v.alloc() # v1 [0..3]
    v_tid_in_wave: VReg = v.alloc() # v2 [0..63]
    v_tid_bytes: VReg = v.alloc() # v3
    v_vaddr: VReg = v.alloc() # v4

    I = CDNA4(func)
    # LDS_offset(M0[15:0]) for CDNA3
    # LDS_offset(M0[17:0]) for CDNA4
    if gfx950: # Not using GFX950 here so the gfx942 kernel can run on gfx950 hw
        MAX_M0_OFFSET: int = (1 << 18) - 1
        I.v_lshlrev_b32(v_tid_bytes, 4, v_tid) # tid* 16byte / 4dwords
    else:
        MAX_M0_OFFSET: int = (1 << 16) - 1
        I.v_lshlrev_b32(v_tid_bytes, 2, v_tid) # tid* 4byte / 1dword

    assert lds_size - 1 <= MAX_M0_OFFSET # M0 can address the last LDS byte

    I.v_lshrrev_b32(v_wave_id, 6, v_tid) # v_wave_id = v_tid // 64
    I.v_and_b32(v_tid_in_wave, 63, v_tid) # v_tid_in_wave = v_tid % 64
    I.v_readfirstlane_b32(s_wave_id, v_wave_id) # hazard, need independent inst before consuming s_wave_id
    I.s_mul_i32(s_block_offset, lds_size, s_bid)
    I.s_mov_b32(s_soffset, s_block_offset)

    func.ld_srsrc("mubuf_in", s_mubuf_in, s_kargptr)
    func.ld_ptr64("s_out_ptr", s_out_ptr, s_kargptr)
    if extract_hwid:
        func.ld_ptr64("hwid_out_ptr", s_hwid_out_ptr, s_kargptr)

    # m0[0..3] = [0, 1024, 2048, 3072]
    I.s_mul_i32(m0, bytes_per_load_per_wave, s_wave_id) # m0 wave offset = s_wave_id * bytes_per_load_per_wave

    I.s_waitcnt(lgkmcnt(0)) # s_mubuf_in, s_out_ptr, s_hwid_out_ptr ready

    if extract_hwid:
        # store where this block runs as hwid_out[block] = (hwid, xccid). The host compares these pairs of two dispatches to find blocks that ran on a different CU
        with s.alloc() as hwid, s.alloc() as hwid_field, s.alloc() as xccid, s.alloc() as blk_hwid_out_offset:
            # hwid = {SE_ID, SH_ID, CU_ID}, the HW_ID fields that identify the CU. rocjitsu can't read the whole register
            std.cu_id(hwid) # hwid[3:0] = CU_ID
            std.sh_id(hwid_field) # SH_ID, 1 bit
            I.s_lshl_b32(hwid_field, hwid_field, 4) # above the 4 bits of CU_ID
            I.s_or_b32(hwid, hwid, hwid_field) # hwid[4] = SH_ID
            std.se_id(hwid_field) # SE_ID, 3 bits
            I.s_lshl_b32(hwid_field, hwid_field, 5) # above CU_ID and SH_ID
            I.s_or_b32(hwid, hwid, hwid_field) # hwid[7:5] = SE_ID
            I.s_mul_i32(blk_hwid_out_offset, s_bid, 4+4) # byte offset of this block's pair, 2x u32 per block
            I.s_store_dword(sdata=hwid,sbase=s_hwid_out_ptr,soffset=blk_hwid_out_offset) # hwid_out[block][0] = hwid
            std.xcc_id(xccid) # XCC the wave runs on, HW_ID does not have it
            I.s_add_u32(blk_hwid_out_offset, blk_hwid_out_offset, 4) # second u32 of the pair
            I.s_store_dword(sdata=xccid,sbase=s_hwid_out_ptr,soffset=blk_hwid_out_offset) # hwid_out[block][1] = xccid
            I.s_waitcnt(lgkmcnt(0)) # both stores are done
            std.scalar_writeback() # flush the scalar data cache, so the host can read hwid_out

    s_kargptr.free()
    del s_kargptr
    s_hwid_out_ptr.free()
    del s_hwid_out_ptr

    std.s_add_u64_u32(s_out_ptr, s_out_ptr, s_block_offset) # s_out_ptr += bid*lds_size

    m0_val: int = 0 # just for asserting
    # MEM_addr = srsrc.Base + Soffset + IOffset(offset12) + Voffset(vaddr[0]) + srsrc.Stride * (Vindex(vaddr[1]) + TID)
    # LDS_addr = LDSbase (hw-alloc) + LDS_offset(M0[15:0]) + IOffset(offset12) + (TIDinWave * 4|16) [0..64] * element_size

    # NOTE: inst_offset aka Ioffset aka offset12 is added to both LDS target addr and MEM source address!
    # if you want them to be independent, you need to use soffset=-offset12 so that it cancels out on the MEM source side.
    # Or only use soffset and m0, leave offset12=0, or even simpler, use soffset=m0 for both sides without overrunning offset12
    # in this case we need to use soffset to also apply the block_offset so we can't use soffset=m0

    for i in range(total_num_loads):
        assert m0_val + 3*bytes_per_load_per_wave <= MAX_M0_OFFSET # largest M0 for this load: wave ids are 0..3, wave 3 adds 3*bytes_per_load_per_wave
        elem = lds.alloc(1, bytes_per_load, name=f"buffer_load_{i}") # just to bump allocation for metadata
        if gfx950:
            # MEM_addr = srsrc.Base + Soffset + v_tid_bytes(0..255 * 16)
            # LDS_addr = M0 + (TIDinWave[0..63] * 16)
            I.buffer_load_dwordx4(vdst=None, vaddr=v_tid_bytes, srsrc=s_mubuf_in, offen=1, lds=1, soffset=s_soffset)
        else:
            # MEM_addr = srsrc.Base + Soffset + v_tid_bytes(0..255 * 4)
            # LDS_addr = M0 + (TIDinWave[0..63] * 4)
            I.buffer_load_dword(vdst=None, vaddr=v_tid_bytes, srsrc=s_mubuf_in, offen=1, lds=1, soffset=s_soffset)

        # M0[0..3] = [0, 1024, 2048, 3072] + i * [4096, 4096, 4096, 4096]
        I.s_add_u32(m0, m0, bytes_per_load) # advance LDS_addr, 4-waves worth of loads
        I.s_add_u32(s_soffset, s_soffset, bytes_per_load) # s_soffset += 4096

        m0_val += bytes_per_load

    I.s_waitcnt(lgkmcnt(0) & vmcnt(0))
    I.s_barrier()

    I.v_lshlrev_b32(v_tid_bytes, 4, v_tid) # recompute as tid* 16byte for ds_read_b128 and global_store_dwordx4 below, the gfx942 loads above used tid* 4byte
    I.v_mov_b32(v_vaddr, v_tid_bytes)

    num_ds_read_b128: int = lds_size // (4*64*16)
    num_pending_ds_read: int = 8
    pending_ds_read: list[VRegs] = []
    assert num_ds_read_b128 % num_pending_ds_read == 0
    rw_blocks: int = num_ds_read_b128 // num_pending_ds_read
    for b in range(rw_blocks):
        offset16: int = 0
        for r in range(num_pending_ds_read):
            vdst: VRegs = v.alloc(4, align=2)
            I.ds_read_b128(vdst, vaddr=v_vaddr, offset16=offset16)
            pending_ds_read.append(vdst)
            offset16 += 4*64*16 # 4 waves, 16byte reads on 64 threads
        I.v_add_u32(v_vaddr, offset16, v_vaddr)
        while len(pending_ds_read) > 0:
            vdata = pending_ds_read.pop(0)
            lgkm: int = len(pending_ds_read)
            I.s_waitcnt(lgkmcnt(lgkm))
            I.global_store_dwordx4(v_tid_bytes, vdata, s_out_ptr)
            std.s_add_u64_u32(s_out_ptr, s_out_ptr, 4*64*16)
            vdata.free()

    I.s_waitcnt(vmcnt(0))
    I.s_endpgm()
    assert lds.max_allocated == lds_size
    func.set_lds_size(lds.max_allocated)

@pytest.mark.arch("gfx9")
@pytest.mark.parametrize("full_cu", [False, True])
def test_buffer_load_to_lds_4wv(shared_cdna4: SharedState, full_cu: bool):
    lds_size: Final[int] = LDSConfig.cdna3().size if GFX942 else LDSConfig.cdna4().size

    dbg_options: Final[DbgOptions] = DbgOptions.Non # DbgOptions.EmitDwarfDebugLineInfo | DbgOptions.PrintEmittedInstToStdOut
    wait_for_stores: Final[bool] = False
    init = shared_cdna4.kernels.add_kernel(f"write_b32_lds{lds_size//1024}k.s", build=write_b32_lds, arch=GFX_ARCH, lds_size=lds_size)
    buffer_to_lds = shared_cdna4.kernels.add_kernel(f"knl_4wv_buffer_load_to_lds_{lds_size}_lds_size_gfx950_{GFX950}_extract_hwid", build=knl_4wv_buffer_load_to_lds, dbg_options=dbg_options, lds_size=lds_size, gfx950=GFX950, extract_hwid=True)
    read = shared_cdna4.kernels.add_kernel(f"read_lds_{lds_size//1024}k_wait_for_stores_{wait_for_stores}_extract_hwid.s", build=read_lds, dbg_options=dbg_options, arch=GFX_ARCH, lds_size=lds_size, wait_for_stores=wait_for_stores, extract_hwid=True)

    CUs: Final[int] = get_CUs()
    init((CUs,1,1), (64, 1, 1), ctypes.c_uint32(0x0000_0000)) # init LDS to 0x0000_0000, allways on full CU count
    hip_check(hip.hipDeviceSynchronize())

    num_blocks: Final[int] = CUs if full_cu else 1
    buffer_size: Final[int]  = lds_size*num_blocks
    ka_lds_4wv_in: DeviceArray = hip_check(hip.hipMalloc(buffer_size))
    ka_lds_4wv_out: DeviceArray = hip_check(hip.hipMalloc(buffer_size))
    ka_hwid_out: DeviceArray = hip_check(hip.hipMalloc(8*num_blocks)) # 8byte, 2x u32 per block
    hip_check(hip.hipMemsetD32(ka_hwid_out, 0, num_blocks*2))

    host_hwid_read: np.ndarray = np.empty(num_blocks*2, dtype=np.uint32) # hwid,xccid
    host_hwid_buffer_to_lds: np.ndarray = np.empty(num_blocks*2, dtype=np.uint32) # hwid,xccid

    cu_mask: list[int] = [0x1] # CU 0 only
    mask_arr = (ctypes.c_uint32 * len(cu_mask))(*cu_mask)
    stream: Stream = hip_check(hip.hipExtStreamCreateWithCUMask(len(cu_mask), mask_arr))
    target_stream: Stream | None = stream if num_blocks == 1 else None # if we are not running on the full grid, we need to pin the CU

    num_dwords:Final[int]  = buffer_size//4
    host_in: np.ndarray = np.arange(num_dwords, dtype=np.uint32) << 2 # dword indicies to byte addresses
    hip_check(hip.hipMemcpy(ka_lds_4wv_in, host_in, buffer_size, hip.hipMemcpyKind.hipMemcpyHostToDevice))
    ka_mubuf_in = mubuf_host(int(ka_lds_4wv_in), num_records=buffer_size)

    # 4wv kernel, read from mubuf_in to LDS, then from LDS back to ka_lds_4wv_out
    buffer_to_lds((num_blocks,1,1), (64*4, 1, 1), ka_mubuf_in, ka_lds_4wv_out, ka_hwid_out, stream=target_stream)
    hip_check(hip.hipStreamSynchronize(target_stream))

    # copy back ka_lds_4wv_out and ka_hwid_out
    host_buffer_to_lds_out: np.ndarray = np.empty(num_dwords, dtype=np.uint32)
    hip_check(hip.hipMemcpy(host_buffer_to_lds_out, ka_lds_4wv_out, buffer_size, hip.hipMemcpyKind.hipMemcpyDeviceToHost))
    hip_check(hip.hipMemcpy(host_hwid_buffer_to_lds, ka_hwid_out, 8*num_blocks, hip.hipMemcpyKind.hipMemcpyDeviceToHost))
    print(f"{buffer_to_lds.func.symbol} dispatch blocks*(hwid,xccid):")
    print(host_hwid_buffer_to_lds)

    bad: np.ndarray = np.flatnonzero(host_buffer_to_lds_out != host_in)

    if bad.size > 0:
        print(f"{bad.size}/{host_buffer_to_lds_out.size} bad dwords:")
        for k in bad[:8]:
            k = int(k)
            print(f"  block {k // (lds_size // 4)} expected {host_in[k]:#x} from memory: "
                f"got {host_buffer_to_lds_out[k]:#x} , delta {int(host_buffer_to_lds_out[k]) - int(host_in[k]):+#x})")

    host_read_out: np.ndarray = np.empty(num_dwords, dtype=np.uint32)
    # read_lds is a 1wv kernel: ds_read_b128 -> global_store_dwordx4
    read((num_blocks,1,1), (64, 1, 1), ka_lds_4wv_out, ka_hwid_out, stream=target_stream)
    hip_check(hip.hipStreamSynchronize(target_stream))
    hip_check(hip.hipMemcpy(host_read_out, ka_lds_4wv_out, buffer_size, hip.hipMemcpyKind.hipMemcpyDeviceToHost))
    hip_check(hip.hipMemcpy(host_hwid_read, ka_hwid_out, 8*num_blocks, hip.hipMemcpyKind.hipMemcpyDeviceToHost))
    print(f"{read.func.symbol} dispatch blocks*(hwid,xccid):")
    print(host_hwid_read)

    host_hwid_read_pairs: np.ndarray = host_hwid_read.reshape(num_blocks, 2)
    host_hwid_b2ld_pairs: np.ndarray = host_hwid_buffer_to_lds.reshape(num_blocks, 2)

    bad_dispatch: np.ndarray = np.flatnonzero(
        np.any(host_hwid_read_pairs != host_hwid_b2ld_pairs, axis=1)
    )
    print(f"Rescheduled dispatches: {bad_dispatch}")

    bad2: np.ndarray = np.flatnonzero(host_read_out != host_in)

    if bad2.size > 0:
        assert bad_dispatch.size > 0
        print(f"{bad2.size}/{host_read_out.size} bad dwords, expecting {bad_dispatch.size} rescheduled blocks causing:")
        for k_value in bad2[:8]:
            k = int(k_value)
            print(f"  block {k // (lds_size // 4)} expected {host_in[k]:#x} from memory: "
                f"got {host_read_out[k]:#x} , delta {int(host_read_out[k]) - int(host_in[k]):+#x})")

    # cleanup before test assert
    hip_check(hip.hipFree(ka_lds_4wv_in))
    hip_check(hip.hipFree(ka_lds_4wv_out))
    hip_check(hip.hipFree(ka_hwid_out))
    hip_check(hip.hipStreamDestroy(stream))

    assert bad.size == 0, "Data read back by knl_4wv_buffer_load_to_lds does not match"

    bad_data_blocks: np.ndarray = np.unique(bad2 // np.int64(lds_size // 4))
    unexpected_bad_blocks: np.ndarray = np.setdiff1d(bad_data_blocks, bad_dispatch)
    print(f"bad_data_blocks: {bad_data_blocks}")
    print(f"unexpected_bad_blocks: {unexpected_bad_blocks}")

    # assert that data mismatches occure only exaclty at the blocks where waves were scheduled to different CU/XCC (hence getting different physical LDS than expected leading to reading other blocks data)
    assert unexpected_bad_blocks.size == 0, f"Data mismatches occurred in blocks without a dispatch-location mismatch: {unexpected_bad_blocks.tolist()}"

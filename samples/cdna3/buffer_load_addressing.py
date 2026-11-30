# Copyright Advanced Micro Devices, Inc.
# SPDX-License-Identifier: MIT

from superasm.gen.cdna3_isa import *
from superasm.gen.cdna3_regs import vcc
from superasm.std.gpr_allocator import sgpr_alloc, vgpr_alloc
from superasm.std.cdna3.lib import STD
import ctypes

class ResultType(int, Enum):
    Success = 0x12341234
    InvalidLaunch = 0XFFAABB11 # FABI
    DivergentLoadResult = 0XDD11FFFF # DIFF

class Result(ctypes.LittleEndianStructure):
    _pack_ = 1
    _fields_ = [
        ("type",                ctypes.c_uint32),
        ("VOffset",             ctypes.c_uint32),
        ("VIndex",              ctypes.c_uint32),
        ("lane",                ctypes.c_uint32),
        ("VCC",                 ctypes.c_uint64),
        ("vaddr_global_load",   ctypes.c_uint64 * 64),
        ("vdst_global_load",    ctypes.c_uint64 * 64),
        ("vdst_buffer_load",    ctypes.c_uint64 * 64),
    ]

@kernel(workgroup_size=64, dbg_options=DbgOptions.PrintEmittedInstToStdOutWithLineNumber | DbgOptions.EmitDwarfDebugLineInfo)
def buffer_load_addressing(func: Function, vindex_as_tid: bool, voffset_as_tid_x_bytes: bool, idxen: int, offen: int, add_tid: bool):
    s = sgpr_alloc()
    v = vgpr_alloc()
    
    kargptr: SRegs = s.alloc(2)
    blockID_x: SReg = s.alloc()

    s_voffset: SReg = s.alloc()
    s_vindex: SReg = s.alloc()
    s_soffset: SReg = s.alloc()
    mubuf_stride: SReg = s.alloc()

    mubuf_srsrc: SRegs = s.alloc(4, align=4)
    buffer_ptr64_start: SRegs = s.alloc(2, align=2)
    result_ptr64: SRegs = s.alloc(2, align=2)

    func.ld_int32(name="s_voffset", sdst=s_voffset, kargptr=kargptr)
    func.ld_int32(name="s_vindex", sdst=s_vindex, kargptr=kargptr)
    func.ld_int32(name="mubuf_stride", sdst=mubuf_stride, kargptr=kargptr)
    func.ld_int32(name="s_soffset", sdst=s_soffset, kargptr=kargptr)
    func.ld_srsrc(name="mubuf_srsrc", sdst=mubuf_srsrc, kargptr=kargptr)
    func.ld_ptr64_const(name="buffer_ptr64_start", sdst=buffer_ptr64_start, kargptr=kargptr)
    func.ld_ptr64_const(name="result_ptr64", sdst=result_ptr64, kargptr=kargptr)

    start_label: str = "start"
    store_result_label: str = "store_result"
    exit_label: str = "exit"

    s_waitcnt(lgkmcnt(0)) # kargs ready

    def store_result_marker(result_typ: ResultType):
        with s.alloc() as marker:
            s_mov_b32(marker, result_typ)
            s_store_dword(sdata=marker, sbase=result_ptr64, soffset=Result.type.offset)

    store_result_marker(ResultType.Success) # init result to success

    # init result for invalid launch case
    s_cmpk_eq_u32(blockID_x, 0)
    s_cbranch_scc1(start_label) # jump to start if blockX == 0, otherwise invalid launch
    store_result_marker(ResultType.InvalidLaunch)
    s_branch(exit_label) # exit

    label(start_label)

    threadID_x: VReg = v.alloc()
    vdst_buffer_load: VRegs = v.alloc(2, align=2)
    vaddr_buffer_load: VRegs = v.alloc(2)
    vindex: VReg = vaddr_buffer_load[0]
    voffset: VReg = vaddr_buffer_load[1]
    vdst_global_load: VRegs = v.alloc(2, align=2)
    vaddr_global_load: VRegs = v.alloc(2, align=2)

    tid_bytes: VReg = v.alloc()
    v_mul_u32_u24(tid_bytes, 8, threadID_x) # tid_bytes = tid*8Byte (u64)

    def store_scalar_field(field: Any, sdata: Sequence[SReg] | SReg | Vcc):
        offset: int = field.offset
        match field.size:
            case 4:
                if isinstance(sdata, Sequence):
                    s_store_dword(sdata=sdata[0], sbase=result_ptr64, soffset=offset)
                else:
                    s_store_dword(sdata=sdata, sbase=result_ptr64, soffset=offset)
            case 8:
                assert isinstance(sdata, Sequence) or isinstance(sdata, Vcc)
                s_store_dwordx2(sdata=sdata, sbase=result_ptr64, soffset=offset)
            case _:
                assert False, f"Size {field.size} not supported"

    def store_vector_field(field: Any, vdata: Sequence[VReg]):
        offset: int = field.offset
        assert len(vdata) == 2
        global_store_dwordx2(vaddr=tid_bytes, vdata=vdata, saddr=result_ptr64, offset13s=offset)

    if idxen:
        if vindex_as_tid:
            v_mov_b32(vindex, threadID_x)
        else:
            v_mov_b32(vindex, s_vindex)
    else:
        v_mov_b32(vindex, 0)

    if offen:
        if voffset_as_tid_x_bytes:
            v_mov_b32(voffset, tid_bytes)
        else:
            v_mov_b32(voffset, s_voffset)
    else:
        v_mov_b32(voffset, 0)

    # compute global_load offset from voffset & vindex, mimic mubuf addressing
    with s.alloc(2) as scalar_base_ptr, v.alloc(2) as addend, v.alloc() as global_vindex:
        STD.s_add_u64_u32(scalar_base_ptr, buffer_ptr64_start, s_soffset) # scalar_base_ptr = srsrc_base + soffset
        v_mov_b32(addend[0], voffset)
        v_mov_b32(addend[1], 0) # zero extend VOffset
        v_mov_b32(global_vindex, vindex) # need to alias vindex, to avoid modifying it for global_load_dwordx2 below
        if add_tid:
            v_add_u32(global_vindex, global_vindex, threadID_x)
        v_mad_u64_u32(vdst=vaddr_global_load, sdst=vcc, src0=global_vindex, src1=mubuf_stride, src2=addend) # src0*src1 + src2: vindex*stride + voffset
        v_mov_b64(addend, scalar_base_ptr) # avoid constant bus limitation on v_addc_co_u32_e64
        STD.v_add_u64(vaddr_global_load, vaddr_global_load, addend) # vdst64 = u64(srsrc_base + soffset) + u64(vindex*stride + voffset)

    # vaddr is a 64-bit address. This mode is indicated by saddr set to off.
    global_load_dwordx2(vdst=vdst_global_load, vaddr=vaddr_global_load, saddr=Off())

    # ADDR = srsrc.Base + baseOffset(s_offset) + Voffset + srsrc.Stride * (Vindex + TID)
    enabled_addr: VReg | Sequence[VReg] | Off = Off()
    if idxen and offen:
        enabled_addr = vaddr_buffer_load
    elif idxen and not offen:
        enabled_addr = vindex
    elif not idxen and offen:
        enabled_addr = voffset
    
    buffer_load_dwordx2(vdst=vdst_buffer_load, vaddr=enabled_addr, srsrc=mubuf_srsrc, soffset=s_soffset, idxen=idxen, offen=offen)

    s_waitcnt(vmcnt(0))

    v_cmp_ne_u64(vcc, src0=vdst_global_load, vsrc1=vdst_buffer_load) # vcc[i] = 1 iff vdst_a[i] != vdst_b[i], vcc==0 all good
    s_cbranch_vccz(store_result_label) # VCC 0=all good, skip DivergentResult marker but write full result:

    store_result_marker(ResultType.DivergentLoadResult)

    label(store_result_label)

    lane: SReg = s.alloc()
    s_voffset_divergent: SReg = s.alloc()
    s_vindex_divergent: SReg = s.alloc()

    s_ff1_i32_b64(lane, vcc) # extract lane index of first bit set in vcc
    v_readlane_b32(s_voffset_divergent, voffset, lane)
    v_readlane_b32(s_vindex_divergent,  vindex, lane)

    store_scalar_field(Result.VOffset, s_voffset_divergent)
    store_scalar_field(Result.VIndex, s_vindex_divergent)
    store_scalar_field(Result.lane, lane)
    store_scalar_field(Result.VCC, vcc)
    store_vector_field(Result.vaddr_global_load, vaddr_global_load)
    store_vector_field(Result.vdst_global_load, vdst_global_load)
    store_vector_field(Result.vdst_buffer_load, vdst_buffer_load)

    label(exit_label)

    # submit results
    s_waitcnt(lgkmcnt(0) & vmcnt(0))
    STD.scalar_writeback()
    
    s_endpgm()
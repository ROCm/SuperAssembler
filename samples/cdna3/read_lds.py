# Copyright Advanced Micro Devices, Inc.
# SPDX-License-Identifier: MIT

from superasm.kernel import kernel
from superasm.gen.cdna3_isa import CDNA3, lgkmcnt, vmcnt, SReg, SRegs, VReg, VRegs, AccRegs, DbgOptions
from superasm.std.gpr_allocator import sgpr_alloc, vgpr_alloc, accgpr_alloc
from superasm.std.cdna3.lib import StdLib
from superasm.function import Function

@kernel(workgroup_size=64, dbg_options=DbgOptions.Non) # , dbg_options=DbgOptions.PrintEmittedInstToStdOut
def read_lds(func: Function, lds_size: int, use_accvgprs: bool = False, wait_for_stores: bool = True, extract_hwid: bool = False):
    assert lds_size % (64*16) == 0, f"Invalid lds_size {lds_size}, not multiple of {64*16}byte"
    func.set_lds_size(lds_size)
    num_b128_reads: int = lds_size // (64*16)
    num_dwordx4_stores: int = 0
    num_dwordx4_reads: int = 0

    I = CDNA3(func)
    s = sgpr_alloc()
    v = vgpr_alloc()
    a = accgpr_alloc()
    std = StdLib(func)

    kargptr: SRegs = s.alloc(2)
    bid: SReg = s.alloc()
    tid = vaddr_lds = v.alloc() # alias tid to vaddr_lds, save one reg
    vaddr_mem: VReg = v.alloc()

    I.v_lshlrev_b32(vaddr_lds, 4, tid) # tid*16
    I.v_mov_b32(vaddr_mem, vaddr_lds)  # tid*16

    out_ptr: SRegs = s.alloc(2, align=2)
    func.ld_ptr64("out_ptr", sdst=out_ptr, kargptr=kargptr)
    s_hwid_out_ptr: SRegs = s.alloc(2, align=2)
    if extract_hwid:
        func.ld_ptr64("hwid_out_ptr", s_hwid_out_ptr, kargptr)

    I.s_waitcnt(lgkmcnt(0))
    
    kargptr.free()
    del kargptr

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
            I.s_mul_i32(blk_hwid_out_offset, bid, 4+4) # byte offset of this block's pair, 2x u32 per block
            I.s_store_dword(sdata=hwid,sbase=s_hwid_out_ptr,soffset=blk_hwid_out_offset) # hwid_out[block][0] = hwid
            std.xcc_id(xccid) # XCC the wave runs on, HW_ID does not have it
            I.s_add_u32(blk_hwid_out_offset, blk_hwid_out_offset, 4) # second u32 of the pair
            I.s_store_dword(sdata=xccid,sbase=s_hwid_out_ptr,soffset=blk_hwid_out_offset) # hwid_out[block][1] = xccid
            I.s_waitcnt(lgkmcnt(0)) # both stores are done
            std.scalar_writeback() # flush the scalar data cache, so the host can read hwid_out

    s_hwid_out_ptr.free()
    del s_hwid_out_ptr

    with s.alloc(2, align=2) as block_offset:
        I.s_mul_hi_u32(block_offset[1], lds_size, bid)
        I.s_mul_i32(block_offset[0], lds_size, bid)
        std.s_add_u64(out_ptr, out_ptr, block_offset) # out_ptr += blockID_x * lds_size
    
    bid.free() # don't need blockID_x after this
    del bid

    max_pending_reads:int = 14
    assert max_pending_reads < 15, "lgkmcnt is 4bit"
    # highest number of push_read() calls before first register is freed again, 1 buffter for hazard avoidance (delayed free)
    max_pending_stores:int = (v.num_free() // 4) - max_pending_reads - 1 # the smaller, the more we reduce register usage, BUT we use the whole LDS, so occupancy is limited to 1 anyway.

    if use_accvgprs:
        if wait_for_stores:
            max_pending_stores = 62 # 1 less than 0x3f 'no wait'
        else:
            max_pending_stores += (a.num_free() // 4)

    read_pos: int = 0
    write_pos: int = 0
    offset16: int = 0
    offset13s: int = 0

    pending_reads: list[tuple[VRegs | AccRegs, int]] = list()
    pending_stores: list[tuple[VRegs| AccRegs, int]] = list()

    def pop_read() -> tuple[VRegs| AccRegs, int, int]:
        assert len(pending_reads) > 0
        vdst_data, posr = pending_reads.pop(0)
        lgkm: int = len(pending_reads)
        return vdst_data, lgkm, posr

    def push_read():
        """Allocates"""
        nonlocal num_dwordx4_reads, pending_reads, read_pos, offset16
        assert len(pending_reads) < max_pending_reads
        assert num_dwordx4_reads < num_b128_reads
        vdst_data: VRegs | AccRegs = a.alloc(4, align=2) if v.num_free() < 4 and use_accvgprs else v.alloc(4, align=2)
        pending_reads.append((vdst_data, read_pos))
        I.ds_read_b128(vdst_data, vaddr_lds, offset16=offset16)
        num_dwordx4_reads += 1
        lgkm: int = len(pending_reads)
        func.instructions[-1].comment(f"lgkm: {lgkm} ready: {max_pending_reads-lgkm}")

        offset16 += (64*16)
        read_pos += (64*16)
        if offset16 > 0xFFFF and num_dwordx4_reads < num_b128_reads: # 16bit
            I.v_add_u32(vaddr_lds, offset16, vaddr_lds)
            offset16 = 0

    def push_store(vdst_data: VRegs| AccRegs, posr: int):
        nonlocal num_dwordx4_stores, write_pos, pending_stores, offset13s
        assert len(pending_stores) < max_pending_stores
        assert num_dwordx4_stores < num_b128_reads
        assert posr == write_pos
        pending_stores.append((vdst_data, write_pos))
        I.global_store_dwordx4(vaddr_mem, vdst_data, out_ptr, offset13s=offset13s)
        num_dwordx4_stores += 1
        vm: int = len(pending_stores)
        func.instructions[-1].comment(f"vm: {vm} ready: {max_pending_stores-vm}")

        offset13s += (64*16)
        write_pos += (64*16)
        if offset13s > 4095 and num_dwordx4_stores < num_b128_reads: # 12bit
            I.v_add_u32(vaddr_mem, offset13s, vaddr_mem)
            offset13s = 0

    def pop_store() -> tuple[VRegs| AccRegs, int]:
        nonlocal pending_stores
        assert len(pending_stores) > 0
        vdst_data, posw = pending_stores.pop(0)
        vm: int = len(pending_stores)
        return vdst_data, vm

    for i in range(min(max_pending_reads, num_b128_reads)):
        push_read() # ds_read_b128: v[] = LDS[read_pos]

    while len(pending_reads) > 0:
        wdata: VRegs| AccRegs | None = None
        rdata, lgkm, posr = pop_read() # s_waitcnt lgkmcnt
        waitcnt = lgkmcnt(lgkm)

        if len(pending_stores) >= max_pending_stores and num_dwordx4_stores < num_b128_reads:
            wdata, vm = pop_store()
            if wait_for_stores:
                waitcnt &= vmcnt(vm)
       
        I.s_waitcnt(waitcnt)
        func.instructions[-1].comment(f"{rdata} ready" + (f", {wdata} stored" if wdata else ""))
        push_store(rdata, posr=posr) # global_store_dwordx4 v[] => data -> MEM[write_pos]

        if num_dwordx4_reads < num_b128_reads:
            push_read() # ds_read_b128: v[] = LDS[read_pos]

        if wdata: # we free only after pushing to avoid the LRU VReg Quad being immediately allocated and used again (hazard after global_store)
            wdata.free()

    assert read_pos == write_pos
    assert num_dwordx4_stores == num_b128_reads == num_dwordx4_reads
    assert len(pending_reads) == 0
    assert len(pending_stores) == min(max_pending_stores, num_b128_reads) # don't care for pending writes at end of kernel, we just wait for all of them:
    I.s_waitcnt(vmcnt(0))

    I.s_endpgm()
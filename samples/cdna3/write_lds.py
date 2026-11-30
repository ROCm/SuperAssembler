# Copyright Advanced Micro Devices, Inc.
# SPDX-License-Identifier: MIT

from superasm.kernel import kernel
from superasm.gen.cdna3_isa import CDNA3, lgkmcnt
from superasm.std.gpr_allocator import sgpr_alloc, vgpr_alloc
from superasm.std.cdna3.lib import StdLib
from superasm.function import Function

@kernel(workgroup_size=64)
def write_b32_lds(func: Function, lds_size: int):
    """write int32 argument 'value' to whole LDS allocation via ds_write_b128"""
    assert lds_size % (64*16) == 0, f"Invalid lds_size {lds_size}, not multiple of {64*16}byte"
    func.set_lds_size(lds_size)
    num_b128writes: int = lds_size // (64*16)

    I = CDNA3(func)
    s = sgpr_alloc()
    v = vgpr_alloc()
    std = StdLib(func)

    kargprt = s.alloc(2)
    bid = s.alloc()
    tid = v.alloc()

    value = s.alloc()
    func.ld_int32("value", value, kargprt)
    I.s_waitcnt(lgkmcnt(0))

    with v.alloc(4, align=2) as vdata, v.alloc() as vaddr:
        std.init_regs(vdata, value)
        I.v_lshlrev_b32(vaddr, 4, tid) # tid*16
        offset16: int = 0
        for i in range(num_b128writes): # unroll
            I.ds_write_b128(vaddr, vdata, offset16=offset16)
            offset16 += (64*16)
            if offset16 > 0xFFFF:
                I.v_add_u32(vaddr, offset16, vaddr)
                offset16 = 0

    I.s_waitcnt(lgkmcnt(0))
    I.s_endpgm()

@kernel(workgroup_size=64)
def write_dword_index_xor_valu_lds(func: Function, lds_size: int, extract_hwid: bool = False):
    """write (bid*(lds_size//4) + dword_addr) xor (int32 argument 'value') to whole LDS allocation via ds_write_b32"""
    assert lds_size % (64*4) == 0, f"Invalid lds_size {lds_size}, not multiple of {64*4}byte"
    func.set_lds_size(lds_size)
    num_b32writes: int = lds_size // (64*4)
    num_dwords: int = lds_size // 4

    I = CDNA3(func)
    s = sgpr_alloc()
    v = vgpr_alloc()
    std = StdLib(func)

    kargptr = s.alloc(2)
    bid = s.alloc()
    tid = v.alloc()
    block_offset = s.alloc()

    I.s_mul_i32(block_offset, bid, num_dwords) # block_offset = bid * num_dwords (in units of dwords)

    init_value = s.alloc()
    s_hwid_out_ptr = s.alloc(2, align=2)

    if extract_hwid:
        func.ld_ptr64("hwid_out_ptr", s_hwid_out_ptr, kargptr)

    func.ld_int32("value", init_value, kargptr)

    I.s_waitcnt(lgkmcnt(0))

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

    with v.alloc() as vaddr, v.alloc() as vdata, v.alloc() as dword_idx, s.alloc() as idx:
        I.s_mov_b32(idx, 0)
        I.v_lshlrev_b32(vaddr, 2, tid) # vaddr = tid*4 [0..63]*4byte-per-dword
        I.v_add_u32(dword_idx, block_offset, tid) # dword_idx = bid * num_dwords + tid [0..63]

        I.label("loop_init")
        I.v_xor_b32(vdata, init_value, dword_idx) # vdata = init_value xor dword_idx
        I.ds_write_b32(vaddr, vdata)
        I.v_add_u32(dword_idx, 64, dword_idx) # dword_idx += 64
        I.v_add_u32(vaddr, 64*4, vaddr)
        I.s_add_u32(idx, idx, 1)
        I.s_cmp_lt_u32(idx, num_b32writes) # if idx < num_writes => loop
        I.s_cbranch_scc1("loop_init")

    I.s_waitcnt(lgkmcnt(0))
    I.s_endpgm()

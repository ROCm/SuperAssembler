# Copyright Advanced Micro Devices, Inc.
# SPDX-License-Identifier: MIT

"""CDNA4 kernels with hazards to trigger detection plugin.

``hazard`` has the hazards. ``hazard_fixed`` has the same code with the
wait, barrier, or s_nop that fixes each one.

Cases 1-5 follow the rules in ``doc/machine_readable_spec/cdna4/README.md``:
- 4.4: a vector memory read is done only after ``vmcnt`` drops to 0.
- 8.3: scalar loads can finish out of order. Only ``lgkmcnt(0)`` makes the
  SGPR valid.
- 4.3: ``s_barrier`` lets one wave see LDS writes from another wave.
  ``s_waitcnt`` alone is not enough.

Cases 6-8 need idle cycles, not a wait. ``s_nop N`` waits N + 1 cycles.
- 6: ISA 4.5 Table 11. ``v_rcp_f32`` followed by a normal VALU read.
  gfx950 needs 3, so ``s_nop 2``.
- 7: ISA 7.6 Table 38. A VALU write to a VGPR, then an MFMA reads it.
  Needs 2, so ``s_nop 1``.
- 8: MFMA writes an AGPR, then ``v_accvgpr_read_b32`` reads it. gfx950
  needs 8 for 16x16x16 bf16, so ``s_nop 7``.

The workgroup is 128 threads, two waves of 64. Each case uses its own
registers, so one case does not hide another.
"""

from superasm.function import Function
from superasm.gen.cdna4_isa import CDNA4, DbgOptions, IConstEnum, OFF, SReg, SRegs, VReg, VRegs, AccRegs, kernel, lgkmcnt, vmcnt
from superasm.std.gpr_allocator import AccGprAllocator, SGprAllocator, VGprAllocator, accgpr_alloc, sgpr_alloc, vgpr_alloc

WORKGROUP_SIZE: int = 128
WAVE_SIZE: int = 64
LDS_BYTES: int = WORKGROUP_SIZE * 4


@kernel(
    workgroup_size=WORKGROUP_SIZE,
    lds_size=LDS_BYTES,
    dbg_options=DbgOptions.Non,
)
def hazard(func: Function) -> None:
    I: CDNA4 = CDNA4(func)
    s: SGprAllocator = sgpr_alloc()
    v: VGprAllocator = vgpr_alloc()

    # Set by the hardware: s[0:1] kernarg pointer, s[2] workgroup id, v[0] thread id.
    kargptr: SRegs = s.alloc(2, align=2)
    block_id_x: SReg = s.alloc()
    thread_id_x: VReg = v.alloc()

    in_ptr: SRegs = s.alloc(2, align=2)
    in_srsrc: SRegs = s.alloc(4, align=4)
    out_ptr: SRegs = s.alloc(2, align=2)

    func.ld_ptr64_const("in_ptr", in_ptr, kargptr)
    func.ld_srsrc("in_srsrc", in_srsrc, kargptr)
    func.ld_ptr64("out_ptr", out_ptr, kargptr)
    # Scalar loads can finish out of order, so wait for all of them.
    I.s_waitcnt(lgkmcnt(0))

    byte_offset: VReg = v.alloc()
    I.v_lshlrev_b32(byte_offset, 2, thread_id_x)

    index64: VRegs = v.alloc(2, align=2)
    I.v_mov_b32(index64[0], thread_id_x)
    I.v_mov_b32(index64[1], 0)
    global_addr: VRegs = v.alloc(2, align=2)
    out_addr: VRegs = v.alloc(2, align=2)
    I.v_lshl_add_u64(global_addr, index64, 2, in_ptr)
    I.v_lshl_add_u64(out_addr, index64, 2, out_ptr)

    # 1. The add reads vgpr_raw while the global load is still running.
    vgpr_raw: VReg = v.alloc()
    vgpr_raw_sum: VReg = v.alloc()
    I.global_load_dword(vgpr_raw, global_addr, OFF)
    I.v_add_u32(vgpr_raw_sum, 1, vgpr_raw)
    func.instructions[-1].comment("hazard 1: VGPR read before the load returns (no vmcnt wait)")
    I.s_waitcnt(vmcnt(0) & lgkmcnt(0))

    # 2. The mov overwrites vgpr_waw while the buffer load is still writing it.
    vgpr_waw: VReg = v.alloc()
    I.buffer_load_dword(vgpr_waw, byte_offset, in_srsrc, 0, offen=1)
    I.v_mov_b32(vgpr_waw, 0)
    func.instructions[-1].comment("hazard 2: VGPR overwritten while the load is still writing it")
    I.s_waitcnt(vmcnt(0))

    # 3. The add reads sgpr_raw before the scalar load has returned.
    sgpr_raw: SReg = s.alloc()
    sgpr_raw_sum: SReg = s.alloc()
    func.ld_int32("sgpr_raw", sgpr_raw, kargptr)
    I.s_add_u32(sgpr_raw_sum, sgpr_raw, 1)
    func.instructions[-1].comment("hazard 3: SGPR read before the scalar load returns (no lgkmcnt wait)")
    I.s_waitcnt(lgkmcnt(0))

    # 4. Two scalar loads write the same SGPR. They can finish in either order.
    sgpr_waw: SReg = s.alloc()
    func.ld_int32("sgpr_waw_lo", sgpr_waw, kargptr)
    func.ld_int32("sgpr_waw_hi", sgpr_waw, kargptr)
    func.instructions[-1].comment("hazard 4: two scalar loads to the same SGPR, no wait in between")
    I.s_waitcnt(lgkmcnt(0))

    # 5. Each thread writes its own LDS slot, then reads the slot of the thread
    # in the other wave (tid ^ 64). There is no s_barrier, so the other wave
    # may not have written yet. lgkmcnt(0) only waits for this wave's write.
    lds_addr: VReg = v.alloc()
    lds_data: VReg = v.alloc()
    I.v_lshlrev_b32(lds_addr, 2, thread_id_x)
    I.v_mov_b32(lds_data, thread_id_x)
    I.ds_write_b32(lds_addr, lds_data)
    I.s_waitcnt(lgkmcnt(0))

    peer_id: VReg = v.alloc()
    peer_addr: VReg = v.alloc()
    lds_read: VReg = v.alloc()
    I.v_xor_b32(peer_id, WAVE_SIZE, thread_id_x)
    I.v_lshlrev_b32(peer_addr, 2, peer_id)
    I.ds_read_b32(lds_read, peer_addr)
    func.instructions[-1].comment("hazard 5: LDS read of the other wave's write, no s_barrier")
    I.s_waitcnt(lgkmcnt(0))

    # 6. v_rcp_f32 result is read by the next instruction.
    trans: VReg = v.alloc()
    trans_sum: VReg = v.alloc()
    I.v_rcp_f32(trans, 1.0)
    I.v_add_f32(trans_sum, trans, trans)
    func.instructions[-1].comment("hazard 6: v_rcp_f32 result read right away, needs 3 wait states")

    # 7. The mov writes mfma_a[0], and the MFMA reads it on the next line.
    a: AccGprAllocator = accgpr_alloc()
    mfma_a: VRegs = v.alloc(2, align=2)
    mfma_b: VRegs = v.alloc(2, align=2)
    acc_mfma: AccRegs = a.alloc(4, align=4)
    I.v_mov_b32(mfma_a[0], 0x3F803F80)
    I.v_mov_b32(mfma_a[1], 0x3F803F80)
    I.v_mov_b32(mfma_b[0], 0x3F803F80)
    I.v_mov_b32(mfma_b[1], 0x3F803F80)
    I.v_accvgpr_write_b32(acc_mfma[0], IConstEnum.I0)
    I.v_accvgpr_write_b32(acc_mfma[1], IConstEnum.I0)
    I.v_accvgpr_write_b32(acc_mfma[2], IConstEnum.I0)
    I.v_accvgpr_write_b32(acc_mfma[3], IConstEnum.I0)
    I.v_mov_b32(mfma_a[0], thread_id_x)
    I.v_mfma_f32_16x16x16_bf16(acc_mfma, mfma_a, mfma_b, acc_mfma)
    func.instructions[-1].comment("hazard 7: MFMA reads a VGPR written one instruction earlier, needs 2 wait states")

    # 8. The MFMA writes acc_read, and v_accvgpr_read reads it right after.
    acc_read: AccRegs = a.alloc(4, align=4)
    agpr_val: VReg = v.alloc()
    I.v_accvgpr_write_b32(acc_read[0], IConstEnum.I0)
    I.v_accvgpr_write_b32(acc_read[1], IConstEnum.I0)
    I.v_accvgpr_write_b32(acc_read[2], IConstEnum.I0)
    I.v_accvgpr_write_b32(acc_read[3], IConstEnum.I0)
    I.v_mfma_f32_16x16x16_bf16(acc_read, mfma_b, mfma_b, acc_read)
    I.v_accvgpr_read_b32(agpr_val, acc_read[0])
    func.instructions[-1].comment("hazard 8: AGPR read right after the MFMA writes it, needs 8 wait states")

    # Store the LDS value from case 5. It is wrong if the other wave was late.
    I.global_store_dword(out_addr, lds_read, OFF)
    I.s_waitcnt(vmcnt(0))
    I.s_endpgm()


@kernel(
    workgroup_size=WORKGROUP_SIZE,
    lds_size=LDS_BYTES,
    dbg_options=DbgOptions.Non,
)
def hazard_fixed(func: Function) -> None:
    I: CDNA4 = CDNA4(func)
    s: SGprAllocator = sgpr_alloc()
    v: VGprAllocator = vgpr_alloc()

    # Set by the hardware: s[0:1] kernarg pointer, s[2] workgroup id, v[0] thread id.
    kargptr: SRegs = s.alloc(2, align=2)
    block_id_x: SReg = s.alloc()
    thread_id_x: VReg = v.alloc()

    in_ptr: SRegs = s.alloc(2, align=2)
    in_srsrc: SRegs = s.alloc(4, align=4)
    out_ptr: SRegs = s.alloc(2, align=2)

    func.ld_ptr64_const("in_ptr", in_ptr, kargptr)
    func.ld_srsrc("in_srsrc", in_srsrc, kargptr)
    func.ld_ptr64("out_ptr", out_ptr, kargptr)
    # Scalar loads can finish out of order, so wait for all of them.
    I.s_waitcnt(lgkmcnt(0))

    byte_offset: VReg = v.alloc()
    I.v_lshlrev_b32(byte_offset, 2, thread_id_x)

    index64: VRegs = v.alloc(2, align=2)
    I.v_mov_b32(index64[0], thread_id_x)
    I.v_mov_b32(index64[1], 0)
    global_addr: VRegs = v.alloc(2, align=2)
    out_addr: VRegs = v.alloc(2, align=2)
    I.v_lshl_add_u64(global_addr, index64, 2, in_ptr)
    I.v_lshl_add_u64(out_addr, index64, 2, out_ptr)

    # 1. Wait for the global load before the add reads vgpr_raw.
    vgpr_raw: VReg = v.alloc()
    vgpr_raw_sum: VReg = v.alloc()
    I.global_load_dword(vgpr_raw, global_addr, OFF)
    I.s_waitcnt(vmcnt(0) & lgkmcnt(0))
    func.instructions[-1].comment("fixed 1: wait for the load before the add reads it")
    I.v_add_u32(vgpr_raw_sum, 1, vgpr_raw)

    # 2. Wait for the buffer load before the mov overwrites vgpr_waw.
    vgpr_waw: VReg = v.alloc()
    I.buffer_load_dword(vgpr_waw, byte_offset, in_srsrc, 0, offen=1)
    I.s_waitcnt(vmcnt(0))
    func.instructions[-1].comment("fixed 2: wait for the load before overwriting its VGPR")
    I.v_mov_b32(vgpr_waw, 0)

    # 3. Wait for the scalar load before the add reads sgpr_raw.
    sgpr_raw: SReg = s.alloc()
    sgpr_raw_sum: SReg = s.alloc()
    func.ld_int32("sgpr_raw", sgpr_raw, kargptr)
    I.s_waitcnt(lgkmcnt(0))
    func.instructions[-1].comment("fixed 3: wait for the scalar load before the add reads it")
    I.s_add_u32(sgpr_raw_sum, sgpr_raw, 1)

    # 4. Wait for the first scalar load before starting the second one.
    sgpr_waw: SReg = s.alloc()
    func.ld_int32("sgpr_waw_lo", sgpr_waw, kargptr)
    I.s_waitcnt(lgkmcnt(0))
    func.instructions[-1].comment("fixed 4: wait for the first scalar load before the second")
    func.ld_int32("sgpr_waw_hi", sgpr_waw, kargptr)
    I.s_waitcnt(lgkmcnt(0))

    # 5. Wait for this wave's LDS write, then s_barrier so the other wave's
    # write is done too. Only after that does the cross-wave read make sense.
    lds_addr: VReg = v.alloc()
    lds_data: VReg = v.alloc()
    I.v_lshlrev_b32(lds_addr, 2, thread_id_x)
    I.v_mov_b32(lds_data, thread_id_x)
    I.ds_write_b32(lds_addr, lds_data)
    I.s_waitcnt(lgkmcnt(0))
    func.instructions[-1].comment("fixed 5: wait for this wave's LDS write before the barrier")
    I.s_barrier()
    func.instructions[-1].comment("fixed 5: barrier, so the other wave's LDS write is done")

    peer_id: VReg = v.alloc()
    peer_addr: VReg = v.alloc()
    lds_read: VReg = v.alloc()
    I.v_xor_b32(peer_id, WAVE_SIZE, thread_id_x)
    I.v_lshlrev_b32(peer_addr, 2, peer_id)
    I.ds_read_b32(lds_read, peer_addr)
    I.s_waitcnt(lgkmcnt(0))
    func.instructions[-1].comment("fixed 5: wait for the LDS read before using the value")

    # 6. Put 3 wait states (s_nop 2) between v_rcp_f32 and the add that reads it.
    trans: VReg = v.alloc()
    trans_sum: VReg = v.alloc()
    I.v_rcp_f32(trans, 1.0)
    I.s_nop(2)
    func.instructions[-1].comment("fixed 6: s_nop 2 = 3 wait states after v_rcp_f32")
    I.v_add_f32(trans_sum, trans, trans)

    # 7. Put 2 wait states (s_nop 1) between the mov and the MFMA.
    a: AccGprAllocator = accgpr_alloc()
    mfma_a: VRegs = v.alloc(2, align=2)
    mfma_b: VRegs = v.alloc(2, align=2)
    acc_mfma: AccRegs = a.alloc(4, align=4)
    I.v_mov_b32(mfma_a[0], 0x3F803F80)
    I.v_mov_b32(mfma_a[1], 0x3F803F80)
    I.v_mov_b32(mfma_b[0], 0x3F803F80)
    I.v_mov_b32(mfma_b[1], 0x3F803F80)
    I.v_accvgpr_write_b32(acc_mfma[0], IConstEnum.I0)
    I.v_accvgpr_write_b32(acc_mfma[1], IConstEnum.I0)
    I.v_accvgpr_write_b32(acc_mfma[2], IConstEnum.I0)
    I.v_accvgpr_write_b32(acc_mfma[3], IConstEnum.I0)
    I.v_mov_b32(mfma_a[0], thread_id_x)
    I.s_nop(1)
    func.instructions[-1].comment("fixed 7: s_nop 1 = 2 wait states before the MFMA reads the VGPR")
    I.v_mfma_f32_16x16x16_bf16(acc_mfma, mfma_a, mfma_b, acc_mfma)

    # 8. Put 8 wait states (s_nop 7) between the MFMA and the AGPR read.
    acc_read: AccRegs = a.alloc(4, align=4)
    agpr_val: VReg = v.alloc()
    I.v_accvgpr_write_b32(acc_read[0], IConstEnum.I0)
    I.v_accvgpr_write_b32(acc_read[1], IConstEnum.I0)
    I.v_accvgpr_write_b32(acc_read[2], IConstEnum.I0)
    I.v_accvgpr_write_b32(acc_read[3], IConstEnum.I0)
    I.v_mfma_f32_16x16x16_bf16(acc_read, mfma_b, mfma_b, acc_read)
    I.s_nop(7)
    func.instructions[-1].comment("fixed 8: s_nop 7 = 8 wait states before the AGPR read")
    I.v_accvgpr_read_b32(agpr_val, acc_read[0])

    I.global_store_dword(out_addr, lds_read, OFF)
    I.s_waitcnt(vmcnt(0))
    I.s_endpgm()

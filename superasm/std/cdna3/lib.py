# Copyright Advanced Micro Devices, Inc.
# SPDX-License-Identifier: MIT

from typing import Callable, Sequence, Any

from ...regs import FlatScratch, SReg, TtmpReg, VReg, Exec, Vcc, XNackMask, assert_length
from ...gen.cdna3_isa import CDNA3
from ...encoding import cdna3 as _enc
from ...function import Function
from ...encoding.generic import Context

# https://github.com/ROCm/amdgpu/blob/d2762fd86fce89f0b32614aeca806a548c7f6993/drivers/gpu/drm/amd/amdkfd/cwsr_trap_handler_gfx9.asm#L83

def vmcnt_hwreg_lo() -> _enc.HwReg: # bits 0-3
    """Lower 4 bits"""
    return _enc.HwReg(_enc.HwRegId.IbSTS, offset=0, size=4)

def vmcnt_hwreg_hi() -> _enc.HwReg: # bits 22-23
    """Upper 2 bits"""
    return _enc.HwReg(_enc.HwRegId.IbSTS, offset=22, size=2)

def lgkmcnt_hwreg() -> _enc.HwReg: # bits 8-11
    return _enc.HwReg(_enc.HwRegId.IbSTS, offset=8, size=4)

def expcnt_hwreg() -> _enc.HwReg: # bits 4-6, CDNA3 only
    return _enc.HwReg(_enc.HwRegId.IbSTS, offset=4, size=3)

def xcc_hwreg() -> _enc.HwReg: # bits 0-3
    return _enc.HwReg(_enc.HwRegId.XccId, offset=0, size=4)

def wave_hwreg() -> _enc.HwReg: # bits 0-3
    return _enc.HwReg(_enc.HwRegId.HwId, offset=0, size=4)

def simd_hwreg() -> _enc.HwReg: # bits 4-5
    return _enc.HwReg(_enc.HwRegId.HwId, offset=4, size=2)

def pipe_hwreg() -> _enc.HwReg: # bits 6-7
    return _enc.HwReg(_enc.HwRegId.HwId, offset=6, size=2)

def cu_hwreg() -> _enc.HwReg: # bits 8-11
    return _enc.HwReg(_enc.HwRegId.HwId, offset=8, size=4)

def sh_hwreg() -> _enc.HwReg: # bit 12
    return _enc.HwReg(_enc.HwRegId.HwId, offset=12, size=1)

def se_hwreg() -> _enc.HwReg: # bits 13-15
    return _enc.HwReg(_enc.HwRegId.HwId, offset=13, size=3)

def tg_hwreg() -> _enc.HwReg: # bits 16-19
    return _enc.HwReg(_enc.HwRegId.HwId, offset=16, size=4)

def vm_hwreg() -> _enc.HwReg: # bits 20-23
    return _enc.HwReg(_enc.HwRegId.HwId, offset=20, size=4)

def queue_hwreg() -> _enc.HwReg: # bits 24-26
    return _enc.HwReg(_enc.HwRegId.HwId, offset=24, size=3)

def state_hwreg() -> _enc.HwReg: # bits 27-29
    return _enc.HwReg(_enc.HwRegId.HwId, offset=27, size=3)

def me_hwreg() -> _enc.HwReg: # bits 30-31
    return _enc.HwReg(_enc.HwRegId.HwId, offset=30, size=2)

class StdLib:
    """
    NOTE: Any function added must take all registers consumed as parameter and NEVER implicitly allocate or access registers or LDS or other resources that are not explicitly passed to the function.
    This is to avoid running out of resources unexpectedly when calling any of the StdLib functions.
    """
    def __init__(self, func: Function | None) -> None:
        self._func: Function | None = func
    def ctx(self):
        return self._func or Context.get()

    def init_regs(self, dst: Sequence[SReg] | Sequence[VReg], value: int | Sequence[int] | SReg | Sequence[SReg] = 0):
        I = CDNA3(self.ctx())
        num: int = len(dst)
        values = [value] * num if (isinstance(value, int) or isinstance(value, SReg)) else value
        assert len(values) == num
        for d, src in zip(dst, values):
            if isinstance(d, SReg):
                I.s_mov_b32(d, src)
            else:
                I.v_mov_b32(d, src)

    def lane_id64(self, vdst: VReg) -> VReg: # wave64
        I = CDNA3(self.ctx())
        I.v_mbcnt_lo_u32_b32(vdst, -1, 0)
        I.v_mbcnt_hi_u32_b32(vdst, -1, vdst)
        return vdst

    def lane_id32(self, vdst: VReg) -> VReg: # wave32
        CDNA3(self.ctx()).v_mbcnt_lo_u32_b32(vdst, -1, 0)
        return vdst

    def active_lane_cnt64(self, vdst: VReg) -> VReg: # wave64
        I = CDNA3(self.ctx())
        I.v_mbcnt_lo_u32_b32(vdst, Exec.lo, 0)
        I.v_mbcnt_hi_u32_b32(vdst, Exec.hi, vdst)
        return vdst

    def active_lane_cnt32(self, vdst: VReg) -> VReg: # wave32
        CDNA3(self.ctx()).v_mbcnt_lo_u32_b32(vdst, Exec.lo, 0)
        return vdst

    def get_vmcnt(self, sdst: _enc.SOP_SDST32_06b266, stmp32: _enc.SOP_SDST32_06b266) -> _enc.SOP_SDST32_06b266:
        """sdst = IB_STS.VM_CNT (0..63): number of VMEM instructions issued but not yet returned.

        VM_CNT is split into the IB_STS bits 3:0 and 23:22, which are read one after the other.
        The result is only exact if VM_CNT[5:4] does not change between the two reads. stmp32 is overwritten.
        """
        assert sdst is not stmp32
        I = CDNA3(self.ctx())
        I.s_getreg_b32(sdst=sdst, reg=vmcnt_hwreg_lo())
        I.s_getreg_b32(sdst=stmp32, reg=vmcnt_hwreg_hi())
        # full_vmcnt = (vm_cnt_hi << 4) | vm_cnt_lo => full 6-bit vmcnt (0..63)
        I.s_lshl_b32(stmp32, stmp32, 4)
        I.s_or_b32(sdst, sdst, stmp32)
        return sdst
    
    def get_lgkmcnt(self, sdst: _enc.SOP_SDST32_06b266) -> _enc.SOP_SDST32_06b266:
        """sdst = IB_STS.LGKM_CNT (0..15): number of LDS, GDS (CDNA3 only), scalar memory and message instructions issued but not yet completed."""
        return CDNA3(self.ctx()).s_getreg_b32(sdst=sdst, reg=lgkmcnt_hwreg())
    
    def get_exptcnt(self, sdst: _enc.SOP_SDST32_06b266) -> _enc.SOP_SDST32_06b266:
        """sdst = IB_STS.EXP_CNT (0..7): number of GDS instructions issued that have not yet read their data from VGPRs.

        CDNA3 only. EXP_CNT is unused on CDNA4 and not part of its IB_STS table.
        """
        return CDNA3(self.ctx()).s_getreg_b32(sdst=sdst, reg=expcnt_hwreg())
    
    def xcc_id(self, sdst: _enc.SOP_SDST32_06b266) -> _enc.SOP_SDST32_06b266:
        """sdst = XCC_ID[3:0]: ID of the XCC this wave is running on"""
        return CDNA3(self.ctx()).s_getreg_b32(sdst=sdst, reg=xcc_hwreg())

    def wave_id(self, sdst: _enc.SOP_SDST32_06b266) -> _enc.SOP_SDST32_06b266:
        """HW_ID.WAVE_ID: wave buffer slot number"""
        return CDNA3(self.ctx()).s_getreg_b32(sdst=sdst, reg=wave_hwreg())

    def simd_id(self, sdst: _enc.SOP_SDST32_06b266) -> _enc.SOP_SDST32_06b266:
        """HW_ID.SIMD_ID: SIMD which the wave is assigned to within the CU"""
        return CDNA3(self.ctx()).s_getreg_b32(sdst=sdst, reg=simd_hwreg())

    def pipe_id(self, sdst: _enc.SOP_SDST32_06b266) -> _enc.SOP_SDST32_06b266:
        """HW_ID.PIPE_ID: pipeline from which the wave was dispatched"""
        return CDNA3(self.ctx()).s_getreg_b32(sdst=sdst, reg=pipe_hwreg())

    def cu_id(self, sdst: _enc.SOP_SDST32_06b266) -> _enc.SOP_SDST32_06b266:
        """HW_ID.CU_ID: compute unit the wave is assigned to"""
        return CDNA3(self.ctx()).s_getreg_b32(sdst=sdst, reg=cu_hwreg())

    def sh_id(self, sdst: _enc.SOP_SDST32_06b266) -> _enc.SOP_SDST32_06b266:
        """HW_ID.SH_ID: shader array (within an SE) the wave is assigned to. Is set to zero."""
        return CDNA3(self.ctx()).s_getreg_b32(sdst=sdst, reg=sh_hwreg())

    def se_id(self, sdst: _enc.SOP_SDST32_06b266) -> _enc.SOP_SDST32_06b266:
        """HW_ID.SE_ID: shader engine the wave is assigned to"""
        return CDNA3(self.ctx()).s_getreg_b32(sdst=sdst, reg=se_hwreg())

    def tg_id(self, sdst: _enc.SOP_SDST32_06b266) -> _enc.SOP_SDST32_06b266:
        """HW_ID.TG_ID: thread-group ID"""
        return CDNA3(self.ctx()).s_getreg_b32(sdst=sdst, reg=tg_hwreg())

    def vm_id(self, sdst: _enc.SOP_SDST32_06b266) -> _enc.SOP_SDST32_06b266:
        """HW_ID.VM_ID: virtual memory ID"""
        return CDNA3(self.ctx()).s_getreg_b32(sdst=sdst, reg=vm_hwreg())

    def queue_id(self, sdst: _enc.SOP_SDST32_06b266) -> _enc.SOP_SDST32_06b266:
        """HW_ID.QUEUE_ID: queue from which this wave was dispatched"""
        return CDNA3(self.ctx()).s_getreg_b32(sdst=sdst, reg=queue_hwreg())

    def state_id(self, sdst: _enc.SOP_SDST32_06b266) -> _enc.SOP_SDST32_06b266:
        """HW_ID.STATE_ID: state ID (unused)"""
        return CDNA3(self.ctx()).s_getreg_b32(sdst=sdst, reg=state_hwreg())

    def me_id(self, sdst: _enc.SOP_SDST32_06b266) -> _enc.SOP_SDST32_06b266:
        """HW_ID.ME_ID: micro-engine ID"""
        return CDNA3(self.ctx()).s_getreg_b32(sdst=sdst, reg=me_hwreg())

    # Using SDST64 for SRC operand here to be able to use [] accessor
    def s_add_u64(self, sdst: _enc.SOP_SDST64_a319e6, src0: _enc.SOP_SDST64_a319e6, src1: _enc.SOP_SDST64_a319e6) -> _enc.SOP_SDST64_a319e6:
        """Accumulate two 64bit values into sdst(u64) = src0(u64) + src1(u64)"""
        assert_length(sdst, 2)
        assert_length(src0, 2)
        assert_length(src1, 2)
        I = CDNA3(self.ctx())
        I.s_add_u32( sdst[0], src0[0], src1[0])
        I.s_addc_u32(sdst[1], src0[1], src1[1])
        return sdst

    def s_add_u64_u32(self, sdst: _enc.SOP_SDST64_a319e6, src0: _enc.SOP_SSRC64_e9f591, src1: _enc.SOP_SSRC32_c5d631) -> _enc.SOP_SDST64_a319e6:
        """Accumulate one 64bit and one 32bit value into sdst(u64) = src0(u64) + src1(u32)"""
        assert_length(sdst, 2)
        assert_length(src0, 2)
        I = CDNA3(self.ctx())
        I.s_add_u32( sdst[0], src0[0],  src1)
        I.s_addc_u32(sdst[1], src0[1],  0)
        return sdst

    type __VSRC64_HELPER_TYPE = Sequence[VReg] | Sequence[SReg] | FlatScratch | XNackMask | Vcc | Sequence[TtmpReg] | Exec
    def v_add_u64(self, vdst: Sequence[VReg], vsrc0: __VSRC64_HELPER_TYPE, vsrc1: __VSRC64_HELPER_TYPE, carry: _enc.VOP3_SDST64_718cc4 = Vcc()) -> Sequence[VReg]:
        """Accumulate two 64bit values into vdst(u64) = src0(u64) + src1(u64)"""
        assert_length(vdst, 2)
        assert_length(vsrc0, 2)
        assert_length(vsrc1, 2)
        I = CDNA3(self.ctx())
        I.v_add_co_u32_e64( vdst[0], carry, vsrc0[0], vsrc1[0])
        I.v_addc_co_u32_e64(vdst[1], carry, vsrc0[1], vsrc1[1], carry)
        return vdst

    def v_add_u64_u32(self, vdst: Sequence[VReg], vsrc0: __VSRC64_HELPER_TYPE, vsrc1: _enc.VOP3_SRC32_d578c4, carry: _enc.VOP3_SDST64_718cc4 = Vcc()) -> Sequence[VReg]:
        """Accumulate one 64bit and one 32bit value into vdst(u64) = vsrc0(u64) + vsrc1(u32)"""
        assert_length(vdst, 2)
        assert_length(vsrc0, 2)
        I = CDNA3(self.ctx())
        I.v_add_co_u32_e64( vdst[0], carry, vsrc0[0], vsrc1)
        I.v_addc_co_u32_e64(vdst[1], carry, vsrc0[1], 0,    carry)
        return vdst

    def s_sub_u64(self, sdst: _enc.SOP_SDST64_a319e6, src0: _enc.SOP_SDST64_a319e6, src1: _enc.SOP_SDST64_a319e6) -> _enc.SOP_SDST64_a319e6:
        """Subtract two 64bit values into sdst(u64) = src0(u64) - src1(u64); use this for s_cmp_lt_u64"""
        assert_length(sdst, 2)
        assert_length(src0, 2)
        assert_length(src1, 2)
        I = CDNA3(self.ctx())
        I.s_sub_u32( sdst[0], src0[0], src1[0])
        I.s_subb_u32(sdst[1], src0[1], src1[1])
        return sdst

    def s_sub_u64_u32(self, sdst: _enc.SOP_SDST64_a319e6, src0: _enc.SOP_SDST64_a319e6, src1: _enc.SOP_SSRC32_c5d631) -> _enc.SOP_SDST64_a319e6:
        """Subtract a 32bit value from a 64bit value into: sdst(64) = src0(u64) - src1(u32)"""
        assert_length(sdst, 2)
        assert_length(src0, 2)
        I = CDNA3(self.ctx())
        I.s_sub_u32( sdst[0], src0[0], src1)
        I.s_subb_u32(sdst[1], src0[1], 0)
        return sdst

    def v_sub_u64(self, vdst: Sequence[VReg], vsrc0: __VSRC64_HELPER_TYPE, vsrc1: __VSRC64_HELPER_TYPE, carry: _enc.VOP3_SDST64_718cc4 = Vcc()) -> Sequence[VReg]:
        """Subtract two 64bit values into: vdst(u64) = src0(u64) - src1(u64)"""
        assert_length(vdst, 2)
        assert_length(vsrc0, 2)
        assert_length(vsrc1, 2)
        I = CDNA3(self.ctx())
        I.v_sub_co_u32_e64( vdst[0], carry, vsrc0[0], vsrc1[0])
        I.v_subb_co_u32_e64(vdst[1], carry, vsrc0[1], vsrc1[1], carry)
        return vdst

    def v_sub_u64_u32(self, vdst: Sequence[VReg], vsrc0: __VSRC64_HELPER_TYPE, vsrc1: _enc.VOP3_VSRC32_6802ce, carry: _enc.VOP3_SDST64_718cc4 = Vcc()) -> Sequence[VReg]:
        """Subtract a 32bit value from a 64bit value into: vdst(64) = src0(u64) - src1(u32)"""
        assert_length(vdst, 2)
        assert_length(vsrc0, 2)
        I = CDNA3(self.ctx())
        I.v_sub_co_u32_e64( vdst[0], carry, vsrc0[0], vsrc1)
        I.v_subb_co_u32_e64(vdst[1], carry, vsrc0[1], 0,    carry)
        return vdst

    # https://lists.llvm.org/pipermail/llvm-commits/Week-of-Mon-20200706/803546.html
    # The algorithm here is based on ideas from "Software Integer Division", Tom Rodeheffer, August 2008.
    # unsigned udiv(unsigned x, unsigned y) {
    #   // Initial estimate of inv(y). The constant is less than 2^32 to ensure
    #   // that this is a lower bound on inv(y), even if some of the calculations
    #   // round up.
    #   unsigned z = (unsigned)((4294967296.0 - 512.0) * v_rcp_f32((float)y)); // 0x4f7ffffe = 4294967296.0 - 512.0
    #
    #   // One round of UNR (Unsigned integer Newton-Raphson) to improve z.
    #   // Empirically this is guaranteed to give a "two-y" lower bound on
    #   // inv(y).
    #   z += umulh(z, -y * z);
    #
    #   // Quotient/remainder estimate.
    #   unsigned q = umulh(x, z);
    #   unsigned r = x - q * y;
    #
    #   // Two rounds of quotient/remainder refinement.
    #   if (r >= y) {
    #     ++q;
    #     r -= y;
    #   }
    #   if (r >= y) {
    #     ++q;
    #     r -= y; // FW we can skip this, only 2 rounds done here
    #   }
    #
    #   return q;
    # }
    def uint_div(self, sdst: SReg, x: SReg, y: SReg, stmp: SReg, vtmp4: Sequence[VReg]) -> SReg:
        """sdst = x(u32) / y(u32)
        V_RCP_IFLAG_F32: D0.f32 = 1.0F / S0.f32

        Unsigned usage:
        CVT_F32_U32
        RCP_IFLAG_F32
        MUL_F32 (2**32 - 1) 4294967295 
        CVT_U32_F32

        Signed usage:
        CVT_F32_I32
        RCP_IFLAG_F32
        MUL_F32 (2**31 - 1) 2147483647
        CVT_I32_F32
        """
        assert_length(vtmp4, 4)
        I = CDNA3(self.ctx())
        I.v_cvt_f32_u32   (vtmp4[0],   y)                    # v_tmp[0] = f32(y)
        I.s_sub_i32       (stmp,      0,         y)          # s_tmp = -y
        I.v_rcp_iflag_f32 (vtmp4[0],   vtmp4[0])             # vtmp[0] = 1/vtmp[0]
        I.s_nop(0)
        # unsigned z = (unsigned)((4294967296.0 - 512.0) * v_rcp_f32((float)y));
        I.v_mul_f32       (vtmp4[0],   0x4f7ffffe,vtmp4[0])  # vtmp[0] *= 4294966784
        I.v_cvt_u32_f32   (vtmp4[0],   vtmp4[0])             # vtmp[0] = u32(vtmp[0])
        # z += umulh(z, -y * z);
        I.v_mul_lo_u32    (vtmp4[1],   stmp,      vtmp4[0])
        I.v_mul_hi_u32    (vtmp4[1],   vtmp4[0],  vtmp4[1])
        I.v_add_u32       (vtmp4[0],   vtmp4[0],  vtmp4[1])
        # unsigned q = umulh(x, z);
        I.v_mul_hi_u32    (vtmp4[0],   x,         vtmp4[0])
        # unsigned r = x - q * y;
        I.v_mul_lo_u32    (vtmp4[1],   vtmp4[0],  y) # q * y
        I.v_sub_u32       (vtmp4[3],   x,         vtmp4[1]) # x - q * y
        # if (r >= y) {
        #   ++q;
        #   r -= y;
        # }
        I.v_add_u32       (vtmp4[2],   1,         vtmp4[0]) # ++q;
        I.v_cmp_le_u32    (Vcc(),       y,        vtmp4[3]) # y < r
        I.v_subrev_u32    (vtmp4[1],   y,         vtmp4[3]) # r -= y;
        I.s_nop(0)
        I.v_cndmask_b32   (vtmp4[0],   vtmp4[0],  vtmp4[2], Vcc()) # vtmp[0][x] = Vcc()[x] ? q(vtmp[0]) : q+1(vtmp[2])
        I.v_cndmask_b32   (vtmp4[3],   vtmp4[3],  vtmp4[1], Vcc()) # vtmp[3][x] = Vcc()[x] ? r(vtmp[3]) : r-=y(vtmp[1])
        #  if (r >= y) {
        #    ++q;
        #  }
        I.v_add_u32       (vtmp4[1],   1,         vtmp4[0]) # ++q;
        I.v_cmp_le_u32    (Vcc(),       y,        vtmp4[3]) # y < r
        I.s_nop(1)
        I.v_cndmask_b32   (vtmp4[3],   vtmp4[0],  vtmp4[1], Vcc()) # vtmp[3][x] = Vcc()[x] ? q(vtmp[0]) : q+1(vtmp[1])
        I.s_nop(3)
        I.v_readfirstlane_b32        (sdst,       vtmp4[3]) # ret q
        I.s_nop(4) # 5 wait states, Table 11: VALU writes SGPR, then VMEM reads that SGPR
        return sdst
    
    def scalar_writeback(self) -> None:
        """Write back dirty scalar mem to L0 (s_dcache_wb). Required after s_store. Remember to issue s_waitcnt(lgkmcnt(0)) before this function."""
        I = CDNA3(self.ctx())
        I.s_dcache_wb()
        I.s_waitcnt(_enc.lgkmcnt(0))

    def get_memrealtime(self, sdst: _enc.SMEM_SDST64) -> _enc.SMEM_SDST64:
        """Read the current real-time counter value (64 bit tick counter based on hipDeviceAttributeWallClockRate frequency)"""
        I = CDNA3(self.ctx())
        I.s_memrealtime(sdst)
        I.s_waitcnt(_enc.lgkmcnt(0))
        return sdst

    def memrealtime_region(self, sdst_ticks_result: _enc.SMEM_SDST64, sdst_begin: _enc.SMEM_SDST64, sdst_end: _enc.SMEM_SDST64, region: Callable[[], Any], instrument: bool = True):
        """
        Wraps region() into a s_memrealtime block and returns the difference in tick values to be used with superasm.rtc.hip_utils.ticks_to_seconds(ticks) iff instrument == True, otherwise just executes region().
        This can used to profile portions of kernel code while allowing the kernel build to disable this instrumentation when building the kernel for 'release'
        """
        I = CDNA3(self.ctx())
        if instrument:
            I.s_memrealtime(sdst_begin)
            I.s_waitcnt(_enc.lgkmcnt(0))

        region()

        if instrument:
            I.s_memrealtime(sdst_end)
            I.s_waitcnt(_enc.lgkmcnt(0))
            I.s_sub_u32(sdst_ticks_result[0], sdst_end[0], sdst_begin[0])
            I.s_subb_u32(sdst_ticks_result[1], sdst_end[1], sdst_begin[1])
    
STD: StdLib = StdLib(func=None)
# Copyright Advanced Micro Devices, Inc.
# SPDX-License-Identifier: MIT

from typing import Final

class LDSConfig:
    def __init__(self, size: int, banks: int, m0_bits: int, bank_width: int, lgkmcnt_max: int) -> None:
        assert size % banks == 0
        self.size: Final[int] = size
        self.banks: Final[int] = banks
        self.bank_width: Final[int] = bank_width
        """bytes per bank"""
        self.segment_size: Final[int] = size // banks
        self.m0_bits: Final[int] = m0_bits
        self.m0_mask: Final[int] = (1<<m0_bits)-1
        self.ioffset12_mask: Final[int] = (1<<12)-1
        self.lgkmcnt_max: Final[int] = lgkmcnt_max
        """s_waitcnt(lgkmcnt(x < lgkmcnt_max)) wait until counter reaches x. s_waitcnt(lgkmcnt(lgkmcnt_max)) -> no wait!"""


    def bank(self, addr: int) -> int:
        assert 0 <= addr < self.size, "Invalid address, out-of-bounds"
        bank: int = (addr // self.bank_width) % self.banks
        return bank

    @staticmethod
    def cdna3():
        """
        CDNA3: There are 64 kB memory per compute unit, segmented into 32 banks of 512 Dwords, each bank being 32bits
        wide. Dwords are placed in the banks serially, but all banks can execute a store or load simultaneously. One
        work-group can request up to 64 kB memory. Reads across wavefront are dispatched over four cycles in
        waterfall
        """
        return LDSConfig(size=64*1024, banks=32, bank_width=4, m0_bits=16, lgkmcnt_max=0xf)

    @staticmethod
    def cdna4():
        """
        CDNA4: There are 160 kB memory per compute unit, segmented into 64 banks of 640 Dwords, each bank being 32bits
        wide. Dwords are placed in the banks serially, but all banks can execute a store or load simultaneously. One
        work-group can request up to 160 kB memory. Reads across wavefront are dispatched over four cycles in
        waterfall
        """
        return LDSConfig(size=160*1024, banks=64, bank_width=4, m0_bits=18, lgkmcnt_max=0xf)

    # DS_READ/DS_WRITE:
    # LDS_Addr = LDS_BASE + VGPR[ADDR] + {InstrOffset1,InstrOffset0}
    def ds_addr(self, offset: int, vaddr: list[int], exec_mask: int = 0xFFFF_FFFF_FFFF_FFFF) -> list[int]:
        max_lane: int = exec_mask.bit_length()
        addr: list[int] = list()
        assert len(vaddr) >= max_lane
        for tid_in_wave in range(max_lane):
            if exec_mask & (1 << tid_in_wave):
                addr.append(offset + vaddr[tid_in_wave])
        return addr

    # DS_READ2/DS_WRITE2: Note that LDS_ADDR1 is used only for READ2*, WRITE2*, and WREXCHG2*.
    # LDS_Addr0 = LDS_BASE + VGPR[ADDR] + InstrOffset0*ADJ +
    # LDS_Addr1 = LDS_BASE + VGPR[ADDR] + InstrOffset1*ADJ
    #    Where ADJ = 4 for 8, 16 and 32-bit data types; and ADJ = 8 for 64-bit
    def ds_addr2(self, offset0: int, offset1: int, adj: int, vaddr: list[int], exec_mask: int = 0xFFFF_FFFF_FFFF_FFFF) -> list[tuple[int, int]]:
        max_lane: int = exec_mask.bit_length()
        addr: list[tuple[int, int]] = list()
        assert len(vaddr) >= max_lane
        for tid_in_wave in range(max_lane):
            if exec_mask & (1 << tid_in_wave):
                addr.append((vaddr[tid_in_wave] + offset0*adj, vaddr[tid_in_wave] + offset1*adj))
        return addr

    # buffer_load to LDS:
    #   BUFFER_LOAD_{ubyte, sbyte, ushort, sshort, dword, dwordX3, dwordX4, format_x}. NOTE FW: no dwordX2
    # LDS_addr = LDSbase (hw-alloc) + LDS_offset(M0[15:0]) + inst_offset(offset12) + (TIDinWave * 4) [0..64] * bytes-per-dword
    # base = LDSbase (hw-alloc) + LDS_offset(M0[15:0]) + inst_offset(offset12)
    # stride = bytes-per-word = 4 or 16 in case of dwordX3 and dwordX4
    # width = same as stride, expect for dwordX3 where it is 12 due to: For loads to LDS with data-size of 3 or 4 dwords, the equation is modified to be: (TIDinWAve * 16). Note that LOAD\_DWORDX3 writes 3 dwords and skips the 4th.
    # exec = exec mask for this access

    # MEM_addr = srsrc.Base + Soffset + IOffset(offset12) + Voffset(vaddr[0]) + srsrc.Stride * (Vindex(vaddr[1]) + TID)
    # LDS_addr = LDSbase (hw-alloc) + LDS_offset(M0[15:0]) + IOffset(offset12) + (TIDinWave * 4|16) [0..64] * element_size
    def buffer_ds_addr(self, m0: int, ioffset:int, stride: int, exec_mask: int = 0xFFFF_FFFF_FFFF_FFFF) -> list[int]:
        assert 0 <= m0 <= self.m0_mask, f"m0={m0} exceeds {self.m0_mask}(M0[{self.m0_bits}:0])"
        assert 0 <= ioffset <= (1<<12)-1, f"ioffset={ioffset} exceeds {(1<<12)-1}(12bit)"
        max_lane: int = exec_mask.bit_length()
        addr: list[int] = list()
        for tid_in_wave in range(max_lane):
            if exec_mask & (1 << tid_in_wave):
                addr.append((m0&self.m0_mask)+(ioffset&self.ioffset12_mask) + tid_in_wave*stride)
        return addr

    def buffer_load_ubyte(self, m0: int, ioffset: int, exec: int = 0xFFFF_FFFF_FFFF_FFFF) -> list[int]:
        return self.buffer_ds_addr(m0=m0, ioffset=ioffset, stride=4, exec_mask=exec)
    def buffer_load_sbyte(self, m0: int, ioffset: int, exec: int = 0xFFFF_FFFF_FFFF_FFFF) -> list[int]:
        return self.buffer_ds_addr(m0=m0, ioffset=ioffset, stride=4, exec_mask=exec)
    def buffer_load_ushort(self, m0: int, ioffset: int, exec: int = 0xFFFF_FFFF_FFFF_FFFF) -> list[int]:
        return self.buffer_ds_addr(m0=m0, ioffset=ioffset, stride=4, exec_mask=exec)
    def buffer_load_sshort(self, m0: int, ioffset: int, exec: int = 0xFFFF_FFFF_FFFF_FFFF) -> list[int]:
        return self.buffer_ds_addr(m0=m0, ioffset=ioffset, stride=4, exec_mask=exec)
    def buffer_load_dword(self, m0: int, ioffset: int, exec: int = 0xFFFF_FFFF_FFFF_FFFF) -> list[int]:
        return self.buffer_ds_addr(m0=m0, ioffset=ioffset, stride=4, exec_mask=exec)
    def buffer_load_dwordx3(self, m0: int, ioffset: int, exec: int = 0xFFFF_FFFF_FFFF_FFFF) -> list[int]:
        return self.buffer_ds_addr(m0=m0, ioffset=ioffset, stride=16, exec_mask=exec)
    def buffer_load_dwordx4(self, m0: int, ioffset: int, exec: int = 0xFFFF_FFFF_FFFF_FFFF) -> list[int]:
        return self.buffer_ds_addr(m0=m0, ioffset=ioffset, stride=16, exec_mask=exec)

# The address comes from VGPR, and both ADDR and InstrOffset are byte addresses.
# Specify only one address by setting both offsets to the same value. This causes only one read or write to occur
# and uses only the first DATA0.

type Phase = list[list[tuple[int, int]]] # inclusive lane ranges in time interval
# https://rocm.blogs.amd.com/software-tools-optimization/cdna4-gemm-kernels/README.html#lds-access-bank-conflicts-and-swizzling
# https://rocm.blogs.amd.com/software-tools-optimization/4wave-fp8gemm/README.html#lds-swizzling
DS_READ_B128_PHASE: Phase = [
    [(0,3),     (12,15),    (20,27)], # Phase 0
    [(4,11),    (16,19),    (28,31)], # Phase 1
    [(32,35),   (44,47),    (52,59)], # Phase 2
    [(36,43),   (48,51),    (60,63)], # Phase 3
]
# Copyright Advanced Micro Devices, Inc.
# SPDX-License-Identifier: MIT

from typing import Final

class VMemConfig:
    def __init__(self, m0_bits: int, num_record_bits: int, vmcnt_max: int) -> None:
        self.m0_bits: Final[int] = m0_bits
        self.m0_mask: Final[int] = (1<<m0_bits)-1
        self.num_record_bits: Final[int] = num_record_bits
        self.num_record_mask: Final[int] = (1<<num_record_bits)-1
        self.ioffset12_mask: Final[int] = (1<<12)-1
        self.vmcnt_max: Final[int] = vmcnt_max
        """s_waitcnt(vmcnt(x < vmcnt_max)) wait until counter reaches x. s_waitcnt(vmcnt(vmcnt_max)) -> no wait!"""

    @staticmethod
    def cdna3():
        return VMemConfig(m0_bits=16, num_record_bits=32, vmcnt_max=0x3f)

    @staticmethod
    def cdna4():
        return VMemConfig(m0_bits=18, num_record_bits=32, vmcnt_max=0x3f)

    def buffer_load(self, soffset: int, ioffset: int, voffset: list[int] | None = None, vindex: list[int] | None= None, stride: int = 0, base: int = 0, add_tid: bool = False, exec_mask: int = 0xFFFF_FFFF_FFFF_FFFF) -> list[int]:
        max_lane: int = exec_mask.bit_length()
        addr: list[int] = list()
        const_offset:int = base + soffset + ioffset
        if add_tid:
            assert not vindex, "VIndex not supported with add_tid_enabled"
        for tid_in_wave in range(max_lane):
            if exec_mask & (1 << tid_in_wave):
                vec_offset: int = voffset[tid_in_wave] if voffset else 0
                vec_index: int = (vindex[tid_in_wave] if vindex else 0) + (tid_in_wave if add_tid else 0)
                dyn_offset: int = vec_offset + vec_index*stride
                assert dyn_offset <= self.num_record_mask, f"Dynamic offset {dyn_offset} (voffset+vindex*stride) exceeds {self.num_record_bits} bits -> wrap around to {(dyn_offset&self.num_record_mask)}!"
                addr.append(const_offset + (dyn_offset&self.num_record_mask))
        return addr

    # Address = vaddr + offset13s. vaddr is a 64-bit address. This mode is indicated by saddr set to off.
    # Address = saddr + vaddr + offset13s. vaddr is a 32-bit offset. This mode is used when saddr is not off.
    def global_store(self, vaddr: list[int], saddr: int, offset13s: int = 0, exec: int = 0xFFFF_FFFF_FFFF_FFFF) -> list[int]:
        max_lane: int = exec.bit_length()
        addr: list[int] = list()
        const_offset:int = saddr + offset13s
        for tid_in_wave in range(max_lane):
            if exec & (1 << tid_in_wave):
                vaddr32_bit: bool = vaddr[tid_in_wave]<=0xFFFF_FFFF
                if not vaddr32_bit:
                    assert saddr == 0, "vaddr is a 64-bit address. This mode is indicated by saddr set to off."
                addr.append(const_offset + vaddr[tid_in_wave])
        return addr

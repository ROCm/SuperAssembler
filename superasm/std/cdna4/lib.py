# Copyright Advanced Micro Devices, Inc.
# SPDX-License-Identifier: MIT

from ...gen.cdna4_isa import CDNA4
from ...function import Function
from ...regs import VReg
from ..cdna3.lib import StdLib as StdLibCDNA3
from ..cdna3.lib import vmcnt_hwreg_lo, vmcnt_hwreg_hi, lgkmcnt_hwreg, xcc_hwreg # re-export cdna3 free-functions, execpt expcnt
from ..cdna3.lib import wave_hwreg, simd_hwreg, pipe_hwreg, cu_hwreg, sh_hwreg, se_hwreg, tg_hwreg, vm_hwreg, queue_hwreg, state_hwreg, me_hwreg # HW_ID fields are the same on CDNA4

class StdLib(StdLibCDNA3):
    def __init__(self, func: Function | None) -> None:
        super().__init__(func=func)
    # add CDNA4 only functions here

STD: StdLib = StdLib(func=None)
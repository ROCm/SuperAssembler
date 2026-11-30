# Copyright Advanced Micro Devices, Inc.
# SPDX-License-Identifier: MIT

from typing import Sequence
from ..operands import Opr
from ..regs import SReg, VReg, TtmpReg, AccReg, Vcc, VccHi, VccLo, XNackMask, XNackMaskLo, XNackMaskHi, FlatScratch, FlatScratchLo, FlatScratchHi
from ..std.generic import align_up
from ..instruction import Instruction
from ..amdhsa import KernelMetadataMapV3, CodeObjectV3

import os
VALIDATE_LDS_ALLOCATED: bool = os.getenv("SUPERASM_VALIDATE_LDS_ALLOCATED", str(__debug__)).lower() in ('true', '1', 't')

def _gfx9_finalize_func(instructions: list[Instruction], metadata: KernelMetadataMapV3, codeobject: CodeObjectV3):
    func_name: str = metadata['name']
    lds_size: int = codeobject['amdhsa_kernel'].get('amdhsa_group_segment_fixed_size', 0)
    max_sgpr: int = -1
    max_vgpr: int = -1
    max_agpr: int = -1
    max_ttmp: int = -1
    vcc: int = 0
    vcc_lo: int = 0
    vcc_hi: int = 0
    xnack: int = 0
    xnack_lo: int = 0
    xnack_hi: int = 0
    flat_scratch: int = 0
    flat_scratch_lo: int = 0
    flat_scratch_hi: int = 0

    def account_register(op: Opr):
        nonlocal max_sgpr, max_vgpr, max_agpr, max_ttmp
        nonlocal vcc, vcc_lo, vcc_hi
        nonlocal xnack, xnack_lo, xnack_hi
        nonlocal flat_scratch, flat_scratch_lo, flat_scratch_hi

        if isinstance(op, SReg):
            if max_sgpr < op.index:
                max_sgpr = op.index
        elif isinstance(op, VReg):
            if max_vgpr < op.index:
                max_vgpr = op.index
        elif isinstance(op, AccReg):
            if max_agpr < op.index:
                max_agpr = op.index
        elif isinstance(op, TtmpReg):
            if max_ttmp < op.index:
                max_ttmp = op.index
        elif isinstance(op, Vcc):
            vcc = 1
        elif isinstance(op, VccLo):
            vcc_lo = 1
        elif isinstance(op, VccHi):
            vcc_hi = 1
        elif isinstance(op, XNackMask):
            xnack = 1
        elif isinstance(op, XNackMaskLo):
            xnack_lo = 1
        elif isinstance(op, XNackMaskHi):
            xnack_hi = 1
        elif isinstance(op, FlatScratch):
            flat_scratch = 1
        elif isinstance(op, FlatScratchLo):
            flat_scratch_lo = 1
        elif isinstance(op, FlatScratchHi):
            flat_scratch_hi = 1

    for inst in instructions:
        for opr in inst.operands:
            if isinstance(opr, Sequence):
                account_register(opr[0])
                account_register(opr[-1])
            else:
                account_register(opr)

        if VALIDATE_LDS_ALLOCATED and lds_size == 0:
            assert not inst.mnemonic.startswith("ds_"), f"Kernel {func_name} emits '{inst}' but does not allocate LDS memory!"
            if inst.mnemonic.startswith("buffer_load"):
                assert all("lds" not in mod.eval() for mod in inst.modifiers), f"Kernel {func_name} emits '{inst}' but does not allocate LDS memory!"
            assert "_lds_" not in inst.mnemonic, f"Kernel {func_name} emits '{inst}' but does not allocate LDS memory!"

    # vcc_count: int = 0 # either 0 (vcc not used), 1 (vcc_lo XOR vcc_hi used), 2 (vcc or vcc_lo an vcc_hi used)
    vcc_count: int = min(vcc * 2 + vcc_lo + vcc_hi, 2)
    xnack_count: int = min(xnack * 2 + xnack_lo + xnack_hi, 2)
    flat_scratch_count: int = min(flat_scratch * 2 + flat_scratch_lo + flat_scratch_hi, 2)

    vgpr_count: int = max_vgpr + 1
    accvgpr_count: int = max_agpr + 1
    ttmp_count: int = max_ttmp + 1

    if ttmp_count > 16:
        print(f"TtmpReg count exceeds 16: {ttmp_count}")

    vgpr_count_aligned: int = max(align_up(vgpr_count, align=4), 4)
    next_free_vgpr: int =  align_up(vgpr_count_aligned + accvgpr_count, align=4)

    codeobject['amdhsa_kernel']['amdhsa_next_free_sgpr'] = max_sgpr + 1
    """Maximum SGPR number explicitly referenced, plus one. Used to calculate GRANULATED_WAVEFRONT_SGPR_COUNT in compute_pgm_rsrc1 for GFX6-GFX12."""
    codeobject['amdhsa_kernel']['amdhsa_next_free_vgpr'] = next_free_vgpr
    codeobject['amdhsa_kernel']['amdhsa_accum_offset'] = vgpr_count_aligned

    sgpr_count: int = max_sgpr + vcc_count + xnack_count + flat_scratch_count + 1
    """
    Number of scalar registers required by a wavefront for GFX6-GFX9.
    A register is required if it is used explicitly, or if a higher numbered register is used explicitly.
    This includes the special SGPRs for VCC, Flat Scratch (GFX7-GFX9) and XNACK (for GFX8-GFX9).
    It does not include the 16 SGPR added if a trap handler is enabled. It is not rounded up to the allocation granularity.
    """

    metadata['sgpr_count'] = sgpr_count
    metadata['vgpr_count'] = vgpr_count
    metadata['agpr_count'] = accvgpr_count

    # TODO: once we switch to CO v4+, we can validate amdhsa.target for GFX942 etc

    # https://llvm.org/docs/AMDGPUUsage.html#amdgpu-amdhsa-code-object-kernel-metadata-map-table-v3
    if codeobject['amdhsa_kernel'].get('amdhsa_reserve_vcc', 1) == 0:
        assert vcc_count == 0, "amdhsa_reserve_vcc was set to 0 but vcc reg was referenced. Forcing amdhsa_reserve_vcc=1"
        codeobject['amdhsa_kernel']['amdhsa_reserve_vcc'] = int(vcc_count > 0)
        """Whether the kernel may use the special VCC SGPR."""

    if codeobject['amdhsa_kernel'].get('amdhsa_reserve_flat_scratch', 1) == 0: # GFX7-GFX10 (except GFX942)
        assert flat_scratch_count == 0, "amdhsa_reserve_flat_scratch was set to 0 but flat_scratch reg was referenced. Forcing amdhsa_reserve_flat_scratch=1"
        codeobject['amdhsa_kernel']['amdhsa_reserve_flat_scratch'] = int(flat_scratch_count > 0)
        """Whether the kernel may use flat instructions to access scratch memory."""

    if codeobject['amdhsa_kernel'].get('amdhsa_reserve_xnack_mask', 1) == 0: # GFX8-GFX10
        assert xnack_count == 0, "amdhsa_reserve_xnack_mask was set to 0 but xnack reg was referenced. Forcing amdhsa_reserve_xnack_mask=1"
        codeobject['amdhsa_kernel']['amdhsa_reserve_xnack_mask'] = int(xnack_count > 0)
        """Whether the kernel may use flat instructions to access scratch memory."""

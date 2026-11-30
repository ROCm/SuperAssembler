# Copyright Advanced Micro Devices, Inc.
# SPDX-License-Identifier: MIT

from enum import Enum, Flag, StrEnum
from types import FunctionType

from ..function import Function
from ..operands import *
from ..regs import *
from .generic import EncodingLUT, ExportRegisters, ExportTypes

# Even-aligned SGPRs are required in the following cases:
# • When 64-bit data is used. This is required for moves to/from 64-bit registers, including the PC.
# • When scalar memory reads that the address-base comes from an SGPR-pair (either in SGPR).
# Quad-alignment is required for the data-GPR when a scalar memory read returns four or more Dwords. 
# VGPRS: Instructions which operate on 64-bit data must use aligned (i.e. even) VGPRs. This applies to ALU and memory instructions

# https://www.amd.com/content/dam/amd/en/documents/instinct-tech-docs/instruction-set-architectures/amd-instinct-mi300-cdna3-instruction-set-architecture.pdf
# https://llvm.org/docs/AMDGPUOperandSyntax.html
# https://llvm.org/docs/AMDGPU/AMDGPUAsmGFX940.html
# https://github.com/llvm/llvm-project/tree/main/llvm/test/MC/AMDGPU

#################################################################################################
#### SOP1 https://llvm.org/docs/AMDGPU/AMDGPUAsmGFX940.html#sop1
#################################################################################################

# SOP1
# sdst:94342d: Size: 1 dword:     s, flat_scratch, xnack_mask, vcc, ttmp
# sdst:06b266: Size: 1 dword:     s, flat_scratch, xnack_mask, vcc, ttmp, m0, exec
# sdst:718cc4: Size: 2 dwords:    s, flat_scratch, xnack_mask, vcc, ttmp
# sdst:a319e6: Size: 2 dwords:    s, flat_scratch, xnack_mask, vcc, ttmp, exec

# ssrc:595c25: Size: 1 dword:     s, flat_scratch, xnack_mask, vcc, ttmp
# ssrc:c5d631: Size: 1 dword:     s, flat_scratch, xnack_mask, vcc, ttmp, m0, exec, vccz, execz, scc, constant, literal
# ssrc:e9f591: Size: 2 dwords:    s, flat_scratch, xnack_mask, vcc, ttmp
# ssrc:aee59c: Size: 2 dwords:    s, flat_scratch, xnack_mask, vcc, ttmp, exec, vccz, execz, scc, constant, literal

type SOP_SDST32_94342d = SReg | FlatScratchLo | FlatScratchHi | XNackMaskLo | XNackMaskHi | VccLo | VccHi | TtmpReg # https://llvm.org/docs/AMDGPU/gfx940_sdst_94342d.html#amdgpu-synid-gfx940-sdst-94342d
type SOP_SDST32_06b266 = SReg | FlatScratchLo | FlatScratchHi | XNackMaskLo | XNackMaskHi | VccLo | VccHi | TtmpReg | M0 | ExecLo | ExecHi # https://llvm.org/docs/AMDGPU/gfx940_sdst_06b266.html#amdgpu-synid-gfx940-sdst-06b266
type SOP_SDST64_718cc4 = Sequence[SReg] | FlatScratch | XNackMask | Vcc | Sequence[TtmpReg] # https://llvm.org/docs/AMDGPU/gfx940_sdst_718cc4.html#amdgpu-synid-gfx940-sdst-718cc4
type SOP_SDST64_a319e6 = Sequence[SReg] | FlatScratch | XNackMask | Vcc | Sequence[TtmpReg] | Exec # https://llvm.org/docs/AMDGPU/gfx940_sdst_a319e6.html#amdgpu-synid-gfx940-sdst-a319e6

type SOP_SSRC32_595c25 = SReg | FlatScratchLo | FlatScratchHi | XNackMaskLo | XNackMaskHi | VccLo | VccHi | TtmpReg # https://llvm.org/docs/AMDGPU/gfx940_ssrc_595c25.html#amdgpu-synid-gfx940-ssrc-595c25
type SOP_SSRC32_c5d631 = SReg | FlatScratchLo | FlatScratchHi | XNackMaskLo | XNackMaskHi | VccLo | VccHi | TtmpReg | M0 | ExecLo | ExecHi | VccZ | ExecZ | Scc | InlineConstValue | LiteralConstValue # https://llvm.org/docs/AMDGPU/gfx940_ssrc_c5d631.html#amdgpu-synid-gfx940-ssrc-c5d631
type SOP_SSRC64_e9f591 = Sequence[SReg] | FlatScratch | XNackMask | Vcc | Sequence[TtmpReg] # https://llvm.org/docs/AMDGPU/gfx940_ssrc_e9f591.html#amdgpu-synid-gfx940-ssrc-e9f591
type SOP_SSRC64_aee59c = Sequence[SReg] | FlatScratch | XNackMask | Vcc | Sequence[TtmpReg] | Exec | VccZ | ExecZ | Scc | InlineConstValue | LiteralConstValue # https://llvm.org/docs/AMDGPU/gfx940_ssrc_aee59c.html#amdgpu-synid-gfx940-ssrc-aee59c

# SSRC
# s_cbranch_join ssrc:595c25
def SOP1_ssrc32(instruction: str, context: Function, ssrc: SOP_SSRC32_595c25):
    context.add_inst(instruction, ssrc)

# s_set_gpr_idx_idx ssrc:c5d631
def SOP1_ssrc32_constlit(instruction: str, context: Function, ssrc: SOP_SSRC32_c5d631):
    context.add_inst(instruction, to_opr(ssrc))

# s_rfe_b64, s_setpc_b64 ssrc:e9f591
def SOP1_ssrc64(instruction: str, context: Function, ssrc: SOP_SSRC64_e9f591):
    assert_if_length(ssrc, 2)
    context.add_inst(instruction, to_opr(ssrc))

# SDST
# s_getpc_b64 sdst:a319e6
def SOP1_sdst64(instruction: str, context: Function, sdst: SOP_SDST64_a319e6) -> SOP_SDST64_a319e6:
    assert_if_length(sdst, 2)
    context.add_inst(instruction, to_opr(sdst))
    return sdst

# SDST SSRC
# sdst:06b266, ssrc:c5d631 (17 inst) _i32, _i32_b32 _i32_i16 _i32_i8
def SOP1_sdst32_06b266_ssrc32_c5d631(instruction: str, context: Function, sdst: SOP_SDST32_06b266, ssrc: SOP_SSRC32_c5d631) -> SOP_SDST32_06b266:
    context.add_inst(instruction, sdst, to_opr(ssrc))
    return sdst
# sdst:718cc4, ssrc:aee59c (13 inst) exec_b64 and s_movreld_b64
def SOP1_sdst64_718cc4_ssrc64_aee59c(instruction: str, context: Function, sdst: SOP_SDST64_718cc4, ssrc: SOP_SSRC64_aee59c) -> SOP_SDST64_718cc4:
    assert_if_length(sdst, 2)
    assert_if_length(ssrc, 2)
    context.add_inst(instruction, to_opr(sdst), to_opr(ssrc))
    return sdst
# sdst:06b266, ssrc:aee59c (6 inst) _i32_b64 _i32_i64
def SOP1_sdst32_06b266_ssrc64_aee59c(instruction: str, context: Function, sdst: SOP_SDST32_06b266, ssrc: SOP_SSRC64_aee59c) -> SOP_SDST32_06b266:
    assert_if_length(ssrc, 2)
    context.add_inst(instruction, sdst, to_opr(ssrc))
    return sdst
# sdst:a319e6, ssrc:c5d631 (3 inst) s_bitreplicate_b64_b32, s_bitset0_b64, s_bitset1_b64
def SOP1_sdst64_a319e6_ssrc32_c5d631(instruction: str, context: Function, sdst: SOP_SDST64_a319e6, ssrc: SOP_SSRC32_c5d631) -> SOP_SDST64_a319e6:
    assert_if_length(sdst, 2)
    context.add_inst(instruction, to_opr(sdst), to_opr(ssrc))
    return sdst
# sdst:a319e6, ssrc:aee59c (6 inst) _b64
def SOP1_sdst64_a319e6_ssrc64_aee59c(instruction: str, context: Function, sdst: SOP_SDST64_a319e6, ssrc: SOP_SSRC64_aee59c) -> SOP_SDST64_a319e6:
    assert_if_length(sdst, 2)
    assert_if_length(ssrc, 2)
    context.add_inst(instruction, to_opr(sdst), to_opr(ssrc))
    return sdst
# sdst:94342d, ssrc:c5d631 (1 inst) s_movreld_b32
def SOP1_sdst32_94342d_ssrc32_c5d631 (instruction: str, context: Function, sdst: SOP_SDST32_94342d, ssrc: SOP_SSRC32_c5d631) -> SOP_SDST32_94342d:
    context.add_inst(instruction, sdst, to_opr(ssrc))
    return sdst
# sdst:06b266, ssrc:595c25 (1 inst) s_movrels_b32
def SOP1_sdst32_06b266_ssrc32_595c25(instruction: str, context: Function, sdst: SOP_SDST32_06b266, ssrc: SOP_SSRC32_595c25) -> SOP_SDST32_06b266:
    context.add_inst(instruction, sdst, ssrc)
    return sdst
# sdst:a319e6, ssrc:e9f591 (2 inst) s_movrels_b64, s_swappc_b64
# NOTE FW: isa\amdgpu_isa_cdna3.xml update removed SOP1_INST_LITERAL, but SuperAssembler only supported ENC_SOP1 before
def SOP1_sdst64_a319e6_ssrc32_e9f591(instruction: str, context: Function, sdst: SOP_SDST64_a319e6, ssrc: SOP_SSRC64_e9f591) -> SOP_SDST64_a319e6:
    assert_if_length(sdst, 2)
    assert_if_length(ssrc, 2)
    context.add_inst(instruction, to_opr(sdst), to_opr(ssrc))
    return sdst

def SOP1(instruction: str) -> Tuple[FunctionType, str]:
    def suffix(suffix: str | tuple[str, ...]) -> bool:
        return instruction.endswith(suffix)
    match instruction:
        case "s_cbranch_join":
            return SOP1_ssrc32, instruction
        case "s_set_gpr_idx_idx":
            return SOP1_ssrc32_constlit, instruction
        case "s_rfe_b64" | "s_setpc_b64":
            return SOP1_ssrc64, instruction
        case "s_getpc_b64":
            return SOP1_sdst64, instruction
        case "s_movreld_b32":
            return SOP1_sdst32_94342d_ssrc32_c5d631, instruction
        case "s_movrels_b32":
            return SOP1_sdst32_06b266_ssrc32_595c25, instruction
        case "s_movrels_b64" | "s_swappc_b64":
            return SOP1_sdst64_a319e6_ssrc32_e9f591, instruction
        case "s_bitreplicate_b64_b32" | "s_bitset0_b64" | "s_bitset1_b64":
            return SOP1_sdst64_a319e6_ssrc32_c5d631, instruction
    
    if suffix(("_i32_b64","_i32_i64")):
        return SOP1_sdst32_06b266_ssrc64_aee59c, instruction
    
    if instruction == "s_movreld_b64" or suffix("exec_b64"):
        return SOP1_sdst64_718cc4_ssrc64_aee59c, instruction

    if suffix("_b64"):
        return SOP1_sdst64_a319e6_ssrc64_aee59c, instruction
    
    return SOP1_sdst32_06b266_ssrc32_c5d631, instruction

#################################################################################################
#### SOP2 https://llvm.org/docs/AMDGPU/AMDGPUAsmGFX940.html#sop2
#################################################################################################

# SOP2
# sdst:06b266: Size: 1 dword:     s, flat_scratch, xnack_mask, vcc, ttmp, m0, exec
# sdst:a319e6: Size: 2 dwords:    s, flat_scratch, xnack_mask, vcc, ttmp, exec

# ssrc0/1:c5d631: Size: 1 dword:    s, flat_scratch, xnack_mask, vcc, ttmp, m0, exec, vccz, execz, scc, constant, literal
# ssrc0/1:c31902: Size: 2 dwords:   s, flat_scratch, xnack_mask, vcc, ttmp, exec, vccz, execz, scc, constant
# ssrc0/1:aee59c: Size: 2 dwords:   s, flat_scratch, xnack_mask, vcc, ttmp, exec, vccz, execz, scc, constant, literal

type SOP_SSRC64_c31902 = Sequence[SReg] | FlatScratch | XNackMask | Vcc | Sequence[TtmpReg] | Exec | VccZ | ExecZ | Scc | InlineConstValue # https://llvm.org/docs/AMDGPU/gfx940_ssrc_c31902.html#amdgpu-synid-gfx940-ssrc-c31902

# SSRC0 SSRC1
# ssrc0:c31902, ssrc1:c31902 (1 Instruction) s_cbranch_g_fork
def SOP2_ssrc64_c31902_ssrc64_c31902(instruction: str, context: Function, ssrc0: SOP_SSRC64_c31902, ssrc1: SOP_SSRC64_c31902):
    assert_if_length(ssrc0, 2)
    assert_if_length(ssrc1, 2)
    context.add_inst(instruction, to_opr(ssrc0), to_opr(ssrc1))
# ssrc0:aee59c, ssrc1:c5d631 (1 Instruction) s_rfe_restore_b64
# NOTE FW: isa\amdgpu_isa_cdna3.xml update removed SOP2_INST_LITERAL, but LLVM should still support literal operands
def SOP2_ssrc64_aee59c_ssrc32_c5d631(instruction: str, context: Function, ssrc0: SOP_SSRC64_aee59c, ssrc1: SOP_SSRC32_c5d631):
    assert_if_length(ssrc0, 2)
    assert_if_length(ssrc1, 2)
    context.add_inst(instruction, to_opr(ssrc0), to_opr(ssrc1))

# SDST SSRC0 SSRC1 (32 Instructions)
# sdst:06b266, ssrc0:c5d631, ssrc1:c5d631 (30 Instructions) _b32 _u32 _i32 b32_b16
# sdst:06b266, ssrc0:c5d631, ssrc1:c5d631 (4 Instructions) s_ashr_i32 s_bfe_i32 s_lshl_b32 s_lshr_b32
# sdst:06b266, ssrc0:c5d631, ssrc1:c5d631 (1 Instructions) s_pack_hh_b32_b16
# sdst:06b266, ssrc0:c5d631, ssrc1:c5d631 (1 Instructions) s_pack_lh_b32_b16
def SOP2_sdst32_06b266_ssrc32_c5d631_ssrc32_c5d631(instruction: str, context: Function, sdst: SOP_SDST32_06b266, ssrc0: SOP_SSRC32_c5d631, ssrc1: SOP_SSRC32_c5d631) -> SOP_SDST32_06b266:
    context.add_inst(instruction, sdst, to_opr(ssrc0), to_opr(ssrc1))
    return sdst

# sdst:a319e6, ssrc0:aee59c, ssrc1:aee59c (9 Instructions) _b64
def SOP2_sdst64_a319e6_ssrc64_aee59c_ssrc64_aee59c(instruction: str, context: Function, sdst: SOP_SDST64_a319e6, ssrc0: SOP_SSRC64_aee59c, ssrc1: SOP_SSRC64_aee59c) -> SOP_SDST64_a319e6:
    assert_if_length(sdst, 2)
    assert_if_length(ssrc0, 2)
    assert_if_length(ssrc1, 2)
    context.add_inst(instruction, to_opr(sdst), to_opr(ssrc0), to_opr(ssrc1))
    return sdst

# sdst:a319e6, ssrc0:aee59c, ssrc1:c5d631 (5 Instructions) s_ashr_i64 s_bfe_i64 s_bfe_u64 s_lshl_b64 s_lshr_b64 
def SOP2_sdst64_a319e6_ssrc64_aee59c_ssrc32_c5d631(instruction: str, context: Function, sdst: SOP_SDST64_a319e6, ssrc0: SOP_SSRC64_aee59c, ssrc1: SOP_SSRC32_c5d631) -> SOP_SDST64_a319e6:
    assert_if_length(sdst, 2)
    assert_if_length(ssrc0, 2)
    context.add_inst(instruction, to_opr(sdst), to_opr(ssrc0), to_opr(ssrc1))
    return sdst

# sdst:a319e6, ssrc0:c5d631, ssrc1:c5d631 (1 Instruction) s_bfm_b64
def SOP2_sdst64_a319e6_ssrc32_c5d631_ssrc32_c5d631(instruction: str, context: Function, sdst: SOP_SDST64_a319e6, ssrc0: SOP_SSRC32_c5d631, ssrc1: SOP_SSRC32_c5d631) -> SOP_SDST64_a319e6:
    assert_if_length(sdst, 2)
    context.add_inst(instruction, to_opr(sdst), to_opr(ssrc0), to_opr(ssrc1))
    return sdst

def SOP2(instruction: str) -> Tuple[FunctionType, str]:
    def suffix(suffix: str | tuple[str, ...]) -> bool:
        return instruction.endswith(suffix)
    match instruction:
        case "s_cbranch_g_fork":
            return SOP2_ssrc64_c31902_ssrc64_c31902, instruction
        case "s_rfe_restore_b64":
            return SOP2_ssrc64_aee59c_ssrc32_c5d631, instruction
        case "s_bfm_b64":
            return SOP2_sdst64_a319e6_ssrc32_c5d631_ssrc32_c5d631, instruction
        case "s_ashr_i64" | "s_bfe_i64" | "s_bfe_u64" | "s_lshl_b64" | "s_lshr_b64":
            return SOP2_sdst64_a319e6_ssrc64_aee59c_ssrc32_c5d631, instruction
    
    if suffix("_b64"):
        return SOP2_sdst64_a319e6_ssrc64_aee59c_ssrc64_aee59c, instruction
        
    return SOP2_sdst32_06b266_ssrc32_c5d631_ssrc32_c5d631, instruction

#################################################################################################
#### SOPC https://llvm.org/docs/AMDGPU/AMDGPUAsmGFX940.html#sopc
#################################################################################################

# https://llvm.org/docs/AMDGPU/gfx940_imask.html
class IMaskEnum(Flag):
    DST = 1 << 0
    SRC0 = 1 << 1
    SRC1 = 1 << 2
    SRC2 = 1 << 3
"""Enable indexing for the specified operands and disable it for the rest. Operand list is a comma-separated list of values which may include:

SRC0 - enable src0 indexing.

SRC1 - enable src1 indexing.

SRC2 - enable src2 indexing.

DST - enable dst indexing.

Each of these values may be specified only once.

Operand list may be empty; this syntax disables indexing for all operands.
"""
class IMask(Opr):
    def __init__(self, operands: IMaskEnum | int) -> None:
        super().__init__()
        self.operands: IMaskEnum | int = operands
        if isinstance(operands, int):
            assert 0 <= operands <= 15, f"Invalid imask value {operands}, must be in range [0..16]"
    def eval(self) -> str:
        if isinstance(self.operands, int):
            return str(self.operands)
        else:
            return f"gpr_idx({','.join([str(opr.name) for opr in self.operands])})"
        
def gpr_idx(idx0: IMaskEnum | None = None, idx1: IMaskEnum | None = None, idx2: IMaskEnum | None = None, idx3: IMaskEnum | None = None) -> IMask:
    indices:IMaskEnum | None = None
    for idx in [idx0,idx1,idx2,idx3]:
        if indices == None and idx != None:
            indices = idx
        elif indices != None and idx != None:
            indices |= idx
    return IMask(indices or 0)

def to_imask(operands: IMask | IMaskEnum | int) -> IMask:
    if isinstance(operands, IMask):
        return operands
    return IMask(operands=operands)

# SOPC
# ssrc0/1:c5d631: Size: 1 dword:    s, flat_scratch, xnack_mask, vcc, ttmp, m0, exec, vccz, execz, scc, constant, literal
# ssrc0/1:aee59c: Size: 2 dwords:   s, flat_scratch, xnack_mask, vcc, ttmp, exec, vccz, execz, scc, constant, literal

# ssrc0:c5d631, ssrc1:c5d631 (15 Instructions)
def SOPC_ssrc32_c5d631_ssrc32_c5d631(instruction: str, context: Function, ssrc0: SOP_SSRC32_c5d631, ssrc1: SOP_SSRC32_c5d631):
    context.add_inst(instruction, to_opr(ssrc0), to_opr(ssrc1))

# ssrc0:aee59c, ssrc1:c5d631:u32 (2 Instructions)
def SOPC_ssrc64_aee59c_ssrc32_c5d631(instruction: str, context: Function, ssrc0: SOP_SSRC64_aee59c, ssrc1: SOP_SSRC32_c5d631):
    assert_if_length(ssrc0, 2)
    context.add_inst(instruction, to_opr(ssrc0), to_opr(ssrc1))

# ssrc0:aee59c, ssrc1:aee59c (2 Instructions)
def SOPC_ssrc64_aee59c_ssrc64_aee59c(instruction: str, context: Function, ssrc0: SOP_SSRC64_aee59c, ssrc1: SOP_SSRC64_aee59c):
    assert_if_length(ssrc0, 2)
    assert_if_length(ssrc1, 2)
    context.add_inst(instruction, to_opr(ssrc0), to_opr(ssrc1))

# ssrc:c5d631, imask:None (1 Instructions) s_set_gpr_idx_on
def SOPC_ssrc32_c5d631_imask(instruction: str, context: Function, ssrc: SOP_SSRC32_c5d631, imask: IMask | IMaskEnum | int):
    context.add_inst(instruction, to_opr(ssrc), to_imask(imask))

def SOPC(instruction: str) -> Tuple[FunctionType, str]:
    match instruction:
        case "s_set_gpr_idx_on":
            return SOPC_ssrc32_c5d631_imask, instruction
        case "s_cmp_eq_u64" | "s_cmp_lg_u64":
            return SOPC_ssrc64_aee59c_ssrc64_aee59c, instruction
        case "s_bitcmp0_b64" | "s_bitcmp1_b64":
            return SOPC_ssrc64_aee59c_ssrc32_c5d631, instruction
        
    return SOPC_ssrc32_c5d631_ssrc32_c5d631, instruction

#################################################################################################
#### SOPK https://llvm.org/docs/AMDGPU/AMDGPUAsmGFX940.html#sopk
#################################################################################################

# SOPK
# sdst:06b266: Size: 1 dword:     s, flat_scratch, xnack_mask, vcc, ttmp, m0, exec
# sdst:a319e6: Size: 2 dwords:    s, flat_scratch, xnack_mask, vcc, ttmp, exec
# ssrc:c8a322: Size: 1 dword:     s, flat_scratch, xnack_mask, vcc, ttmp, m0, exec
# ssrc:65f041: Size: 2 dwords:    s, flat_scratch, xnack_mask, vcc, ttmp, exec
# imm16:0533c2: Modifier: integer_number, absolute_expression https://llvm.org/docs/AMDGPU/gfx940_imm16_0533c2.html suggests The value must be in the range from -32768 to 65535. But that exceeds 16bit, so probably a typo.
# imm16:169952: Modifier: integer_number, absolute_expression # https://llvm.org/docs/AMDGPU/gfx940_imm16_169952.html uimm16
# simm32:a3e80c: Modifier:        integer_number, absolute_expression
# hwreg: Modifier:        integer_number, absolute_expression, integer numbers, absolute expressions
# label: Modifier:        integer_number, absolute_expression, symbol

type SOP_SSRC32_c8a322 = SReg | FlatScratchLo | FlatScratchHi | XNackMaskLo | XNackMaskHi | VccLo | VccHi |TtmpReg | M0 | ExecLo | ExecHi
type SOP_SSRC64_65f041 = Sequence[SReg] | FlatScratch | XNackMask | Vcc | Sequence[TtmpReg] | Exec

# https://llvm.org/docs/AMDGPU/gfx940_hwreg.html
# https://github.com/llvm/llvm-project/blob/main/llvm/lib/Target/AMDGPU/SIDefines.h#L516
class HwRegId(str, Enum):
    Mode = "HW_REG_MODE"
    Status = "HW_REG_STATUS"
    TrapSTS = "HW_REG_TRAPSTS"
    HwId = "HW_REG_HW_ID"
    GprAlloc = "HW_REG_GPR_ALLOC"
    LdsAlloc = "HW_REG_LDS_ALLOC"
    IbSTS = "HW_REG_IB_STS" # lgkm, vm, exp
    PcLo = "HW_REG_PC_LO"
    PcHi = "HW_REG_PC_HI"
    InstDw0 = "HW_REG_INST_DW0"
    InstDw1 = "HW_REG_INST_DW1"
    IBDbg0 = "HW_REG_IB_DBG0"
    IBDbg1 = "HW_REG_IB_DBG1"
    FlushIB = "HW_REG_FLUSH_IB"
    ShMemBases = "HW_REG_SH_MEM_BASES"
    SqShaderTbaLo = "HW_REG_SQ_SHADER_TBA_LO"
    SqShaderTbaHi = "HW_REG_SQ_SHADER_TBA_HI"
    SqShaderTmaLo = "HW_REG_SQ_SHADER_TMA_LO"
    SqShaderTmaHi = "HW_REG_SQ_SHADER_TMA_HI"
    XccId = "HW_REG_XCC_ID"
    SqPerfSnapshotData = "HW_REG_SQ_SNAPSHOT_DATA"
    SqPerfSnapshotData1 = "HW_REG_SQ_SNAPSHOT_DATA1"
    SqPerfSnapshotPcLo = "HW_REG_SQ_SNAPSHOT_PC_LO"
    SqPerfSnapshotPcHi = "HW_REG_SQ_SNAPSHOT_PC_HI"

class HwReg(Opr):
    def __init__(self, reg: HwRegId | int, offset: int | None = None, size: int | None = None) -> None:
        super().__init__()
        assert (offset is None and size is None) or (offset != None and size != None)
        self.value: int | HwRegId = reg
        self.offset: int | None = offset
        self.size: int | None = size
        assert (self.offset is None and self.size is None) or (self.offset != None and self.size != None)
    def eval(self) -> str:
        reg: str = str(self.value) if isinstance(self.value, int) else f"{self.value.value}"
        off: str = "" if self.offset == None else f", {self.offset}"
        size: str = "" if self.size == None else f", {self.size}"
        return f"hwreg({reg}{off}{size})"

def hwreg(reg: HwRegId, offset: int | None = None, size: int | None = None) -> HwReg:
    return HwReg(reg=reg, offset=offset, size=size)

def to_hwreg(reg: HwReg | HwRegId | int) -> HwReg:
    if isinstance(reg, HwReg):
        return reg
    return HwReg(reg=reg)

# sdst:06b266, imm16:0533c2 (4 Instructions) s_addk_i32 s_cmovk_i32 s_movk_i32 s_mulk_i32
def SOPK_sdst32_06b266_simm16_0533c2(instruction: str, context: Function, sdst: SOP_SDST32_06b266, simm16: SImm16 | int) -> SOP_SDST32_06b266:
    context.add_inst(instruction, sdst, to_simm16(simm16))
    return sdst

# sdst:a319e6, label (1 Instructions) s_call_b64
def SOPK_sdst64_a319e6_label(instruction: str, context: Function, sdst: SOP_SDST64_a319e6, label: Label | str | int) -> SOP_SDST64_a319e6:
    assert_if_length(sdst, 2)
    context.add_inst(instruction, to_opr(sdst), to_label(label))
    return sdst

# ssrc:65f041, label (1 Instructions) s_cbranch_i_fork
def SOPK_ssrc64_65f041_label(instruction: str, context: Function, ssrc: SOP_SSRC64_65f041, label: Label | str | int):
    assert_if_length(ssrc, 2)
    context.add_inst(instruction, to_opr(ssrc), to_label(label))

# ssrc:c8a322, imm16:0533c2 (6 Instructions) s_cmpk_*_i32 use simm16
def SOPK_ssrc32_c8a322_simm16_0533c2(instruction: str, context: Function, ssrc: SOP_SSRC32_c8a322, simm16: SImm16 | int) -> Scc:
    context.add_inst(instruction, ssrc, to_simm16(simm16))
    return Scc()

# ssrc:c8a322, imm16:169952 (6 Instructions) s_cmpk_*_u32 use uimm16
def SOPK_ssrc32_c8a322_simm16_169952(instruction: str, context: Function, ssrc: SOP_SSRC32_c8a322, uimm16: UImm16 | int) -> Scc:
    context.add_inst(instruction, ssrc, to_uimm16(uimm16))
    return Scc()

# sdst:06b266, hwreg (1 Instructions) s_getreg_b32
def SOPK_sdst32_06b266_hwreg(instruction: str, context: Function, sdst: SOP_SDST32_06b266, reg: HwReg | int) -> SOP_SDST32_06b266:
    context.add_inst(instruction, sdst, to_hwreg(reg))
    return sdst

# hwreg, ssrc:c8a322 (1 Instructions) s_setreg_b32 
def SOPK_hwreg_ssrc32_c8a322(instruction: str, context: Function, reg: HwReg | int, ssrc: SOP_SSRC32_c8a322):
    context.add_inst(instruction, to_hwreg(reg), ssrc)

# hwreg, simm32:a3e80c (1 Instructions) s_setreg_imm32_b32
def SOPK_hwreg_simm32_a3e80c(instruction: str, context: Function, reg: HwReg | int, simm32: SImm32 | int):
    context.add_inst(instruction, to_hwreg(reg), to_simm32(simm32))

def SOPK(instruction: str) -> Tuple[FunctionType, str]:
    match instruction:
        case "s_addk_i32" | "s_cmovk_i32" | "s_movk_i32" | "s_mulk_i32":
            return SOPK_sdst32_06b266_simm16_0533c2, instruction
        case "s_call_b64":
            return SOPK_sdst64_a319e6_label, instruction
        case "s_cbranch_i_fork":
            return SOPK_ssrc64_65f041_label, instruction
        case "s_getreg_b32":
            return SOPK_sdst32_06b266_hwreg, instruction
        case "s_setreg_b32":
            return SOPK_hwreg_ssrc32_c8a322, instruction
        case "s_setreg_imm32_b32":
            return SOPK_hwreg_simm32_a3e80c, instruction

    if instruction.endswith("_i32"):
        return SOPK_ssrc32_c8a322_simm16_0533c2, instruction

    assert instruction.endswith("_u32")
    return SOPK_ssrc32_c8a322_simm16_169952, instruction

#################################################################################################
#### SOPP https://llvm.org/docs/AMDGPU/AMDGPUAsmGFX940.html#sop1
#################################################################################################

# https://github.com/llvm/llvm-project/blob/main/llvm/docs/AMDGPU/gfx940_waitcnt.rst
def expcnt(cnt: int = 0x7) -> WaitCnt:
    """Export wait count. 0x7 means do not wait on EXPCNT. CNT must not exceed the largest EXP_CNT value."""
    assert cnt <= 0x7, f"{cnt} exceeds largest EXP_CNT value 0x7"
    return WaitCnt([('expcnt', cnt)])

def lgkmcnt(cnt: int = 0xf) -> WaitCnt:
    """LGKM wait count. 0xf means do not wait on LGKMCNT. CNT must not exceed the largest LGKM_CNT value."""
    return WaitCnt([('lgkmcnt', cnt)])

def vmcnt(cnt: int = 0x3f) -> WaitCnt:
    """VM wait count. 0x3f means do not wait on VMCNT. CNT must not exceed the largest VM_CNT value."""
    assert cnt <= 0x3f, f"{cnt} exceeds largest VM_CNT value 0x3f"
    return WaitCnt([('vmcnt', cnt)])

def expcnt_sat(cnt: int) -> WaitCnt:
    """An EXP_CNT value computed as min(N, the largest EXP_CNT value)."""
    return WaitCnt([('expcnt_sat', cnt)])

def lgkmcnt_sat(cnt: int) -> WaitCnt:
    """An LGKM_CNT value computed as min(N, the largest LGKM_CNT value)."""
    return WaitCnt([('lgkmcnt_sat', cnt)])

def vmcnt_sat(cnt: int) -> WaitCnt:
    """A VM_CNT value computed as min(N, the largest VM_CNT value)."""
    return WaitCnt([('vmcnt_sat', cnt)])

# https://llvm.org/docs/AMDGPU/gfx940_msg.html 
class MsgType(Enum):
    MSG_INTERRUPT = 1
    MSG_GS = 2
    MSG_GS_DONE = 3
    MSG_SAVEWAVE = 4
    MSG_STALL_WAVE_GEN = 5
    MSG_HALT_WAVES = 6
    MSG_ORDERED_PS_DONE = 7
    MSG_EARLY_PRIM_DEALLOC = 8
    MSG_GS_ALLOC_REQ = 9
    MSG_GET_DOORBELL = 10
    MSG_SYSMSG = 15

class MsgOpGS(Enum):
    GS_OP_CUT = 1
    GS_OP_EMIT = 2
    GS_OP_EMIT_CUT = 3

class MsgOpGSDone(Enum):
    GS_OP_NOP = 0
    GS_OP_CUT = 1
    GS_OP_EMIT = 2
    GS_OP_EMIT_CUT = 3

class MsgOpSysMsg(Enum):
    SYSMSG_OP_ECC_ERR_INTERRUPT = 1
    SYSMSG_OP_REG_RD = 2
    SYSMSG_OP_TTRACE_PC = 3

class SendMsg(Opr):
    def __init__(self, value:int | MsgType, op: MsgOpGS | MsgOpGSDone | MsgOpSysMsg | None, stream: int | None) -> None:
        super().__init__()
        self.type: int | MsgType = value
        self.op: MsgOpGS | MsgOpGSDone | MsgOpSysMsg | None = op
        self.stream: int | None = stream
        if isinstance(self.type, int):
            assert_uint_bits(self.type, 16)
            assert self.op == None
            assert self.stream == None
        elif self.stream != None:
            assert 0 <= self.stream <= 3
        elif self.type == MsgType.MSG_GS:
            assert isinstance(self.op, MsgOpGS)
        elif self.type == MsgType.MSG_GS_DONE:
            assert isinstance(self.op, MsgOpGSDone)
        elif self.type == MsgType.MSG_SYSMSG:
            assert isinstance(self.op, MsgOpSysMsg)
        else:
            assert self.op == None, f"Op must be None for {self.type}, only 'MSG_GS' 'MSG_GS_DONE' 'MSG_SYSMSG' use Op"
    def eval(self) -> str:
        if isinstance(self.type, int):
            return str(self.type)
        if self.op != None and (self.type == MsgType.MSG_GS or self.type == MsgType.MSG_GS_DONE or self.type == MsgType.MSG_SYSMSG):
            return f" sendmsg({self.type.name},{self.op.name}{"" if self.stream == None else f",{self.stream}"})"
        return f" sendmsg({self.type.name}{"" if self.stream == None else f",{self.stream}"})"

def sendmsg(value:int | MsgType, op: MsgOpGS | MsgOpGSDone | MsgOpSysMsg | None = None, stream: int | None = None) -> SendMsg:
    return SendMsg(value=value, op=op, stream=stream)

def to_sendmsg(value: SendMsg | int | MsgType) -> SendMsg:
    if isinstance(value, SendMsg):
        return value
    return SendMsg(value=value, op=None, stream=None)

# SOPP
# imm16:0533c2: Modifier: integer_number, absolute_expression
# imask: Modifier:        integer_number, absolute_expression
# waitcnt: Modifier:      integer_number, absolute_expression, integer number, absolute expression
# msg: Modifier:  integer_number, absolute_expression, integer numbers, absolute expressions
# label: Modifier:        integer_number, absolute_expression, symbol

# s_barrier, s_wakeup
def SOPP_none(instruction: str, context: Function) -> None:
    context.add_inst(instruction)

# S_CBRANCH_SCC0 https://llvm.org/docs/AMDGPU/AMDGPUAsmGFX940.html#sopp
def SOPP_simm16(instruction: str, context: Function, simm16: SImm16 | int) -> None:
    context.add_inst(instruction, to_simm16(simm16))

def SOPP_branch(instruction: str, context: Function, label: Label | str | int) -> None:
    context.add_inst(instruction, to_label(label))

def SOPP_waitcnt(instruction: str, context: Function, cnt: WaitCnt) -> None:
    context.add_inst(instruction, cnt)

def SOPP_sendmsg(instruction: str, context: Function, msg: SendMsg | MsgType | int) -> None:
    context.add_inst(instruction, to_sendmsg(msg))

def SOPP_imask(instruction: str, context: Function, imask: IMask | IMaskEnum | int): # s_set_gpr_idx_mode
    context.add_inst(instruction, to_imask(imask))

# https://llvm.org/docs/AMDGPU/AMDGPUAsmGFX940.html#sopp
def SOPP(instruction: str) -> Tuple[FunctionType, str]:
    if "branch" in instruction:
        return SOPP_branch, instruction
    if "waitcnt" in instruction:
        return SOPP_waitcnt, instruction
    if "sendmsg" in instruction:
        return SOPP_sendmsg, instruction
    match instruction:
        case "s_decperflevel" | "s_incperflevel" | "s_nop" | "s_sethalt" | "s_setkill" | "s_setprio" | "s_sleep" | "s_trap":
            return SOPP_simm16, instruction
        case "s_set_gpr_idx_mode":
            return SOPP_imask, instruction
        case _:
            return SOPP_none, instruction
    raise AssertionError(f"unreachable: {instruction}")

#################################################################################################
#### SMEM https://llvm.org/docs/AMDGPU/AMDGPUAsmGFX940.html#smem
#################################################################################################

############################################# SDST #############################################

# https://llvm.org/docs/AMDGPU/gfx940_sdst_94342d.html#amdgpu-synid-gfx940-sdst-94342d
type SMEM_SDST32 = SReg | FlatScratchLo | FlatScratchHi | XNackMaskLo | XNackMaskHi | VccLo | VccHi | TtmpReg
"""Instruction output.

Size: 1 dword.

Operands: s, flat_scratch, xnack_mask, vcc, ttmp"""

# https://llvm.org/docs/AMDGPU/gfx940_sdst_718cc4.html#amdgpu-synid-gfx940-sdst-718cc4
type SMEM_SDST64 = Sequence[SReg] | FlatScratch | XNackMask | Vcc | Sequence[TtmpReg]
"""Instruction output.

Size: 2 dwords.

Operands: s, flat_scratch, xnack_mask, vcc, ttmp"""

# https://llvm.org/docs/AMDGPU/gfx940_sdst_0804b1.html#amdgpu-synid-gfx940-sdst-0804b1 sdst-362c37 -sdst-3bc700
type SMEM_SDST = Sequence[SReg] | Sequence[TtmpReg]
"""Instruction output.

Size: 4/8/16 dwords.

Operands: s, ttmp"""

############################################# SBASE #############################################

# https://llvm.org/docs/AMDGPU/gfx940_sbase_044055.html#amdgpu-synid-gfx940-sbase-044055
type SMEM_SBASE64 = Sequence[SReg] | Sequence[TtmpReg] | FlatScratch | XNackMask | Vcc 
"""A 64-bit base address for scalar memory operations.

Size: 2 dwords.

Operands: s, flat_scratch, xnack_mask, vcc, ttmp"""

# https://llvm.org/docs/AMDGPU/gfx940_sbase_b0aa25.html#amdgpu-synid-gfx940-sbase-b0aa25
type SMEM_SBASE128 = Sequence[SReg] | Sequence[TtmpReg]
"""A 128-bit buffer resource constant for scalar memory operations which provides a base address, a size, and a stride.

Size: 4 dwords.

Operands: s, ttmp"""

############################################ SDATA #############################################

# https://llvm.org/docs/AMDGPU/gfx940_sdata_595c25.html#amdgpu-synid-gfx940-sdata-595c25
type SMEM_SDATA32 = SReg | FlatScratchLo | FlatScratchHi | XNackMaskLo | XNackMaskHi | VccLo | VccHi | TtmpReg
"""Instruction input.

Size: 1 dword.

Operands: s, flat_scratch, xnack_mask, vcc, ttmp"""

# https://llvm.org/docs/AMDGPU/gfx940_sdata_45d924.html#amdgpu-synid-gfx940-sdata-45d924
type SMEM_SDATA64 = Sequence[SReg] | FlatScratch | XNackMask | Vcc | Sequence[TtmpReg]
"""Input data for an atomic instruction.

Optionally, this operand may be used to store output data:

If glc is specified, gets the memory value before the operation.

Size: 2 dwords.

Operands: s, flat_scratch, xnack_mask, vcc, ttmp"""

# https://llvm.org/docs/AMDGPU/gfx940_sdata_c1aec6.html#amdgpu-synid-gfx940-sdata-c1aec6
type SMEM_SDATA128 = Sequence[SReg] | Sequence[TtmpReg]
"""Input data for an atomic instruction.

Optionally, this operand may be used to store output data:

If glc is specified, gets the memory value before the operation.

Size: 4 dwords.

Operands: s, ttmp"""

########################################### SOFFSET #############################################

class OffsetMod(Mod):
    def __init__(self, offset: int, min: int, max: int, name: str = "offset") -> None:
        super().__init__(name=name)
        self.offset: int = offset
        self.min: int = min
        self.max: int = max
        assert min <= offset <= max, f"Modifier '{self.name}:{offset}' {self} not in range [{min}..{max}]"
    def eval(self) -> str:
        return f"{self.name}:{self.offset}"

# https://llvm.org/docs/AMDGPU/gfx940_soffset_8a17c8.html#amdgpu-synid-gfx940-soffset-8a17c8
 # s_atc_probe                              probe,           sbase,    soffset        offset21s
type SMEM_SOFFSET_S21 = SReg | FlatScratchLo | FlatScratchHi | XNackMaskLo | XNackMaskHi | VccLo | VccHi | TtmpReg | M0 | SImm21 | int
"""An offset from the base address.

If offset is specified as a register, it supplies an unsigned byte offset.

If offset is specified as a 21-bit immediate, it supplies a signed byte offset.

Note that an immediate offset may be specified using either simm21 operand or offset21s modifier, but not both.

Size: 1 dword.

Operands: s, flat_scratch, xnack_mask, vcc, ttmp, m0, simm21"""

# https://llvm.org/docs/AMDGPU/gfx940_soffset_02ec85.html#amdgpu-synid-gfx940-soffset-02ec85
# s_atc_probe_buffer                       probe,           sbase,    soffset        offset20u
type SMEM_SOFFSET_U20 = SReg | FlatScratchLo | FlatScratchHi | XNackMaskLo | XNackMaskHi | VccLo | VccHi | TtmpReg | M0 | UImm20 | int
"""An unsigned offset from the base address. May be specified as either a register or a 20-bit immediate.

Note that an immediate offset may be specified using either uimm20 operand or offset20u modifier, but not both.

Size: 1 dword.

Operands: s, flat_scratch, xnack_mask, vcc, ttmp, m0, uimm20"""

class Offset20u(OffsetMod): # https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-smem-offset20u
    def __init__(self, offset: int) -> None:
        super().__init__(offset=offset, min=0, max=0xFFFFF)
def offset20u_mod(offset20u: int | None) -> Offset20u | None:
    if offset20u != None:
        return Offset20u(offset=offset20u)
    return None

class Offset21s(OffsetMod): # https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-smem-offset21s
    def __init__(self, offset: int) -> None:
        super().__init__(offset=offset, min=-0x100000 , max=0xFFFFF)
def offset21s_mod(offset21s: int | None) -> Offset21s | None:
    if offset21s != None:
        return Offset21s(offset=offset21s)
    return None

class GlcMod(Mod):
    def __init__(self) -> None:
        super().__init__(name="glc")

# https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-glc
def glc_mod(glc: int | None) -> GlcMod | None:
    if glc != None:
        assert glc == 1, f"glc:{glc} must be None or 1"
        return GlcMod()
    return None

# NONE
# s_dcache_inv .. s_dcache_wb_vol
def SMEM_none(instruction: str, context: Function):
    context.add_inst(instruction)

# SDST
# s_memrealtime                  sdst:b64
# s_memtime                      sdst:b64
def SMEM_sdst(instruction: str, context: Function, sdst: SMEM_SDST64) -> SMEM_SDST64:
    assert_if_length(sdst, 2)
    context.add_inst(instruction, to_opr(sdst))
    return sdst

def assert_soffset_xor_offset_mod(soffset: SMEM_SOFFSET_S21 | SMEM_SOFFSET_U20, offset: OffsetMod | int | None):
    assert not (soffset != 0 and offset != None), "Can not pass soffset AND offset at the same time (soffset=0 when using offset)"

# SBASE SOFFSET
# s_dcache_discard                         sbase,           soffset                  offset21s
# s_dcache_discard_x2                      sbase,           soffset                  offset21s
def SMEM_sbase_soffset(instruction: str, context: Function, sbase: SMEM_SBASE64, soffset: SMEM_SOFFSET_S21 = 0, offset21s: int | None = None):
    assert_if_length(sbase, 2)
    assert_soffset_xor_offset_mod(soffset=soffset, offset=offset21s)
    context.add_inst(instruction, to_opr(sbase), to_opr(soffset), offset21s_mod(offset21s=offset21s))

# PROBE SBASE SOFFSET
# https://llvm.org/docs/AMDGPU/gfx940_probe.html#amdgpu-synid-gfx940-probe
"""A bit mask which indicates request permissions.

This operand must be specified as an integer_number or an absolute_expression. The value is truncated to 7 bits, but only 3 low bits are significant.

0 Request read permission.

1 Request write permission.

2 Request execute permission.
"""

# s_atc_probe                              probe,           sbase,    soffset        offset21s
def SMEM_prope_sbase_soffset_s21(instruction: str, context: Function, probe: int, sbase: SMEM_SBASE64, soffset: SMEM_SOFFSET_S21, offset21s: int | None = None):
    assert_if_length(sbase, 2)
    assert_soffset_xor_offset_mod(soffset=soffset, offset=offset21s)
    context.add_inst(instruction, to_opr(probe), to_opr(sbase), to_opr(soffset), offset21s_mod(offset21s=offset21s))

# s_atc_probe_buffer                       probe,           sbase,    soffset        offset20u
def SMEM_prope_sbase_soffset_u20(instruction: str, context: Function, probe: int, sbase: SMEM_SBASE128, soffset: SMEM_SOFFSET_U20, offset20u: int | None = None):
    assert_if_length(sbase, 2)
    assert_soffset_xor_offset_mod(soffset=soffset, offset=offset20u)
    context.add_inst(instruction, to_opr(probe), to_opr(sbase), to_opr(soffset), offset20u_mod(offset20u=offset20u))

# SDST SBASE SOFFSET
# s_buffer_load_dword            sdst,     sbase,           soffset                  offset20u glc
def impl_SMEM_sdst_sbase_soffset_u20(instruction: str, context: Function, dst_dim: int, sdst: SMEM_SDST32 | SMEM_SDST64 | SMEM_SDST, sbase: SMEM_SBASE128, soffset: SMEM_SOFFSET_U20, offset20u: int | None):
    assert_if_length(sdst, dst_dim)
    assert_length(sbase, 4)
    assert_soffset_xor_offset_mod(soffset=soffset, offset=offset20u)
    context.add_inst(instruction, to_opr(sdst), to_opr(sbase), to_opr(soffset), offset20u_mod(offset20u=offset20u))

# s_buffer_load_dword            sdst,     sbase,           soffset                  offset20u glc
def SMEM_sdst_sbase_soffset_u20(instruction: str, context: Function, sdst: SMEM_SDST32, sbase: SMEM_SBASE128, soffset: SMEM_SOFFSET_U20 = 0, offset20u: int | None = None) -> SMEM_SDST32:
    impl_SMEM_sdst_sbase_soffset_u20(instruction=instruction, context=context, dst_dim=1, sdst=sdst, sbase=sbase, soffset=soffset, offset20u=offset20u)
    return sdst
# s_buffer_load_dwordx2          sdst,     sbase,           soffset                  offset20u glc
def SMEM_sdst2_sbase_soffset_u20(instruction: str, context: Function, sdst: SMEM_SDST64, sbase: SMEM_SBASE128, soffset: SMEM_SOFFSET_U20 = 0, offset20u: int | None = None) -> SMEM_SDST64:
    impl_SMEM_sdst_sbase_soffset_u20(instruction=instruction, context=context, dst_dim=2, sdst=sdst, sbase=sbase, soffset=soffset, offset20u=offset20u)
    return sdst
# s_buffer_load_dwordx4          sdst,     sbase,           soffset                  offset20u glc
def SMEM_sdst4_sbase_soffset_u20(instruction: str, context: Function, sdst: SMEM_SDST, sbase: SMEM_SBASE128, soffset: SMEM_SOFFSET_U20 = 0, offset20u: int | None = None) -> SMEM_SDST:
    impl_SMEM_sdst_sbase_soffset_u20(instruction=instruction, context=context, dst_dim=4, sdst=sdst, sbase=sbase, soffset=soffset, offset20u=offset20u)
    return sdst
# s_buffer_load_dwordx8          sdst,     sbase,           soffset                  offset20u glc
def SMEM_sdst8_sbase_soffset_u20(instruction: str, context: Function, sdst: SMEM_SDST, sbase: SMEM_SBASE128, soffset: SMEM_SOFFSET_U20 = 0, offset20u: int | None = None) -> SMEM_SDST:
    impl_SMEM_sdst_sbase_soffset_u20(instruction=instruction, context=context, dst_dim=8, sdst=sdst, sbase=sbase, soffset=soffset, offset20u=offset20u)
    return sdst
# s_buffer_load_dwordx8          sdst,     sbase,           soffset                  offset20u glc
def SMEM_sdst16_sbase_soffset_u20(instruction: str, context: Function, sdst: SMEM_SDST, sbase: SMEM_SBASE128, soffset: SMEM_SOFFSET_U20 = 0, offset20u: int | None = None) -> SMEM_SDST:
    impl_SMEM_sdst_sbase_soffset_u20(instruction=instruction, context=context, dst_dim=16, sdst=sdst, sbase=sbase, soffset=soffset, offset20u=offset20u)
    return sdst

def assert_smem_quadalign(sdst, dst_dim: int):
    """Quad-alignment is required for the data-GPR when a scalar memory read returns four or more Dwords."""
    if ENFORCE_GPR_TUPLE_ALIGNMENT and dst_dim>=4 and isinstance(sdst, Sequence):
        assert sdst[0].index%4==0, f"{sdst} must be quad-aligned!"

# s_load_dword                   sdst,     sbase,           soffset                  offset21s glc
def impl_SMEM_sdst_sbase_soffset_s21(instruction: str, context: Function, dst_dim: int, sdst: SMEM_SDST32 | SMEM_SDST64 | SMEM_SDST, sbase: SMEM_SBASE64, soffset: SMEM_SOFFSET_S21, offset21s: int | None, glc: int | None):
    assert_if_length(sdst, dst_dim)
    assert_smem_quadalign(sdst, dst_dim)
    assert_length(sbase, 2)
    assert_soffset_xor_offset_mod(soffset=soffset, offset=offset21s)
    context.add_inst(instruction, to_opr(sdst), to_opr(sbase), to_opr(soffset), offset21s_mod(offset21s=offset21s), glc_mod(glc=glc))

# s_load_dword                   sdst,     sbase,           soffset                  offset21s glc
def SMEM_sdst_sbase_soffset_s21(instruction: str, context: Function, sdst: SMEM_SDST32, sbase: SMEM_SBASE64, soffset: SMEM_SOFFSET_S21 = 0, offset21s: int | None = None, glc: int | None = None) -> SMEM_SDST32:
    impl_SMEM_sdst_sbase_soffset_s21(instruction=instruction, context=context, dst_dim=1, sdst=sdst, sbase=sbase, soffset=soffset, offset21s=offset21s, glc=glc)
    return sdst
# s_load_dwordx2                 sdst,     sbase,           soffset                  offset21s glc
def SMEM_sdst2_sbase_soffset_s21(instruction: str, context: Function, sdst: SMEM_SDST64, sbase: SMEM_SBASE64, soffset: SMEM_SOFFSET_S21 = 0, offset21s: int | None = None, glc: int | None = None) -> SMEM_SDST64:
    impl_SMEM_sdst_sbase_soffset_s21(instruction=instruction, context=context, dst_dim=2, sdst=sdst, sbase=sbase, soffset=soffset, offset21s=offset21s, glc=glc)
    return sdst
# s_load_dwordx4                 sdst,     sbase,           soffset                  offset21s glc
def SMEM_sdst4_sbase_soffset_s21(instruction: str, context: Function, sdst: SMEM_SDST, sbase: SMEM_SBASE64, soffset: SMEM_SOFFSET_S21 = 0, offset21s: int | None = None, glc: int | None = None) -> SMEM_SDST:
    impl_SMEM_sdst_sbase_soffset_s21(instruction=instruction, context=context, dst_dim=4, sdst=sdst, sbase=sbase, soffset=soffset, offset21s=offset21s, glc=glc)
    return sdst
# s_load_dwordx8                 sdst,     sbase,           soffset                  offset21s glc
def SMEM_sdst8_sbase_soffset_s21(instruction: str, context: Function, sdst: SMEM_SDST, sbase: SMEM_SBASE64, soffset: SMEM_SOFFSET_S21 = 0, offset21s: int | None = None, glc: int | None = None) -> SMEM_SDST:
    impl_SMEM_sdst_sbase_soffset_s21(instruction=instruction, context=context, dst_dim=8, sdst=sdst, sbase=sbase, soffset=soffset, offset21s=offset21s, glc=glc)
    return sdst
# s_load_dwordx16                sdst,     sbase,           soffset                  offset21s glc
def SMEM_sdst16_sbase_soffset_s21(instruction: str, context: Function, sdst: SMEM_SDST, sbase: SMEM_SBASE64, soffset: SMEM_SOFFSET_S21 = 0, offset21s: int | None = None, glc: int | None = None) -> SMEM_SDST:
    impl_SMEM_sdst_sbase_soffset_s21(instruction=instruction, context=context, dst_dim=16, sdst=sdst, sbase=sbase, soffset=soffset, offset21s=offset21s, glc=glc)
    return sdst

# SDATA SBASE SOFFSET
# s_buffer_store_dword                     sdata,           sbase,    soffset        offset20u glc
# s_buffer_atomic_add                      sdata:dst,       sbase,    soffset        offset20u glc
# s_scratch_store_dword                    sdata,           sbase,    soffset        offset21s glc

def impl_SMEM_sdata_sbase_soffset(instruction: str, context: Function, data_dim: int, base_dim: int, sdata: SMEM_SDATA32 | SMEM_SDATA64 | SMEM_SDATA128, sbase: SMEM_SBASE64 | SMEM_SBASE128, soffset: SMEM_SOFFSET_U20 | SMEM_SOFFSET_S21, offset: OffsetMod | None, glc: int | None):
    assert_if_length(sdata, data_dim)
    assert_if_length(sbase, base_dim)
    assert_soffset_xor_offset_mod(soffset=soffset, offset=offset)
    context.add_inst(instruction, to_opr(sdata), to_opr(sbase), to_opr(soffset), offset ,glc_mod(glc=glc))

# s_buffer_store_dword                     sdata,           sbase,    soffset        offset20u glc
def SMEM_sdata_sbase_soffset_buffer(instruction: str, context: Function, sdata: SMEM_SDATA32, sbase: SMEM_SBASE128, soffset: SMEM_SOFFSET_U20, offset20u: int | None = None, glc: int | None = None) -> SMEM_SDATA32:
    impl_SMEM_sdata_sbase_soffset(instruction=instruction, context=context, data_dim=1, base_dim=4, sdata=sdata, sbase=sbase, soffset=soffset, offset=offset20u_mod(offset20u), glc=glc)
    return sdata
# s_buffer_store_dwordx2                   sdata,           sbase,    soffset        offset20u glc
def SMEM_sdata2_sbase_soffset_buffer(instruction: str, context: Function, sdata: SMEM_SDATA64, sbase: SMEM_SBASE128, soffset: SMEM_SOFFSET_U20, offset20u: int | None = None, glc: int | None = None) -> SMEM_SDATA64:
    impl_SMEM_sdata_sbase_soffset(instruction=instruction, context=context, data_dim=2, base_dim=4, sdata=sdata, sbase=sbase, soffset=soffset, offset=offset20u_mod(offset20u), glc=glc)
    return sdata
# s_buffer_store_dwordx4                   sdata,           sbase,    soffset        offset20u glc
def SMEM_sdata4_sbase_soffset_buffer(instruction: str, context: Function, sdata: SMEM_SDATA128, sbase: SMEM_SBASE128, soffset: SMEM_SOFFSET_U20, offset20u: int | None = None, glc: int | None = None) -> SMEM_SDATA128:
    impl_SMEM_sdata_sbase_soffset(instruction=instruction, context=context, data_dim=4, base_dim=4, sdata=sdata, sbase=sbase, soffset=soffset, offset=offset20u_mod(offset20u), glc=glc)
    return sdata

# s_scratch_store_dword                    sdata,           sbase,    soffset        offset21s glc
def SMEM_sdata_sbase_soffset(instruction: str, context: Function, sdata: SMEM_SDATA32, sbase: SMEM_SBASE64, soffset: SMEM_SOFFSET_S21, offset21s: int | None = None, glc: int | None = None) -> SMEM_SDATA32:
    impl_SMEM_sdata_sbase_soffset(instruction=instruction, context=context, data_dim=1, base_dim=2, sdata=sdata, sbase=sbase, soffset=soffset, offset=offset21s_mod(offset21s), glc=glc)
    return sdata
# s_store_dwordx2                          sdata,           sbase,    soffset        offset21s glc
# s_atomic_xor_x2                          sdata:dst,       sbase,    soffset        offset21s glc
def SMEM_sdata2_sbase_soffset(instruction: str, context: Function, sdata: SMEM_SDATA64, sbase: SMEM_SBASE64, soffset: SMEM_SOFFSET_S21, offset21s: int | None = None, glc: int | None = None) -> SMEM_SDATA64:
    impl_SMEM_sdata_sbase_soffset(instruction=instruction, context=context, data_dim=2, base_dim=2, sdata=sdata, sbase=sbase, soffset=soffset, offset=offset21s_mod(offset21s), glc=glc)
    return sdata
# s_atomic_cmpswap_x2                      sdata:dst:b64x2, sbase,    soffset        offset21s glc
def SMEM_sdata4_sbase_soffset(instruction: str, context: Function, sdata: SMEM_SDATA128, sbase: SMEM_SBASE64, soffset: SMEM_SOFFSET_S21, offset21s: int | None = None, glc: int | None = None) -> SMEM_SDATA128:
    impl_SMEM_sdata_sbase_soffset(instruction=instruction, context=context, data_dim=4, base_dim=2, sdata=sdata, sbase=sbase, soffset=soffset, offset=offset21s_mod(offset21s), glc=glc)
    return sdata

def SMEM(instruction: str) -> Tuple[FunctionType, str]:
    def prefix(prefix: str | tuple[str, ...]) -> bool:
        return instruction.startswith(prefix)
    def suffix(suffix: str | tuple[str, ...]) -> bool:
        return instruction.endswith(suffix)
    def eq(inst: str | tuple[str, ...]) -> bool:
        if isinstance(inst, str):
            return inst == instruction
        for s in inst:
            if s == instruction:
                return True
        return False
    
    # NONE (4 inst)
    if prefix(("s_dcache_inv", "s_dcache_wb")):
        return SMEM_none, instruction

    # SDST (2 inst)
    if prefix("s_mem"):
        return SMEM_sdst, instruction

    # SBASE SOFFSET (2 inst)
    if prefix("s_dcache_discard_x2"):
        return SMEM_sbase_soffset, instruction
    
    # PROBE SBASE SOFFSET (2 inst)
    if eq("s_atc_probe_buffer"):
        return SMEM_prope_sbase_soffset_u20, instruction
    if eq("s_atc_probe"):
        return SMEM_prope_sbase_soffset_s21, instruction

    # SDST SBASE SOFFSET (13 inst)
    if suffix("load_dword"):
        if prefix("s_buffer"):
            return SMEM_sdst_sbase_soffset_u20, instruction
        return SMEM_sdst_sbase_soffset_s21, instruction
    if suffix("load_dwordx2"):
        if prefix("s_buffer"):
            return SMEM_sdst2_sbase_soffset_u20, instruction
        return SMEM_sdst2_sbase_soffset_s21, instruction
    if suffix("load_dwordx4"):
        if prefix("s_buffer"):
            return SMEM_sdst4_sbase_soffset_u20, instruction
        return SMEM_sdst4_sbase_soffset_s21, instruction
    if suffix("load_dwordx8"):
        if prefix("s_buffer"):
            return SMEM_sdst8_sbase_soffset_u20, instruction
        return SMEM_sdst8_sbase_soffset_s21, instruction
    if suffix("load_dwordx16"):
        if prefix("s_buffer"):
            return SMEM_sdst16_sbase_soffset_u20, instruction
        return SMEM_sdst16_sbase_soffset_s21, instruction
    
    # SDATA SBASE SOFFSET (60 inst)
    if prefix("s_buffer"):
        if suffix(("cmpswap_x2", "x4")):
            return SMEM_sdata4_sbase_soffset_buffer, instruction
        if suffix(("cmpswap", "x2")):
            return SMEM_sdata2_sbase_soffset_buffer, instruction
        return SMEM_sdata_sbase_soffset_buffer, instruction

    if suffix(("cmpswap_x2", "x4")):
            return SMEM_sdata4_sbase_soffset, instruction
    if suffix(("cmpswap", "x2")):
            return SMEM_sdata2_sbase_soffset, instruction
    return SMEM_sdata_sbase_soffset, instruction

#################################################################################################
#### VOP1 https://llvm.org/docs/AMDGPU/AMDGPUAsmGFX940.html#vop1
#################################################################################################

class DppCtrlType(StrEnum):
    QUAD_PERM = 'quad_perm'
    """Full permute of 4 threads."""
    ROW_MIRROR = 'row_mirror'
    """Mirror threads within row."""
    ROW_MIRROR_HALF = 'row_mirror_half'
    """Mirror threads within 1/2 row (8 threads)."""
    ROW_SHL = 'row_shl'
    """Row shift left by 1-15 threads."""
    ROW_SHR = 'row_shr'
    """Row shift right by 1-15 threads."""
    ROW_ROR = 'row_ror'
    """Row rotate right by 1-15 threads."""

    # https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-dpp16-ctrl
    ROW_SHARE = 'row_share'
    """Share the value from the specified lane with other lanes in the row."""
    ROW_XMASK = 'row_xmask'
    """"Fetch from XOR(<current lane id>,<specified lane id>)."""

    # https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-dpp32-ctrl
    ROW_BCAST = 'row_bcast'
    """
    row_bcast:15 Broadcast the 15th thread of each row to the next row.

    row_bcast:31 Broadcast thread 31 to rows 2 and 3.
    """
    WAVE_SHL = 'wave_shl'
    """Wavefront left shift by 1 thread."""
    WAVE_ROL = 'wave_rol'
    """Wavefront left rotate by 1 thread."""
    WAVE_SHR = 'wave_shr'
    """Wavefront right shift by 1 thread."""
    WAVE_ROR = 'wave_ror'
    """Wavefront right rotate by 1 thread."""

    # https://llvm.org/docs/AMDGPUModifierSyntax.html#dpp64-ctrl and dpp32-ctrl
    ROW_NEWBCAST = 'row_newbcast'
    """Broadcast a thread within a row to the whole row."""

type QuadPerm = Tuple[int, int, int, int]

# https://llvm.org/docs/AMDGPUModifierSyntax.html#dst-sel
class Select(int, Enum):
    DWORD = 0
    """Use bits 31:0."""
    BYTE_0 = 1
    """Use bits 7:0."""
    BYTE_1 = 2
    """Use bits 15:8."""
    BYTE_2 = 3
    """Use bits 23:16."""
    BYTE_3 = 4
    """Use bits 31:24."""
    WORD_0 = 5
    """Use bits 15:0."""
    WORD_1 = 6
    """Use bits 31:16."""

class DstUnused(int, Enum):
    UNUSED_PAD = 0
    """Pad with zeros."""
    UNUSED_SEXT = 1
    """Sign-extend upper bits, zero lower bits."""
    UNUSED_PRESERVE = 2
    """Preserve bits."""

class DppRowMaskMod(Mod):
    def __init__(self, row_mask: int) -> None:
        super().__init__("row_mask")
        self.row_mask: int = row_mask
        assert 0 <= row_mask <= 15, f"row_mask:{row_mask} must be in range [0..15]"
    def eval(self) -> str:
        return f"row_mask:{self.row_mask}"
def to_rowmask_mod(row_mask: int | None) -> DppRowMaskMod | None:
    if row_mask != None:
        return DppRowMaskMod(row_mask=row_mask)
    return None

class DppBankMaskMod(Mod):
    def __init__(self, bank_mask: int) -> None:
        super().__init__("bank_mask")
        self.bank_mask: int = bank_mask
        assert 0 <= bank_mask <= 15, f"bank_mask:{bank_mask} must be in range [0..15]"
    def eval(self) -> str:
        return f"bank_mask:{self.bank_mask}"
def to_bankmask_mod(bank_mask: int | None) -> DppBankMaskMod | None:
    if bank_mask != None:
        return DppBankMaskMod(bank_mask=bank_mask)
    return None

class DppBoundCtrlMod(Mod): # https://llvm.org/docs/AMDGPUModifierSyntax.html#bound-ctrl
    def __init__(self, bound_ctrl: int) -> None:
        super().__init__("bound_ctrl")
        self.bound_ctrl: int = bound_ctrl
        assert bound_ctrl == 1 or bound_ctrl == 0, f"bound_ctrl:{bound_ctrl} must be 0 or 1"
    def eval(self) -> str:
        return f"bound_ctrl:{self.bound_ctrl}"
def to_boundctrl_mod(bound_ctrl: int | None) -> DppBoundCtrlMod | None:
    if bound_ctrl != None:
        return DppBoundCtrlMod(bound_ctrl=bound_ctrl)
    return None

#### dpp32_crtl mods

class Dpp32QuadPermMod(Mod):
    def __init__(self, quad_perm: QuadPerm) -> None:
        super().__init__("quad_perm")
        self.quad_perm: QuadPerm = quad_perm
        a, b, c, d = self.quad_perm
        assert 0 <= a <= 3, f"QuadPerm t0 {a} must be in range [0..3]"
        assert 0 <= b <= 3, f"QuadPerm t1 {b} must be in range [0..3]"
        assert 0 <= c <= 3, f"QuadPerm t2 {c} must be in range [0..3]"
        assert 0 <= d <= 3, f"QuadPerm t3 {d} must be in range [0..3]"
    def eval(self) -> str:
        a, b, c, d = self.quad_perm
        return f"quad_perm:[{a}, {b}, {c}, {d}]"
def to_quadperm_mod(quad_perm: QuadPerm | None) -> Dpp32QuadPermMod | None:
    if quad_perm != None:
        return Dpp32QuadPermMod(quad_perm=quad_perm)
    return None

class Dpp32RowMirrorMod(Mod):
    def __init__(self) -> None:
        super().__init__("row_mirror")
def to_rowmirror_mod(row_mirror: int | None) -> Dpp32RowMirrorMod | None:
    if row_mirror != None:
        assert row_mirror == 1, f"row_mirror:{row_mirror} must be 1"
        return Dpp32RowMirrorMod()
    return None

class Dpp32RowHalfMirrorMod(Mod):
    def __init__(self) -> None:
        super().__init__("row_half_mirror")
def to_rowhalfmirror_mod(row_half_mirror: int | None) -> Dpp32RowHalfMirrorMod | None:
    if row_half_mirror != None:
        assert row_half_mirror == 1, f"row_half_mirror:{row_half_mirror} must be 1"
        return Dpp32RowHalfMirrorMod()
    return None

class Dpp32RowBCastMod(Mod):
    def __init__(self, row_bcast: int) -> None:
        super().__init__("row_bcast")
        self.row_bcast: int = row_bcast
        assert row_bcast == 15 or row_bcast == 31, f"row_bcast:{row_bcast} must be 15 or 31"
    def eval(self) -> str:
        return f"row_bcast:{self.row_bcast}"
def to_rowbcast_mod(row_bcast: int | None) -> Dpp32RowBCastMod | None:
    if row_bcast != None:
        return Dpp32RowBCastMod(row_bcast)
    return None

class Dpp32WaveShlMod(Mod):
    def __init__(self) -> None:
        super().__init__("wave_shl")
    def eval(self) -> str:
        return "wave_shl:1"
def to_waveshl_mod(wave_shl:int | None) -> Dpp32WaveShlMod | None:
    if wave_shl == 1:
        return Dpp32WaveShlMod()
    return None

class Dpp32WaveRolMod(Mod):
    def __init__(self) -> None:
        super().__init__("wave_rol")
    def eval(self) -> str:
        return "wave_rol:1"
def to_waverol_mod(wave_rol:int | None) -> Dpp32WaveRolMod | None:
    if wave_rol == 1:
        return Dpp32WaveRolMod()
    return None

class Dpp32WaveShrMod(Mod):
    def __init__(self) -> None:
        super().__init__("wave_shr")
    def eval(self) -> str:
        return "wave_shr:1"
def to_waveshr_mod(wave_shr:int | None) -> Dpp32WaveShrMod | None:
    if wave_shr == 1:
        return Dpp32WaveShrMod()
    return None

class Dpp32WaveRorMod(Mod):
    def __init__(self) -> None:
        super().__init__("wave_ror")
    def eval(self) -> str:
        return "wave_ror:1"
def to_waveror_mod(wave_ror:int | None) -> Dpp32WaveRorMod | None:
    if wave_ror == 1:
        return Dpp32WaveRorMod()
    return None

class Dpp32RowShlMod(Mod):
    def __init__(self, row_shl: int) -> None:
        super().__init__("row_shl")
        self.row_shl: int = row_shl
        assert 0 <= row_shl <= 15, f"row_shl:{row_shl} must be in range [0..15]"
    def eval(self) -> str:
        return f"row_shl:{self.row_shl}"
def to_rowshl_mod(row_shl: int | None) -> Dpp32RowShlMod | None:
    if row_shl != None:
        return Dpp32RowShlMod(row_shl=row_shl)
    return None

class Dpp32RowShrMod(Mod):
    def __init__(self, row_shr: int) -> None:
        super().__init__("row_shr")
        self.row_shr: int = row_shr
        assert 0 <= row_shr <= 15, f"row_shr:{row_shr} must be in range [0..15]"
    def eval(self) -> str:
        return f"row_shr:{self.row_shr}"
def to_rowshr_mod(row_shr: int | None) -> Dpp32RowShrMod | None:
    if row_shr != None:
        return Dpp32RowShrMod(row_shr=row_shr)
    return None

class Dpp32RowRorMod(Mod):
    def __init__(self, row_ror: int) -> None:
        super().__init__("row_ror")
        self.row_ror: int = row_ror
        assert 0 <= row_ror <= 15, f"row_shr:{row_ror} must be in range [0..15]"
    def eval(self) -> str:
        return f"row_ror:{self.row_ror}"
def to_rowror_mod(row_ror: int | None) -> Dpp32RowRorMod | None:
    if row_ror != None:
        return Dpp32RowRorMod(row_ror=row_ror)
    return None

#### dpp32_ctrl and dpp64_ctrl
class DppRowNewBCastMod(Mod):
    def __init__(self, row_newbcast: int) -> None:
        super().__init__("row_newbcast")
        self.row_newbcast: int = row_newbcast
        assert 0 <= row_newbcast <= 15, f"row_newbcast:{row_newbcast} must be in range [0..15]"
    def eval(self) -> str:
        return f"row_newbcast:{self.row_newbcast}"
def to_rownewbcast_mod(row_newbcast: int | None) -> DppRowNewBCastMod | None:
    if row_newbcast != None:
        return DppRowNewBCastMod(row_newbcast=row_newbcast)
    return None

#### ddp16_crtl
class Dpp16RowShareMod(Mod):
    def __init__(self, row_share: int) -> None:
        super().__init__("row_share")
        self.row_share: int = row_share
        assert 0 <= row_share <= 15, f"row_share:{row_share} must be in range [0..15]"
    def eval(self) -> str:
        return f"row_share:{self.row_share}"
def to_rowshare_mod(row_share: int | None) -> Dpp16RowShareMod | None:
    if row_share != None:
        return Dpp16RowShareMod(row_share=row_share)
    return None

class Dpp16RowXMaskMod(Mod):
    def __init__(self, row_xmask: int) -> None:
        super().__init__("row_xmask")
        self.row_xmask: int = row_xmask
        assert 0 <= row_xmask <= 15, f"row_xmask:{row_xmask} must be in range [0..15]"
    def eval(self) -> str:
        return f"row_xmask:{self.row_xmask}"
def to_rowxmask_mod(row_xmask: int | None) -> Dpp16RowXMaskMod | None:
    if row_xmask != None:
        return Dpp16RowXMaskMod(row_xmask=row_xmask)
    return None

#### SDWA MODS

class SdwaClampMod(Mod): # https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-clamp
    def __init__(self) -> None:
        super().__init__("clamp")
def to_clamp_mod(clamp: int | None) -> SdwaClampMod | None:
    if clamp == 1:
        return SdwaClampMod()
    return None

class SdwaMulOMod(Mod): # https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-omod
    def __init__(self, mul: int) -> None:
        super().__init__("mul")
        self.mul: int = mul
        assert mul == 2 or mul == 4, f"mul:{mul} must be 2 or 4"
    def eval(self) -> str:
        return f"mul:{self.mul}"
def to_mul_mod(mul: int | None) -> SdwaMulOMod | None:
    if mul != None:
        return SdwaMulOMod(mul)
    return None

class SdwaDivOMod(Mod): # https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-omod
    def __init__(self, div: int) -> None:
        super().__init__("div")
        self.div: int = div
        assert div == 2, f"div:{div} must be 2"
    def eval(self) -> str:
        return f"div:{self.div}"
def to_div_mod(div: int | None) -> SdwaDivOMod | None:
    if div != None:
        return SdwaDivOMod(div)
    return None

class SdwaSelectMod(Mod):
    def __init__(self, name: str, select: Select) -> None:
        super().__init__(name)
        self.select: Select = select
    def eval(self) -> str:
        return f"{self.name}:{self.select.name}"

class SdwaDstSelectMod(SdwaSelectMod):
    def __init__(self, select: Select) -> None:
        super().__init__(name="dst_sel", select=select)
def to_dstsel_mod(select: Select | None) -> SdwaDstSelectMod | None:
    if select != None:
        return SdwaDstSelectMod(select=select)
    return None

class SdwaSrc0SelectMod(SdwaSelectMod):
    def __init__(self, select: Select) -> None:
        super().__init__(name="src0_sel", select=select)
def to_src0sel_mod(select: Select | None) -> SdwaSrc0SelectMod | None:
    if select != None:
        return SdwaSrc0SelectMod(select=select)
    return None

class SdwaSrc1SelectMod(SdwaSelectMod):
    def __init__(self, select: Select) -> None:
        super().__init__(name="src1_sel", select=select)
def to_src1sel_mod(select: Select | None) -> SdwaSrc1SelectMod | None:
    if select != None:
        return SdwaSrc1SelectMod(select=select)
    return None

class SdwaDstUnusedMod(Mod):
    def __init__(self, dst_unused: DstUnused) -> None:
        super().__init__("dst_unused")
        self.dst_unused: DstUnused = dst_unused
    def eval(self) -> str:
        return f"dst_unused:{self.dst_unused.name}"
def to_dstunused_mod(dst_unused: DstUnused | None) -> SdwaDstUnusedMod | None:
    if dst_unused != None:
        return SdwaDstUnusedMod(dst_unused=dst_unused)
    return None

# sdst:59204c: Size: 1 dword:     s, flat_scratch, xnack_mask, ttmp

# vdst:78dd0a: Size: 1 dword:     a
# vdst:89680f: Size: 1 dword:     v
# vdst:bdb32f: Size: 2 dwords:    v

# vsrc:1027ca: Size: 1 dword:     a
# vsrc:6802ce: Size: 1 dword:     v
# vsrc:fd235e: Size: 2 dwords:    v

# src:d578c4: Size: 1 dword:      v, s, flat_scratch, xnack_mask, vcc, ttmp, m0, exec, vccz, execz, scc, constant
# src:e1561c: Size: 1 dword:      v, s, flat_scratch, xnack_mask, vcc, ttmp, m0, exec, vccz, execz, scc, constant, literal
# src:d95796: Size: 1 dword:      v, s, flat_scratch, xnack_mask, vcc, ttmp, m0, exec, vccz, execz, scc, iconst, ival
# src:4de5c6: Size: 1 dword:      v, s, flat_scratch, xnack_mask, vcc, ttmp, m0, exec, vccz, execz, scc, iconst, ival, literal
# src:56ed80: Size: 2 dwords:     v, s, flat_scratch, xnack_mask, vcc, ttmp, exec, vccz, execz, scc, constant, literal

type VOP_SDST32_59204c = SReg | FlatScratchLo | FlatScratchHi | XNackMaskLo | XNackMaskHi | TtmpReg # https://llvm.org/docs/AMDGPU/gfx940_sdst_59204c.html#amdgpu-synid-gfx940-sdst-59204c, 1 DWORD

type VOP_VDST32_78dd0a = AccReg
type VOP_VDST32_89680f = VReg # https://llvm.org/docs/AMDGPU/gfx940_vdst_89680f.html#amdgpu-synid-gfx940-vdst-89680f, 1 DWORD
type VOP_VDST64_bdb32f = Sequence[VReg] # https://llvm.org/docs/AMDGPU/gfx940_vdst_bdb32f.html#amdgpu-synid-gfx940-vdst-bdb32f, 2 DWORDS

type VOP_VSRC32_1027ca = AccReg
type VOP_VSRC32_6802ce = VReg
type VOP_VSRC64_fd235e = Sequence[VReg]

type VOP_SRC32_d578c4 = VReg | SReg | FlatScratchLo | FlatScratchHi | XNackMaskLo | XNackMaskHi | VccLo | VccHi | TtmpReg | M0 | ExecLo | ExecHi | VccZ | ExecZ | Scc | InlineConstValue
type VOP_SRC32_e1561c = VReg | SReg | FlatScratchLo | FlatScratchHi | XNackMaskLo | XNackMaskHi | VccLo | VccHi | TtmpReg | M0 | ExecLo | ExecHi | VccZ | ExecZ | Scc | InlineConstValue | LiteralConstValue
type VOP_SRC32_d95796 = VReg | SReg | FlatScratchLo | FlatScratchHi | XNackMaskLo | XNackMaskHi | VccLo | VccHi | TtmpReg | M0 | ExecLo | ExecHi | VccZ | ExecZ | Scc | IConstEnum | IConstLit | IVal
type VOP_SRC32_4de5c6 = VReg | SReg | FlatScratchLo | FlatScratchHi | XNackMaskLo | XNackMaskHi | VccLo | VccHi | TtmpReg | M0 | ExecLo | ExecHi | VccZ | ExecZ | Scc | IConstEnum | IConstLit | IVal | LiteralConstValue
type VOP_SRC64_56ed80 = Sequence[VReg] | Sequence[SReg] | FlatScratch | XNackMask | Vcc | Sequence[TtmpReg] | Exec | Scc | InlineConstValue | LiteralConstValue

######################################################################################################################
# ENC_VOP1, VOP1_INST_LITERAL:

# (2 Instructions) v_clrexcp v_nop 
def VOP1_none(instruction: str, context: Function):
    context.add_inst(instruction)

# vdst:78dd0a, vsrc:1027ca (1 Instructions) v_accvgpr_mov_b32
def VOP1_vdst32_78dd0a_vsrc32_1027ca(instruction: str, context: Function, vdst: VOP_VDST32_78dd0a, vsrc: VOP_VSRC32_1027ca) -> VOP_VDST32_78dd0a:
    context.add_inst(instruction, vdst, vsrc)
    return vdst

# vdst:bdb32f, src:56ed80 (10 Instructions) v_ceil_f64 v_floor_f64 v_fract_f64 v_frexp_mant_f64 v_mov_b64 v_rcp_f64 v_rndne_f64 v_rsq_f64 v_sqrt_f64 v_trunc_f64
def VOP1_vdst64_bdb32f_src64_56ed80(instruction: str, context: Function, vdst: VOP_VDST64_bdb32f, src: VOP_SRC64_56ed80) -> VOP_VDST64_bdb32f:
    assert_length(vdst, 2)
    assert_if_length(src, 2)
    context.add_inst(instruction, to_opr(vdst), to_opr(src))
    return vdst

# vdst:89680f, src:4de5c6 (2 Instructions) v_cvt_f16_i16 v_cvt_f16_u16
def VOP1_vdst32_89680f_src32_4de5c6(instruction: str, context: Function, vdst: VOP_VDST32_89680f, src: VOP_SRC32_4de5c6) -> VOP_VDST32_89680f:
    context.add_inst(instruction, vdst, to_opr(src))
    return vdst

# vdst:89680f, src:e1561c (55 Instructions)
# vdst:89680f, src:e1561c:bf8x4 (1 Instructions) v_cvt_f32_bf8
# vdst:89680f, src:e1561c:f8x4 (1 Instructions) v_cvt_f32_fp8
# vdst:89680f:u8x4, src:e1561c (1 Instructions) v_sat_pk_u8_i16
def VOP1_vdst32_89680f_src32_e1561c(instruction: str, context: Function, vdst: VOP_VDST32_89680f, src: VOP_SRC32_e1561c) -> VOP_VDST32_89680f:
    context.add_inst(instruction, vdst, to_opr(src))
    return vdst

# vdst:89680f, vsrc:6802ce (1 Instructions) v_swap_b32
def VOP1_vdst32_89680f_vsrc32_6802ce(instruction: str, context: Function, vdst: VOP_VDST32_89680f, vsrc: VOP_VSRC32_6802ce) -> VOP_VDST32_89680f:
    context.add_inst(instruction, vdst, vsrc)
    return vdst

# vdst:89680f, src:56ed80 (4 Instructions) v_cvt_f32_f64 v_cvt_i32_f64 v_cvt_u32_f64 v_frexp_exp_i32_f64
def VOP1_vdst32_89680f_src64_56ed80(instruction: str, context: Function, vdst: VOP_VDST32_89680f, src: VOP_SRC64_56ed80) ->VOP_VDST32_89680f:
    assert_if_length(src, 2)
    context.add_inst(instruction, vdst, to_opr(src))
    return vdst

# vdst:bdb32f, src:e1561c (3 Instructions) v_cvt_f64_f32 v_cvt_f64_i32 v_cvt_f64_u32
# vdst:bdb32f, src:e1561c:bf8x4 (1 Instructions) v_cvt_pk_f32_bf8
# vdst:bdb32f, src:e1561c:f8x4 (1 Instructions) v_cvt_pk_f32_fp8
def VOP1_vdst64_bdb32f_src32_e1561c(instruction: str, context: Function, vdst: VOP_VDST64_bdb32f, src: VOP_SRC32_e1561c) -> VOP_VDST64_bdb32f:
    assert_length(vdst, 2)
    context.add_inst(instruction, to_opr(vdst), to_opr(src))
    return vdst

# sdst:59204c, vsrc:6802ce (1 Instructions) v_readfirstlane_b32
# NOTE FW: isa\amdgpu_isa_cdna3.xml update removed VOP1_INST_LITERAL, SuperAssembler only emits ENC_VOP1 variant.
def VOP1_sdst32_59204c_vsrc32_6802ce(instruction: str, context: Function, sdst: VOP_SDST32_59204c, vsrc: VOP_VSRC32_6802ce) -> VOP_SDST32_59204c:
    context.add_inst(instruction, sdst, vsrc)
    return sdst

# SDWA:
# vdst:89680f, src:d95796 clamp, omod, dst_sel, dst_unused, src0_sel (2 Instructions) v_cvt_f16_i16_sdwa v_cvt_f16_u16_sdwa 
def VOP1_sdwa_vdst32_89680f_src32_d95796(instruction: str, context: Function,
                                         vdst: VOP_VDST32_89680f, src: VOP_SRC32_d95796,
                                         clamp: int | None = None,
                                         mul: int | None = None, # omod
                                         div: int | None = None, # omod
                                         dst_sel: Select | None = None,
                                         dst_unused: DstUnused | None= None,
                                         src0_sel: Select | None = None) -> VOP_VDST32_89680f:
    assert not (mul and div), "only one omod 'mul' OR 'div' can be specified"
    context.add_inst(instruction, vdst, to_opr(src), to_clamp_mod(clamp), to_mul_mod(mul), to_div_mod(div), to_dstsel_mod(dst_sel), to_dstunused_mod(dst_unused), to_src0sel_mod(src0_sel))
    return vdst

# vdst:bdb32f, src:d578c4:bf8x4 clamp, omod, src0_sel (1 Instructions) v_cvt_pk_f32_bf8_sdwa
# vdst:bdb32f, src:d578c4:f8x4 clamp, omod, src0_sel (1 Instructions) v_cvt_pk_f32_fp8_sdwa
def VOP1_sdwa_vdst64_bdb32f_src32_d578c4(instruction: str, context: Function,
                                         vdst: VOP_VDST64_bdb32f, src: VOP_SRC32_d578c4,
                                         clamp: int | None = None,
                                         mul: int | None = None, # omod
                                         div: int | None = None, # omod
                                         src0_sel: Select | None = None) -> VOP_VDST64_bdb32f:
    assert_length(vdst, 2)
    assert not (mul and div), "only one omod 'mul' OR 'div' can be specified"
    context.add_inst(instruction, to_opr(vdst), to_opr(src), to_clamp_mod(clamp), to_mul_mod(mul), to_div_mod(div), to_src0sel_mod(src0_sel))
    return vdst

# vdst:89680f, src:d578c4 clamp, omod, dst_sel, dst_unused, src0_sel (38 Instructions)
def VOP1_sdwa_vdst32_89680f_src32_d578c4_clamp_omod_dstsel_dstunused_src0sel(instruction: str, context: Function,
                                                                             vdst: VOP_VDST32_89680f, src: VOP_SRC32_d578c4,
                                                                             clamp: int | None = None,
                                                                             mul: int | None = None, # omod
                                                                             div: int | None = None, # omod
                                                                             dst_sel: Select | None = None,
                                                                             dst_unused: DstUnused | None= None,
                                                                             src0_sel: Select | None = None) -> VOP_VDST32_89680f:
    assert not (mul and div), "only one omod 'mul' OR 'div' can be specified"
    context.add_inst(instruction, vdst, to_opr(src), to_clamp_mod(clamp), to_mul_mod(mul), to_div_mod(div), to_dstsel_mod(dst_sel), to_dstunused_mod(dst_unused), to_src0sel_mod(src0_sel))
    return vdst

# vdst:89680f, src:d578c4:bf8x4 clamp, omod, src0_sel (1 Instructions) v_cvt_f32_bf8_sdwa
# vdst:89680f, src:d578c4:f8x4 clamp, omod, src0_sel (1 Instructions) v_cvt_f32_fp8_sdwa
def VOP1_sdwa_vdst32_89680f_src32_d578c4_clamp_omod_src0sel(instruction: str, context: Function,
                                                            vdst: VOP_VDST32_89680f, src: VOP_SRC32_d578c4,
                                                            clamp: int | None = None,
                                                            mul: int | None = None, # omod
                                                            div: int | None = None, # omod
                                                            src0_sel: Select | None = None) -> VOP_VDST32_89680f:
    assert not (mul and div), "only one omod 'mul' OR 'div' can be specified"
    context.add_inst(instruction, vdst, to_opr(src), to_clamp_mod(clamp), to_mul_mod(mul), to_div_mod(div), to_src0sel_mod(src0_sel))
    return vdst

# vdst:89680f, src:d578c4 dst_sel, dst_unused, src0_sel (11 Instructions) v_bfrev_b32_sdwa v_cvt_flr_i32_f32_sdwa v_cvt_rpi_i32_f32_sdwa v_ffbh_i32_sdwa v_ffbh_u32_sdwa v_ffbl_b32_sdwa v_frexp_exp_i16_f16_sdwa v_frexp_exp_i32_f32_sdwa v_mov_b32_sdwa v_not_b32_sdwa v_screen_partition_4se_b32_sdwa
# vdst:89680f:u8x4, src:d578c4 dst_sel, dst_unused, src0_sel (1 Instructions) v_sat_pk_u8_i16_sdwa
def VOP1_sdwa_vdst32_89680f_src32_d578c4_dstsel_dstunused_src0sel(instruction: str, context: Function,
                                                                  vdst: VOP_VDST32_89680f, src: VOP_SRC32_d578c4,
                                                                  dst_sel: Select | None = None,
                                                                  dst_unused: DstUnused | None = None,
                                                                  src0_sel: Select | None = None
                                                                  ) -> VOP_VDST32_89680f:
    context.add_inst(instruction, vdst, to_opr(src), to_dstsel_mod(dst_sel), to_dstunused_mod(dst_unused), to_src0sel_mod(src0_sel))
    return vdst

# vdst:89680f, src:d578c4 clamp, dst_sel, dst_unused, src0_sel (6 Instructions) v_cvt_i16_f16_sdwa v_cvt_i32_f32_sdwa v_cvt_norm_i16_f16_sdwa v_cvt_norm_u16_f16_sdwa v_cvt_u16_f16_sdwa v_cvt_u32_f32_sdwa
def VOP1_sdwa_vdst32_89680f_src32_d578c4_clamp_dstsel_dstunused_src0sel(instruction: str, context: Function,
                                         vdst: VOP_VDST32_89680f, src: VOP_SRC32_d578c4,
                                         clamp: int | None = None,
                                         dst_sel: Select | None = None,
                                         dst_unused: DstUnused | None = None,
                                         src0_sel: Select | None = None
                                         ) -> VOP_VDST32_89680f:
    context.add_inst(instruction, vdst, to_opr(src), to_clamp_mod(clamp), to_dstsel_mod(dst_sel), to_dstunused_mod(dst_unused), to_src0sel_mod(src0_sel))
    return vdst

# DPP32
# vdst:89680f, vsrc:6802ce dpp32_ctrl, row_mask, bank_mask, bound_ctrl (57 Instructions)
# vdst:89680f, vsrc:6802ce:bf8x4 dpp32_ctrl, row_mask, bank_mask, bound_ctrl (1 Instructions) v_cvt_f32_bf8_dpp
# vdst:89680f, vsrc:6802ce:f8x4 dpp32_ctrl, row_mask, bank_mask, bound_ctrl (1 Instructions) v_cvt_f32_fp8_dpp
# vdst:89680f:u8x4, vsrc:6802ce dpp32_ctrl, row_mask, bank_mask, bound_ctrl (1 Instructions) v_sat_pk_u8_i16_dpp
def VOP1_dpp32_vdst32_89680f_vsrc32_6802ce(instruction: str, context: Function,
                                           vdst: VOP_VDST32_89680f, vsrc: VOP_VSRC32_6802ce,
                                           # dpp32_ctrl:
                                           quad_perm: QuadPerm | None = None,
                                           row_mirror: int | None = None,
                                           row_half_mirror: int | None = None,
                                           row_bcast: int | None = None,
                                           wave_shl: int | None = None,
                                           wave_rol: int | None = None,
                                           wave_shr: int | None = None,
                                           wave_ror: int | None = None,
                                           row_shl: int | None = None,
                                           row_shr: int | None = None,
                                           row_ror: int | None = None,
                                           row_newbcast: int | None = None,

                                           row_mask: int | None = None,
                                           bank_mask: int | None = None,
                                           bound_ctrl: int | None = None) -> VOP_VDST32_89680f:
    context.add_inst(instruction, vdst, vsrc,
                     to_quadperm_mod(quad_perm), to_rowmirror_mod(row_mirror), to_rowhalfmirror_mod(row_half_mirror), to_rowbcast_mod(row_bcast),
                     to_waveshl_mod(wave_shl), to_waverol_mod(wave_rol), to_waveshr_mod(wave_shr), to_waveror_mod(wave_ror),
                     to_rowshl_mod(row_shl), to_rowshr_mod(row_shr), to_rowror_mod(row_ror), to_rownewbcast_mod(row_newbcast),
                     to_rowmask_mod(row_mask), to_bankmask_mod(bank_mask), to_boundctrl_mod(bound_ctrl))
    return vdst

# vdst:bdb32f, vsrc:6802ce:bf8x4 dpp32_ctrl, row_mask, bank_mask, bound_ctrl (1 Instructions) v_cvt_pk_f32_bf8_dpp
# vdst:bdb32f, vsrc:6802ce:f8x4 dpp32_ctrl, row_mask, bank_mask, bound_ctrl (1 Instructions) v_cvt_pk_f32_fp8_dpp
def VOP1_dpp32_vdst64_bdb32f_vsrc32_6802ce(instruction: str, context: Function,
                                           vdst: VOP_VDST64_bdb32f, vsrc: VOP_VSRC32_6802ce,
                                           # dpp32_ctrl:
                                           quad_perm: QuadPerm | None = None,
                                           row_mirror: int | None = None,
                                           row_half_mirror: int | None = None,
                                           row_bcast: int | None = None,
                                           wave_shl: int | None = None,
                                           wave_rol: int | None = None,
                                           wave_shr: int | None = None,
                                           wave_ror: int | None = None,
                                           row_shl: int | None = None,
                                           row_shr: int | None = None,
                                           row_ror: int | None = None,
                                           row_newbcast: int | None = None,

                                           row_mask: int | None = None,
                                           bank_mask: int | None = None,
                                           bound_ctrl: int | None = None) -> VOP_VDST64_bdb32f:
    assert_length(vdst, 2)
    context.add_inst(instruction, to_opr(vdst), vsrc,
                     to_quadperm_mod(quad_perm), to_rowmirror_mod(row_mirror), to_rowhalfmirror_mod(row_half_mirror), to_rowbcast_mod(row_bcast),
                     to_waveshl_mod(wave_shl), to_waverol_mod(wave_rol), to_waveshr_mod(wave_shr), to_waveror_mod(wave_ror),
                     to_rowshl_mod(row_shl), to_rowshr_mod(row_shr), to_rowror_mod(row_ror), to_rownewbcast_mod(row_newbcast),
                     to_rowmask_mod(row_mask), to_bankmask_mod(bank_mask), to_boundctrl_mod(bound_ctrl))
    return vdst

# DPP64:
# vdst:bdb32f, vsrc:fd235e dpp64_ctrl, row_mask, bank_mask, bound_ctrl (6 Instructions) v_ceil_f64_dpp v_floor_f64_dpp v_fract_f64_dpp v_frexp_mant_f64_dpp v_mov_b64_dpp v_trunc_f64_dpp
def VOP1_dpp64_vdst64_bdb32f_vsrc64_fd235e(instruction: str, context: Function, vdst: VOP_VDST64_bdb32f, vsrc: VOP_VSRC64_fd235e, row_newbcast: int, row_mask: int | None = None, bank_mask: int | None = None, bound_ctrl: int | None = None) -> VOP_VDST64_bdb32f:
    assert_length(vdst, 2)
    assert_length(vsrc, 2)
    context.add_inst(instruction, to_opr(vdst), to_opr(vsrc), to_rownewbcast_mod(row_newbcast), to_rowmask_mod(row_mask), to_bankmask_mod(bank_mask), to_boundctrl_mod(bound_ctrl))
    return vdst

# vdst:89680f, vsrc:fd235e dpp64_ctrl, row_mask, bank_mask, bound_ctrl (4 Instructions) v_cvt_f32_f64_dpp v_cvt_i32_f64_dpp v_cvt_u32_f64_dpp v_frexp_exp_i32_f64_dpp
def VOP1_dpp64_vdst64_89680f_vsrc64_fd235e(instruction: str, context: Function, vdst: VOP_VDST32_89680f, vsrc: VOP_VSRC64_fd235e, row_newbcast: int, row_mask: int | None = None, bank_mask: int | None = None, bound_ctrl: int | None = None) -> VOP_VDST32_89680f:
    assert_length(vsrc, 2)
    context.add_inst(instruction, vdst, to_opr(vsrc), to_rownewbcast_mod(row_newbcast), to_rowmask_mod(row_mask), to_bankmask_mod(bank_mask), to_boundctrl_mod(bound_ctrl))
    return vdst

def VOP1_sdwa(instruction: str)-> Tuple[FunctionType | None, str]:
    match instruction:
        case "v_nop_sdwa": # don't encode v_nop with vop1_sdwa
            return None, instruction
        case "v_cvt_f16_i16_sdwa" | "v_cvt_f16_u16_sdwa":
            return VOP1_sdwa_vdst32_89680f_src32_d95796, instruction
        case "v_cvt_pk_f32_bf8_sdwa" | "v_cvt_pk_f32_fp8_sdwa":
            return VOP1_sdwa_vdst64_bdb32f_src32_d578c4, instruction
        case "v_cvt_f32_bf8_sdwa" | "v_cvt_f32_fp8_sdwa":
            return VOP1_sdwa_vdst32_89680f_src32_d578c4_clamp_omod_src0sel, instruction
        case "v_cvt_i16_f16_sdwa" | "v_cvt_i32_f32_sdwa" | "v_cvt_norm_i16_f16_sdwa" | "v_cvt_norm_u16_f16_sdwa" | "v_cvt_u16_f16_sdwa" | "v_cvt_u32_f32_sdwa":
            return VOP1_sdwa_vdst32_89680f_src32_d578c4_clamp_dstsel_dstunused_src0sel, instruction
        case "v_sat_pk_u8_i16_sdwa":
            return VOP1_sdwa_vdst32_89680f_src32_d578c4_dstsel_dstunused_src0sel, instruction
        case "v_bfrev_b32_sdwa" | "v_cvt_flr_i32_f32_sdwa" | "v_cvt_rpi_i32_f32_sdwa" | "v_ffbh_i32_sdwa" | "v_ffbh_u32_sdwa" | "v_ffbl_b32_sdwa" | "v_frexp_exp_i16_f16_sdwa" | "v_frexp_exp_i32_f32_sdwa" | "v_mov_b32_sdwa" | "v_not_b32_sdwa" | "v_screen_partition_4se_b32_sdwa":
            return VOP1_sdwa_vdst32_89680f_src32_d578c4_dstsel_dstunused_src0sel, instruction
    # v_log_legacy_f32_sdwa, v_exp_legacy_f32_sdwa
    return VOP1_sdwa_vdst32_89680f_src32_d578c4_clamp_omod_dstsel_dstunused_src0sel, instruction

def VOP1_dpp(instruction: str) -> Tuple[FunctionType | None, str]:
    def prefix(prefix: str | tuple[str, ...]) -> bool:
        return instruction.startswith(prefix)
    def suffix(suffix: str | tuple[str, ...]) -> bool:
        return instruction.endswith(suffix)
    
    if prefix("v_nop_"): # don't encode v_nop with vop1_dpp
        return None, instruction
    if suffix("64_dpp"):
        if prefix(("v_cvt_", "v_frexp_exp")):
            return VOP1_dpp64_vdst64_89680f_vsrc64_fd235e, instruction
        else:
            return VOP1_dpp64_vdst64_bdb32f_vsrc64_fd235e, instruction
    elif prefix("v_cvt_pk_f32_"):
        return VOP1_dpp32_vdst64_bdb32f_vsrc32_6802ce, instruction
    else: # v_log_legacy_f32_dpp, v_exp_legacy_f32_dpp
        return VOP1_dpp32_vdst32_89680f_vsrc32_6802ce, instruction
    
def VOP1(instruction: str) -> Tuple[FunctionType, str]:
    def prefix(prefix: str | tuple[str, ...]) -> bool:
        return instruction.startswith(prefix)
    def suffix(suffix: str | tuple[str, ...]) -> bool:
        return instruction.endswith(suffix)
    def eq(inst: str | tuple[str, ...]) -> bool:
        if isinstance(inst, str):
            return inst == instruction
        for s in inst:
            if s == instruction:
                return True
        return False
    
    if eq(("v_clrexcp", "v_nop")):
        return VOP1_none, instruction
    if eq("v_readfirstlane_b32"):
        return VOP1_sdst32_59204c_vsrc32_6802ce, instruction
    if eq("v_accvgpr_mov_b32"):
        return VOP1_vdst32_78dd0a_vsrc32_1027ca, instruction
    if eq(("v_cvt_f16_i16", "v_cvt_f16_u16")):
        return VOP1_vdst32_89680f_src32_4de5c6, instruction
    if eq(("v_cvt_f32_f64", "v_cvt_i32_f64", "v_cvt_u32_f64", "v_frexp_exp_i32_f64")):
        return VOP1_vdst32_89680f_src64_56ed80, instruction
    if suffix(("_f64", "_b64")):
        return VOP1_vdst64_bdb32f_src64_56ed80, instruction
    if prefix(("v_cvt_f64", "v_cvt_pk_f32")):
        return VOP1_vdst64_bdb32f_src32_e1561c, instruction
    if eq("v_swap_b32"):
        return VOP1_vdst32_89680f_vsrc32_6802ce, instruction
    
    return VOP1_vdst32_89680f_src32_e1561c, instruction

#################################################################################################
#### VOP2 # https://llvm.org/docs/AMDGPU/AMDGPUAsmGFX940.html#vop2
#################################################################################################

# simm32:6f0844: Other:   floating-point_number, integer_number, absolute_expression, here
# simm32:be0c1c: Other:   floating-point_number, integer_number, absolute_expression, here
# vdst:89680f: Size: 1 dword:     v
# vdst:bdb32f: Size: 2 dwords:    v
# vsrc0/1/2:6802ce: Size: 1 dword:v
# vsrc0/1:fd235e: Size: 2 dwords: v
# src0/1:d578c4: Size: 1 dword:   v, s, flat_scratch, xnack_mask, vcc, ttmp, m0, exec, vccz, execz, scc, constant
# src0:e1561c: Size: 1 dword:     v, s, flat_scratch, xnack_mask, vcc, ttmp, m0, exec, vccz, execz, scc, constant, literal
# src0/1:d95796: Size: 1 dword:   v, s, flat_scratch, xnack_mask, vcc, ttmp, m0, exec, vccz, execz, scc, iconst, ival
# src0:4de5c6: Size: 1 dword:     v, s, flat_scratch, xnack_mask, vcc, ttmp, m0, exec, vccz, execz, scc, iconst, ival, literal
# src0:56ed80: Size: 2 dwords:    v, s, flat_scratch, xnack_mask, vcc, ttmp, exec, vccz, execz, scc, constant, literal
# vcc: Size: 2 dwords:    vcc

# ENC_VOP2, VOP2_INST_LITERAL
# vdst:89680f, src0:e1561c, vsrc1:6802ce (30 Instructions) v_add_f16 v_add_f32 ...
# vdst:89680f, src0:e1561c:u32, vsrc1:6802ce (3 Instructions) v_ashrrev_i32 v_lshlrev_b32 v_lshrrev_b32
# vdst:89680f, src0:e1561c:f16x2, vsrc1:6802ce:f16x2 (1 Instructions) v_dot2c_f32_f16
# vdst:89680f, src0:e1561c:i16x2, vsrc1:6802ce:i16x2 (1 Instructions) v_dot2c_i32_i16
# vdst:89680f, src0:e1561c:i8x4, vsrc1:6802ce:i8x4 (1 Instructions) v_dot4c_i32_i8
# vdst:89680f, src0:e1561c:i4x8, vsrc1:6802ce:i4x8 (1 Instructions) v_dot8c_i32_i4
# vdst:89680f, src0:e1561c, vsrc1:6802ce:i16 (1 Instructions) v_ldexp_f16
def VOP2_vdst32_89680f_src32_e1561c_vsrc32_6802ce(instruction: str, context: Function, vdst: VOP_VDST32_89680f, src0: VOP_SRC32_e1561c, vsrc1: VOP_VSRC32_6802ce) -> VOP_VDST32_89680f:
    context.add_inst(instruction, vdst, to_opr(src0), vsrc1)
    return vdst

# vdst:bdb32f, src0:56ed80, vsrc1:fd235e (1 Instructions) v_fmac_f64
def VOP2_vdst64_bdb32f_src64_56ed80_vsrc64_fd235ee(instruction: str, context: Function, vdst: VOP_VDST64_bdb32f, src0: VOP_SRC64_56ed80, vsrc1: VOP_VSRC64_fd235e) -> VOP_VDST64_bdb32f:
    context.add_inst(instruction, to_opr(vdst), to_opr(src0), to_opr(vsrc1))
    return vdst

# vdst:89680f, src0:4de5c6, vsrc1:6802ce (8 Instructions) v_add_u16 v_max_i16 v_max_u16 v_min_i16 v_min_u16 v_mul_lo_u16 v_sub_u16 v_subrev_u16
# vdst:89680f, src0:4de5c6:u16, vsrc1:6802ce (3 Instructions) v_ashrrev_i16 v_lshlrev_b16 v_lshrrev_b16
def VOP2_vdst32_89680f_src32_4de5c6_vsrc32_6802ce(instruction: str, context: Function, vdst: VOP_VDST32_89680f, src0: VOP_SRC32_4de5c6, vsrc1: VOP_VSRC32_6802ce) -> VOP_VDST32_89680f:
    context.add_inst(instruction, vdst, to_opr(src0), vsrc1)
    return vdst

# vdst:89680f, vcc:None, src0:e1561c, vsrc1:6802ce (3 Instructions) v_add_co_u32 v_sub_co_u32 v_subrev_co_u32
def VOP2_vdst32_89680f_vcc_src32_e1561c_vsrc32_6802ce(instruction: str, context: Function, vdst: VOP_VDST32_89680f, vcc: Vcc, src0: VOP_SRC32_e1561c, vsrc1: VOP_VSRC32_6802ce) -> VOP_VDST32_89680f:
    context.add_inst(instruction, vdst, vcc, to_opr(src0), vsrc1)
    return vdst

# vdst:89680f, vcc:None, src0:e1561c, vsrc1:6802ce, vcc:None (3 Instructions) v_addc_co_u32 v_subb_co_u32 v_subbrev_co_u32
def VOP2_vdst32_89680f_vcc_src32_e1561c_vsrc32_6802ce_vcc(instruction: str, context: Function, vdst: VOP_VDST32_89680f, vcc0: Vcc, src0: VOP_SRC32_e1561c, vsrc1: VOP_VSRC32_6802ce, vcc1: Vcc) -> VOP_VDST32_89680f:
    assert vcc0 == vcc1
    context.add_inst(instruction, vdst, vcc0, to_opr(src0), vsrc1, vcc1)
    return vdst

# vdst:89680f, src0:e1561c, vsrc1:6802ce, vcc:None (1 Instructions) v_cndmask_b32
def VOP2_vdst32_89680f_src32_e1561c_vsrc32_6802ce_vcc(instruction: str, context: Function, vdst: VOP_VDST32_89680f, src0: VOP_SRC32_e1561c, vsrc1: VOP_VSRC32_6802ce, vcc: Vcc) -> VOP_VDST32_89680f:
    context.add_inst(instruction, vdst, to_opr(src0), vsrc1, vcc)
    return vdst

# vdst:89680f, src0:e1561c, vsrc1:6802ce, simm32:6f0844 (1 Instructions) v_fmaak_f32
# vdst:89680f, src0:e1561c, vsrc1:6802ce, simm32:be0c1c (1 Instructions) v_madak_f16 be0c1c use same SImm32
def VOP2_vdst32_89680f_src32_e1561c_vsrc32_6802ce_simm32_6f0844(instruction: str, context: Function, vdst: VOP_VDST32_89680f, src0: VOP_SRC32_e1561c, vsrc1: VOP_VSRC32_6802ce, simm32: SImm32 | int) -> VOP_VDST32_89680f:
    context.add_inst(instruction, vdst, to_opr(src0), to_opr(vsrc1), to_simm32(simm32))
    return vdst

# vdst:89680f, src0:e1561c, simm32:6f0844, vsrc2:6802ce (1 Instructions) v_fmamk_f32
# vdst:89680f, src0:e1561c, simm32:be0c1c, vsrc2:6802ce (1 Instructions) v_madmk_f16 be0c1c use same SImm32
def VOP2_vdst32_89680f_src32_e1561c_simm32_6f0844_vsrc32_6802ce(instruction: str, context: Function, vdst: VOP_VDST32_89680f, src0: VOP_SRC32_e1561c, simm32: SImm32 | int, vsrc1: VOP_VSRC32_6802ce) -> VOP_VDST32_89680f:
    context.add_inst(instruction, vdst, to_opr(src0), to_simm32(simm32), vsrc1)
    return vdst

# ENC_VOP2 and VOP2_INST_LITERAL
def ENC_VOP2_INST_LITERAL(instruction: str) -> Tuple[FunctionType, str]:
    match instruction:
        case "v_fmac_f64":
            return VOP2_vdst64_bdb32f_src64_56ed80_vsrc64_fd235ee, instruction
        case "v_cndmask_b32":
            return VOP2_vdst32_89680f_src32_e1561c_vsrc32_6802ce_vcc, instruction
        case "v_add_co_u32" | "v_sub_co_u32" | "v_subrev_co_u32":
            return VOP2_vdst32_89680f_vcc_src32_e1561c_vsrc32_6802ce, instruction
        case "v_addc_co_u32" | "v_subb_co_u32" | "v_subbrev_co_u32":
            return VOP2_vdst32_89680f_vcc_src32_e1561c_vsrc32_6802ce_vcc, instruction
        case "v_fmaak_f32" | "v_madak_f16":
            return VOP2_vdst32_89680f_src32_e1561c_vsrc32_6802ce_simm32_6f0844, instruction
        case "v_fmamk_f32" | "v_madmk_f16":
            return VOP2_vdst32_89680f_src32_e1561c_simm32_6f0844_vsrc32_6802ce, instruction
        case "v_add_u16" | "v_max_i16" | "v_max_u16" | "v_min_i16" | "v_min_u16" 'v_mul_lo_u16' "v_sub_u16" | "v_subrev_u16" | "v_ashrrev_i16" | "v_lshlrev_b16" | "v_lshrrev_b16":
            return VOP2_vdst32_89680f_src32_4de5c6_vsrc32_6802ce, instruction
        
    return VOP2_vdst32_89680f_src32_e1561c_vsrc32_6802ce, instruction

# DPP32 VOP2_VOP_DPP
def impl_dpp32_VOP2_vdst32_89680f_vcc_vsrc32_6802ce_vsrc32_6802ce_vcc(instruction: str, context: Function,
                                                                vdst: VOP_VDST32_89680f, vcc0: Vcc | None, vsrc0: VOP_VSRC32_6802ce, vsrc1: VOP_VSRC32_6802ce, vcc1: Vcc | None,
                                                                # dpp32_ctrl:
                                                                quad_perm: QuadPerm | None = None,
                                                                row_mirror: int | None = None,
                                                                row_half_mirror: int | None = None,
                                                                row_bcast: int | None = None,
                                                                wave_shl: int | None = None,
                                                                wave_rol: int | None = None,
                                                                wave_shr: int | None = None,
                                                                wave_ror: int | None = None,
                                                                row_shl: int | None = None,
                                                                row_shr: int | None = None,
                                                                row_ror: int | None = None,
                                                                row_newbcast: int | None = None,

                                                                row_mask: int | None = None,
                                                                bank_mask: int | None = None,
                                                                bound_ctrl: int | None = None) -> VOP_VDST32_89680f:
    context.add_inst(instruction, vdst, vcc0, vsrc0, vsrc1, vcc1,
                     to_quadperm_mod(quad_perm), to_rowmirror_mod(row_mirror), to_rowhalfmirror_mod(row_half_mirror), to_rowbcast_mod(row_bcast),
                     to_waveshl_mod(wave_shl), to_waverol_mod(wave_rol), to_waveshr_mod(wave_shr), to_waveror_mod(wave_ror),
                     to_rowshl_mod(row_shl), to_rowshr_mod(row_shr), to_rowror_mod(row_ror), to_rownewbcast_mod(row_newbcast),
                     to_rowmask_mod(row_mask), to_bankmask_mod(bank_mask), to_boundctrl_mod(bound_ctrl))
    return vdst

# vdst:89680f, vsrc0:6802ce, vsrc1:6802ce dpp32_ctrl, row_mask, bank_mask, bound_ctrl (37 Instructions) v_add_f16_dpp v_add_f32_dpp v_add_u16_dpp ..
# vdst:89680f, vsrc0:6802ce:u16, vsrc1:6802ce dpp32_ctrl, row_mask, bank_mask, bound_ctrl (3 Instructions) v_ashrrev_i16_dpp v_lshlrev_b16_dpp v_lshrrev_b16_dpp
# vdst:89680f, vsrc0:6802ce:u32, vsrc1:6802ce dpp32_ctrl, row_mask, bank_mask, bound_ctrl (3 Instructions) v_ashrrev_i32_dpp v_lshlrev_b32_dpp v_lshrrev_b32_dpp
# vdst:89680f, vsrc0:6802ce:m, vsrc1:6802ce:m dpp32_ctrl, row_mask, bank_mask, bound_ctrl (1 Instructions) v_dot2c_f32_f16_dpp
# vdst:89680f, vsrc0:6802ce:i16x2, vsrc1:6802ce:i16x2 dpp32_ctrl, row_mask, bank_mask, bound_ctrl (1 Instructions) v_dot2c_i32_i16_dpp
# vdst:89680f, vsrc0:6802ce:i8x4, vsrc1:6802ce:i8x4 dpp32_ctrl, row_mask, bank_mask, bound_ctrl (1 Instructions) v_dot4c_i32_i8_dpp
# vdst:89680f, vsrc0:6802ce:i4x8, vsrc1:6802ce:i4x8 dpp32_ctrl, row_mask, bank_mask, bound_ctrl (1 Instructions) v_dot8c_i32_i4_dpp
# vdst:89680f, vsrc0:6802ce, vsrc1:6802ce:i16 dpp32_ctrl, row_mask, bank_mask, bound_ctrl (1 Instructions) v_ldexp_f16_dpp
def VOP2_dpp32_vdst32_89680f_vsrc32_6802ce_vsrc32_6802ce(instruction: str, context: Function,
                                                   vdst: VOP_VDST32_89680f, vsrc0: VOP_VSRC32_6802ce, vsrc1: VOP_VSRC32_6802ce,
                                                   # dpp32_ctrl:
                                                   quad_perm: QuadPerm | None = None,
                                                   row_mirror: int | None = None,
                                                   row_half_mirror: int | None = None,
                                                   row_bcast: int | None = None,
                                                   wave_shl: int | None = None,
                                                   wave_rol: int | None = None,
                                                   wave_shr: int | None = None,
                                                   wave_ror: int | None = None,
                                                   row_shl: int | None = None,
                                                   row_shr: int | None = None,
                                                   row_ror: int | None = None,
                                                   row_newbcast: int | None = None,

                                                   row_mask: int | None = None,
                                                   bank_mask: int | None = None,
                                                   bound_ctrl: int | None = None) -> VOP_VDST32_89680f:
    return impl_dpp32_VOP2_vdst32_89680f_vcc_vsrc32_6802ce_vsrc32_6802ce_vcc(instruction=instruction,context=context,vdst=vdst, vcc0=None, vsrc0=vsrc0, vsrc1=vsrc1, vcc1=None,
                                                                       quad_perm=quad_perm,row_mirror=row_mirror,row_half_mirror=row_half_mirror,row_bcast=row_bcast,wave_shl=wave_shl,wave_rol=wave_rol,wave_shr=wave_shr,wave_ror=wave_ror,row_shl=row_shl,row_shr=row_shr,row_ror=row_ror,row_newbcast=row_newbcast,
                                                                       row_mask=row_mask, bank_mask=bank_mask, bound_ctrl=bound_ctrl)

# vdst:89680f, vsrc0:6802ce, vsrc1:6802ce, vcc:None dpp32_ctrl, row_mask, bank_mask, bound_ctrl (1 Instructions) v_cndmask_b32_dpp
def VOP2_dpp32_vdst32_89680f_vsrc32_6802ce_vsrc32_6802ce_vcc(instruction: str, context: Function,
                                                       vdst: VOP_VDST32_89680f, vsrc0: VOP_VSRC32_6802ce, vsrc1: VOP_VSRC32_6802ce, vcc: Vcc,
                                                       # dpp32_ctrl:
                                                       quad_perm: QuadPerm | None = None,
                                                       row_mirror: int | None = None,
                                                       row_half_mirror: int | None = None,
                                                       row_bcast: int | None = None,
                                                       wave_shl: int | None = None,
                                                       wave_rol: int | None = None,
                                                       wave_shr: int | None = None,
                                                       wave_ror: int | None = None,
                                                       row_shl: int | None = None,
                                                       row_shr: int | None = None,
                                                       row_ror: int | None = None,
                                                       row_newbcast: int | None = None,   
                                                       row_mask: int | None = None,
                                                       bank_mask: int | None = None,
                                                       bound_ctrl: int | None = None) -> VOP_VDST32_89680f:
    return impl_dpp32_VOP2_vdst32_89680f_vcc_vsrc32_6802ce_vsrc32_6802ce_vcc(instruction=instruction,context=context,vdst=vdst, vcc0=None, vsrc0=vsrc0, vsrc1=vsrc1, vcc1=vcc,
                                                                       quad_perm=quad_perm,row_mirror=row_mirror,row_half_mirror=row_half_mirror,row_bcast=row_bcast,wave_shl=wave_shl,wave_rol=wave_rol,wave_shr=wave_shr,wave_ror=wave_ror,row_shl=row_shl,row_shr=row_shr,row_ror=row_ror,row_newbcast=row_newbcast,
                                                                       row_mask=row_mask, bank_mask=bank_mask, bound_ctrl=bound_ctrl)

# vdst:89680f, vcc:None, vsrc0:6802ce, vsrc1:6802ce dpp32_ctrl, row_mask, bank_mask, bound_ctrl (3 Instructions) v_add_co_u32_dpp v_sub_co_u32_dpp v_subrev_co_u32_dpp
def VOP2_dpp32_vdst32_89680f_vcc_vsrc32_6802ce_vsrc32_6802ce(instruction: str, context: Function,
                                                       vdst: VOP_VDST32_89680f, vcc: Vcc, vsrc0: VOP_VSRC32_6802ce, vsrc1: VOP_VSRC32_6802ce,
                                                       # dpp32_ctrl:
                                                       quad_perm: QuadPerm | None = None,
                                                       row_mirror: int | None = None,
                                                       row_half_mirror: int | None = None,
                                                       row_bcast: int | None = None,
                                                       wave_shl: int | None = None,
                                                       wave_rol: int | None = None,
                                                       wave_shr: int | None = None,
                                                       wave_ror: int | None = None,
                                                       row_shl: int | None = None,
                                                       row_shr: int | None = None,
                                                       row_ror: int | None = None,
                                                       row_newbcast: int | None = None,   
                                                       row_mask: int | None = None,
                                                       bank_mask: int | None = None,
                                                       bound_ctrl: int | None = None) -> VOP_VDST32_89680f:
    return impl_dpp32_VOP2_vdst32_89680f_vcc_vsrc32_6802ce_vsrc32_6802ce_vcc(instruction=instruction,context=context,vdst=vdst, vcc0=vcc, vsrc0=vsrc0, vsrc1=vsrc1, vcc1=None,
                                                                       quad_perm=quad_perm,row_mirror=row_mirror,row_half_mirror=row_half_mirror,row_bcast=row_bcast,wave_shl=wave_shl,wave_rol=wave_rol,wave_shr=wave_shr,wave_ror=wave_ror,row_shl=row_shl,row_shr=row_shr,row_ror=row_ror,row_newbcast=row_newbcast,
                                                                       row_mask=row_mask, bank_mask=bank_mask, bound_ctrl=bound_ctrl)

# vdst:89680f, vcc:None, vsrc0:6802ce, vsrc1:6802ce, vcc:None dpp32_ctrl, row_mask, bank_mask, bound_ctrl (3 Instructions) v_addc_co_u32_dpp v_subb_co_u32_dpp v_subbrev_co_u32_dpp
def VOP2_dpp32_vdst32_89680f_vcc_vsrc32_6802ce_vsrc32_6802ce_vcc(instruction: str, context: Function,
                                                           vdst: VOP_VDST32_89680f, vcc0: Vcc, vsrc0: VOP_VSRC32_6802ce, vsrc1: VOP_VSRC32_6802ce, vcc1: Vcc,
                                                           # dpp32_ctrl:
                                                           quad_perm: QuadPerm | None = None,
                                                           row_mirror: int | None = None,
                                                           row_half_mirror: int | None = None,
                                                           row_bcast: int | None = None,
                                                           wave_shl: int | None = None,
                                                           wave_rol: int | None = None,
                                                           wave_shr: int | None = None,
                                                           wave_ror: int | None = None,
                                                           row_shl: int | None = None,
                                                           row_shr: int | None = None,
                                                           row_ror: int | None = None,
                                                           row_newbcast: int | None = None,   
                                                           row_mask: int | None = None,
                                                           bank_mask: int | None = None,
                                                           bound_ctrl: int | None = None) -> VOP_VDST32_89680f:
    return impl_dpp32_VOP2_vdst32_89680f_vcc_vsrc32_6802ce_vsrc32_6802ce_vcc(instruction=instruction,context=context,vdst=vdst, vcc0=vcc0, vsrc0=vsrc0, vsrc1=vsrc1, vcc1=vcc1,
                                                                       quad_perm=quad_perm,row_mirror=row_mirror,row_half_mirror=row_half_mirror,row_bcast=row_bcast,wave_shl=wave_shl,wave_rol=wave_rol,wave_shr=wave_shr,wave_ror=wave_ror,row_shl=row_shl,row_shr=row_shr,row_ror=row_ror,row_newbcast=row_newbcast,
                                                                       row_mask=row_mask, bank_mask=bank_mask, bound_ctrl=bound_ctrl)

# DPP64 VOP2_VOP_DPP
# vdst:bdb32f, vsrc0:fd235e, vsrc1:fd235e dpp64_ctrl, row_mask, bank_mask, bound_ctrl (1 Instructions) v_fmac_f64_dpp
def VOP2_dpp64_vdst64_bdb32f_vsrc64_fd235e_vsrc64_fd235e(instruction: str, context: Function, vdst: VOP_VDST64_bdb32f, vsrc0: VOP_VSRC64_fd235e, vsrc1: VOP_VSRC64_fd235e, row_newbcast: int, row_mask: int | None = None, bank_mask: int | None = None, bound_ctrl: int | None = None) -> VOP_VDST64_bdb32f:
    assert_length(vdst, 2)
    assert_length(vsrc0, 2)
    assert_length(vsrc1, 2)
    context.add_inst(instruction, to_opr(vdst), to_opr(vsrc0), to_opr(vsrc1), to_rownewbcast_mod(row_newbcast), to_rowmask_mod(row_mask), to_bankmask_mod(bank_mask), to_boundctrl_mod(bound_ctrl))
    return vdst

def VOP2_VOP_DPP(instruction: str) -> Tuple[FunctionType, str]:
    match instruction:
        case "v_fmac_f64_dpp":
            return VOP2_dpp64_vdst64_bdb32f_vsrc64_fd235e_vsrc64_fd235e, instruction
        case "v_cndmask_b32_dpp":
            return VOP2_dpp32_vdst32_89680f_vsrc32_6802ce_vsrc32_6802ce_vcc, instruction
        case "v_add_co_u32_dpp" | "v_sub_co_u32_dpp" | "v_subrev_co_u32_dpp":
            return VOP2_dpp32_vdst32_89680f_vcc_vsrc32_6802ce_vsrc32_6802ce, instruction
        case "v_addc_co_u32_dpp" | "v_subb_co_u32_dpp" | "v_subbrev_co_u32_dpp":
            return VOP2_dpp32_vdst32_89680f_vcc_vsrc32_6802ce_vsrc32_6802ce_vcc, instruction
        
    return VOP2_dpp32_vdst32_89680f_vsrc32_6802ce_vsrc32_6802ce, instruction

# SDWA VOP2_VOP_SDWA
def impl_VOP2_sdwa_vdst32_89680f_vcc_src32_src32_vcc(instruction: str, context: Function,
                                            vdst: VOP_VDST32_89680f, vcc0: Vcc | None, src0: VOP_SRC32_d95796 | VOP_SRC32_d578c4, src1: VOP_SRC32_d95796 | VOP_SRC32_d578c4, vcc1: Vcc | None,
                                            clamp: int | None,
                                            mul: int | None, # omod
                                            div: int | None, # omod
                                            dst_sel: Select | None,
                                            dst_unused: DstUnused | None,
                                            src0_sel: Select | None,
                                            src1_sel: Select | None) -> VOP_VDST32_89680f:
    assert not (mul and div), "only one omod 'mul' OR 'div' can be specified"
    context.add_inst(instruction, vdst, vcc0, to_opr(src0), to_opr(src1), vcc1,
                     to_clamp_mod(clamp), to_mul_mod(mul), to_div_mod(div), to_dstsel_mod(dst_sel), to_dstunused_mod(dst_unused), to_src0sel_mod(src0_sel), to_src1sel_mod(src1_sel))
    return vdst

# vdst:89680f, src0:d95796, src1:d95796 clamp, dst_sel, dst_unused, src0_sel, src1_sel (3 Instructions) v_add_u16_sdwa v_sub_u16_sdwa v_subrev_u16_sdwa
def VOP2_vdst32_89680f_src32_d95796_src32_d95796_clamp_destsel_dstunused_src0sel_src1sel(instruction: str, context: Function, vdst: VOP_VDST32_89680f, src0: VOP_SRC32_d95796, src1: VOP_SRC32_d95796,
                                                                                        clamp: int | None = None,
                                                                                        dst_sel: Select | None = None,
                                                                                        dst_unused: DstUnused | None = None,
                                                                                        src0_sel: Select | None = None,
                                                                                        src1_sel: Select | None = None) -> VOP_VDST32_89680f:
    return impl_VOP2_sdwa_vdst32_89680f_vcc_src32_src32_vcc(instruction=instruction, context=context, vdst=vdst, vcc0=None, src0=src0, src1=src1, vcc1=None,
                                                             clamp=clamp, mul=None, div=None, dst_sel=dst_sel, dst_unused=dst_unused, src0_sel=src0_sel, src1_sel=src1_sel)

# vdst:89680f, src0:d95796:m, src1:d95796 dst_sel, dst_unused, src0_sel, src1_sel (3 Instructions) v_ashrrev_i16_sdwa v_lshlrev_b16_sdwa v_lshrrev_b16_sdwa
# vdst:89680f, src0:d95796, src1:d95796 dst_sel, dst_unused, src0_sel, src1_sel (5 Instructions) v_max_i16_sdwa v_max_u16_sdwa v_min_i16_sdwa v_min_u16_sdwa v_mul_lo_u16_sdwa
def VOP2_vdst32_89680f_src32_d95796_src32_d95796_destsel_dstunused_src0sel_src1sel(instruction: str, context: Function, vdst: VOP_VDST32_89680f, src0: VOP_SRC32_d95796, src1: VOP_SRC32_d95796,
                                                                                    dst_sel: Select | None = None,
                                                                                    dst_unused: DstUnused | None = None,
                                                                                    src0_sel: Select | None = None,
                                                                                    src1_sel: Select | None = None) -> VOP_VDST32_89680f:
    return impl_VOP2_sdwa_vdst32_89680f_vcc_src32_src32_vcc(instruction=instruction, context=context, vdst=vdst, vcc0=None, src0=src0, src1=src1, vcc1=None,
                                                             clamp=None, mul=None, div=None, dst_sel=dst_sel, dst_unused=dst_unused, src0_sel=src0_sel, src1_sel=src1_sel)

# vdst:89680f, src0:d578c4, src1:d578c4 clamp, omod, dst_sel, dst_unused, src0_sel, src1_sel (12 Instructions) v_add_f16_sdwa v_add_f32_sdwa v_max_f16_sdwa ..
# vdst:89680f, src0:d578c4, src1:d578c4:m clamp, omod, dst_sel, dst_unused, src0_sel, src1_sel (1 Instructions) v_ldexp_f16_sdwa
def VOP2_sdwa_vdst32_89680f_src32_d578c4_src32_d578c4_clamp_omod_dstsel_dstunused_src0sel_src1sel(instruction: str, context: Function, vdst: VOP_VDST32_89680f, src0: VOP_SRC32_d578c4, src1: VOP_SRC32_d578c4,
                                                                                                    clamp: int | None = None, vcc=None,
                                                                                                    mul: int | None = None, # omod
                                                                                                    div: int | None = None, # omod
                                                                                                    dst_sel: Select | None = None,
                                                                                                    dst_unused: DstUnused | None = None,
                                                                                                    src0_sel: Select | None = None,
                                                                                                    src1_sel: Select | None = None) -> VOP_VDST32_89680f:
    return impl_VOP2_sdwa_vdst32_89680f_vcc_src32_src32_vcc(instruction=instruction, context=context, vdst=vdst, vcc0=None, src0=src0, src1=src1, vcc1=None,
                                               clamp=clamp, mul=mul, div=div, dst_sel=dst_sel, dst_unused=dst_unused, src0_sel=src0_sel, src1_sel=src1_sel)

# vdst:89680f, src0:d578c4, src1:d578c4 clamp, dst_sel, dst_unused, src0_sel, src1_sel (5 Instructions) v_add_u32_sdwa v_mul_i32_i24_sdwa v_mul_u32_u24_sdwa v_sub_u32_sdwa v_subrev_u32_sdwa
def VOP2_sdwa_vdst32_89680f_src32_d578c4_src32_d578c4_clamp_dstsel_dstunused_src0sel_src1sel(instruction: str, context: Function, vdst: VOP_VDST32_89680f, src0: VOP_SRC32_d578c4, src1: VOP_SRC32_d578c4,
                                                                                            clamp: int | None = None,
                                                                                            dst_sel: Select | None = None,
                                                                                            dst_unused: DstUnused | None = None,
                                                                                            src0_sel: Select | None = None,
                                                                                            src1_sel: Select | None = None) -> VOP_VDST32_89680f:
    return impl_VOP2_sdwa_vdst32_89680f_vcc_src32_src32_vcc(instruction=instruction, context=context, vdst=vdst, vcc0=None, src0=src0, src1=src1, vcc1=None,
                                                        clamp=clamp, mul=None, div=None, dst_sel=dst_sel, dst_unused=dst_unused, src0_sel=src0_sel, src1_sel=src1_sel)

# vdst:89680f, src0:d578c4, src1:d578c4 dst_sel, dst_unused, src0_sel, src1_sel (10 Instructions) v_and_b32_sdwa v_max_i32_sdwa v_max_u32_sdwa v_min_i32_sdwa v_min_u32_sdwa v_mul_hi_i32_i24_sdwa v_mul_hi_u32_u24_sdwa v_or_b32_sdwa v_xnor_b32_sdwa v_xor_b32_sdwa
# vdst:89680f, src0:d578c4:m, src1:d578c4 dst_sel, dst_unused, src0_sel, src1_sel (3 Instructions) v_ashrrev_i32_sdwa v_lshlrev_b32_sdwa v_lshrrev_b32_sdwa
def VOP2_sdwa_vdst32_89680f_src32_d578c4_src32_d578c4_dstsel_dstunused_src0sel_src1sel(instruction: str, context: Function, vdst: VOP_VDST32_89680f, src0: VOP_SRC32_d578c4, src1: VOP_SRC32_d578c4,
                                                                                        dst_sel: Select | None = None,
                                                                                        dst_unused: DstUnused | None = None,
                                                                                        src0_sel: Select | None = None,
                                                                                        src1_sel: Select | None = None) -> VOP_VDST32_89680f:
    return impl_VOP2_sdwa_vdst32_89680f_vcc_src32_src32_vcc(instruction=instruction, context=context, vdst=vdst, vcc0=None, src0=src0, src1=src1, vcc1=None,
                                                        clamp=None, mul=None, div=None, dst_sel=dst_sel, dst_unused=dst_unused, src0_sel=src0_sel, src1_sel=src1_sel)

# vdst:89680f, src0:d578c4, src1:d578c4, vcc:None dst_sel, dst_unused, src0_sel, src1_sel (1 Instructions) v_cndmask_b32_sdwa
def VOP2_sdwa_vdst32_89680f_src32_d578c4_src32_d578c4_dstsel_dstunused_src0sel_src1sel_vcc(instruction: str, context: Function, vdst: VOP_VDST32_89680f, src0: VOP_SRC32_d578c4, src1: VOP_SRC32_d578c4, vcc: Vcc,
                                                                                            dst_sel: Select | None = None,
                                                                                            dst_unused: DstUnused | None = None,
                                                                                            src0_sel: Select | None = None,
                                                                                            src1_sel: Select | None = None) -> VOP_VDST32_89680f:
    return impl_VOP2_sdwa_vdst32_89680f_vcc_src32_src32_vcc(instruction=instruction, context=context, vdst=vdst, vcc0=None, src0=src0, src1=src1, vcc1=vcc,
                                                        clamp=None, mul=None, div=None, dst_sel=dst_sel, dst_unused=dst_unused, src0_sel=src0_sel, src1_sel=src1_sel)

def VOP2_VOP_SDWA(instruction: str) -> Tuple[FunctionType, str]:
    def suffix(suffix: str | tuple[str, ...]) -> bool:
        return instruction.endswith(suffix)
    
    match instruction:
        case "v_cndmask_b32_sdwa":
            return VOP2_sdwa_vdst32_89680f_src32_d578c4_src32_d578c4_dstsel_dstunused_src0sel_src1sel_vcc, instruction
        case "v_add_u16_sdwa" | "v_sub_u16_sdwa" | "v_subrev_u16_sdwa":
            return VOP2_vdst32_89680f_src32_d95796_src32_d95796_clamp_destsel_dstunused_src0sel_src1sel, instruction
        case "v_add_u32_sdwa" | "v_mul_i32_i24_sdwa" | "v_mul_u32_u24_sdwa" | "v_sub_u32_sdwa" | "v_subrev_u32_sdwa":
            return VOP2_sdwa_vdst32_89680f_src32_d578c4_src32_d578c4_clamp_dstsel_dstunused_src0sel_src1sel, instruction
    
    if suffix(("i16_sdwa", "u16_sdwa")):
        return VOP2_vdst32_89680f_src32_d95796_src32_d95796_destsel_dstunused_src0sel_src1sel, instruction
    if suffix(("f16_sdwa", "f32_sdwa")):
        return VOP2_sdwa_vdst32_89680f_src32_d578c4_src32_d578c4_clamp_omod_dstsel_dstunused_src0sel_src1sel, instruction

    return VOP2_sdwa_vdst32_89680f_src32_d578c4_src32_d578c4_dstsel_dstunused_src0sel_src1sel, instruction

# VOP2_VOP_SDWA_SDST_ENC:
# vdst:89680f, vcc:None, src0:d578c4, src1:d578c4 clamp, dst_sel, dst_unused, src0_sel, src1_sel (3 Instructions) v_add_co_u32_sdwa v_sub_co_u32_sdwa v_subrev_co_u32_sdwa
def VOP2_sdwa_vdst32_89680f_vcc_src32_d578c4_src32_d578c4_clamp_dstsel_dstunused_src0sel_src1sel(instruction: str, context: Function, vdst: VOP_VDST32_89680f, vcc: Vcc, src0: VOP_SRC32_d578c4, src1: VOP_SRC32_d578c4,
                                                                                                    clamp: int | None = None,
                                                                                                    dst_sel: Select | None = None,
                                                                                                    dst_unused: DstUnused | None = None,
                                                                                                    src0_sel: Select | None = None,
                                                                                                    src1_sel: Select | None = None) -> VOP_VDST32_89680f:
    return impl_VOP2_sdwa_vdst32_89680f_vcc_src32_src32_vcc(instruction=instruction, context=context, vdst=vdst, vcc0=vcc, src0=src0, src1=src1, vcc1=None,
                                                        clamp=clamp, mul=None, div=None, dst_sel=dst_sel, dst_unused=dst_unused, src0_sel=src0_sel, src1_sel=src1_sel)

# vdst:89680f, vcc:None, src0:d578c4, src1:d578c4, vcc:None clamp, dst_sel, dst_unused, src0_sel, src1_sel (3 Instructions) v_addc_co_u32_sdwa v_subb_co_u32_sdwa v_subbrev_co_u32_sdwa
def VOP2_sdwa_vdst32_89680f_vcc_src32_d578c4_src32_d578c4_clamp_dstsel_dstunused_src0sel_src1sel_vcc(instruction: str, context: Function, vdst: VOP_VDST32_89680f, vcc0: Vcc, src0: VOP_SRC32_d578c4, src1: VOP_SRC32_d578c4, vcc1: Vcc,
                                                                                                    clamp: int | None = None,
                                                                                                    dst_sel: Select | None = None,
                                                                                                    dst_unused: DstUnused | None = None,
                                                                                                    src0_sel: Select | None = None,
                                                                                                    src1_sel: Select | None = None) -> VOP_VDST32_89680f:
    return impl_VOP2_sdwa_vdst32_89680f_vcc_src32_src32_vcc(instruction=instruction, context=context, vdst=vdst, vcc0=vcc0, src0=src0, src1=src1, vcc1=vcc1,
                                                        clamp=clamp, mul=None, div=None, dst_sel=dst_sel, dst_unused=dst_unused, src0_sel=src0_sel, src1_sel=src1_sel)

def VOP2_VOP_SDWA_SDST_ENC(instruction: str) -> Tuple[FunctionType, str]:
    match instruction:
        case "v_add_co_u32_sdwa" | "v_sub_co_u32_sdwa" | "v_subrev_co_u32_sdwa":
            return VOP2_sdwa_vdst32_89680f_vcc_src32_d578c4_src32_d578c4_clamp_dstsel_dstunused_src0sel_src1sel, instruction
        case "v_addc_co_u32_sdwa" | "v_subb_co_u32_sdwa" | "v_subbrev_co_u32_sdwa":
            return VOP2_sdwa_vdst32_89680f_vcc_src32_d578c4_src32_d578c4_clamp_dstsel_dstunused_src0sel_src1sel_vcc, instruction
    raise ValueError(f"Unsupported instruction {instruction} for VOP2_VOP_SDWA_SDST_ENC encoding")

#################################################################################################
#### VOP3 https://llvm.org/docs/AMDGPU/AMDGPUAsmGFX940.html#vop3
#################################################################################################

# https://github.com/llvm/llvm-project/blob/main/llvm/test/MC/AMDGPU/gfx9_asm_vop3.s

# https://llvm.org/docs/AMDGPU/gfx940_sdst_59204c.html#amdgpu-synid-gfx940-sdst-59204c
# Size: 1 dword: s, flat_scratch, xnack_mask, ttmp
type VOP3_SDST32_59204c = SReg | FlatScratchHi | FlatScratchLo | XNackMaskHi | XNackMaskLo | TtmpReg

# https://llvm.org/docs/AMDGPU/gfx940_sdst_718cc4.html#amdgpu-synid-gfx940-sdst-718cc4
# Size: 2 dwords: s, flat_scratch, xnack_mask, vcc, ttmp
type VOP3_SDST64_718cc4 = Sequence[SReg] | FlatScratch | XNackMask | Vcc | Sequence[TtmpReg]
# https://llvm.org/docs/AMDGPU/gfx940_sdst_a319e6 .html#amdgpu-synid-gfx940-sdst-a319e6 
# sdst: Size: 2 dwords: s, flat_scratch, xnack_mask, vcc, ttmp, exec
type VOP3_SDST64_a319e6 = Sequence[SReg] | FlatScratch | XNackMask | Vcc | Sequence[TtmpReg] | Exec

# ssrc https://llvm.org/docs/AMDGPU/gfx940_ssrc_57838b.html#amdgpu-synid-gfx940-ssrc-57838b
type VOP3_SSRC32_57838b = SReg | FlatScratchHi | FlatScratchLo | XNackMaskHi | XNackMaskLo | VccHi | VccLo | TtmpReg | M0 | IConstLit

# https://llvm.org/docs/AMDGPU/gfx940_vsrc_6802ce.html#amdgpu-synid-gfx940-vsrc-6802ce
type VOP3_VSRC32_6802ce = VReg
# https://llvm.org/docs/AMDGPU/gfx940_src_d95796.html#amdgpu-synid-gfx940-src-d95796
# Size: 1 dword: v, s, flat_scratch, xnack_mask, vcc, ttmp, m0, exec, vccz, execz, scc, iconst, ival
type VOP3_SRC32_d95796 = VReg | SReg | FlatScratchHi | FlatScratchLo | XNackMaskHi | XNackMaskLo | VccHi | VccLo | TtmpReg | M0 | ExecHi | ExecLo | VccZ | ExecZ | Scc | IConstLit | IVal
# https://llvm.org/docs/AMDGPU/gfx940_src_d578c4.html#amdgpu-synid-gfx940-src-d578c4
# Size: 1 dword:  v, s, flat_scratch, xnack_mask, vcc, ttmp, m0, exec, vccz, execz, scc, constant
type VOP3_SRC32_d578c4 = VReg | SReg | FlatScratchHi | FlatScratchLo | XNackMaskHi | XNackMaskLo | VccHi | VccLo | TtmpReg | M0 | ExecHi | ExecLo | Scc | InlineConstValue
# https://llvm.org/docs/AMDGPU/gfx940_src_f73668.html#amdgpu-synid-gfx940-src-f73668
# Size: 2 dwords: v, s, flat_scratch, xnack_mask, vcc, ttmp, exec, vccz, execz, scc, constant
type VOP3_SRC64_f73668 = Sequence[VReg] | Sequence[SReg] | FlatScratch | XNackMask | Vcc | Sequence[TtmpReg] | Exec | VccZ | ExecZ | Scc | InlineConstValue

# v_clrexcp_e64, v_nop_e64
def VOP3_none(instruction: str, context: Function):
    context.add_inst(instruction)

# V_CMP_ sdst64 src32/64 src32/64:
# sdst:718cc4, src0:f73668, src1:d578c4:b32 (1 Instructions) v_cmp_class_f64_e64
# sdst:718cc4, src0:d578c4, src1:d578c4:b32 (2 Instructions) v_cmp_class_f16_e64 v_cmp_class_f32_e64
# sdst:718cc4, src0:d578c4, src1:d578c4 (16 Instructions) v_cmp_eq_i32_e64 .. v_cmp_t_u32_e64
# sdst:718cc4, src0:d578c4, src1:d578c4 clamp (32 Instructions) v_cmp_eq_f16_e64 .. v_cmp_u_f32_e64
# sdst:718cc4, src0:f73668, src1:f73668 (16 Instructions) v_cmp_eq_i64_e64 .. v_cmp_t_u64_e64
# sdst:718cc4, src0:f73668, src1:f73668 clamp (16 Instructions) v_cmp_eq_f64_e64 .. v_cmp_u_f64_e64
# sdst:718cc4, src0:d95796, src1:d95796 (16 Instructions) v_cmp_eq_i16_e64 .. v_cmp_t_u16_e64

# sdst:718cc4, src0:f73668, src1:d578c4:b32 (1 Instructions) v_cmp_class_f64_e64
# sdst: Size: 2 dwords: s, flat_scratch, xnack_mask, vcc, ttmp
# src0: Size: 2 dwords: v, s, flat_scratch, xnack_mask, vcc, ttmp, exec, vccz, execz, scc, constant
# src1: Size: 1 dword: v, s, flat_scratch, xnack_mask, vcc, ttmp, m0, exec, vccz, execz, scc, constant
def VOP3_sdst64_718cc4_src0_f73668_src1_d578c4(instruction: str, context: Function, sdst: VOP3_SDST64_718cc4, src0: VOP3_SRC64_f73668, src1: VOP3_SRC32_d578c4) -> VOP3_SDST64_718cc4:
    assert_length(sdst, 2)
    assert_if_length(src0, 2)
    context.add_inst(instruction, to_opr(sdst), to_opr(src0), to_opr(src1))
    return sdst

# sdst:718cc4, src0:d578c4, src1:d578c4 clamp (32 Instructions) v_cmp_eq_f16_e64 .. v_cmp_u_f32_e64
def VOP3_sdst64_718cc4_src0_d578c4_src1_d578c4_clamp(instruction: str, context: Function, sdst: VOP3_SDST64_718cc4, src0: VOP3_SRC32_d578c4, src1: VOP3_SRC32_d578c4, clamp: int | None = None) -> VOP3_SDST64_718cc4:
    assert_length(sdst, 2)
    context.add_inst(instruction, to_opr(sdst), to_opr(src0), to_opr(src1), to_clamp_mod(clamp))
    return sdst
# dst:718cc4, src0:d578c4, src1:d578c4:b32 (2 Instructions) v_cmp_class_f16_e64, v_cmp_class_f32_e64
# sdst:718cc4, src0:d578c4, src1:d578c4 (16 Instructions) v_cmp_eq_i32_e64 .. v_cmp_t_u32_e64
# sdst: Size: 2 dwords: s, flat_scratch, xnack_mask, vcc, ttmp
# src0/1: Size: 1 dword: v, s, flat_scratch, xnack_mask, vcc, ttmp, m0, exec, vccz, execz, scc, constant
def VOP3_sdst64_718cc4_src0_d578c4_src1_d578c4(instruction: str, context: Function, sdst: VOP3_SDST64_718cc4, src0: VOP3_SRC32_d578c4, src1: VOP3_SRC32_d578c4) -> VOP3_SDST64_718cc4:
    return VOP3_sdst64_718cc4_src0_d578c4_src1_d578c4_clamp(instruction=instruction, context=context, sdst=sdst, src0=src0, src1=src1, clamp=None)

# sdst:718cc4, src0:f73668, src1:f73668 clamp (16 Instructions) v_cmp_eq_f64_e64 .. v_cmp_u_f64_e64
# sdst: Size: 2 dwords: s, flat_scratch, xnack_mask, vcc, ttmp
# src0/1: Size: 2 dwords: v, s, flat_scratch, xnack_mask, vcc, ttmp, exec, vccz, execz, scc, constant
def VOP3_sdst64_718cc4_src0_f73668_src1_f73668_clamp(instruction: str, context: Function, sdst: VOP3_SDST64_718cc4, src0: VOP3_SRC64_f73668, src1: VOP3_SRC64_f73668, clamp: int | None = None) -> VOP3_SDST64_718cc4:
    assert_length(sdst, 2)
    context.add_inst(instruction, to_opr(sdst), to_opr(src0), to_opr(src1), to_clamp_mod(clamp))
    return sdst
# sdst:718cc4, src0:f73668, src1:f73668 (16 Instructions) v_cmp_eq_i64_e64 .. v_cmp_t_u64_e64
# sdst: Size: 2 dwords: s, flat_scratch, xnack_mask, vcc, ttmp
# src0/1: Size: 2 dwords: v, s, flat_scratch, xnack_mask, vcc, ttmp, exec, vccz, execz, scc, constant
def VOP3_sdst64_718cc4_src0_f73668_src1_f73668(instruction: str, context: Function, sdst: VOP3_SDST64_718cc4, src0: VOP3_SRC64_f73668, src1: VOP3_SRC64_f73668) -> VOP3_SDST64_718cc4:
    return VOP3_sdst64_718cc4_src0_f73668_src1_f73668_clamp(instruction=instruction, context=context, sdst=sdst, src0=src0, src1=src1, clamp=None)

# sdst:718cc4, src0:d95796, src1:d95796 (16 Instructions) v_cmp_eq_i16_e64 .. v_cmp_t_u16_e64
# sdst: Size: 2 dwords: s, flat_scratch, xnack_mask, vcc, ttmp
# src0/1: Size: 1 dword: v, s, flat_scratch, xnack_mask, vcc, ttmp, m0, exec, vccz, execz, scc, iconst, ival
def VOP3_sdst64_718cc4_src0_d95796_src1_d95796(instruction: str, context: Function, sdst: VOP3_SDST64_718cc4, src0: VOP3_SRC32_d95796, src1: VOP3_SRC32_d95796) -> VOP3_SDST64_718cc4:
    assert_length(sdst, 2)
    context.add_inst(instruction, to_opr(sdst), to_opr(src0), to_opr(src1))
    return sdst

# V_CMPX_ sdst64 src32/64 src32/64:
# sdst:a319e6, src0:d578c4, src1:d578c4 (16 Instructions) v_cmpx_eq_i32_e64 .. v_cmpx_t_u32_e64
# sdst:a319e6, src0:d578c4, src1:d578c4:b32 (2 Instructions) v_cmpx_class_f16_e64, v_cmpx_class_f32_e64
# sdst:a319e6, src0:d578c4, src1:d578c4 clamp (32 Instructions) v_cmpx_eq_f16_e64 .. v_cmpx_u_f32_e64
# sdst:a319e6, src0:f73668, src1:d578c4:b32 (1 Instructions) v_cmpx_class_f64_e64
# sdst:a319e6, src0:f73668, src1:f73668 (16 Instructions) v_cmpx_eq_i64_e64 .. v_cmpx_t_u64_e64
# sdst:a319e6, src0:f73668, src1:f73668 clamp (16 Instructions) v_cmpx_eq_f64_e64 .. v_cmpx_u_f64_e64
# sdst:a319e6, src0:d95796, src1:d95796 (16 Instructions) v_cmpx_eq_i16_e64 .. v_cmpx_t_u16_e64

# sdst:a319e6, src0:d578c4, src1:d578c4 clamp (32 Instructions) v_cmpx_eq_f16_e64 .. v_cmpx_u_f32_e64
# sdst: Size: 2 dwords: s, flat_scratch, xnack_mask, vcc, ttmp, exec
# src0/1: Size: 1 dword: v, s, flat_scratch, xnack_mask, vcc, ttmp, m0, exec, vccz, execz, scc, constant
def VOP3_sdst64_a319e6_src0_d578c4_src1_d578c4_clamp(instruction: str, context: Function, sdst: VOP3_SDST64_a319e6, src0: VOP3_SRC32_d578c4, src1: VOP3_SRC32_d578c4, clamp: int | None = None) -> VOP3_SDST64_a319e6:
    assert_length(sdst, 2)
    context.add_inst(instruction, to_opr(sdst), to_opr(src0), to_opr(src1), to_clamp_mod(clamp))
    return sdst
# sdst:a319e6, src0:d578c4, src1:d578c4 (16 Instructions) v_cmpx_eq_i32_e64 .. v_cmpx_t_u32_e64
# sdst:a319e6, src0:d578c4, src1:d578c4:b32 (2 Instructions) v_cmpx_class_f16_e64, v_cmpx_class_f32_e64
def VOP3_sdst64_a319e6_src0_d578c4_src1_d578c4(instruction: str, context: Function, sdst: VOP3_SDST64_a319e6, src0: VOP3_SRC32_d578c4, src1: VOP3_SRC32_d578c4) -> VOP3_SDST64_a319e6:
    return VOP3_sdst64_a319e6_src0_d578c4_src1_d578c4_clamp(instruction=instruction, context=context, sdst=sdst, src0=src0, src1=src1, clamp=None)

# sdst:a319e6, src0:f73668, src1:d578c4:b32 (1 Instructions) v_cmpx_class_f64_e64
def VOP3_sdst64_a319e6_src0_f73668_src1_d578c4(instruction: str, context: Function, sdst: VOP3_SDST64_a319e6, src0: VOP3_SRC64_f73668, src1: VOP3_SRC32_d578c4) -> VOP3_SDST64_a319e6:
    assert_length(sdst, 2)
    context.add_inst(instruction, to_opr(sdst), to_opr(src0), to_opr(src1))
    return sdst

# sdst:a319e6, src0:f73668, src1:f73668 clamp (16 Instructions) v_cmpx_eq_f64_e64 .. v_cmpx_u_f64_e64
# sdst: Size: 2 dwords: s, flat_scratch, xnack_mask, vcc, ttmp, exec
# src0/1: Size: 2 dwords: v, s, flat_scratch, xnack_mask, vcc, ttmp, exec, vccz, execz, scc, constant
def VOP3_sdst64_a319e6_src0_f73668_src1_f73668_clamp(instruction: str, context: Function, sdst: VOP3_SDST64_a319e6, src0: VOP3_SRC64_f73668, src1: VOP3_SRC64_f73668, clamp: int | None = None) -> VOP3_SDST64_a319e6:
    assert_length(sdst, 2)
    context.add_inst(instruction, to_opr(sdst), to_opr(src0), to_opr(src1), to_clamp_mod(clamp))
    return sdst
# sdst:a319e6, src0:f73668, src1:f73668 (16 Instructions) v_cmpx_eq_i64_e64 .. v_cmpx_t_u64_e64
def VOP3_sdst64_a319e6_src0_f73668_src1_f73668(instruction: str, context: Function, sdst: VOP3_SDST64_a319e6, src0: VOP3_SRC64_f73668, src1: VOP3_SRC64_f73668) -> VOP3_SDST64_a319e6:
    return VOP3_sdst64_a319e6_src0_f73668_src1_f73668_clamp(instruction=instruction, context=context, sdst=sdst, src0=src0, src1=src1, clamp=None)

# sdst:a319e6, src0:d95796, src1:d95796 (16 Instructions) v_cmpx_eq_i16_e64 .. v_cmpx_t_u16_e64
# sdst: Size: 2 dwords: s, flat_scratch, xnack_mask, vcc, ttmp, exec
# src0/1: Size: 1 dword: v, s, flat_scratch, xnack_mask, vcc, ttmp, m0, exec, vccz, execz, scc, iconst, ival
def VOP3_sdst64_a319e6_src0_d95796_src1_d95796(instruction: str, context: Function, sdst: VOP3_SDST64_a319e6, src0: VOP3_SRC32_d95796, src1: VOP3_SRC32_d95796) -> VOP3_SDST64_a319e6:
    assert_length(sdst, 2)
    context.add_inst(instruction, to_opr(sdst), to_opr(src0), to_opr(src1))
    return sdst

# sdst:59204c, vsrc0:6802ce, ssrc1:57838b (1 Instructions) v_readlane_b32
# sdst: Size: 1 dword: s, flat_scratch, xnack_mask, ttmp
# vsrc0: Size: 1 dword: v
# ssrc1: Size: 1 dword: s, flat_scratch, xnack_mask, vcc, ttmp, m0, iconst
def VOP3_sdst_59204c_vsrc0_6802ce_ssrc1_57838b(instruction: str, context: Function, sdst: VOP3_SDST32_59204c, vsrc0: VOP3_VSRC32_6802ce, ssrc1: VOP3_SSRC32_57838b) -> VOP3_SDST32_59204c:
    context.add_inst(instruction, sdst, vsrc0, to_opr(ssrc1))
    return sdst

# VDST SRC:
# vdst:89680f, src:d578c4 (11 Instructions) v_bfrev_b32_e64 .. v_screen_partition_4se_b32_e64
# vdst:89680f, src:d578c4 clamp, omod (38 Instructions) v_ceil_f16_e64 .. v_trunc_f32_e64
# vdst:89680f, src:d578c4:bf8x4 clamp, omod (1 Instructions) v_cvt_f32_bf8_e64
# vdst:89680f, src:d578c4:f8x4 clamp, omod (1 Instructions) v_cvt_f32_fp8_e64
# vdst:89680f, src:d578c4 clamp (6 Instructions) v_cvt_i16_f16_e64 .. v_cvt_u32_f32_e64
# vdst:89680f:u8x4, src:d578c4 (1 Instructions) v_sat_pk_u8_i16_e64

###
# vdst:89680f, src:d578c4 clamp, omod (38 Instructions) v_ceil_f16_e64 .. v_trunc_f32_e64
# vdst:89680f, src:d578c4:bf8x4 clamp, omod (1 Instructions) v_cvt_f32_bf8_e64
# vdst:89680f, src:d578c4:f8x4 clamp, omod (1 Instructions) v_cvt_f32_fp8_e64
# vdst:89680f:u8x4, src:d578c4 (1 Instructions) v_sat_pk_u8_i16_e64
def VOP3_vdst32_89680f_src_d578c4_clamp_omod(instruction: str, context: Function, vdst: VOP_VDST32_89680f, src: VOP3_SRC32_d578c4, clamp: int | None = None, mul: int | None = None, div: int | None = None) -> VOP_VDST32_89680f:
    context.add_inst(instruction, to_opr(vdst), to_opr(src), to_clamp_mod(clamp), to_mul_mod(mul), to_div_mod(div))
    return vdst
# vdst:89680f, src:d578c4 clamp (6 Instructions) v_cvt_i16_f16_e64 .. v_cvt_u32_f32_e64
def VOP3_vdst32_89680f_src_d578c4_clamp(instruction: str, context: Function, vdst: VOP_VDST32_89680f, src: VOP3_SRC32_d578c4, clamp: int | None = None) -> VOP_VDST32_89680f:
    context.add_inst(instruction, to_opr(vdst), to_opr(src), to_clamp_mod(clamp))
    return vdst
# vdst:89680f, src:d578c4 (11 Instructions) v_bfrev_b32_e64 .. v_screen_partition_4se_b32_e64
def VOP3_vdst32_89680f_src_d578c4(instruction: str, context: Function, vdst: VOP_VDST32_89680f, src: VOP3_SRC32_d578c4) -> VOP_VDST32_89680f:
    context.add_inst(instruction, to_opr(vdst), to_opr(src))
    return vdst

# vdst:89680f, src:f73668 (1 Instructions) v_frexp_exp_i32_f64_e64
# vdst: Size: 1 dword: v
# src: Size: 2 dwords: v, s, flat_scratch, xnack_mask, vcc, ttmp, exec, vccz, execz, scc, constant
def VOP3_vdst32_89680f_src_f73668(instruction: str, context: Function, vdst: VOP_VDST32_89680f, src: VOP3_SRC64_f73668) -> VOP_VDST32_89680f:
    assert_if_length(src, 2)
    context.add_inst(instruction, vdst, to_opr(src))
    return vdst
# vdst:89680f, src:f73668 clamp (2 Instructions) v_cvt_i32_f64_e64, v_cvt_u32_f64_e64
# vdst: Size: 1 dword: v
# src: Size: 2 dwords: v, s, flat_scratch, xnack_mask, vcc, ttmp, exec, vccz, execz, scc, constant
def VOP3_vdst32_89680f_src_f73668_clamp(instruction: str, context: Function, vdst: VOP_VDST32_89680f, src: VOP3_SRC64_f73668, clamp: int | None = None) -> VOP_VDST32_89680f:
    assert_if_length(src, 2)
    context.add_inst(instruction, vdst, to_opr(src), to_clamp_mod(clamp))
    return vdst
# vdst:89680f, src:f73668 clamp, omod (1 Instructions) v_cvt_f32_f64_e64
# vdst: Size: 1 dword: v
# src: Size: 2 dwords: v, s, flat_scratch, xnack_mask, vcc, ttmp, exec, vccz, execz, scc, constant
def VOP3_vdst32_89680f_src_f73668_clamp_omod(instruction: str, context: Function, vdst: VOP_VDST32_89680f, src: VOP3_SRC64_f73668, clamp: int | None = None, mul: int | None = None, div: int | None = None) -> VOP_VDST32_89680f:
    assert_if_length(src, 2)
    context.add_inst(instruction, vdst, to_opr(src), to_clamp_mod(clamp), to_mul_mod(mul), to_div_mod(div))
    return vdst

# vdst:bdb32f, src:f73668 (1 Instructions) v_mov_b64_e64
def VOP3_vdst64_bdb32f_src_f73668(instruction: str, context: Function, vdst: VOP_VDST64_bdb32f, src: VOP3_SRC64_f73668) -> VOP_VDST64_bdb32f:
    assert_length(vdst, 2)
    assert_if_length(src, 2)
    context.add_inst(instruction, to_opr(vdst), to_opr(src))
    return vdst

# VDST SRC clamp omod
# vdst:bdb32f, src:f73668 clamp, omod (9 Instructions) v_ceil_f64_e64 .. v_trunc_f64_e64
# vdst: Size: 2 dwords: v
# src: Size: 2 dwords: v, s, flat_scratch, xnack_mask, vcc, ttmp, exec, vccz, execz, scc, constant
def VOP3_vdst64_bdb32f_src_f73668_clamp_omod(instruction: str, context: Function, vdst: VOP_VDST64_bdb32f, src: VOP3_SRC64_f73668, clamp: int | None = None, mul: int | None = None, div: int | None = None) -> VOP_VDST64_bdb32f:
    assert_length(vdst, 2)
    assert_if_length(src, 2)
    context.add_inst(instruction, to_opr(vdst), to_opr(src), to_clamp_mod(clamp), to_mul_mod(mul), to_div_mod(div))
    return vdst

# vdst:bdb32f, src:d578c4 clamp, omod (3 Instructions) v_cvt_f64_f32_e64 v_cvt_f64_i32_e64 v_cvt_f64_u32_e64
def VOP3_vdst64_bdb32f_src_d578c4_clamp_omod(instruction: str, context: Function, vdst: VOP_VDST64_bdb32f, src: VOP3_SRC32_d578c4, clamp: int | None = None, mul: int | None = None, div: int | None = None) -> VOP_VDST64_bdb32f:
    assert_length(vdst, 2)
    context.add_inst(instruction, to_opr(vdst), to_opr(src), to_clamp_mod(clamp), to_mul_mod(mul), to_div_mod(div))
    return vdst

# https://llvm.org/docs/AMDGPUModifierSyntax.html#op-sel
type OpSel = list[int]
"""
Selects the low [15:0] or high [31:16] operand bits for source and destination operands. By default, low bits are used for all operands.

The number of values specified with the op_sel modifier must match the number of instruction operands (both source and destination). The first value controls src0, the second value controls src1 and so on, except that the last value controls destination. The value 0 selects the low bits, while 1 selects the high bits.

Note: op_sel modifier affects 16-bit operands only. For 32-bit operands, the value specified by op_sel must be 0.

Syntax | Description 

op_sel:[{0..1},{0..1}] Select operand bits for instructions with 1 source operand.

op_sel:[{0..1},{0..1},{0..1}] Select operand bits for instructions with 2 source operands.

op_sel:[{0..1},{0..1},{0..1},{0..1}] Select operand bits for instructions with 3 source operands.
"""

class SelectMod(Mod): # https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-op-sel
    def __init__(self, name: str, op_sel: OpSel, check_cnt: int) -> None:
        super().__init__(name)
        self.op_sel: OpSel = op_sel
        self.check_cnt: int = check_cnt
        assert len(op_sel) == check_cnt, f"{op_sel} length {len(op_sel)} != {check_cnt}"
    def eval(self) -> str:
        return f"{self.name}:[{', '.join([str(o) for o in self.op_sel])}]"
    
class OpSelMod(SelectMod):
    def __init__(self, op_sel: list[int], check_cnt: int) -> None:
        super().__init__("op_sel", op_sel, check_cnt)
def to_opsel_mod(op_sel: OpSel | None, check_cnt: int) -> OpSelMod | None:
    if op_sel != None:
        return OpSelMod(op_sel=op_sel, check_cnt=check_cnt)
    return None

# NOTE that VOP3P selects 1 less op compared to VOP3:
"""
op_sel_hi:[{0..1}]

Select operand bits for instructions with 1 source operand.

op_sel_hi:[{0..1},{0..1}]

Select operand bits for instructions with 2 source operands.

op_sel_hi:[{0..1},{0..1},{0..1}]

Select operand bits for instructions with 3 source operands.
"""

class OpSelHiMod(SelectMod): # https://llvm.org/docs/AMDGPUModifierSyntax.html#op-sel-hi
    def __init__(self, op_sel: list[int], check_cnt: int) -> None:
        super().__init__("op_sel_hi", op_sel, check_cnt)
def to_opsel_hi_mod(op_sel: OpSel | None, check_cnt: int) -> OpSelHiMod | None:
    if op_sel != None:
        return OpSelHiMod(op_sel=op_sel, check_cnt=check_cnt)
    return None

class NegLoMod(SelectMod): # https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-neg-lo
    def __init__(self, op_sel: list[int], check_cnt: int) -> None:
        super().__init__("neg_lo", op_sel, check_cnt)
def to_neg_lo_mod(neg_lo: OpSel | None, check_cnt: int) -> NegLoMod | None:
    if neg_lo != None:
        return NegLoMod(op_sel=neg_lo, check_cnt=check_cnt)
    return None

class NegHiMod(SelectMod): # https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-neg-hi
    def __init__(self, op_sel: list[int], check_cnt: int) -> None:
        super().__init__("neg_hi", op_sel, check_cnt)
def to_neg_hi_mod(neg_hi: OpSel | None, check_cnt: int) -> NegHiMod | None:
    if neg_hi != None:
        return NegHiMod(op_sel=neg_hi, check_cnt=check_cnt)
    return None

# VDST SRC0 SCR1
# vdst:89680f, src0:d578c4, src1:d578c4 (17 Instructions) v_and_b32_e64 .. v_xor_b32_e64
# vdst: Size: 1 dword: v
# src0/1: Size: 1 dword: v, s, flat_scratch, xnack_mask, vcc, ttmp, m0, exec, vccz, execz, scc, constant
def VOP3_vdst32_89680f_src0_d578c4_src1_d578c4(instruction: str, context: Function, vdst: VOP_VDST32_89680f, src0: VOP3_SRC32_d578c4, src1: VOP3_SRC32_d578c4) -> VOP_VDST32_89680f:
    context.add_inst(instruction, vdst, to_opr(src0), to_opr(src1))
    return vdst

# vdst:89680f, src0:d95796, src1:d95796 (5 Instructions) v_max_i16_e64 .. v_mul_lo_u16_e64
# vdst: Size: 1 dword: v
# src0/1: Size: 1 dword: v, s, flat_scratch, xnack_mask, vcc, ttmp, m0, exec, vccz, execz, scc, iconst, ival
def VOP3_vdst32_89680f_src0_d95796_src1_d95796(instruction: str, context: Function, vdst: VOP_VDST32_89680f, src0: VOP3_SRC32_d95796, src1: VOP3_SRC32_d95796) -> VOP_VDST32_89680f:
    context.add_inst(instruction, vdst, to_opr(src0), to_opr(src1))
    return vdst
# vdst:89680f, src0:d95796, src1:d95796 clamp (3 Instructions) v_add_u16_e64 v_sub_u16_e64 v_subrev_u16_e64
def VOP3_vdst32_89680f_src0_d95796_src1_d95796_clamp(instruction: str, context: Function, vdst: VOP_VDST32_89680f, src0: VOP3_SRC32_d95796, src1: VOP3_SRC32_d95796, clamp: int | None = None) -> VOP_VDST32_89680f:
    context.add_inst(instruction, vdst, to_opr(src0), to_opr(src1), to_clamp_mod(clamp))
    return vdst

# vdst:bdb32f, src0:d578c4:u32, src1:f73668 (3 Instructions) v_ashrrev_i64 v_lshlrev_b64 v_lshrrev_b64
# vdst: Size: 2 dwords: v
# src0: Size: 1 dword: v, s, flat_scratch, xnack_mask, vcc, ttmp, m0, exec, vccz, execz, scc, constant
# src1: Size: 2 dwords: v, s, flat_scratch, xnack_mask, vcc, ttmp, exec, vccz, execz, scc, constant
def VOP3_vdst64_bdb32f_src0_d578c4_src1_f73668(instruction: str, context: Function, vdst: VOP_VDST64_bdb32f, src0: VOP3_SRC32_d578c4, src1: VOP3_SRC64_f73668) -> VOP_VDST64_bdb32f:
    assert_length(vdst, 2)
    assert_if_length(src1, 2)
    context.add_inst(instruction, to_opr(vdst), to_opr(src0), to_opr(src1))
    return vdst

# vdst:89680f, src0:d578c4, src1:d578c4 clamp (7 Instructions) v_add_i32 .. v_subrev_u32_e64
# vdst:89680f, src0:d578c4:i16x2, src1:d578c4:i16x2 clamp (1 Instructions) v_dot2c_i32_i16_e64
# vdst:89680f, src0:d578c4:i4x8, src1:d578c4:i4x8 clamp (1 Instructions) v_dot8c_i32_i4_e64
# vdst:89680f, src0:d578c4:i8x4, src1:d578c4:i8x4 clamp (1 Instructions) v_dot4c_i32_i8
def VOP3_vdst32_89680f_src0_d578c4_src1_d578c4_clamp(instruction: str, context: Function, vdst: VOP_VDST32_89680f, src0: VOP3_SRC32_d578c4, src1: VOP3_SRC32_d578c4, clamp: int | None = None) -> VOP_VDST32_89680f:
    context.add_inst(instruction, vdst, to_opr(src0), to_opr(src1), to_clamp_mod(clamp))
    return vdst
# vdst:89680f, src0:d578c4, src1:d578c4 clamp, omod (15 Instructions) v_add_f16_e64 .. v_subrev_f32_e64
# vdst:89680f, src0:d578c4, src1:d578c4:i16 clamp, omod (1 Instructions) v_ldexp_f16_e64
# vdst:89680f, src0:d578c4, src1:d578c4:i32 clamp, omod (1 Instructions) v_ldexp_f32
def VOP3_vdst32_89680f_src0_d578c4_src1_d578c4_clamp_omod(instruction: str, context: Function, vdst: VOP_VDST32_89680f, src0: VOP3_SRC32_d578c4, src1: VOP3_SRC32_d578c4, clamp: int | None = None, mul: int | None = None, div: int | None = None) -> VOP_VDST32_89680f:
    context.add_inst(instruction, vdst, to_opr(src0), to_opr(src1), to_clamp_mod(clamp), to_mul_mod(mul), to_div_mod(div))
    return vdst

# vdst:89680f, src0:d578c4, src1:d578c4 op_sel (1 Instructions) v_pack_b32_f16
# vdst:89680f, src0:d578c4:m, src1:d578c4:m op_sel (2 Instructions) v_cvt_pknorm_i16_f16 v_cvt_pknorm_u16_f16
# vdst:89680f:bf8x4, src0:d578c4, src1:d578c4:u32 op_sel (1 Instructions) v_cvt_sr_bf8_f32
# vdst:89680f:bf8x4, src0:d578c4:m, src1:d578c4:m op_sel (1 Instructions) v_cvt_pk_bf8_f32
# vdst:89680f:f8x4, src0:d578c4, src1:d578c4:u32 op_sel (1 Instructions) v_cvt_sr_fp8_f32
# vdst:89680f:f8x4, src0:d578c4:m, src1:d578c4:m op_sel (1 Instructions) v_cvt_pk_fp8_f32
# vdst: Size: 1 dword: v
# src0/1: Size: 1 dword: v, s, flat_scratch, xnack_mask, vcc, ttmp, m0, exec, vccz, execz, scc, constant
def VOP3_vdst32_89680f_src0_d578c4_src1_d578c4_opsel(instruction: str, context: Function, vdst: VOP_VDST32_89680f, src0: VOP3_SRC32_d578c4, src1: VOP3_SRC32_d578c4, op_sel: OpSel | None = None) -> VOP_VDST32_89680f:
    context.add_inst(instruction, vdst, to_opr(src0), to_opr(src1), to_opsel_mod(op_sel=op_sel, check_cnt=3))
    return vdst

# vdst:89680f, src0:d95796, src1:d95796 op_sel, clamp (2 Instructions) v_add_i16 v_sub_i16 
def VOP3_vdst32_89680f_src0_d95796_src1_d95796_opsel_clamp(instruction: str, context: Function, vdst: VOP_VDST32_89680f, src0: VOP3_SRC32_d578c4, src1: VOP3_SRC32_d578c4, op_sel: OpSel | None = None, clamp: int | None = None) -> VOP_VDST32_89680f:
    context.add_inst(instruction, vdst, to_opr(src0), to_opr(src1), to_opsel_mod(op_sel=op_sel, check_cnt=3), to_clamp_mod(clamp))
    return vdst

# vdst:bdb32f, src0:f73668, src1:d578c4:i32 clamp, omod (1 Instructions) v_ldexp_f64
# vdst: Size: 2 dwords:        v
# src0: Size: 2 dwords:        v, s, flat_scratch, xnack_mask, vcc, ttmp, exec, vccz, execz, scc, constant
# src1: Size: 1 dword: v, s, flat_scratch, xnack_mask, vcc, ttmp, m0, exec, vccz, execz, scc, constant
def VOP3_vdst64_bdb32f_src0_f73668_src1_d578c4_clamp_omod(instruction: str, context: Function, vdst: VOP_VDST64_bdb32f, src0: VOP3_SRC64_f73668, src1: VOP3_SRC32_d578c4, clamp: int | None = None, mul: int | None = None, div: int | None = None) -> VOP_VDST64_bdb32f:
    assert_length(vdst, 2)
    assert_if_length(src0, 2)
    context.add_inst(instruction, to_opr(vdst), to_opr(src0), to_opr(src1), to_clamp_mod(clamp), to_mul_mod(mul), to_div_mod(div))
    return vdst

# vdst:bdb32f, src0:f73668, src1:f73668 clamp, omod (v_add_f64, v_fmac_f64_e64, v_max_f64, v_min_f64, v_mul_f64)
# vdst: Size: 2 dwords:     v
# src0/1: Size: 2 dwords:   v, s, flat_scratch, xnack_mask, vcc, ttmp, exec, vccz, execz, scc, constant
def VOP3_vdst64_bdb32f_src0_f73668_src1_f73668_clamp_omod(instruction: str, context: Function, vdst: VOP_VDST64_bdb32f, src0: VOP3_SRC64_f73668, src1: VOP3_SRC64_f73668, clamp: int | None = None, mul: int | None = None, div: int | None = None) -> VOP_VDST64_bdb32f:
    assert_length(vdst, 2)
    assert_if_length(src0, 2)
    assert_if_length(src1, 2)
    context.add_inst(instruction, to_opr(vdst), to_opr(src0), to_opr(src1), to_clamp_mod(clamp), to_mul_mod(mul), to_div_mod(div))
    return vdst

# VDST SSRC0 SSRC1

type VOP3_SSRC32_4db4a9 = SReg | FlatScratchHi | FlatScratchLo | XNackMaskHi | XNackMaskLo | VccHi | VccLo | TtmpReg | M0 | ExecHi | ExecLo | VccZ | ExecZ | Scc | InlineConstValue
# vdst:89680f, ssrc0:4db4a9, ssrc1:57838b (1 Instructions) v_writelane_b32
# vdst: Size: 1 dword: v
# ssrc0: Size: 1 dword: s, flat_scratch, xnack_mask, vcc, ttmp, m0, exec, vccz, execz, scc, constant https://llvm.org/docs/AMDGPU/gfx940_ssrc_4db4a9.html#amdgpu-synid-gfx940-ssrc-4db4a9
# ssrc1: Size: 1 dword: s, flat_scratch, xnack_mask, vcc, ttmp, m0, iconst https://llvm.org/docs/AMDGPU/gfx940_ssrc_57838b.html#amdgpu-synid-gfx940-ssrc-57838b
def VOP3_vdst32_89680f_ssrc_4db4a9_ssrc_57838b(instruction: str, context: Function, vdst: VOP_VDST32_89680f, ssrc0: VOP3_SSRC32_4db4a9, ssrc1: VOP3_SSRC32_57838b) -> VOP_VDST32_89680f:
    context.add_inst(instruction, vdst, to_opr(ssrc0), to_opr(ssrc1))
    return vdst

# VDST SRC0 SRC1 SRC2
# TODO: REMOVE
def impl_VOP3_vdst_src_src_src(instruction: str, context: Function, vdst: VOP_VDST32_89680f | VOP_VDST64_bdb32f, src0: VOP3_SRC32_d578c4 | VOP3_SRC64_f73668, src1: VOP3_SRC32_d578c4 | VOP3_SRC64_f73668, src2: VOP3_SRC32_d578c4| VOP3_SRC64_f73668, op_sel: OpSel | None, clamp: int | None, mul: int | None, div: int | None):
    context.add_inst(instruction, to_opr(vdst), to_opr(src0), to_opr(src1), to_opr(src2), to_opsel_mod(op_sel=op_sel, check_cnt=4), to_clamp_mod(clamp), to_mul_mod(mul), to_div_mod(div))
    return vdst

# vdst:89680f, src0:d578c4, src1:d578c4, src2:d578c4 (15 Instructions) v_add3_u32 .. v_xad_u32
# vdst:89680f, src0:d578c4, src1:d578c4:u32, src2:d578c4:u32 (1 Instructions) v_bfe_i32
# vdst:89680f:b32, src0:d578c4:m, src1:d578c4:u32, src2:d578c4:u32 (1 Instructions) v_cvt_pk_u8_f32
# vdst:89680f, src0:d578c4, src1:d578c4:u32, src2:d578c4 (1 Instructions) v_lshl_or_b32
# vdst:89680f:u32, src0:d578c4:b32, src1:d578c4:b32, src2:d578c4:b32 (1 Instructions) v_lerp_u8
# vdst: Size: 1 dword: v
# src0/1/2: Size: 1 dword: v, s, flat_scratch, xnack_mask, vcc, ttmp, m0, exec, vccz, execz, scc, constant
def VOP3_vdst32_89680f_src0_d578c4_src1_d578c4_src2_d578c4(instruction: str, context: Function, vdst: VOP_VDST32_89680f, src0: VOP3_SRC32_d578c4, src1: VOP3_SRC32_d578c4, src2: VOP3_SRC32_d578c4) -> VOP_VDST32_89680f:
    context.add_inst(instruction, vdst, to_opr(src0), to_opr(src1), to_opr(src2))
    return vdst
# vdst:89680f, src0:d578c4, src1:d578c4, src2:d578c4 clamp (1 Instructions) v_sad_u32
# vdst:89680f, src0:d578c4, src1:d578c4, src2:d578c4:i32 clamp (1 Instructions) v_mad_i32_i24
# vdst:89680f, src0:d578c4, src1:d578c4, src2:d578c4:u32 clamp (1 Instructions) v_mad_u32_u24
# vdst:89680f:u32, src0:d578c4:u8x4, src1:d578c4:u8x4, src2:d578c4:u32 clamp (3 Instructions) v_msad_u8 v_sad_hi_u8 v_sad_u8
# vdst:89680f:u32, src0:d578c4:u16x2, src1:d578c4:u16x2, src2:d578c4:u32 clamp (1 Instructions) v_sad_u16 
def VOP3_vdst32_89680f_src0_d578c4_src1_d578c4_src2_d578c4_clamp(instruction: str, context: Function, vdst: VOP_VDST32_89680f, src0: VOP3_SRC32_d578c4, src1: VOP3_SRC32_d578c4, src2: VOP3_SRC32_d578c4, clamp: int | None = None) -> VOP_VDST32_89680f:
    context.add_inst(instruction, vdst, to_opr(src0), to_opr(src1), to_opr(src2), to_clamp_mod(clamp))
    return vdst
# vdst:89680f, src0:d578c4, src1:d578c4, src2:d578c4 clamp, omod (13 Instructions) v_cubeid_f32 .. v_min3_f32
def VOP3_vdst32_89680f_src0_d578c4_src1_d578c4_src2_d578c4_clamp_omod(instruction: str, context: Function, vdst: VOP_VDST32_89680f, src0: VOP3_SRC32_d578c4, src1: VOP3_SRC32_d578c4, src2: VOP3_SRC32_d578c4, clamp: int | None = None, mul: int | None = None, div: int | None = None) -> VOP_VDST32_89680f:
    context.add_inst(instruction, vdst, to_opr(src0), to_opr(src1), to_opr(src2), to_clamp_mod(clamp), to_mul_mod(mul), to_div_mod(div))
    return vdst
# vdst:89680f, src0:d578c4, src1:d578c4, src2:d578c4 op_sel, clamp, omod (6 Instructions) v_div_fixup_f16 .. v_min3_f16
def VOP3_vdst32_89680f_src0_d578c4_src1_d578c4_src2_d578c4_opsel_clamp_omod(instruction: str, context: Function, vdst: VOP_VDST32_89680f, src0: VOP3_SRC32_d578c4, src1: VOP3_SRC32_d578c4, src2: VOP3_SRC32_d578c4, op_sel: OpSel | None = None, clamp: int | None = None, mul: int | None = None, div: int | None = None) -> VOP_VDST32_89680f:
    context.add_inst(instruction, vdst, to_opr(src0), to_opr(src1), to_opr(src2), to_opsel_mod(op_sel=op_sel, check_cnt=4), to_clamp_mod(clamp), to_mul_mod(mul), to_div_mod(div))
    return vdst

# vdst:89680f, src0:d578c4, src1:d578c4, src2:d95796:b16 (2 Instructions) v_alignbit_b32 v_alignbyte_b32
# vdst: Size: 1 dword: v
# src0/1: Size: 1 dword: v, s, flat_scratch, xnack_mask, vcc, ttmp, m0, exec, vccz, execz, scc, constant
# src2: Size: 1 dword: v, s, flat_scratch, xnack_mask, vcc, ttmp, m0, exec, vccz, execz, scc, iconst, ival
def VOP3_sdst32_89680f_src0_d578c4_src1_d578c4_src2_d95796(instruction: str, context: Function, vdst: VOP_VDST32_89680f, src0: VOP3_SRC32_d578c4, src1: VOP3_SRC32_d578c4, src2: VOP3_SRC32_d95796) -> VOP_VDST32_89680f:
    context.add_inst(instruction, vdst, to_opr(src0), to_opr(src1), to_opr(src2))
    return vdst

# vdst:bdb32f, src0:f73668, src1:d578c4:u32, src2:f73668 (1 Instructions) v_lshl_add_u64
# vdst: Size: 2 dwords: v
# src0: Size: 2 dwords: v, s, flat_scratch, xnack_mask, vcc, ttmp, exec, vccz, execz, scc, constant
# src1: Size: 1 dword: v, s, flat_scratch, xnack_mask, vcc, ttmp, m0, exec, vccz, execz, scc, constant
# src2: Size: 2 dwords: v, s, flat_scratch, xnack_mask, vcc, ttmp, exec, vccz, execz, scc, constant
def VOP3_vdst64_bdb32f_src0_f73668_src1_d578c4_src2_f73668(instruction: str, context: Function, vdst: VOP_VDST64_bdb32f, src0: VOP3_SRC64_f73668, src1: VOP3_SRC32_d578c4, src2: VOP3_SRC64_f73668) -> VOP_VDST64_bdb32f:
    assert_length(vdst, 2)
    assert_if_length(src0, 2)
    assert_if_length(src2, 2)
    context.add_inst(instruction, to_opr(vdst), to_opr(src0), to_opr(src1), to_opr(src2))
    return vdst

# vdst:89680f, src0:d95796, src1:d95796, src2:d95796 clamp (2 Instructions) v_mad_legacy_i16 v_mad_legacy_u16
# vdst: Size: 1 dword: v
# src0/1/2: Size: 1 dword: v, s, flat_scratch, xnack_mask, vcc, ttmp, m0, exec, vccz, execz, scc, iconst, ival
def VOP3_vdst32_89680f_src0_d95796_src1_d95796_src2_d95796_clamp(instruction: str, context: Function, vdst: VOP_VDST32_89680f, src0: VOP3_SRC32_d95796, src1: VOP3_SRC32_d95796, src2: VOP3_SRC32_d95796, clamp: int | None = None) -> VOP_VDST32_89680f:
    context.add_inst(instruction, vdst, to_opr(src0), to_opr(src1), to_opr(src2), to_clamp_mod(clamp=clamp))
    return vdst

# vdst:bdb32f:u16x4, src0:f73668:u8x8, src1:d578c4:u8x4, src2:f73668:u16x4 clamp (2 Instructions) v_mqsad_pk_u16_u8 v_qsad_pk_u16_u8
# vdst: Size: 2 dwords: v
# src0: Size: 2 dwords: v, s, flat_scratch, xnack_mask, vcc, ttmp, exec, vccz, execz, scc, constant
# src1: Size: 1 dword: v, s, flat_scratch, xnack_mask, vcc, ttmp, m0, exec, vccz, execz, scc, constant
# src2: Size: 2 dwords: v, s, flat_scratch, xnack_mask, vcc, ttmp, exec, vccz, execz, scc, constant
def VOP3_vdst64_bdb32f_src0_f73668_src1_d578c4_src2_f73668_clamp(instruction: str, context: Function, vdst: VOP_VDST64_bdb32f, src0: VOP3_SRC64_f73668, src1: VOP3_SRC32_d578c4, src2: VOP3_SRC64_f73668, clamp: int | None = None) -> VOP_VDST64_bdb32f: 
    assert_length(vdst, 2)
    assert_if_length(src0, 2)
    assert_if_length(src2, 2)
    context.add_inst(instruction, to_opr(vdst), to_opr(src0), to_opr(src1), to_opr(src2), to_clamp_mod(clamp=clamp))
    return vdst
 
# vdst:89680f, src0:d95796, src1:d95796, src2:d95796 op_sel (6 Instructions) v_max3_i16 .. v_min3_u16 
# vdst: Size: 1 dword: v
# src0/1/2: Size: 1 dword: v, s, flat_scratch, xnack_mask, vcc, ttmp, m0, exec, vccz, execz, scc, iconst, ival
def VOP3_vdst32_89680f_src0_d95796_src1_d95796_src2_d95796_opsel(instruction: str, context: Function, vdst: VOP_VDST32_89680f, src0: VOP3_SRC32_d95796, src1: VOP3_SRC32_d95796, src2: VOP3_SRC32_d95796, op_sel: OpSel | None = None) -> VOP_VDST32_89680f:
    context.add_inst(instruction, vdst, to_opr(src0), to_opr(src1), to_opr(src2), to_opsel_mod(op_sel=op_sel, check_cnt=4))
    return vdst

# vdst:89680f, src0:d95796, src1:d95796, src2:d95796 op_sel, clamp (2 Instructions) v_mad_i16 v_mad_u16
# vdst: Size: 1 dword: v
# src0/1/2: Size: 1 dword: v, s, flat_scratch, xnack_mask, vcc, ttmp, m0, exec, vccz, execz, scc, iconst, ival
def VOP3_vdst32_89680f_src0_d95796_src1_d95796_src2_d95796_opsel_clamp(instruction: str, context: Function, vdst: VOP_VDST32_89680f, src0: VOP3_SRC32_d95796, src1: VOP3_SRC32_d95796, src2: VOP3_SRC32_d95796, op_sel: OpSel | None = None, clamp: int | None = None) -> VOP_VDST32_89680f:
    context.add_inst(instruction, vdst, to_opr(src0), to_opr(src1), to_opr(src2), to_opsel_mod(op_sel=op_sel, check_cnt=4), to_clamp_mod(clamp=clamp))
    return vdst

# vdst:89680f, src0:d95796, src1:d95796, src2:d578c4:i32 op_sel, clamp (1 Instructions) v_mad_i32_i16
# vdst:89680f, src0:d95796, src1:d95796, src2:d578c4:u32 op_sel, clamp (1 Instructions) v_mad_u32_u16
def VOP3_vdst32_89680f_src0_d95796_src1_d95796_src2_d578c4_opsel_clamp(instruction: str, context: Function, vdst: VOP_VDST32_89680f, src0: VOP3_SRC32_d95796, src1: VOP3_SRC32_d95796, src2: VOP3_SRC32_d578c4, op_sel: OpSel | None = None, clamp: int | None = None) -> VOP_VDST32_89680f:
    context.add_inst(instruction, vdst, to_opr(src0), to_opr(src1), to_opr(src2), to_opsel_mod(op_sel=op_sel, check_cnt=4), to_clamp_mod(clamp=clamp))
    return vdst

# vdst:bdb32f, src0:f73668, src1:f73668, src2:f73668 clamp, omod (3 Instructions) v_div_fixup_f64 v_div_fmas_f64 v_fma_f64
# vdst: Size: 2 dwords: v
# src0: Size: 2 dwords: v, s, flat_scratch, xnack_mask, vcc, ttmp, exec, vccz, execz, scc, constant
def VOP3_vdst64_bdb32f_src0_f73668_src1_f73668_src2_f73668_clamp_omod(instruction: str, context: Function, vdst: VOP_VDST64_bdb32f, src0: VOP3_SRC64_f73668, src1: VOP3_SRC64_f73668, src2: VOP3_SRC64_f73668, clamp: int | None = None, mul: int | None = None, div: int | None = None) -> VOP_VDST64_bdb32f:
    assert_length(vdst, 2)
    assert_if_length(src0, 2)
    assert_if_length(src1, 2)
    assert_if_length(src2, 2)
    context.add_inst(instruction, to_opr(vdst), to_opr(src0), to_opr(src1), to_opr(src2), to_clamp_mod(clamp=clamp), to_mul_mod(mul=mul), to_div_mod(div=div))
    return vdst

# VDST SRC0 SRC1 VSRC2
type VOP_VDST128_69a144 = Sequence[VReg] # https://llvm.org/docs/AMDGPU/gfx940_vdst_69a144.html#amdgpu-synid-gfx940-vdst-69a144
type VOP_VSRC128_e016a1 = Sequence[VReg] # https://llvm.org/docs/AMDGPU/gfx940_vsrc_e016a1.html#amdgpu-synid-gfx940-vsrc-e016a1

# vdst:69a144:u32x4, src0:f73668:u8x8, src1:d578c4:u8x4, vsrc2:e016a1:u32x4 clamp (1 Instructions) v_mqsad_u32_u8
# vdst: Size: 4 dwords: v
# src0: Size: 2 dwords: v, s, flat_scratch, xnack_mask, vcc, ttmp, exec, vccz, execz, scc, constant
# src1: Size: 1 dword: v, s, flat_scratch, xnack_mask, vcc, ttmp, m0, exec, vccz, execz, scc, constant
# vsrc2: Size: 4 dwords: v
def VOP3_vdst128_69a144_src0_f73668_src1_d578c4_vsrc2_e016a1_clamp(instruction: str, context: Function, vdst: VOP_VDST128_69a144, src0: VOP3_SRC64_f73668, src1: VOP3_SRC32_d578c4, vsrc2: VOP_VSRC128_e016a1, clamp: int | None = None) -> VOP_VDST128_69a144:
    assert_length(vdst, 4)
    assert_if_length(src0, 2)
    assert_length(vsrc2, 4)
    context.add_inst(instruction, to_opr(vdst), to_opr(src0), to_opr(src1), to_opr(vsrc2), to_clamp_mod(clamp))
    return vdst

# VDST SRC0 SRC1 SSRC2
type VOP3_SSRC64_e9f591 = Sequence[SReg] | FlatScratch | XNackMask | Vcc | Sequence[TtmpReg] # https://llvm.org/docs/AMDGPU/gfx940_ssrc_e9f591.html#amdgpu-synid-gfx940-ssrc-e9f591
# vdst:89680f, src0:d578c4, src1:d578c4, ssrc2:e9f591 (1 Instructions) v_cndmask_b32_e6
# vdst: Size: 1 dword: v
# src0/1: Size: 1 dword: v, s, flat_scratch, xnack_mask, vcc, ttmp, m0, exec, vccz, execz, scc, constant
# ssrc2: Size: 2 dwords: s, flat_scratch, xnack_mask, vcc, ttmp
def VOP3_vdst32_89680f_src0_d578c4_src1_d578c4_ssrc2_e9f591(instruction: str, context: Function, vdst: VOP_VDST32_89680f, src0: VOP3_SRC32_d578c4, src1: VOP3_SRC32_d578c4, ssrc2: VOP3_SSRC64_e9f591) -> VOP_VDST32_89680f:
    assert_length(ssrc2, 2)
    context.add_inst(instruction, vdst, to_opr(src0), to_opr(src1), to_opr(ssrc2))
    return vdst

# NOTE: VOP3 LLVM operands are quite non-uniform wrt to input types, so a lot of explicit instruction name checking happens here.
def VOP3(instruction: str) -> Tuple[FunctionType | None, str]:
    def prefix(prefix: str | tuple[str, ...]) -> bool:
        return instruction.startswith(prefix)
    def suffix(suffix: str | tuple[str, ...]) -> bool:
        return instruction.endswith(suffix)
    def eq(inst: str | tuple[str, ...]) -> bool:
        if isinstance(inst, str):
            return inst == instruction
        for s in inst:
            if s == instruction:
                return True
        return False
    # NOTE that _e64 suffix does not exisit in the ISA spec xml, it's LLVM syntax

    # (none) SDST SRC0|VRSC0 SRC1|SSRC1
    if instruction == "v_nop" or instruction == "v_clrexcp":
        return VOP3_none, f"{instruction}_e64"
    if instruction == "v_readlane_b32":
        return VOP3_sdst_59204c_vsrc0_6802ce_ssrc1_57838b, instruction # v_readlane_b32 has no e64 suffix

    if prefix("v_cmp_"):
        if eq("v_cmp_class_f64"): # sdst:718cc4, src0:f73668, src1:d578c4:b32 (1 Instructions) v_cmp_class_f64_e64
            return VOP3_sdst64_718cc4_src0_f73668_src1_d578c4, f"{instruction}_e64"
        if eq(("v_cmp_class_f16", "v_cmp_class_f32")): # sdst:718cc4, src0:d578c4, src1:d578c4:b32 (2 Instructions) v_cmp_class_f16_e64 v_cmp_class_f32_e64
            return VOP3_sdst64_718cc4_src0_d578c4_src1_d578c4, f"{instruction}_e64"
        if suffix(("_i32", "_u32")): # sdst:718cc4, src0:d578c4, src1:d578c4 (16 Instructions) v_cmp_eq_i32_e64 .. v_cmp_t_u32_e64
            return VOP3_sdst64_718cc4_src0_d578c4_src1_d578c4, f"{instruction}_e64"
        if suffix(("_f16", "_f32")): # sdst:718cc4, src0:d578c4, src1:d578c4 clamp (32 Instructions) v_cmp_eq_f16_e64 .. v_cmp_u_f32_e64
            return VOP3_sdst64_718cc4_src0_d578c4_src1_d578c4_clamp, f"{instruction}_e64"
        if suffix(("_i64", "_u64")): # sdst:718cc4, src0:f73668, src1:f73668 (16 Instructions) v_cmp_eq_i64_e64 .. v_cmp_t_u64_e64
            return VOP3_sdst64_718cc4_src0_f73668_src1_f73668, f"{instruction}_e64"
        if suffix("_f64"): # sdst:718cc4, src0:f73668, src1:f73668 clamp (16 Instructions) v_cmp_eq_f64_e64 .. v_cmp_u_f64_e64
            return VOP3_sdst64_718cc4_src0_f73668_src1_f73668_clamp, f"{instruction}_e64"
        if suffix(("_i16", "_u16")): # sdst:718cc4, src0:d95796, src1:d95796 (16 Instructions) v_cmp_eq_i16_e64 .. v_cmp_t_u16_e64
            return VOP3_sdst64_718cc4_src0_d95796_src1_d95796, f"{instruction}_e64"
        raise ValueError(f"Unsupported instruction {instruction} for VOP3 encoding")
    elif(prefix("v_cmpx_")):
        if eq("v_cmpx_class_f64"): # sdst:a319e6, src0:f73668, src1:d578c4:b32 (1 Instructions) v_cmpx_class_f64_e64
            return VOP3_sdst64_a319e6_src0_f73668_src1_d578c4, f"{instruction}_e64"
        if eq(("v_cmpx_class_f16", "v_cmpx_class_f32")): # sdst:a319e6, src0:d578c4, src1:d578c4:b32 (2 Instructions) v_cmpx_class_f16_e64, v_cmpx_class_f32_e64
            return VOP3_sdst64_a319e6_src0_d578c4_src1_d578c4, f"{instruction}_e64"
        if suffix(("_i32", "_u32")): # sdst:a319e6, src0:d578c4, src1:d578c4 (16 Instructions) v_cmpx_eq_i32_e64 .. v_cmpx_t_u32_e64
            return VOP3_sdst64_a319e6_src0_d578c4_src1_d578c4, f"{instruction}_e64"
        if suffix(("_f16", "f32")): # sdst:a319e6, src0:d578c4, src1:d578c4 clamp (32 Instructions) v_cmpx_eq_f16_e64 .. v_cmpx_u_f32_e64
            return VOP3_sdst64_a319e6_src0_d578c4_src1_d578c4_clamp, f"{instruction}_e64"
        if suffix(("_i64", "_u64")): # sdst:a319e6, src0:f73668, src1:f73668 (16 Instructions) v_cmpx_eq_i64_e64 .. v_cmpx_t_u64_e64
            return VOP3_sdst64_a319e6_src0_f73668_src1_f73668, f"{instruction}_e64"
        if suffix("_f64"): # sdst:a319e6, src0:f73668, src1:f73668 clamp (16 Instructions) v_cmpx_eq_f64_e64 .. v_cmpx_u_f64_e64
            return VOP3_sdst64_a319e6_src0_f73668_src1_f73668_clamp, f"{instruction}_e64"
        if suffix(("_i16", "_u16")): # sdst:a319e6, src0:d95796, src1:d95796 (16 Instructions) v_cmpx_eq_i16_e64 .. v_cmpx_t_u16_e64
            return VOP3_sdst64_a319e6_src0_d95796_src1_d95796, f"{instruction}_e64"
        raise ValueError(f"Unsupported instruction {instruction} for VOP3 encoding")
    
    # VDST SRC
    match instruction:
        case "v_mov_b64": # vdst:bdb32f, src:f73668 (1 Instructions)
            return VOP3_vdst64_bdb32f_src_f73668, f"{instruction}_e64"
        case "v_frexp_exp_i32_f64": # vdst:89680f, src:f73668 (1 Instructions)
            return VOP3_vdst32_89680f_src_f73668,  f"{instruction}_e64"
        case ("v_bfrev_b32" | # vdst:89680f, src:d578c4 (11 Instructions)
              "v_ffbh_i32"  | "v_ffbh_u32"  | "v_ffbl_b32" |
              "v_mov_b32"   | "v_not_b32"   |
              "v_screen_partition_4se_b32"  |
              "v_cvt_flr_i32_f32"           | "v_cvt_rpi_i32_f32" |
              "v_frexp_exp_i16_f16"         | "v_frexp_exp_i32_f32" |
              "v_sat_pk_u8_i16"): # vdst:89680f:u8x4, src:d578c4 (1 Instructions)
            return VOP3_vdst32_89680f_src_d578c4, f"{instruction}_e64"

    # VDST SRC clamp
    if eq(("v_cvt_i32_f64", "v_cvt_u32_f64")): # vdst:89680f, src:f73668 clamp (2 Instructions)
        return VOP3_vdst32_89680f_src_f73668_clamp, f"{instruction}_e64"
    if prefix(("v_cvt_i", "v_cvt_u", "v_cvt_norm")): # vdst:89680f, src:d578c4 clamp (6 Instructions)
        return VOP3_vdst32_89680f_src_d578c4_clamp, f"{instruction}_e64"

    # VDST SRC clamp omod

    # v_cvt
    if prefix("v_cvt_f64"): # vdst:bdb32f, src:d578c4 clamp, omod (3 Instructions) v_cvt_f64_f32_e64 v_cvt_f64_i32_e64 v_cvt_f64_u32_e64
        return VOP3_vdst64_bdb32f_src_d578c4_clamp_omod, f"{instruction}_e64"
    if eq("v_cvt_f32_f64"): # vdst:89680f, src:f73668 clamp, omod (1 Instructions) v_cvt_f32_f64_e64
        return VOP3_vdst32_89680f_src_f73668_clamp_omod, f"{instruction}_e64"
    if prefix(("v_cvt_f", "v_cvt_off")): # vdst:89680f, src:d578c4 clamp, omod (38 Instructions) v_cvt_f16_f32_e64 .. v_cvt_off_f32_i4_e64
        return VOP3_vdst32_89680f_src_d578c4_clamp_omod, f"{instruction}_e64"

    if prefix(("v_ceil", "v_cos", "v_exp", "v_floor", "v_fract", "v_frexp", "v_log", "v_rcp", "v_rndne", "v_rsq", "v_sin", "v_sqrt", "v_trunc")):
        if suffix("_f64"): # vdst:bdb32f, src:f73668 clamp, omod (9 Instructions) v_ceil_f64_e64 .. v_trunc_f64_e64
            return VOP3_vdst64_bdb32f_src_f73668_clamp_omod, f"{instruction}_e64"
        else: # vdst:89680f, src:d578c4 clamp, omod (38 Instructions) v_ceil_f16_e64 .. v_trunc_f32_e64
            return VOP3_vdst32_89680f_src_d578c4_clamp_omod, f"{instruction}_e64"
        
    # VDST SRC0 SRC1
   
    if eq(("v_max_i16", "v_max_u16", "v_min_i16", "v_min_u16", "v_mul_lo_u16")): # vdst:89680f, src0:d95796, src1:d95796 (5 Instructions) v_max_i16_e64 v_max_u16_e64 v_min_i16_e64 v_min_u16_e64 v_mul_lo_u16_e64
        return VOP3_vdst32_89680f_src0_d95796_src1_d95796, f"{instruction}_e64"
    if eq(("v_and_b32", "v_max_i32", "v_max_u32", "v_min_i32", "v_min_u32", "v_mul_hi_i32_i24", "v_mul_hi_u32_u24", "v_or_b32", "v_xnor_b32", "v_xor_b32")): # vdst:89680f, src0:d578c4, src1:d578c4 (17 Instructions) v_and_b32_e64 .. v_xor_b32_e64
        return VOP3_vdst32_89680f_src0_d578c4_src1_d578c4, f"{instruction}_e64"
    if eq(("v_bcnt_u32_b32", "v_bfm_b32", "v_mbcnt_hi_u32_b32", "v_mbcnt_lo_u32_b32", "v_mul_hi_i32" ,"v_mul_hi_u32", "v_mul_lo_u32")): # vdst:89680f, src0:d578c4, src1:d578c4 (17 Instructions) v_and_b32_e64 .. v_xor_b32_e64
        return VOP3_vdst32_89680f_src0_d578c4_src1_d578c4, instruction # no suffix!
    
    # 6 inst: cvt_pk* 16 bit packed, no op_sel, no clamp
    # vdst:89680f, src0:d578c4:i32, src1:d578c4:i32 (1 Instructions) v_cvt_pk_i16_i32
    # vdst:89680f, src0:d578c4:m, src1:d578c4:m (3 Instructions) v_cvt_pknorm_i16_f32 v_cvt_pknorm_u16_f32 v_cvt_pkrtz_f16_f32
    # vdst:89680f, src0:d578c4:u32, src1:d578c4:u32 (1 Instructions) v_cvt_pk_u16_u32
    # vdst:89680f:b32, src0:d578c4:m, src1:d578c4:u32 (1 Instructions) v_cvt_pkaccum_u8_f32 
    if eq(("v_cvt_pk_i16_i32", "v_cvt_pknorm_i16_f32", "v_cvt_pknorm_u16_f32", "v_cvt_pkrtz_f16_f32", "v_cvt_pk_u16_u32", "v_cvt_pkaccum_u8_f32")):
        return VOP3_vdst32_89680f_src0_d578c4_src1_d578c4, instruction # no suffix!

    # vdst:89680f, src0:d578c4:u32, src1:d578c4 (3 Instructions) v_ashrrev_i32_e64 v_lshlrev_b32_e64 v_lshrrev_b32_e64
    if eq(("v_ashrrev_i32", "v_lshlrev_b32", "v_lshrrev_b32")):
         return VOP3_vdst32_89680f_src0_d578c4_src1_d578c4, f"{instruction}_e64"

    # vdst:89680f, src0:d95796:u16, src1:d95796 (3 Instructions) v_ashrrev_i16_e64 v_lshlrev_b16_e64 v_lshrrev_b16_e64
    if eq(("v_ashrrev_i16", "v_lshlrev_b16", "v_lshrrev_b16")):
        return VOP3_vdst32_89680f_src0_d95796_src1_d95796, f"{instruction}_e64"

    # vdst:bdb32f, src0:d578c4:u32, src1:f73668 (3 Instructions) v_ashrrev_i64 v_lshlrev_b64 v_lshrrev_b64
    if eq(("v_ashrrev_i64", "v_lshlrev_b64", "v_lshrrev_b64")):
        return VOP3_vdst64_bdb32f_src0_d578c4_src1_f73668, instruction # no suffix!
    
    # VDST SRC0 SRC1 clamp
    # vdst:89680f, src0:d95796, src1:d95796 clamp (3 Instructions) v_add_u16_e64 v_sub_u16_e64 v_subrev_u16_e64
    if eq(("v_add_u16", "v_sub_u16", "v_subrev_u16")):
        return VOP3_vdst32_89680f_src0_d95796_src1_d95796_clamp, f"{instruction}_e64"

    # vdst:89680f, src0:d578c4, src1:d578c4 clamp (7 Instructions) v_add_i32 .. v_subrev_u32_e64
    if eq(("v_add_i32", "v_sub_i32")):
        return VOP3_vdst32_89680f_src0_d578c4_src1_d578c4_clamp, instruction # no suffix!
    # vdst:89680f, src0:d578c4, src1:d578c4 clamp (7 Instructions) v_add_i32 .. v_subrev_u32_e64
    if eq(("v_add_u32", "v_mul_i32_i24", "v_mul_u32_u24", "v_sub_u32", "v_subrev_u32")):
        return VOP3_vdst32_89680f_src0_d578c4_src1_d578c4_clamp, f"{instruction}_e64"
    # vdst:89680f, src0:d578c4:i16x2, src1:d578c4:i16x2 clamp (1 Instructions) v_dot2c_i32_i16_e64
    # vdst:89680f, src0:d578c4:i4x8, src1:d578c4:i4x8 clamp (1 Instructions) v_dot8c_i32_i4_e64
    # vdst:89680f, src0:d578c4:i8x4, src1:d578c4:i8x4 clamp (1 Instructions) v_dot4c_i32_i8
    if eq(("v_dot2c_i32_i16", "v_dot8c_i32_i4", "v_dot4c_i32_i8")):
        return VOP3_vdst32_89680f_src0_d578c4_src1_d578c4_clamp, f"{instruction}_e64"

    # VDST SRC0 SRC1 op_sel:

    # vdst:89680f, src0:d578c4, src1:d578c4 op_sel (1 Instructions) v_pack_b32_f16
    # vdst:89680f, src0:d578c4:m, src1:d578c4:m op_sel (2 Instructions) v_cvt_pknorm_i16_f16 v_cvt_pknorm_u16_f16
    # vdst:89680f:bf8x4, src0:d578c4, src1:d578c4:u32 op_sel (1 Instructions) v_cvt_sr_bf8_f32
    # vdst:89680f:bf8x4, src0:d578c4:m, src1:d578c4:m op_sel (1 Instructions) v_cvt_pk_bf8_f32
    # vdst:89680f:f8x4, src0:d578c4, src1:d578c4:u32 op_sel (1 Instructions) v_cvt_sr_fp8_f32
    # vdst:89680f:f8x4, src0:d578c4:m, src1:d578c4:m op_sel (1 Instructions) v_cvt_pk_fp8_f32

    # 7 inst
    if eq(("v_pack_b32_f16", "v_cvt_pknorm_i16_f16", "v_cvt_pknorm_u16_f16", "v_cvt_sr_bf8_f32", "v_cvt_pk_bf8_f32", "v_cvt_sr_fp8_f32", "v_cvt_pk_fp8_f32")):
        return VOP3_vdst32_89680f_src0_d578c4_src1_d578c4_opsel, instruction # no suffix!
    
    # VDST SRC0 SRC1 op_sel clamp
    if eq(("v_add_i16", "v_sub_i16")): # vdst:89680f, src0:d95796, src1:d95796 op_sel, clamp (2 Instructions)
        return VOP3_vdst32_89680f_src0_d95796_src1_d95796_opsel_clamp, instruction # no suffix!

    # VDST SRC0 SRC1 clamp omod

    # vdst:bdb32f, src0:f73668, src1:d578c4:i32 clamp, omod (1 Instructions) v_ldexp_f64
    # vdst:bdb32f, src0:f73668, src1:d578c4:u32 clamp, omod (1 Instructions) v_trig_preop_f64
    if eq(("v_ldexp_f64", "v_trig_preop_f64")):
        return VOP3_vdst64_bdb32f_src0_f73668_src1_d578c4_clamp_omod, instruction # no suffix!

    if eq("v_fmac_f64"): # vdst:bdb32f, src0:f73668, src1:f73668 clamp, omod v_fmac_f64_e64 (+4)
        return VOP3_vdst64_bdb32f_src0_f73668_src1_f73668_clamp_omod, f"{instruction}_e64"
    if eq(("v_add_f64", "v_max_f64", "v_min_f64", "v_mul_f64")): # vdst:bdb32f, src0:f73668, src1:f73668 clamp, omod (5 Instructions) v_add_f64 (v_fmac_f64_e64) v_max_f64 v_min_f64 v_mul_f64
        return VOP3_vdst64_bdb32f_src0_f73668_src1_f73668_clamp_omod, instruction # no suffix!

    # vdst:89680f, src0:d578c4, src1:d578c4 clamp, omod (15 Instructions) v_add_f16_e64 .. v_subrev_f32_e64 (+v_mul_legacy_f32)
    # vdst:89680f, src0:d578c4, src1:d578c4:i32 clamp, omod (1 Instructions) v_ldexp_f32
    # vdst:89680f, src0:d578c4, src1:d578c4:i16 clamp, omod (1 Instructions) v_ldexp_f16_e64
    # vdst:89680f, src0:d578c4:m, src1:d578c4:m clamp, omod (1 Instructions) v_dot2c_f32_f16_e64
    if eq(("v_ldexp_f32", "v_mul_legacy_f32")): # vdst:89680f, src0:d578c4, src1:d578c4:i32 clamp, omod (1 Instructions) v_ldexp_f32
        return VOP3_vdst32_89680f_src0_d578c4_src1_d578c4_clamp_omod, instruction # no suffix!
    if eq(("v_ldexp_f16", "v_dot2c_f32_f16")): # vdst:89680f, src0:d578c4, src1:d578c4:i16 clamp, omod (1 Instructions) v_ldexp_f16_e64
        return VOP3_vdst32_89680f_src0_d578c4_src1_d578c4_clamp_omod, f"{instruction}_e64" 
    if prefix(("v_add_f", "v_fmac_f", "v_mac_f", "v_max_f", "v_min_f", "v_mul_f", "v_sub_f", "v_subrev_f")) and suffix(("f16", "f32")): # vdst:89680f, src0:d578c4, src1:d578c4 clamp, omod (15 Instructions)
        return VOP3_vdst32_89680f_src0_d578c4_src1_d578c4_clamp_omod, f"{instruction}_e64"

    # VDST SSRC0 SSRC1
    if eq("v_writelane_b32"):
        return VOP3_vdst32_89680f_ssrc_4db4a9_ssrc_57838b, instruction # no suffix!

    # VDST SRC0 SRC1 SRC2 (22 inst)
    if eq("v_lshl_add_u64"): # vdst:bdb32f, src0:f73668, src1:d578c4:u32, src2:f73668 (1 Instructions)
        return VOP3_vdst64_bdb32f_src0_f73668_src1_d578c4_src2_f73668, instruction # no suffix!

    # vdst:89680f, src0:d578c4, src1:d578c4, src2:d578c4 (15 Instructions) v_add3_u32 .. v_xad_u32
    # vdst:89680f, src0:d578c4, src1:d578c4:u32, src2:d578c4:u32 (1 Instructions) v_bfe_i32
    # vdst:89680f:b32, src0:d578c4:m, src1:d578c4:u32, src2:d578c4:u32 (1 Instructions) v_cvt_pk_u8_f32
    # vdst:89680f, src0:d578c4, src1:d578c4:u32, src2:d578c4 (1 Instructions) v_lshl_or_b32
    # vdst:89680f:u32, src0:d578c4:b32, src1:d578c4:b32, src2:d578c4:b32 (1 Instructions) v_lerp_u8
    match instruction:
        case    ("v_add3_u32" | "v_add_lshl_u32" | "v_and_or_b32" |
                "v_bfe_u32" | "v_bfi_b32" | "v_lshl_add_u32" |
                "v_max3_i32" | "v_max3_u32" |
                "v_med3_i32" | "v_med3_u32" |
                "v_min3_i32" | "v_min3_u32" |
                "v_or3_b32" | "v_perm_b32" | "v_xad_u32" |
                "v_bfe_i32" | "v_cvt_pk_u8_f32" | "v_lshl_or_b32" | "v_lerp_u8"):
            return VOP3_vdst32_89680f_src0_d578c4_src1_d578c4_src2_d578c4, instruction # no suffix!
    # vdst:89680f, src0:d578c4, src1:d578c4, src2:d578c4 clamp (1 Instructions) v_sad_u32
    # vdst:89680f, src0:d578c4, src1:d578c4, src2:d578c4:i32 clamp (1 Instructions) v_mad_i32_i24
    # vdst:89680f, src0:d578c4, src1:d578c4, src2:d578c4:u32 clamp (1 Instructions) v_mad_u32_u24
    # vdst:89680f:u32, src0:d578c4:u8x4, src1:d578c4:u8x4, src2:d578c4:u32 clamp (3 Instructions) v_msad_u8 v_sad_hi_u8 v_sad_u8
    # vdst:89680f:u32, src0:d578c4:u16x2, src1:d578c4:u16x2, src2:d578c4:u32 clamp (1 Instructions) v_sad_u16
        case    ("v_sad_u32" | "v_mad_i32_i24" | "v_mad_u32_u24" |
                "v_msad_u8" | "v_sad_hi_u8" | "v_sad_u8" |
                "v_sad_u16"):
            return VOP3_vdst32_89680f_src0_d578c4_src1_d578c4_src2_d578c4_clamp, instruction # no suffix!
    # vdst:89680f, src0:d578c4, src1:d578c4, src2:d578c4 clamp, omod (13 Instructions) v_cubeid_f32 .. v_min3_f32
        case    ("v_cubeid_f32" | "v_cubema_f32" | "v_cubesc_f32" | "v_cubetc_f32" |
                "v_div_fixup_f32" | "v_div_fixup_legacy_f16" | "v_div_fmas_f32" |
                "v_fma_f32" | "v_fma_legacy_f16" | "v_mad_legacy_f16" |
                "v_max3_f32" | "v_med3_f32" | "v_min3_f32"):
            return VOP3_vdst32_89680f_src0_d578c4_src1_d578c4_src2_d578c4_clamp_omod, instruction # no suffix!
    # vdst:89680f, src0:d578c4, src1:d578c4, src2:d578c4 op_sel, clamp, omod (6 Instructions) v_div_fixup_f16 .. v_min3_f16
        case    ("v_div_fixup_f16" | "v_fma_f16" | "v_mad_f16" | "v_max3_f16" | "v_med3_f16" | "v_min3_f16"):
            return VOP3_vdst32_89680f_src0_d578c4_src1_d578c4_src2_d578c4_opsel_clamp_omod, instruction # no suffix!

    # vdst:89680f, src0:d578c4, src1:d578c4, src2:d95796:b16 (2 Instructions) v_alignbit_b32 v_alignbyte_b32
    if eq(("v_alignbit_b32", "v_alignbyte_b32")):
        return VOP3_sdst32_89680f_src0_d578c4_src1_d578c4_src2_d95796, instruction # no suffix!

    # VDST SRC0 SRC1 SRC2 clamp (11 inst)
    if eq(("v_mad_legacy_i16", "v_mad_legacy_u16")): # vdst:89680f, src0:d95796, src1:d95796, src2:d95796 clamp (2 Instructions)
        return VOP3_vdst32_89680f_src0_d95796_src1_d95796_src2_d95796_clamp, instruction # no suffix!

    if eq(("v_mqsad_pk_u16_u8", "v_qsad_pk_u16_u8")): # vdst:bdb32f:u16x4, src0:f73668:u8x8, src1:d578c4:u8x4, src2:f73668:u16x4 clamp (2 Instructions)
        return VOP3_vdst64_bdb32f_src0_f73668_src1_d578c4_src2_f73668_clamp, instruction # no suffix!

    # VDST SRC0 SRC1 SRC2 op_sel (6 inst)
    if prefix(("v_max3_", "v_med3_", "v_min3_")) and suffix(("_i16", "_u16")): # vdst:89680f, src0:d95796, src1:d95796, src2:d95796 op_sel (6 Instructions) v_max3_i16 .. v_min3_u16 
        return VOP3_vdst32_89680f_src0_d95796_src1_d95796_src2_d95796_opsel, instruction # no suffix!

    # VDST SRC0 SRC1 SRC2 op_sel clamp (4 inst)
    # vdst:89680f, src0:d95796, src1:d95796, src2:d95796 op_sel, clamp (2 Instructions) v_mad_i16 v_mad_u16
    if eq(("v_mad_i16", "v_mad_u16")):
        return VOP3_vdst32_89680f_src0_d95796_src1_d95796_src2_d95796_opsel_clamp, instruction # no suffix!

    # vdst:89680f, src0:d95796, src1:d95796, src2:d578c4:i32 op_sel, clamp (1 Instructions) v_mad_i32_i16
    # vdst:89680f, src0:d95796, src1:d95796, src2:d578c4:u32 op_sel, clamp (1 Instructions) v_mad_u32_u16
    if eq(("v_mad_i32_i16", "v_mad_u32_u16")):
        return VOP3_vdst32_89680f_src0_d95796_src1_d95796_src2_d578c4_opsel_clamp, instruction # no suffix!

    # VDST SRC0 SRC1 SRC2 clamp omod
    if eq(("v_div_fixup_f64", "v_div_fmas_f64", "v_fma_f64")): # vdst:bdb32f, src0:f73668, src1:f73668, src2:f73668 clamp, omod (3 Instructions)
        return VOP3_vdst64_bdb32f_src0_f73668_src1_f73668_src2_f73668_clamp_omod, instruction # no suffix!

    # VDST SRC0 SRC1 VSRC2 (1 inst)
    if eq("v_mqsad_u32_u8"): # vdst:69a144:u32x4, src0:f73668:u8x8, src1:d578c4:u8x4, vsrc2:e016a1:u32x4 clamp (1 Instructions)
        return VOP3_vdst128_69a144_src0_f73668_src1_d578c4_vsrc2_e016a1_clamp, instruction # no suffix!

    # VDST SRC0 SRC1 SSRC2 (1 inst)
    if eq("v_cndmask_b32"): # vdst:89680f, src0:d578c4, src1:d578c4, ssrc2:e9f591 (1 Instructions) v_cndmask_b32_e64
        return VOP3_vdst32_89680f_src0_d578c4_src1_d578c4_ssrc2_e9f591, f"{instruction}_e64"

    # LLVM does not encode the following enstructions with VOP3, but with VOP1 and VOP2 https://llvm.org/docs/AMDGPU/AMDGPUAsmGFX940.html
    if not eq(("v_readfirstlane_b32", "v_swap_b32", "v_accvgpr_mov_b32", "v_cvt_pk_f32_fp8", "v_cvt_pk_f32_bf8", "v_pk_fmac_f16")):
        raise ValueError(f"Unsupported instruction {instruction} for VOP3 encoding")

    return None, f"{instruction}_e64"

# VOP3_SDST_ENC (vdst, sdst ...)
# VDST SDST SRC0 SRC1

# vdst:89680f, sdst:718cc4, src0:d578c4, src1:d578c4 clamp (3 Instructions) v_add_co_u32_e64 v_sub_co_u32_e64 v_subrev_co_u32_e64
# vdst: Size: 1 dword:      v
# sdst: Size: 2 dwords:     s, flat_scratch, xnack_mask, vcc, ttmp
# src0/1: Size: 1 dword:    v, s, flat_scratch, xnack_mask, vcc, ttmp, m0, exec, vccz, execz, scc, constant
def VOP3_SDST_ENC_vdst32_89680f_sdst64_718cc4_src0_d578c4_src1_d578c4_clamp(instruction: str, context: Function, vdst: VOP_VDST32_89680f, sdst: VOP3_SDST64_718cc4, src0: VOP3_SRC32_d578c4, src1: VOP3_SRC32_d578c4, clamp: int | None = None) -> Tuple[VOP_VDST32_89680f, VOP3_SDST64_718cc4]:
    assert_length(sdst, 2)
    context.add_inst(instruction, vdst, to_opr(sdst), to_opr(src0), to_opr(src1), to_clamp_mod(clamp))
    return vdst, sdst

# VDST SDST SRC0 SRC1 SRC2
# vdst:bdb32f, sdst:718cc4, src0:d578c4, src1:d578c4, src2:f73668:i64 clamp (1 Instructions) v_mad_i64_i32
# vdst:bdb32f, sdst:718cc4, src0:d578c4, src1:d578c4, src2:f73668:u64 clamp (1 Instructions) v_mad_u64_u32
# vdst: Size: 2 dwords: v
# sdst: Size: 2 dwords: s, flat_scratch, xnack_mask, vcc, ttmp
# src0/1: Size: 1 dword: v, s, flat_scratch, xnack_mask, vcc, ttmp, m0, exec, vccz, execz, scc, constant
# src2: Size: 2 dwords: v, s, flat_scratch, xnack_mask, vcc, ttmp, exec, vccz, execz, scc, constant
def VOP3_SDST_ENC_vdst64_bdb32f_sdst64_718cc4_src0_d578c4_src1_d578c4_src2_f73668_clamp(instruction: str, context: Function, vdst: VOP_VDST64_bdb32f, sdst: VOP3_SDST64_718cc4, src0: VOP3_SRC32_d578c4, src1: VOP3_SRC32_d578c4, src2: VOP3_SRC64_f73668, clamp: int | None = None) -> Tuple[VOP_VDST64_bdb32f, VOP3_SDST64_718cc4]:
    assert_length(vdst, 2)
    assert_length(sdst, 2)
    assert_if_length(src2, 2)
    context.add_inst(instruction, to_opr(vdst), to_opr(sdst), to_opr(src0), to_opr(src1), to_opr(src2), to_clamp_mod(clamp))
    return vdst, sdst

# VDST VCC SRC0 SRC1 SRC2

# vdst:89680f, vcc:None, src0:d578c4, src1:d578c4, src2:d578c4 (1 Instructions) v_div_scale_f32
# vdst: Size: 1 dword: v
# vcc: Size: 2 dwords: vcc
# src0: Size: 1 dword: v, s, flat_scratch, xnack_mask, vcc, ttmp, m0, exec, vccz, execz, scc, constant
def VOP3_SDST_ENC_vdst32_89680f_vcc_src0_d578c4_src1_d578c4_src2_d578c4(instruction: str, context: Function, vdst: VOP_VDST32_89680f, vcc: Vcc, src0: VOP3_SRC32_d578c4, src1: VOP3_SRC32_d578c4, src2: VOP3_SRC32_d578c4) -> VOP_VDST32_89680f:
    context.add_inst(instruction, vdst, vcc, to_opr(src0), to_opr(src1), to_opr(src2))
    return vdst

# vdst:bdb32f, vcc:None, src0:f73668, src1:f73668, src2:f73668 (1 Instructions) v_div_scale_f64
# vdst: Size: 2 dwords: v
# vcc: Size: 2 dwords: vcc
# src0/1/2: Size: 2 dwords: v, s, flat_scratch, xnack_mask, vcc, ttmp, exec, vccz, execz, scc, constant
def VOP3_SDST_ENC_vdst64_bdb32f_vcc_src0_f73668_src1_f73668_src2_f73668(instruction: str, context: Function, vdst: VOP_VDST64_bdb32f, vcc: Vcc, src0: VOP3_SRC64_f73668, src1: VOP3_SRC64_f73668, src2: VOP3_SRC64_f73668) -> VOP_VDST64_bdb32f:
    assert_length(vdst, 2)
    assert_if_length(src0, 2)
    assert_if_length(src1, 2)
    assert_if_length(src2, 2)
    context.add_inst(instruction, to_opr(vdst), vcc, to_opr(src0), to_opr(src1), to_opr(src2))
    return vdst

# VDST SDST SRC0 SRC1 SSRC2

# vdst:89680f, sdst:718cc4, src0:d578c4, src1:d578c4, ssrc2:e9f591 clamp (3 Instructions) v_addc_co_u32_e64 v_subb_co_u32_e64 v_subbrev_co_u32_e64
# vdst: Size: 1 dword: v
# sdst: Size: 2 dwords: s, flat_scratch, xnack_mask, vcc, ttmp
# src0/1: Size: 1 dword: v, s, flat_scratch, xnack_mask, vcc, ttmp, m0, exec, vccz, execz, scc, constant
# ssrc2: Size: 2 dwords: s, flat_scratch, xnack_mask, vcc, ttmp
def VOP3_SDST_ENC_vdst32_89680f_sdst64_718cc4_src0_d578c4_src1_d578c4_ssrc2_e9f591_clamp(instruction: str, context: Function, vdst: VOP_VDST32_89680f, sdst: VOP3_SDST64_718cc4, src0: VOP3_SRC32_d578c4, src1: VOP3_SRC32_d578c4, ssrc2: VOP3_SSRC64_e9f591, clamp: int | None = None) -> Tuple[VOP_VDST32_89680f, VOP3_SDST64_718cc4]:
    assert_length(sdst, 2)
    assert_length(ssrc2, 2)
    context.add_inst(instruction, vdst, to_opr(sdst), to_opr(src0), to_opr(src1), to_opr(ssrc2), to_clamp_mod(clamp))
    return vdst, sdst

# VOP3_SDST_ENC (vdst, sdst ...)
def VOP3_SDST(instruction: str) -> Tuple[FunctionType, str]:
    match instruction:
        # VDST SDST SRC0 SRC1 (3 inst)
        case "v_add_co_u32" | "v_sub_co_u32" |  "v_subrev_co_u32": # vdst:89680f, sdst:718cc4, src0:d578c4, src1:d578c4 clamp (3 Instructions)
            return VOP3_SDST_ENC_vdst32_89680f_sdst64_718cc4_src0_d578c4_src1_d578c4_clamp, f"{instruction}_e64"
        # VDST SDTS SRC0 SRC1 SRC2 (2 inst)
        # vdst:bdb32f, sdst:718cc4, src0:d578c4, src1:d578c4, src2:f73668:i64 clamp (1 Instructions)
        # vdst:bdb32f, sdst:718cc4, src0:d578c4, src1:d578c4, src2:f73668:u64 clamp (1 Instructions)
        case "v_mad_i64_i32" | "v_mad_u64_u32":
            return VOP3_SDST_ENC_vdst64_bdb32f_sdst64_718cc4_src0_d578c4_src1_d578c4_src2_f73668_clamp, instruction # no suffix!
        # VDST VCC SRC0 SRC1 SRC2 (2 inst)
        case "v_div_scale_f32": # vdst:89680f, vcc:None, src0:d578c4, src1:d578c4, src2:d578c4 (1 Instructions) v_div_scale_f32
            return VOP3_SDST_ENC_vdst32_89680f_vcc_src0_d578c4_src1_d578c4_src2_d578c4, instruction # no suffix!
        case "v_div_scale_f64": # vdst:bdb32f, vcc:None, src0:f73668, src1:f73668, src2:f73668 (1 Instructions) v_div_scale_f64
            return VOP3_SDST_ENC_vdst64_bdb32f_vcc_src0_f73668_src1_f73668_src2_f73668, instruction # no suffix!
        # VDST SDST SRC0 SRC1 SSRC2 (3 inst)
        case "v_addc_co_u32" | "v_subb_co_u32" | "v_subbrev_co_u32": # vdst:89680f, sdst:718cc4, src0:d578c4, src1:d578c4, ssrc2:e9f591 clamp (3 Instructions)
            return VOP3_SDST_ENC_vdst32_89680f_sdst64_718cc4_src0_d578c4_src1_d578c4_ssrc2_e9f591_clamp, f"{instruction}_e64"

    raise ValueError(f"Unsupported instruction {instruction} for VOP3_SDST encoding")

#################################################################################################
#### VOP3P https://llvm.org/docs/AMDGPU/AMDGPUAsmGFX940.html#vop3p
#################################################################################################

# v_accvgpr_write_b32            vdst,        src
# src: v, s, flat_scratch, xnack_mask, vcc, ttmp, m0, exec, vccz, execz, scc, constant https://llvm.org/docs/AMDGPU/gfx940_src_d578c4.html#amdgpu-synid-gfx940-src-d578c4
def VOP3P_vdst_src(instruction: str, context: Function, vdst: AccReg, src: VOP3_SRC32_d578c4) -> AccReg:
    context.add_inst(instruction, vdst, to_opr(src))
    return vdst

# v_accvgpr_read_b32             vdst,        vsrc
def VOP3P_vdst_vsrc(instruction: str, context: Function, vdst: VReg, vsrc: AccReg) -> VReg:
    context.add_inst(instruction, vdst, vsrc)
    return vdst

# VDST SRC0 SRC1 

# v_pk_add_f32                   vdst,        src0,         src1                       op_sel op_sel_hi
# vdst(64): v https://llvm.org/docs/AMDGPU/gfx940_vdst_bdb32f.html#amdgpu-synid-gfx940-vdst-bdb32f
# src0/1(64): v, s, flat_scratch, xnack_mask, vcc, ttmp, exec, vccz, execz, scc, constant https://llvm.org/docs/AMDGPU/gfx940_src_f73668.html#amdgpu-synid-gfx940-src-f73668

def VOP3P_vdst64_src64_src64_opsel(instruction: str, context: Function, vdst: VOP_VDST64_bdb32f, src0: VOP3_SRC64_f73668, src1: VOP3_SRC64_f73668, op_sel: OpSel | None = None, op_sel_hi: OpSel | None = None) -> VOP_VDST64_bdb32f:
    assert_length(vdst, 2)
    assert_if_length(src0, 2)
    assert_if_length(src1, 2)
    context.add_inst(instruction, to_opr(vdst), to_opr(src0), to_opr(src1), to_opsel_mod(op_sel=op_sel, check_cnt=2), to_opsel_hi_mod(op_sel=op_sel_hi, check_cnt=2))
    return vdst

# vdst:89680f, src0:d95796, src1:d95796 op_sel, op_sel_hi (5 Instructions) v_pk_max_i16 v_pk_max_u16 v_pk_min_i16 v_pk_min_u16 v_pk_mul_lo_u16
# vdst32: v
# src0/1: v, s, flat_scratch, xnack_mask, vcc, ttmp, m0, exec, vccz, execz, scc, iconst, ival https://llvm.org/docs/AMDGPU/gfx940_src_d95796.html#amdgpu-synid-gfx940-src-d95796
def VOP3P_vdst32_src32_src32_int_opsel(instruction: str, context: Function, vdst: VOP_VDST32_89680f, src0: VOP3_SRC32_d95796, src1: VOP3_SRC32_d95796, op_sel: OpSel | None = None, op_sel_hi: OpSel | None = None) -> VOP_VDST32_89680f:
    context.add_inst(instruction, vdst, to_opr(src0), to_opr(src1), to_opsel_mod(op_sel=op_sel, check_cnt=2), to_opsel_hi_mod(op_sel=op_sel_hi, check_cnt=2))
    return vdst

# vdst:89680f, src0:d95796, src1:d95796 op_sel, op_sel_hi, clamp (4 Instructions) v_pk_add_i16 v_pk_add_u16 v_pk_sub_i16 v_pk_sub_u16
# vdst: Size: 1 dword: v
# src0: Size: 1 dword: v, s, flat_scratch, xnack_mask, vcc, ttmp, m0, exec, vccz, execz, scc, iconst, ival
def VOP3P_vdst32_src32_src32_int_opsel_clamp(instruction: str, context: Function, vdst: VOP_VDST32_89680f, src0: VOP3_SRC32_d95796, src1: VOP3_SRC32_d95796, op_sel: OpSel | None = None, op_sel_hi: OpSel | None = None, clamp: int | None = None) -> VOP_VDST32_89680f:
    context.add_inst(instruction, vdst, to_opr(src0), to_opr(src1), to_opsel_mod(op_sel=op_sel, check_cnt=2), to_opsel_hi_mod(op_sel=op_sel_hi, check_cnt=2), to_clamp_mod(clamp))
    return vdst

# v_pk_add_f16                   vdst,        src0,         src1                       op_sel op_sel_hi neg_lo neg_hi clamp
# src0/1: v, s, flat_scratch, xnack_mask, vcc, ttmp, m0, exec, vccz, execz, scc, constant https://llvm.org/docs/AMDGPU/gfx940_src_d578c4.html#amdgpu-synid-gfx940-src-d578c4
def VOP3P_vdst32_src32_src32_fp(instruction: str, context: Function, vdst: VOP_VDST32_89680f, src0: VOP3_SRC32_d578c4, src1: VOP3_SRC32_d578c4, op_sel: OpSel | None = None, op_sel_hi: OpSel | None = None, neg_lo: OpSel | None = None, neg_hi: OpSel | None = None, clamp: int | None = None) -> VOP_VDST32_89680f:
    context.add_inst(instruction, vdst, to_opr(src0), to_opr(src1), to_opsel_mod(op_sel=op_sel, check_cnt=2), to_opsel_hi_mod(op_sel=op_sel_hi, check_cnt=2), to_neg_lo_mod(neg_lo=neg_lo, check_cnt=2), to_neg_hi_mod(neg_hi=neg_hi, check_cnt=2), to_clamp_mod(clamp))
    return vdst

# VDST SRC0 SRC1 SRC2

# v_dot2_i32_i16                 vdst,        src0:i16x2,   src1:i16x2,   src2:i32     clamp
def VOP3P_vdst32_src32_src32_src32_fp_clamp(instruction: str, context: Function, vdst: VOP_VDST32_89680f, src0: VOP3_SRC32_d578c4, src1: VOP3_SRC32_d578c4, src2: VOP3_SRC32_d578c4, clamp: int | None = None) -> VOP_VDST32_89680f:
    context.add_inst(instruction, vdst, to_opr(src0), to_opr(src1), to_opr(src2), to_clamp_mod(clamp))
    return vdst

# v_pk_fma_f32                   vdst,        src0,         src1,         src2         op_sel op_sel_hi
# src0/1/2: v, s, flat_scratch, xnack_mask, vcc, ttmp, exec, vccz, execz, scc, constant https://llvm.org/docs/AMDGPU/gfx940_src_f73668.html#amdgpu-synid-gfx940-src-f73668
def VOP3P_vdst64_src64_src64_src64_fp_opsel(instruction: str, context: Function, vdst: VOP_VDST64_bdb32f, src0: VOP3_SRC64_f73668, src1: VOP3_SRC64_f73668, src2: VOP3_SRC64_f73668, op_sel: OpSel | None = None, op_sel_hi: OpSel | None = None) -> VOP_VDST64_bdb32f:
    assert_length(vdst, 2)
    assert_length(src0, 2)
    assert_length(src1, 2)
    assert_length(src2, 2)
    context.add_inst(instruction, to_opr(vdst), to_opr(src0), to_opr(src1), to_opr(src2), to_opsel_mod(op_sel=op_sel, check_cnt=3), to_opsel_hi_mod(op_sel=op_sel_hi, check_cnt=3))
    return vdst

# vdst:89680f, src0:d95796, src1:d95796, src2:d95796 op_sel, op_sel_hi, clamp (2 Instructions) v_pk_mad_i16 v_pk_mad_u16
# src0/1/2: v, s, flat_scratch, xnack_mask, vcc, ttmp, m0, exec, vccz, execz, scc, iconst, ival https://llvm.org/docs/AMDGPU/gfx940_src_d95796.html#amdgpu-synid-gfx940-src-d95796
def VOP3P_vdst32_src32_src32_src32_int_opsel_clamp(instruction: str, context: Function, vdst: VOP_VDST32_89680f, src0: VOP3_SRC32_d95796, src1: VOP3_SRC32_d95796, src2: VOP3_SRC32_d95796, op_sel: OpSel | None = None, op_sel_hi: OpSel | None = None, clamp: int | None = None) -> VOP_VDST32_89680f:
    context.add_inst(instruction, vdst, to_opr(src0), to_opr(src1), to_opr(src2), to_opsel_mod(op_sel=op_sel, check_cnt=3), to_opsel_hi_mod(op_sel=op_sel_hi, check_cnt=3), to_clamp_mod(clamp))
    return vdst

# v_dot2_f32_f16                 vdst,        src0:f16x2,   src1:f16x2,   src2:f32     neg_lo neg_hi clamp
# src0/1/2: https://llvm.org/docs/AMDGPU/gfx940_src_d578c4.html#amdgpu-synid-gfx940-src-d578c4
def VOP3P_vdst32_src32_src32_src32_fp_neg_clamp(instruction: str, context: Function, vdst: VOP_VDST32_89680f, src0: VOP3_SRC32_d578c4, src1: VOP3_SRC32_d578c4, src2: VOP3_SRC32_d578c4, neg_lo: OpSel | None = None, neg_hi: OpSel | None = None, clamp: int | None = None) -> VOP_VDST32_89680f:
    context.add_inst(instruction, vdst, to_opr(src0), to_opr(src1), to_opr(src2), to_neg_lo_mod(neg_lo=neg_lo, check_cnt=3), to_neg_hi_mod(neg_hi=neg_hi, check_cnt=3), to_clamp_mod(clamp))
    return vdst

# NOTE: v_fma_mix are NOT in gfx9, https://llvm.org/docs/AMDGPU/AMDGPUAsmGFX940.html#vop3p incorrect listing
# should be https://github.com/llvm/llvm-project/blob/main/llvm/docs/AMDGPU/AMDGPUAsmGFX900.rst
# v_mad_mix_f32                  vdst,        src0:m:fx,    src1:m:fx,    src2:m:fx    m_op_sel m_op_sel_hi clamp  https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-mad-mix-op-sel-hi
# v_mad_mixhi_f16                vdst,        src0:m:fx,    src1:m:fx,    src2:m:fx    m_op_sel m_op_sel_hi clamp
# v_mad_mixlo_f16                vdst,        src0:m:fx,    src1:m:fx,    src2:m:fx    m_op_sel m_op_sel_hi clamp
# src0/1/2: v, s, flat_scratch, xnack_mask, vcc, ttmp, m0, exec, vccz, execz, scc, constant https://llvm.org/docs/AMDGPU/gfx940_src_d578c4.html#amdgpu-synid-gfx940-src-d578c4
def VOP3P_vdst32_src32_src32_src32_fp_opsel_clamp(instruction: str, context: Function, vdst: VOP_VDST32_89680f, src0: VOP3_SRC32_d578c4, src1: VOP3_SRC32_d578c4, src2: VOP3_SRC32_d578c4, op_sel: OpSel | None = None, op_sel_hi: OpSel | None = None, clamp: int | None = None) -> VOP_VDST32_89680f:
    context.add_inst(instruction, vdst, to_opr(src0), to_opr(src1), to_opr(src2), to_opsel_mod(op_sel=op_sel, check_cnt=3), to_opsel_hi_mod(op_sel=op_sel_hi, check_cnt=3), to_clamp_mod(clamp))
    return vdst

# v_pk_fma_f16                   vdst,        src0,         src1,         src2         op_sel op_sel_hi neg_lo neg_hi clamp
# src0/1/2: https://llvm.org/docs/AMDGPU/gfx940_src_d578c4.html#amdgpu-synid-gfx940-src-d578c4
def VOP3P_vdst32_src32_src32_src32_fp_opsel_neg_clamp(instruction: str, context: Function, vdst: VOP_VDST32_89680f, src0: VOP3_SRC32_d578c4, src1: VOP3_SRC32_d578c4, src2: VOP3_SRC32_d578c4, op_sel: OpSel | None = None, op_sel_hi: OpSel | None = None, neg_lo: OpSel | None = None, neg_hi: OpSel | None = None, clamp: int | None = None) -> VOP_VDST32_89680f:
    context.add_inst(instruction, vdst, to_opr(src0), to_opr(src1), to_opr(src2), to_opsel_mod(op_sel=op_sel, check_cnt=3), to_opsel_hi_mod(op_sel=op_sel_hi, check_cnt=3), to_neg_lo_mod(neg_lo=neg_lo, check_cnt=3), to_neg_hi_mod(neg_hi=neg_hi, check_cnt=3), to_clamp_mod(clamp))
    return vdst

# ENC_VOP3P
def VOP3P(instruction: str) -> Tuple[FunctionType, str]:
    def prefix(prefix: str | tuple[str, ...]) -> bool:
        return instruction.startswith(prefix)
    def suffix(suffix: str | tuple[str, ...]) -> bool:
        return instruction.endswith(suffix)
    def eq(inst: str | tuple[str, ...]) -> bool:
        if isinstance(inst, str):
            return inst == instruction
        for s in inst:
            if s == instruction:
                return True
        return False
    
    if eq("v_accvgpr_write"):   # VDST SRC0
        return VOP3P_vdst_src, f"{instruction}_b32"
    if eq("v_accvgpr_read"):    # VDST VSRC0
        return VOP3P_vdst_vsrc, f"{instruction}_b32"
    
    # catch VDST SRC0 SRC1 SRC2 first, overlapped with VDST SRC0 SRC1
    if eq("v_pk_fma_f32"): # 1 inst
        return VOP3P_vdst64_src64_src64_src64_fp_opsel, instruction
    if eq("v_pk_fma_f16"): # 1 inst
        return VOP3P_vdst32_src32_src32_src32_fp_opsel_neg_clamp, instruction 
    if eq(("v_pk_mad_i16", "v_pk_mad_u16")): # 2 inst
        return VOP3P_vdst32_src32_src32_src32_int_opsel_clamp, instruction
    if prefix("v_dot"):
        if suffix("_f32_f16"): # v_dot2_f32_f16
            return VOP3P_vdst32_src32_src32_src32_fp_neg_clamp, instruction 
        else: # 6 inst v_dot2_i32_i16, v_dot8_i32_i4, v_dot4_i32_i8, v_dot2_u32_u16, v_dot8_u32_u4, v_dot4_u32_u8
            return VOP3P_vdst32_src32_src32_src32_fp_clamp, instruction
    if prefix("v_mad_mix"): # 3 inst: v_mad_mix_f32, v_mad_mixhi_f16 v_mad_mixlo_f16
        return VOP3P_vdst32_src32_src32_src32_fp_opsel_clamp, instruction
    
    # # VDST SRC0 SRC1 
    if prefix("v_pk_"):
        if suffix(("_f32", "_b32")): # 3 inst: v_pk_add_f32, v_pk_mov_b32, v_pk_mul_f32
            return VOP3P_vdst64_src64_src64_opsel, instruction # no suffix
        if suffix("_f16"): # 4 inst op_sel op_sel_hi neg_lo neg_hi clamp
            return VOP3P_vdst32_src32_src32_fp, instruction # v_pk_add_f16
        if prefix(("v_pk_add_", "v_pk_sub_")): # 4 inst: v_pk_add/sub_i/u16 op_sel op_sel_hi clamp
            return VOP3P_vdst32_src32_src32_int_opsel_clamp, instruction
        return VOP3P_vdst32_src32_src32_int_opsel, instruction # 8 inst, v_pk_ashrrev_i16, v_pk_max_i16, v_pk_mul_lo_u16
    
    raise ValueError(f"Unsupported instruction {instruction} for VOP3P encoding")

#################################################################################################
#### VOP3P MFMA https://llvm.org/docs/AMDGPU/AMDGPUAsmGFX940.html#vop3p
#################################################################################################

type VOP3P_MFMA_VDST = Sequence[VReg] | Sequence[AccReg] # v, a https://llvm.org/docs/AMDGPU/gfx940_vdst_0f48d1.html#amdgpu-synid-gfx940-vdst-0f48d1
type VOP3P_MFMA_VSRC = Sequence[VReg] | Sequence[AccReg] # v, a https://llvm.org/docs/AMDGPU/gfx940_vsrc_9ad749.html#amdgpu-synid-gfx940-vsrc-9ad749
type VOP3P_MFMA_VSRC32 = VReg | AccReg
type VOP3P_MFMA_SRC = Sequence[VReg] | Sequence[AccReg] | IConstLit | IConstEnum | FConst # v, a, iconst, fconst https://llvm.org/docs/AMDGPU/gfx940_src_64ea89.html#amdgpu-synid-gfx940-src-64ea89

class MfmaNegMod(SelectMod): # https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-mfma-neg
    def __init__(self, op_sel: list[int]) -> None:
        super().__init__("neg", op_sel, check_cnt=3)
def to_mfma_neg_mod(neg: OpSel | None,) -> MfmaNegMod | None:
    if neg:
        return MfmaNegMod(op_sel=neg)
    return None

class CbszMod(Mod): # https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-cbsz
    def __init__(self, cbsz: int) -> None:
        super().__init__("cbsz")
        self.cbsz: int = cbsz
    def eval(self) -> str:
        assert 0 <= self.cbsz < 8, f"cbsz:{self.cbsz} must be in range [0..7]"
        return f"cbsz:{self.cbsz}"
def to_cbsz_mod(cbsz: int | None) -> CbszMod | None:
    if cbsz != None:
        return CbszMod(cbsz=cbsz)
    return None

class AbidMod(Mod): # https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-abid
    def __init__(self, abid: int) -> None:
        super().__init__("abid")
        self.abid: int = abid
    def eval(self) -> str:
        assert 0 <= self.abid < 8, f"abid:{self.abid} must be in range [0..7]"
        return f"abid:{self.abid}"
def to_abid_mod(abid: int | None) -> AbidMod | None:
    if abid != None:
        return AbidMod(abid=abid)
    return None

class BlgpMod(Mod): # https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-blgp
    def __init__(self, blgp: int) -> None:
        super().__init__("blgp")
        self.blgp: int = blgp
    def eval(self) -> str:
        assert 0 <= self.blgp < 8, f"abid:{self.blgp} must be in range [0..7]"
        return f"blgp:{self.blgp}"
def to_blgp_mod(blgp: int | None) -> BlgpMod | None:
    if blgp != None:
        return BlgpMod(blgp=blgp)
    return None

# VDST VSRC0 VSRC1 SRC2

# v_mfma_f64_4x4x4_4b_f64        vdst,        vsrc0,        vsrc1,        src2         cbsz abid neg
# v_mfma_f32_16x16x1_4b_f32      vdst:f32x16, vsrc0,        vsrc1,        src2:f32x16  cbsz abid blgp
# dst_dim = len of vdst and src2 (accum), src_dim = len of vsrc0, vsrc1
def impl_VOP3P_MFMA_vdst_vsrc_vsrc_src(instruction: str, context: Function, dst_dim: int, src_dim: int, vdst: VOP3P_MFMA_VDST, vsrc0: VOP3P_MFMA_VSRC | VOP3P_MFMA_VSRC32, vsrc1: VOP3P_MFMA_VSRC | VOP3P_MFMA_VSRC32, src2: VOP3P_MFMA_SRC, cbsz: int | None = None, abid: int | None = None, blgp: int | None = None, neg: OpSel | None = None) -> VOP3P_MFMA_VDST:
    assert_length(operand=vdst, length=dst_dim)
    assert_if_length(operand=vsrc0, length=src_dim)
    assert_if_length(operand=vsrc1, length=src_dim)
    assert_if_length(operand=src2, length=dst_dim)
    context.add_inst(instruction, to_opr(vdst), to_opr(vsrc0), to_opr(vsrc1), to_opr(src2), to_cbsz_mod(cbsz=cbsz), to_abid_mod(abid=abid), to_blgp_mod(blgp=blgp), to_mfma_neg_mod(neg=neg))
    return vdst

## vdst2 vsrc2 vsrc2 src2
# v_mfma_f64_4x4x4_4b_f64        vdst,        vsrc0,        vsrc1,        src2         cbsz abid neg
def VOP3P_MFMA_vdst2_vsrc2_vsrc2_src2_cbsz_abid_neg(instruction: str, context: Function, vdst: VOP3P_MFMA_VDST, vsrc0: VOP3P_MFMA_VSRC, vsrc1: VOP3P_MFMA_VSRC, src2: VOP3P_MFMA_SRC, cbsz: int | None = None, abid: int | None = None, neg: OpSel | None = None) -> VOP3P_MFMA_VDST:
    return impl_VOP3P_MFMA_vdst_vsrc_vsrc_src(instruction=instruction, context=context, dst_dim=2, src_dim=2, vdst=vdst, vsrc0=vsrc0, vsrc1=vsrc1, src2=src2, cbsz=cbsz, abid=abid, blgp=None, neg=neg)

## vdst4 vsrc1 vsrc1 src4
# v_mfma_f32_16x16x4_f32 .. v_mfma_i32_4x4x4i8
def VOP3P_MFMA_vdst4_vsrc1_vsrc1_src4_cbsz_abid_blgp(instruction: str, context: Function, vdst: VOP3P_MFMA_VDST, vsrc0: VOP3P_MFMA_VSRC32, vsrc1: VOP3P_MFMA_VSRC32, src2: VOP3P_MFMA_SRC, cbsz: int | None = None, abid: int | None = None, blgp: int | None = None) -> VOP3P_MFMA_VDST:
    return impl_VOP3P_MFMA_vdst_vsrc_vsrc_src(instruction=instruction, context=context, dst_dim=4, src_dim=1, vdst=vdst, vsrc0=vsrc0, vsrc1=vsrc1, src2=src2, cbsz=cbsz, abid=abid, blgp=blgp, neg=None)

## vdst4 vsrc2 vsrc2 src4
# v_mfma_f32_16x16x16_bf16 .. v_mfma_f32_16x16x32_fp8_fp8
def VOP3P_MFMA_vdst4_vsrc2_vsrc2_src4_cbsz_abid_blgp(instruction: str, context: Function, vdst: VOP3P_MFMA_VDST, vsrc0: VOP3P_MFMA_VSRC, vsrc1: VOP3P_MFMA_VSRC, src2: VOP3P_MFMA_SRC, cbsz: int | None = None, abid: int | None = None, blgp: int | None = None) -> VOP3P_MFMA_VDST:
    return impl_VOP3P_MFMA_vdst_vsrc_vsrc_src(instruction=instruction, context=context, dst_dim=4, src_dim=2, vdst=vdst, vsrc0=vsrc0, vsrc1=vsrc1, src2=src2, cbsz=cbsz, abid=abid, blgp=blgp, neg=None)

## vdst8 vsrc2 vsrc2 src8
# v_mfma_f64_16x16x4_f64        vdst,        vsrc0,        vsrc1,        src2         cbsz abid neg
def VOP3P_MFMA_vdst8_vsrc2_vsrc2_src8_cbsz_abid_neg(instruction: str, context: Function, vdst: VOP3P_MFMA_VDST, vsrc0: VOP3P_MFMA_VSRC, vsrc1: VOP3P_MFMA_VSRC, src2: VOP3P_MFMA_SRC, cbsz: int | None = None, abid: int | None = None, neg: OpSel | None = None) -> VOP3P_MFMA_VDST:
    return impl_VOP3P_MFMA_vdst_vsrc_vsrc_src(instruction=instruction, context=context, dst_dim=8, src_dim=2, vdst=vdst, vsrc0=vsrc0, vsrc1=vsrc1, src2=src2, cbsz=cbsz, abid=abid, blgp=None, neg=neg)

# vdst16 vsrc1 vsrc1 src16
# v_mfma_f32_16x16x1_4b_f32      vdst:f32x16, vsrc0,        vsrc1,        src2:f32x16  cbsz abid blgp
# v_mfma_f32_32x32x2_f32         vdst:f32x16, vsrc0,        vsrc1,        src2:f32x16  cbsz abid blgp
def VOP3P_MFMA_vdst16_vsrc1_vsrc1_src16_cbsz_abid_blgp(instruction: str, context: Function, vdst: VOP3P_MFMA_VDST, vsrc0: VOP3P_MFMA_VSRC32, vsrc1: VOP3P_MFMA_VSRC32, src2: VOP3P_MFMA_SRC, cbsz: int | None = None, abid: int | None = None, blgp: int | None = None) -> VOP3P_MFMA_VDST:
    return impl_VOP3P_MFMA_vdst_vsrc_vsrc_src(instruction=instruction, context=context, dst_dim=16, src_dim=1, vdst=vdst, vsrc0=vsrc0, vsrc1=vsrc1, src2=src2, cbsz=cbsz, abid=abid, blgp=blgp, neg=None)

# vdst16 vsrc2 vsrc2 src16
# v_mfma_f32_16x16x4_4b_bf16 .. v_mfma_f32_32x32x8bf16_1k .. v_mfma_f32_32x32x16_bf8_bf8
def VOP3P_MFMA_vdst16_vsrc2_vsrc2_src16_cbsz_abid_blgp(instruction: str, context: Function, vdst: VOP3P_MFMA_VDST, vsrc0: VOP3P_MFMA_VSRC, vsrc1: VOP3P_MFMA_VSRC, src2: VOP3P_MFMA_SRC, cbsz: int | None = None, abid: int | None = None, blgp: int | None = None) -> VOP3P_MFMA_VDST:
    return impl_VOP3P_MFMA_vdst_vsrc_vsrc_src(instruction=instruction, context=context, dst_dim=16, src_dim=2, vdst=vdst, vsrc0=vsrc0, vsrc1=vsrc1, src2=src2, cbsz=cbsz, abid=abid, blgp=blgp, neg=None)

## vdst32 vsrc1 vsrc1 src32
# v_mfma_f32_32x32x1_2b_f32      vdst:f32x32, vsrc0,        vsrc1,        src2:f32x32  cbsz abid blgp
# v_mfma_f32_32x32x1f32          vdst:f32x32, vsrc0,        vsrc1,        src2:f32x32  cbsz abid blgp
# v_mfma_i32_32x32x4_2b_i8       vdst:i32x32, vsrc0:i8x4,   vsrc1:i8x4,   src2:i32x32  cbsz abid blgp
# v_mfma_i32_32x32x4i8           vdst:i32x32, vsrc0:i8x4,   vsrc1:i8x4,   src2:i32x32  cbsz abid blgp
def VOP3P_MFMA_vdst32_vsrc1_vsrc1_src32_cbsz_abid_blgp(instruction: str, context: Function, vdst: VOP3P_MFMA_VDST, vsrc0: VOP3P_MFMA_VSRC32, vsrc1: VOP3P_MFMA_VSRC32, src2: VOP3P_MFMA_SRC, cbsz: int | None = None, abid: int | None = None, blgp: int | None = None) -> VOP3P_MFMA_VDST:
    return impl_VOP3P_MFMA_vdst_vsrc_vsrc_src(instruction=instruction, context=context, dst_dim=32, src_dim=1, vdst=vdst, vsrc0=vsrc0, vsrc1=vsrc1, src2=src2, cbsz=cbsz, abid=abid, blgp=blgp, neg=None)

## vdst32 vsrc2 vsrc2 src32
# v_mfma_f32_32x32x4_2b_bf16 .. v_mfma_f32_32x32x4f16
def VOP3P_MFMA_vdst32_vsrc2_vsrc2_src32_cbsz_abid_blgp(instruction: str, context: Function, vdst: VOP3P_MFMA_VDST, vsrc0: VOP3P_MFMA_VSRC, vsrc1: VOP3P_MFMA_VSRC, src2: VOP3P_MFMA_SRC, cbsz: int | None = None, abid: int | None = None, blgp: int | None = None) -> VOP3P_MFMA_VDST:
    return impl_VOP3P_MFMA_vdst_vsrc_vsrc_src(instruction=instruction, context=context, dst_dim=32, src_dim=2, vdst=vdst, vsrc0=vsrc0, vsrc1=vsrc1, src2=src2, cbsz=cbsz, abid=abid, blgp=blgp, neg=None)

# VDST VSRC0 VSRC1 VSRC2

## vdst4 vsrc2 vrsc4 vsrc1
# v_smfmac_f32_16x16x32_bf16     vdst:f32x4,  vsrc0:bf16x4, vsrc1:bf16x8, vsrc2:b32    cbsz abid
def VOP3P_SMFMAC_vdst4_vsrc2_vsrc4_vsrc1(instruction: str, context: Function, vdst: VOP3P_MFMA_VDST, vsrc0: VOP3P_MFMA_VSRC, vsrc1: VOP3P_MFMA_VSRC, vsrc2: VReg, cbsz: int | None = None, abid: int | None = None) -> VOP3P_MFMA_VDST:
    assert_length(operand=vdst, length=4)
    assert_length(operand=vsrc0, length=2)
    assert_length(operand=vsrc1, length=4)
    context.add_inst(instruction, to_opr(vdst), to_opr(vsrc0), to_opr(vsrc1), to_opr(vsrc2), to_cbsz_mod(cbsz=cbsz), to_abid_mod(abid=abid))
    return vdst

## vdst16 vsrc2 vrsc4 vsrc1
# v_smfmac_f32_32x32x16_bf16     vdst:f32x16, vsrc0:bf16x4, vsrc1:bf16x8, vsrc2:b32    cbsz abid
def VOP3P_SMFMAC_vdst16_vsrc2_vsrc4_vsrc1(instruction: str, context: Function, vdst: VOP3P_MFMA_VDST, vsrc0: VOP3P_MFMA_VSRC, vsrc1: VOP3P_MFMA_VSRC, vsrc2: VReg, cbsz: int | None = None, abid: int | None = None) -> VOP3P_MFMA_VDST:
    assert_length(operand=vdst, length=16)
    assert_length(operand=vsrc0, length=2)
    assert_length(operand=vsrc1, length=4)
    context.add_inst(instruction, to_opr(vdst), to_opr(vsrc0), to_opr(vsrc1), to_opr(vsrc2), to_cbsz_mod(cbsz=cbsz), to_abid_mod(abid=abid))
    return vdst

# VOP3P_MFMA
def VOP3P_MFMA(instruction: str) -> Tuple[FunctionType, str]:
    def prefix(prefix: str | tuple[str, ...]) -> bool:
        return instruction.startswith(prefix)
    def eq(inst: str | tuple[str, ...]) -> bool:
        if isinstance(inst, str):
            return inst == instruction
        for s in inst:
            if s == instruction:
                return True
        return False
    
    if prefix("v_mfma_"): # 61 inst
        if eq("v_mfma_f64_4x4x4_4b_f64"): # 2 inst: vdst2 vsrc2 vsrc2 src2
            return VOP3P_MFMA_vdst2_vsrc2_vsrc2_src2_cbsz_abid_neg, instruction
        if eq(("v_mfma_f32_16x16x4_f32","v_mfma_f32_4x4x1_16b_f32", "v_mfma_i32_4x4x4_16b_i8")): # 6 inst: vdst4 vsrc1 vsrc1 src4
            return VOP3P_MFMA_vdst4_vsrc1_vsrc1_src4_cbsz_abid_blgp, instruction
        if eq("v_mfma_i32_16x16x32_i8"): # 2 inst: vdst4 vrsc2 vsrc2 src4 (int)
            return VOP3P_MFMA_vdst4_vsrc2_vsrc2_src4_cbsz_abid_blgp, instruction
        if eq(("v_mfma_f32_16x16x16_bf16", "v_mfma_f32_4x4x4_16b_bf16", "v_mfma_f32_16x16x32_bf8_bf8", "v_mfma_f32_16x16x32_bf8_fp8", "v_mfma_f32_16x16x16_f16","v_mfma_f32_4x4x4_16b_f16", "v_mfma_f32_16x16x8_xf32", "v_mfma_f32_16x16x32_fp8_bf8", "v_mfma_f32_16x16x32_fp8_fp8")):
            return VOP3P_MFMA_vdst4_vsrc2_vsrc2_src4_cbsz_abid_blgp, instruction # 16 inst: vdst4 vsrc2 vsrc2 src4
        if eq("v_mfma_f64_16x16x4_f64"): # 2 inst: vdst8 vsrc2 vsrc2 src8
            return VOP3P_MFMA_vdst8_vsrc2_vsrc2_src8_cbsz_abid_neg, instruction
        if eq("v_mfma_i32_16x16x4_4b_i8"): # 2 inst: vdst16 vsrc1 vsrc1 src16
            return VOP3P_MFMA_vdst16_vsrc1_vsrc1_src16_cbsz_abid_blgp, instruction
        if eq(("v_mfma_f32_16x16x1_4b_f32", "v_mfma_f32_32x32x2_f32")): # 4 inst: vdst16 vsrc1 vsrc1 src16
            return VOP3P_MFMA_vdst16_vsrc1_vsrc1_src16_cbsz_abid_blgp, instruction
        if eq("v_mfma_i32_32x32x16_i8"): # 2 inst: vdst16 vsrc2 vsrc2 src16 (int)
            return VOP3P_MFMA_vdst16_vsrc2_vsrc2_src16_cbsz_abid_blgp, instruction
        if eq(("v_mfma_f32_16x16x4_4b_bf16", "v_mfma_f32_32x32x8_bf16", "v_mfma_f32_32x32x16_bf8_bf8", "v_mfma_f32_32x32x16_bf8_fp8", "v_mfma_f32_16x16x4_4b_f16", "v_mfma_f32_32x32x8_f16", "v_mfma_f32_32x32x4_xf32", "v_mfma_f32_32x32x16_fp8_bf8", "v_mfma_f32_32x32x16_fp8_fp8")):
            return VOP3P_MFMA_vdst16_vsrc2_vsrc2_src16_cbsz_abid_blgp, instruction # 16 inst: vdst16 vsrc2 vsrc2 src16
        if eq(("v_mfma_f32_32x32x1_2b_f32", "v_mfma_i32_32x32x4_2b_i8")): # 4 inst: vdst32 vsrc1 vsrc1 src32
            return VOP3P_MFMA_vdst32_vsrc1_vsrc1_src32_cbsz_abid_blgp, instruction
        if eq(("v_mfma_f32_32x32x4_2b_bf16", "v_mfma_f32_32x32x4_2b_f16")): # 5 inst: vdst32 vsrc2 vsrc2 src32
            return VOP3P_MFMA_vdst32_vsrc2_vsrc2_src32_cbsz_abid_blgp, instruction
        
    if prefix(("v_smfmac_f32_16x16", "v_smfmac_i32_16x16")): # 14 inst: vdst4 vsrc2 vrsc4 vsrc1
        return VOP3P_SMFMAC_vdst4_vsrc2_vsrc4_vsrc1, instruction
    if prefix(("v_smfmac_f32_32x32", "v_smfmac_i32_32x32")): # 14 inst: vdst16 vsrc2 vrsc4 vsrc1
        return VOP3P_SMFMAC_vdst16_vsrc2_vsrc4_vsrc1, instruction

    raise ValueError(f"Unsupported instruction {instruction} for VOP3P_MFMA encoding")

#################################################################################################
#### VOPC https://llvm.org/docs/AMDGPU/AMDGPUAsmGFX940.html#vopc
#################################################################################################

# vcc:None, src0:e1561c, vsrc1:6802ce:b32 (4 Instructions) v_cmp_class_f16 v_cmp_class_f32 v_cmpx_class_f16 v_cmpx_class_f32
# vcc:None, src0:e1561c, vsrc1:6802ce (96 Instructions) v_cmp_eq_f16 .. v_cmpx_u_f32
# vcc:None, src0:56ed80, vsrc1:6802ce:b32 (2 Instructions) v_cmp_class_f64 v_cmpx_class_f64
# vcc:None, src0:56ed80, vsrc1:fd235e (64 Instructions) v_cmp_eq_f64 .. v_cmpx_u_f64
# vcc:None, src0:4de5c6, vsrc1:6802ce (32 Instructions) v_cmp_eq_i16 .. v_cmpx_t_u16
# sdst:a319e6, src0:d578c4, src1:d578c4:m src0_sel, src1_sel (2 Instructions) v_cmpx_class_f16_sdwa v_cmpx_class_f32_sdwa
# sdst:a319e6, src0:d578c4, src1:d578c4 src0_sel, src1_sel (48 Instructions) v_cmpx_eq_f16_sdwa .. v_cmpx_u_f32_sdwa
# sdst:718cc4, src0:d578c4, src1:d578c4:m src0_sel, src1_sel (2 Instructions) v_cmp_class_f16_sdwa v_cmp_class_f32_sdwa
# sdst:718cc4, src0:d578c4, src1:d578c4 src0_sel, src1_sel (48 Instructions) v_cmp_eq_f16_sdwa .. v_cmp_u_f32_sdwa
# sdst:718cc4, src0:d95796, src1:d95796 src0_sel, src1_sel (16 Instructions) v_cmp_eq_i16_sdwa .. v_cmp_t_u16_sdwa
# sdst:a319e6, src0:d95796, src1:d95796 src0_sel, src1_sel (16 Instructions) v_cmpx_eq_i16_sdwa .. v_cmpx_t_u16_sdwa

# vcc:None, src0:e1561c, vsrc1:6802ce:b32 (4 Instructions) v_cmp_class_f16 v_cmp_class_f32 v_cmpx_class_f16 v_cmpx_class_f32
# vcc:None, src0:e1561c, vsrc1:6802ce (96 Instructions) v_cmp_eq_f16 .. v_cmpx_u_f32
# vcc: Size: 2 dwords: vcc
# src0: Size: 1 dword: v, s, flat_scratch, xnack_mask, vcc, ttmp, m0, exec, vccz, execz, scc, constant, literal
# vsrc1: Size: 1 dword: v
def VOPC_vcc_src0_e1561c_vsrc1_6802ce(instruction: str, context: Function, vcc: Vcc, src0: VOP_SRC32_e1561c, vsrc1: VOP_VSRC32_6802ce) -> Vcc:
    context.add_inst(instruction, vcc, to_opr(src0), vsrc1)
    return vcc

# vcc:None, src0:56ed80, vsrc1:6802ce:b32 (2 Instructions) v_cmp_class_f64 v_cmpx_class_f64
# vcc: Size: 2 dwords: vcc
# src0: Size: 2 dwords: v, s, flat_scratch, xnack_mask, vcc, ttmp, exec, vccz, execz, scc, constant, literal
# vsrc1: Size: 1 dword: v
def VOPC_vcc_src0_56ed80_vsrc1_6802ce(instruction: str, context: Function, vcc: Vcc, src0: VOP_SRC64_56ed80, vsrc1: VOP_VSRC32_6802ce) -> Vcc:
    assert_if_length(src0, 2)
    context.add_inst(instruction, vcc, to_opr(src0), vsrc1)
    return vcc

# vcc:None, src0:56ed80, vsrc1:fd235e (64 Instructions) v_cmp_eq_f64 .. v_cmpx_u_f64
# vcc: Size: 2 dwords: vcc
# src0: Size: 2 dwords: v, s, flat_scratch, xnack_mask, vcc, ttmp, exec, vccz, execz, scc, constant, literal
# vsrc1: Size: 2 dwords: v
def VOPC_vcc_src0_56ed80_vsrc1_fd235e(instruction: str, context: Function, vcc: Vcc, src0: VOP_SRC64_56ed80, vsrc1: VOP_VSRC64_fd235e) -> Vcc:
    assert_if_length(src0, 2)
    assert_length(vsrc1, 2)
    context.add_inst(instruction, vcc, to_opr(src0), to_opr(vsrc1))
    return vcc

# vcc:None, src0:4de5c6, vsrc1:6802ce (32 Instructions) v_cmp_eq_i16 .. v_cmpx_t_u16
# vcc: Size: 2 dwords: vcc
# src0: Size: 1 dword: v, s, flat_scratch, xnack_mask, vcc, ttmp, m0, exec, vccz, execz, scc, iconst, ival, literal
# vsrc1: Size: 1 dword: v
def VOPC_vcc_src0_4de5c6_vsrc1_6802ce(instruction: str, context: Function, vcc: Vcc, src0: VOP_SRC32_4de5c6, vsrc1: VOP_VSRC32_6802ce) -> Vcc:
    context.add_inst(instruction, vcc, to_opr(src0), vsrc1)
    return vcc

#### VOPC SDWA:

# sdst:a319e6, src0:d578c4, src1:d578c4:m src0_sel, src1_sel (2 Instructions) v_cmpx_class_f16_sdwa v_cmpx_class_f32_sdwa
# sdst:a319e6, src0:d578c4, src1:d578c4 src0_sel, src1_sel (48 Instructions) v_cmpx_eq_f16_sdwa .. v_cmpx_u_f32_sdwa
# sdst: Size: 2 dwords: s, flat_scratch, xnack_mask, vcc, ttmp, exec
# src0/1: Size: 1 dword: v, s, flat_scratch, xnack_mask, vcc, ttmp, m0, exec, vccz, execz, scc, constant
def VOPC_sdst64_a319e6_src0_d578c4_src1_d578c4_src0_sel_src1_sel(instruction: str, context: Function, sdst: SOP_SDST64_a319e6, src0: VOP_SRC32_d578c4, src1: VOP_SRC32_d578c4, src0_sel: Select | None = None, src1_sel: Select | None = None) -> SOP_SDST64_a319e6:
    assert_length(sdst, 2)
    context.add_inst(instruction, to_opr(sdst), to_opr(src0), to_opr(src1), to_src0sel_mod(src0_sel), to_src1sel_mod(src1_sel))
    return sdst

# sdst:718cc4, src0:d578c4, src1:d578c4:m src0_sel, src1_sel (2 Instructions) v_cmp_class_f16_sdwa v_cmp_class_f32_sdwa
# sdst:718cc4, src0:d578c4, src1:d578c4 src0_sel, src1_sel (48 Instructions) v_cmp_eq_f16_sdwa .. v_cmp_u_f32_sdwa
# sdst: Size: 2 dwords: s, flat_scratch, xnack_mask, vcc, ttmp
# src0/1: Size: 1 dword: v, s, flat_scratch, xnack_mask, vcc, ttmp, m0, exec, vccz, execz, scc, constant
def VOPC_sdst64_718cc4_src0_d578c4_src1_d578c4_src0_sel_src1_sel(instruction: str, context: Function, sdst: SOP_SDST64_718cc4, src0: VOP_SRC32_d578c4, src1: VOP_SRC32_d578c4, src0_sel: Select | None = None, src1_sel: Select | None = None) -> SOP_SDST64_a319e6:
    assert_length(sdst, 2)
    context.add_inst(instruction, to_opr(sdst), to_opr(src0), to_opr(src1), to_src0sel_mod(src0_sel), to_src1sel_mod(src1_sel))
    return sdst

# sdst:718cc4, src0:d95796, src1:d95796 src0_sel, src1_sel (16 Instructions) v_cmp_eq_i16_sdwa .. v_cmp_t_u16_sdwa
# sdst: Size: 2 dwords: s, flat_scratch, xnack_mask, vcc, ttmp
# src0/1: Size: 1 dword: v, s, flat_scratch, xnack_mask, vcc, ttmp, m0, exec, vccz, execz, scc, iconst, ival
def VOPC_sdst64_718cc4_src0_d95796_src1_d95796_src0_sel_src1_sel(instruction: str, context: Function, sdst: SOP_SDST64_718cc4, src0: VOP_SRC32_d95796, src1: VOP_SRC32_d95796, src0_sel: Select | None = None, src1_sel: Select | None = None) -> SOP_SDST64_a319e6:
    assert_length(sdst, 2)
    context.add_inst(instruction, to_opr(sdst), to_opr(src0), to_opr(src1), to_src0sel_mod(src0_sel), to_src1sel_mod(src1_sel))
    return sdst

# sdst:a319e6, src0:d95796, src1:d95796 src0_sel, src1_sel (16 Instructions) v_cmpx_eq_i16_sdwa .. v_cmpx_t_u16_sdwa
# sdst: Size: 2 dwords: s, flat_scratch, xnack_mask, vcc, ttmp, exec
# src0/1: Size: 1 dword: v, s, flat_scratch, xnack_mask, vcc, ttmp, m0, exec, vccz, execz, scc, iconst, ival
def VOPC_sdst64_a319e6_src0_d95796_src1_d95796_src0_sel_src1_sel(instruction: str, context: Function, sdst: SOP_SDST64_a319e6, src0: VOP_SRC32_d95796, src1: VOP_SRC32_d95796, src0_sel: Select | None = None, src1_sel: Select | None = None) -> SOP_SDST64_a319e6:
    assert_length(sdst, 2)
    context.add_inst(instruction, to_opr(sdst), to_opr(src0), to_opr(src1), to_src0sel_mod(src0_sel), to_src1sel_mod(src1_sel))
    return sdst

def VOPC_sdwa(instruction: str) -> Tuple[FunctionType, str]:
    def prefix(prefix: str | tuple[str, ...]) -> bool:
        return instruction.startswith(prefix)
    def suffix(suffix: str | tuple[str, ...]) -> bool:
        return instruction.endswith(suffix)

    if prefix("v_cmpx_"):
        # sdst:a319e6, src0:d578c4, src1:d578c4:m src0_sel, src1_sel (2 Instructions) v_cmpx_class_f16_sdwa v_cmpx_class_f32_sdwa
        # sdst:a319e6, src0:d578c4, src1:d578c4 src0_sel, src1_sel (48 Instructions) v_cmpx_eq_f16_sdwa .. v_cmpx_u_f32_sdwa
        if suffix(("_f16_sdwa", "_f32_sdwa", "_i32_sdwa", "_u32_sdwa")):
            return VOPC_sdst64_a319e6_src0_d578c4_src1_d578c4_src0_sel_src1_sel, instruction
        if suffix(("_i16_sdwa", "_u16_sdwa")): # sdst:a319e6, src0:d95796, src1:d95796 src0_sel, src1_sel (16 Instructions) v_cmpx_eq_i16_sdwa .. v_cmpx_t_u16_sdwa
            return VOPC_sdst64_a319e6_src0_d95796_src1_d95796_src0_sel_src1_sel, instruction
        raise ValueError(f"Unsupported instruction {instruction} for VOPC_VOP_SDWA_SDST_ENC encoding")

    if prefix("v_cmp_"):
        # sdst:718cc4, src0:d578c4, src1:d578c4:m src0_sel, src1_sel (2 Instructions) v_cmp_class_f16_sdwa v_cmp_class_f32_sdwa
        # sdst:718cc4, src0:d578c4, src1:d578c4 src0_sel, src1_sel (48 Instructions) v_cmp_eq_f16_sdwa .. v_cmp_u_f32_sdwa
        if suffix(("_f16_sdwa", "_f32_sdwa", "_i32_sdwa", "_u32_sdwa")):
            return VOPC_sdst64_718cc4_src0_d578c4_src1_d578c4_src0_sel_src1_sel, instruction
        if suffix(("_i16_sdwa", "_u16_sdwa")): # sdst:718cc4, src0:d95796, src1:d95796 src0_sel, src1_sel (16 Instructions) v_cmp_eq_i16_sdwa .. v_cmp_t_u16_sdwa
            return VOPC_sdst64_718cc4_src0_d95796_src1_d95796_src0_sel_src1_sel, instruction
        raise ValueError(f"Unsupported instruction {instruction} for VOPC_VOP_SDWA_SDST_ENC encoding")

    raise ValueError(f"Unsupported instruction {instruction} for VOPC_VOP_SDWA_SDST_ENC encoding")

def VOPC(instruction: str) -> Tuple[FunctionType, str]:
    def prefix(prefix: str | tuple[str, ...]) -> bool:
        return instruction.startswith(prefix)
    def suffix(suffix: str | tuple[str, ...]) -> bool:
        return instruction.endswith(suffix)
    
    # vcc:None, src0:e1561c, vsrc1:6802ce:b32 (4 Instructions) v_cmp_class_f16 v_cmp_class_f32 v_cmpx_class_f16 v_cmpx_class_f32
    # vcc:None, src0:e1561c, vsrc1:6802ce (96 Instructions) v_cmp_eq_f16 .. v_cmpx_u_f32
    if prefix(("v_cmp_", "v_cmpx_")) and suffix(("_f16", "_f32", "_i32", "_u32")):
        return VOPC_vcc_src0_e1561c_vsrc1_6802ce, instruction

    # vcc:None, src0:56ed80, vsrc1:6802ce:b32 (2 Instructions) v_cmp_class_f64 v_cmpx_class_f64
    if instruction == "v_cmp_class_f64" or instruction == "v_cmpx_class_f64":
        return VOPC_vcc_src0_56ed80_vsrc1_6802ce, instruction

    # vcc:None, src0:56ed80, vsrc1:fd235e (64 Instructions) v_cmp_eq_f64 .. v_cmpx_u_f64
    if prefix(("v_cmp_", "v_cmpx_")) and suffix(("_f64", "_i64", "_u64")):
        return VOPC_vcc_src0_56ed80_vsrc1_fd235e, instruction

    # vcc:None, src0:4de5c6, vsrc1:6802ce (32 Instructions) v_cmp_eq_i16 .. v_cmpx_t_u16
    if prefix(("v_cmp_", "v_cmpx_")) and suffix(("_i16", "_u16")):
        return VOPC_vcc_src0_4de5c6_vsrc1_6802ce, instruction

    raise ValueError(f"Unsupported instruction {instruction} for VOPC encoding")

#################################################################################################
#### MUBUF https://llvm.org/docs/AMDGPU/AMDGPUAsmGFX940.html#mubuf
#################################################################################################

# https://www.amd.com/content/dam/amd/en/documents/instinct-tech-docs/instruction-set-architectures/amd-instinct-mi300-cdna3-instruction-set-architecture.pdf
# 12.13 MUBUF

type BUF_VDATA32 = VReg | AccReg
type BUF_VDATA2 = Sequence[VReg] | Sequence[AccReg]
type BUF_VDATA3 = Sequence[VReg] | Sequence[AccReg]
type BUF_VDATA4 = Sequence[VReg] | Sequence[AccReg]
type BUF_VADDR = VReg | Sequence[VReg] | Off
"""
This is an optional operand which may specify offset and/or index.

Size: 0, 1 or 2 dwords. Size is controlled by modifiers offen and idxen:

If only idxen is specified, this operand supplies an index. Size is 1 dword.

If only offen is specified, this operand supplies an offset. Size is 1 dword.

If both modifiers are specified, index is in the first register and offset is in the second. Size is 2 dwords.

If none of these modifiers are specified, this operand must be set to off.
"""

type BUF_SRSRC = Sequence[SReg] | Sequence[TtmpReg]
"""Buffer resource constant, which defines the address and characteristics of the buffer in memory. Size: 4 dwords."""

# https://llvm.org/docs/AMDGPU/gfx940_soffset_4318ca.html#amdgpu-synid-gfx940-soffset-4318ca
type BUF_SOFFSET = SReg | FlatScratchHi | FlatScratchLo | FlatScratch | XNackMaskHi | XNackMaskLo | XNackMask | VccHi | VccLo | VccZ | Vcc | TtmpReg | M0 | ExecHi | ExecLo | ExecZ | Exec | Scc | InlineConstValue
"""
An unsigned byte offset.

Size: 1 dword.
"""

class IdxenMod(Mod):
    def __init__(self) -> None:
        super().__init__("idxen")
def to_idxen_mod(idxen: int | None) -> IdxenMod | None:
    if idxen == 1:
        return IdxenMod()
    return None

class OffenMod(Mod):
    def __init__(self) -> None:
        super().__init__("offen")
def to_offen_mod(offen: int | None) -> OffenMod | None:
    if offen == 1:
        return OffenMod()
    return None

class Offset12u(OffsetMod): # https://llvm.org/docs/AMDGPUModifierSyntax.html#offset12
    def __init__(self, offset: int) -> None:
        super().__init__(offset=offset, min=0 , max=4095)
def to_offset12u_mod(offset12: int | None) -> Offset12u | None:
    if offset12 != None:
        return Offset12u(offset=offset12)
    return None

class Sc0Mod(Mod):
    def __init__(self) -> None:
        super().__init__("sc0")
def to_sc0_mod(sc0: int | None) -> Sc0Mod | None:
    if sc0 == 1:
        return Sc0Mod()
    return None

class Sc1Mod(Mod):
    def __init__(self) -> None:
        super().__init__("sc1")
def to_sc1_mod(sc1: int | None) -> Sc1Mod | None:
    if sc1 == 1:
        return Sc1Mod()
    return None

class LdsMod(Mod):
    def __init__(self) -> None:
        super().__init__("lds")
def to_lds_mod(lds: int | None) -> LdsMod | None:
    if lds == 1:
        return LdsMod()
    return None

class NtMod(Mod):
    def __init__(self) -> None:
        super().__init__("nt")
def to_nt_mod(nt: int | None) -> NtMod | None:
    if nt == 1:
        return NtMod()
    return None

def assert_vaddr(vaddr: BUF_VADDR, idxen: int | None, offen: int | None):
    assert (idxen and offen and check_length(vaddr, 2)) or ((idxen or offen) and isinstance(vaddr, VReg)) or (not (idxen and offen) and (isinstance(vaddr, Off))), "Make sure that vaddr has length matching enabled number of idxen, offen modiers or 0 for OFF"

def assert_srsrc_quadalign(srsrc: BUF_SRSRC):
    """Quad-alignment is required for the V# buffer resource"""
    if ENFORCE_GPR_TUPLE_ALIGNMENT:
        assert srsrc[0].index%4==0, f"{srsrc} must be quad-aligned!"

# buffer_inv
# buffer_wbl2
def MUBUF_none(instruction: str, context: Function):
    context.add_inst(instruction)

# buffer_atomic_add                       vdata:dst,       vaddr, srsrc,  soffset  idxen offen offset12 sc0 nt sc1
# buffer_atomic_add_f32                   vdata:dst,       vaddr, srsrc,  soffset  idxen offen offset12 sc0 nt sc1
def MUBUF_atomic_x1(instruction: str, context: Function, vdata: BUF_VDATA32, vaddr: BUF_VADDR, srsrc: BUF_SRSRC, soffset: BUF_SOFFSET = 0,
                    idxen: int | None = None, offen: int | None = None, offset12: int | None = None, sc0: int | None = None, nt: int | None = None, sc1: int | None = None):
    assert_vaddr(vaddr=vaddr, idxen=idxen, offen=offen)
    assert_length(srsrc, 4)
    assert_srsrc_quadalign(srsrc)
    context.add_inst(instruction, vdata, to_opr(vaddr), to_opr(srsrc), to_opr(soffset), to_idxen_mod(idxen), to_offen_mod(offen), to_offset12u_mod(offset12), to_sc0_mod(sc0), to_nt_mod(nt), to_sc1_mod(sc1))

# buffer_atomic_add_f64                   vdata:dst,       vaddr, srsrc,  soffset  idxen offen offset12 sc0 nt sc1
# buffer_atomic_add_x2                    vdata:dst,       vaddr, srsrc,  soffset  idxen offen offset12 sc0 nt sc1
def MUBUF_atomic_x2(instruction: str, context: Function, vdata: BUF_VDATA2, vaddr: BUF_VADDR, srsrc: BUF_SRSRC, soffset: BUF_SOFFSET = 0,
                    idxen: int | None = None, offen: int | None = None, offset12: int | None = None, sc0: int | None = None, nt: int | None = None, sc1: int | None = None):
    assert_length(vdata, 2)
    assert_vaddr(vaddr=vaddr, idxen=idxen, offen=offen)
    assert_length(srsrc, 4)
    assert_srsrc_quadalign(srsrc)
    context.add_inst(instruction, to_opr(vdata), to_opr(vaddr), to_opr(srsrc), to_opr(soffset), to_idxen_mod(idxen), to_offen_mod(offen), to_offset12u_mod(offset12), to_sc0_mod(sc0), to_nt_mod(nt), to_sc1_mod(sc1))

# vdst:opt, vaddr,           srsrc, soffset          idxen offen offset12 sc0 nt sc1 lds
def impl_MUBUF_load(dst_len: int,
                    instruction: str, context: Function,
                    vdst: BUF_VDATA32 | BUF_VDATA2 | None, vaddr: BUF_VADDR, srsrc: BUF_SRSRC, soffset: BUF_SOFFSET,
                    idxen: int | None, offen: int | None, offset12: int | None, sc0: int | None, nt: int | None, sc1: int | None, lds: int | None):
    assert_if_length(vdst, dst_len)
    assert_vaddr(vaddr=vaddr, idxen=idxen, offen=offen)
    assert_length(srsrc, 4)
    assert_srsrc_quadalign(srsrc)

    # https://llvm.org/docs/AMDGPU/gfx940_opt_0d447d.html#amdgpu-synid-gfx940-opt-0d447d
    # buffer_load_dword             vdst:opt "This is an optional operand. It must be used if and only if lds is omitted."

    if lds == 1:
        assert vdst == None
        context.add_inst(instruction, to_opr(vaddr), to_opr(srsrc), to_opr(soffset), to_idxen_mod(idxen), to_offen_mod(offen), to_offset12u_mod(offset12), to_sc0_mod(sc0), to_nt_mod(nt), to_sc1_mod(sc1), to_lds_mod(lds))
    else:
        assert vdst != None
        context.add_inst(instruction, to_opr(vdst), to_opr(vaddr), to_opr(srsrc), to_opr(soffset), to_idxen_mod(idxen), to_offen_mod(offen), to_offset12u_mod(offset12), to_sc0_mod(sc0), to_nt_mod(nt), to_sc1_mod(sc1), to_lds_mod(lds))

# buffer_load_dword             vdst:opt, vaddr,           srsrc, soffset          idxen offen offset12 sc0 nt sc1 lds
def MUBUF_load_x1(instruction: str, context: Function,
                  vdst: BUF_VDATA32 | None, vaddr: BUF_VADDR, srsrc: BUF_SRSRC, soffset: BUF_SOFFSET = 0,
                  idxen: int | None = None, offen: int | None = None, offset12: int | None = None, sc0: int | None = None, nt: int | None = None, sc1: int | None = None, lds: int | None = None) -> BUF_VDATA32 | None:
    impl_MUBUF_load(dst_len=1,
                    context=context, instruction=instruction,
                    vdst=vdst,vaddr=vaddr,srsrc=srsrc,soffset=soffset,idxen=idxen,offen=offen,offset12=offset12,sc0=sc0,nt=nt,sc1=sc1,lds=lds)
    return vdst

# buffer_load_dwordx2           vdst,     vaddr,           srsrc, soffset          idxen offen offset12 sc0 nt sc1
def MUBUF_load_x2(instruction: str, context: Function,
                  vdst: BUF_VDATA2, vaddr: BUF_VADDR, srsrc: BUF_SRSRC, soffset: BUF_SOFFSET = 0,
                  idxen: int | None = None, offen: int | None = None, offset12: int | None = None, sc0: int | None = None, nt: int | None = None, sc1: int | None = None) -> BUF_VDATA2:
    impl_MUBUF_load(dst_len=2,
                    context=context, instruction=instruction,
                    vdst=vdst,vaddr=vaddr,srsrc=srsrc,soffset=soffset,idxen=idxen,offen=offen,offset12=offset12,sc0=sc0,nt=nt,sc1=sc1,lds=None)
    return vdst

# buffer_load_dwordx3           vdst,     vaddr,           srsrc, soffset          idxen offen offset12 sc0 nt sc1
def MUBUF_load_x3(instruction: str, context: Function,
                  vdst: BUF_VDATA3, vaddr: BUF_VADDR, srsrc: BUF_SRSRC, soffset: BUF_SOFFSET = 0,
                  idxen: int | None = None, offen: int | None = None, offset12: int | None = None, sc0: int | None = None, nt: int | None = None, sc1: int | None = None) -> BUF_VDATA3:
    impl_MUBUF_load(dst_len=3,
                    context=context, instruction=instruction,
                    vdst=vdst,vaddr=vaddr,srsrc=srsrc,soffset=soffset,idxen=idxen,offen=offen,offset12=offset12,sc0=sc0,nt=nt,sc1=sc1,lds=None)
    return vdst

# buffer_load_dwordx4           vdst,     vaddr,           srsrc, soffset          idxen offen offset12 sc0 nt sc1
def MUBUF_load_x4(instruction: str, context: Function,
                  vdst: BUF_VDATA4, vaddr: BUF_VADDR, srsrc: BUF_SRSRC, soffset: BUF_SOFFSET = 0,
                  idxen: int | None = None, offen: int | None = None, offset12: int | None = None, sc0: int | None = None, nt: int | None = None, sc1: int | None = None) -> BUF_VDATA4:
    impl_MUBUF_load(dst_len=4,
                    context=context, instruction=instruction,
                    vdst=vdst,vaddr=vaddr,srsrc=srsrc,soffset=soffset,idxen=idxen,offen=offen,offset12=offset12,sc0=sc0,nt=nt,sc1=sc1,lds=None)
    return vdst

# vdata,           vaddr, srsrc,  soffset  idxen offen offset12 sc0 nt sc1
def impl_MUBUF_store(dst_len: int,
                    instruction: str, context: Function,
                    vdata: BUF_VDATA32 | BUF_VDATA2, vaddr: BUF_VADDR, srsrc: BUF_SRSRC, soffset: BUF_SOFFSET,
                    idxen: int | None, offen: int | None, offset12: int | None, sc0: int | None, nt: int | None, sc1: int | None):
    assert_if_length(vdata, dst_len)
    assert_vaddr(vaddr=vaddr, idxen=idxen, offen=offen)
    assert_length(srsrc, 4)
    assert_srsrc_quadalign(srsrc)
    context.add_inst(instruction, to_opr(vdata), to_opr(vaddr), to_opr(srsrc), to_opr(soffset), to_idxen_mod(idxen), to_offen_mod(offen), to_offset12u_mod(offset12), to_sc0_mod(sc0), to_nt_mod(nt), to_sc1_mod(sc1))

# buffer_store_dword                      vdata,           vaddr, srsrc,  soffset  idxen offen offset12 sc0 nt sc1
def MUBUF_store_x1(instruction: str, context: Function,
                   vdata: BUF_VDATA32, vaddr: BUF_VADDR, srsrc: BUF_SRSRC, soffset: BUF_SOFFSET = 0,
                   idxen: int | None = None, offen: int | None = None, offset12: int | None = None, sc0: int | None = None, nt: int | None = None, sc1: int | None = None):
    impl_MUBUF_store(dst_len=1,
                    context=context, instruction=instruction,
                    vdata=vdata,vaddr=vaddr,srsrc=srsrc,soffset=soffset,idxen=idxen,offen=offen,offset12=offset12,sc0=sc0,nt=nt,sc1=sc1)

# buffer_store_dwordx2                    vdata,           vaddr, srsrc,  soffset  idxen offen offset12 sc0 nt sc1
def MUBUF_store_x2(instruction: str, context: Function,
                   vdata: BUF_VDATA2, vaddr: BUF_VADDR, srsrc: BUF_SRSRC, soffset: BUF_SOFFSET = 0,
                   idxen: int | None = None, offen: int | None = None, offset12: int | None = None, sc0: int | None = None, nt: int | None = None, sc1: int | None = None):
    impl_MUBUF_store(dst_len=2,
                    context=context, instruction=instruction,
                    vdata=vdata,vaddr=vaddr,srsrc=srsrc,soffset=soffset,idxen=idxen,offen=offen,offset12=offset12,sc0=sc0,nt=nt,sc1=sc1)
# buffer_store_dwordx3                    vdata,           vaddr, srsrc,  soffset  idxen offen offset12 sc0 nt sc1
def MUBUF_store_x3(instruction: str, context: Function,
                   vdata: BUF_VDATA3, vaddr: BUF_VADDR, srsrc: BUF_SRSRC, soffset: BUF_SOFFSET = 0,
                   idxen: int | None = None, offen: int | None = None, offset12: int | None = None, sc0: int | None = None, nt: int | None = None,   sc1: int | None = None):
    impl_MUBUF_store(dst_len=3,
                    context=context, instruction=instruction,
                    vdata=vdata,vaddr=vaddr,srsrc=srsrc,soffset=soffset,idxen=idxen,offen=offen,offset12=offset12,sc0=sc0,nt=nt,sc1=sc1)

# buffer_store_dwordx4                    vdata,           vaddr, srsrc,  soffset  idxen offen offset12 sc0 nt sc1
def MUBUF_store_x4(instruction: str, context: Function,
                   vdata: BUF_VDATA4, vaddr: BUF_VADDR, srsrc: BUF_SRSRC, soffset: BUF_SOFFSET = 0,
                   idxen: int | None = None, offen: int | None = None, offset12: int | None = None, sc0: int | None = None, nt: int | None = None, sc1: int | None = None):
    impl_MUBUF_store(dst_len=4,
                    context=context, instruction=instruction,
                    vdata=vdata,vaddr=vaddr,srsrc=srsrc,soffset=soffset,idxen=idxen,offen=offen,offset12=offset12,sc0=sc0,nt=nt,sc1=sc1)

# https://llvm.org/docs/AMDGPU/AMDGPUAsmGFX940.html#mubuf
def MUBUF(instruction: str) -> Tuple[FunctionType, str]:
    if instruction == "buffer_inv" or instruction == "buffer_wbl2":
        # TODO: buffer_inv() Invalidate CU and/or L2 cache depending on sc0 and sc1 bits. Returns ACK to shader.
        return MUBUF_none, instruction
    if "buffer_atomic" in instruction:
        if instruction.endswith(("_x2", "_f64")):
            return MUBUF_atomic_x2, instruction
        return MUBUF_atomic_x1, instruction
    if "buffer_load" in instruction:
        if instruction.endswith(("dwordx4", "_format_xyzw")):
            return MUBUF_load_x4, instruction
        if instruction.endswith(("dwordx3", "_format_xyz")):
            return MUBUF_load_x3, instruction
        if instruction.endswith(("dwordx2", "_format_xy", "d16_xyzw")):
            return MUBUF_load_x2, instruction
        return MUBUF_load_x1, instruction
    if "buffer_store" in instruction:
        if instruction.endswith(("dwordx4", "_format_xyzw")):
            return MUBUF_store_x4, instruction
        if instruction.endswith(("dwordx3", "_format_xyz")):
            return MUBUF_store_x3, instruction
        if instruction.endswith(("dwordx2", "_format_xy", "d16_xyzw")):
            return MUBUF_store_x2, instruction
        return MUBUF_store_x1, instruction
    raise ValueError(f"Unsupported instruction {instruction} for MUBUF encoding")

#################################################################################################
#### MTBUF https://llvm.org/docs/AMDGPU/AMDGPUAsmGFX940.html#mtbuf
#################################################################################################

# fmt mod https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-fmt
class BufDataFormat(Enum):
    BUF_DATA_FORMAT_INVALID = 0
    BUF_DATA_FORMAT_8 = 1
    BUF_DATA_FORMAT_16 = 2
    BUF_DATA_FORMAT_8_8 = 3
    BUF_DATA_FORMAT_32 = 4
    BUF_DATA_FORMAT_16_16 = 5
    BUF_DATA_FORMAT_10_11_11 = 6
    BUF_DATA_FORMAT_11_11_10 = 7
    BUF_DATA_FORMAT_10_10_10_2 = 8
    BUF_DATA_FORMAT_2_10_10_10 = 9
    BUF_DATA_FORMAT_8_8_8_8 = 10
    BUF_DATA_FORMAT_32_32 = 11
    BUF_DATA_FORMAT_16_16_16_16 = 12
    BUF_DATA_FORMAT_32_32_32 = 13
    BUF_DATA_FORMAT_32_32_32_32 = 14
    BUF_DATA_FORMAT_RESERVED_15 = 15

class BufNumFormat(Enum):
    BUF_NUM_FORMAT_UNORM = 0
    BUF_NUM_FORMAT_SNORM = 1
    BUF_NUM_FORMAT_USCALED = 2
    BUF_NUM_FORMAT_SSCALED = 3
    BUF_NUM_FORMAT_UINT = 4
    BUF_NUM_FORMAT_SINT = 5
    BUF_NUM_FORMAT_RESERVED_6 = 6
    BUF_NUM_FORMAT_FLOAT = 7

class BufFormatMod(Mod):
    def __init__(self, format: int | list[BufDataFormat | BufNumFormat]) -> None:
        super().__init__("format")
        self.format: int | list[BufDataFormat | BufNumFormat] = format
        if isinstance(self.format, int):
            assert_uint_bits(self.format, 7)
        else:
            assert 1 <= len(self.format) <= 2, "format:[] must have 1 or 2 elements: BufDataFormat or BufDataFormat and BufNumFormat"
            if len(self.format) == 2:
                assert isinstance(self.format[0], BufDataFormat) and isinstance(self.format[1], BufNumFormat), "Buffer format expects [BUF_DATA_FORMAT, BUF_NUM_FORMAT] tuple"
    def eval(self) -> str:
        if isinstance(self.format, int):
            return f"format:[{self.format}]"
        return f"format:[{','.join([fmt.name for fmt in self.format])}]"
def to_buf_format_mod(format: BufFormatMod | int | list[BufDataFormat | BufNumFormat] | None) -> BufFormatMod | None:
    if isinstance(format, BufFormatMod) or format == None:
        return format
    else:
        return BufFormatMod(format)

def impl_MTBUF_load(dst_len: int,
                    instruction: str, context: Function,
                    vdst: BUF_VDATA32 | BUF_VDATA2, vaddr: BUF_VADDR, srsrc: BUF_SRSRC, soffset: BUF_SOFFSET,
                    format: BufFormatMod | int | list[BufDataFormat | BufNumFormat] | None, idxen: int | None, offen: int | None, offset12: int | None, sc0: int | None, nt: int | None, sc1: int | None):
    assert_if_length(vdst, dst_len)
    assert_vaddr(vaddr=vaddr, idxen=idxen, offen=offen)
    assert_length(srsrc, 4)
    context.add_inst(instruction, to_opr(vdst), to_opr(vaddr), to_opr(srsrc), to_opr(soffset), to_buf_format_mod(format), to_idxen_mod(idxen), to_offen_mod(offen), to_offset12u_mod(offset12), to_sc0_mod(sc0), to_nt_mod(nt), to_sc1_mod(sc1))

def impl_MTBUF_store(dst_len: int,
                    instruction: str, context: Function,
                    vdata: BUF_VDATA32 | BUF_VDATA2, vaddr: BUF_VADDR, srsrc: BUF_SRSRC, soffset: BUF_SOFFSET,
                    format: BufFormatMod | int | list[BufDataFormat | BufNumFormat] | None, idxen: int | None, offen: int | None, offset12: int | None, sc0: int | None, nt: int | None, sc1: int | None):
    assert_if_length(vdata, dst_len)
    assert_vaddr(vaddr=vaddr, idxen=idxen, offen=offen)
    assert_length(srsrc, 4)
    context.add_inst(instruction, to_opr(vdata), to_opr(vaddr), to_opr(srsrc), to_opr(soffset), to_buf_format_mod(format), to_idxen_mod(idxen), to_offen_mod(offen), to_offset12u_mod(offset12), to_sc0_mod(sc0), to_nt_mod(nt), to_sc1_mod(sc1))

# vaddr:b73dc0: Modifier: offen, idxen, idxen, offen, off, v, off
# soffset:4318ca: Size: 1 dword:  s, flat_scratch, xnack_mask, vcc, ttmp, m0, exec, vccz, execz, scc, constant
# vdst:d0c0cb: Size: 1 dword:     v, a VDATA32
# vdst:d8236e: Size: 2 dwords:    v, a VDATA2
# vdst:e2898f: Size: 3 dwords:    v, a VDATA3
# vdst:a32035: Size: 4 dwords:    v, a VDATA4
# vdata:be4895: Size: 1 dword:    v, a VDATA32
# vdata:9ad749: Size: 2 dwords:   v, a VDATA2
# vdata:cfb402: Size: 3 dwords:   v, a VDATA3
# vdata:848ff7: Size: 4 dwords:   v, a VDATA4
# srsrc: Size: 4 dwords:  s, ttmp

# vdst:d0c0cb, vaddr:b73dc0, srsrc, soffset:4318ca (3 Instructions)
def MTBUF_load_vdst32_vaddr_srsrc_soffset(
        instruction: str, context: Function,
        vdst: BUF_VDATA32, vaddr: BUF_VADDR, srsrc: BUF_SRSRC, soffset: BUF_SOFFSET,
        format: BufFormatMod | int | list[BufDataFormat | BufNumFormat] | None = None, idxen: int | None = None, offen: int | None = None, offset12: int | None = None, sc0: int | None = None, nt: int | None = None, sc1: int | None = None) -> BUF_VDATA32:
    impl_MTBUF_load(dst_len=1, instruction=instruction, context=context, vdst=vdst, vaddr=vaddr, srsrc=srsrc, soffset=soffset, format=format, idxen=idxen, offen=offen, offset12=offset12, sc0=sc0, nt=nt, sc1=sc1)
    return vdst
# vdata:be4895, vaddr:b73dc0, srsrc, soffset:4318ca (3 Instructions)
def MTBUF_store_vdata32_vaddr_srsrc_soffset(
        instruction: str, context: Function,
        vdata: BUF_VDATA32, vaddr: BUF_VADDR, srsrc: BUF_SRSRC, soffset: BUF_SOFFSET,
        format: BufFormatMod | int | list[BufDataFormat | BufNumFormat] | None = None, idxen: int | None = None, offen: int | None = None, offset12: int | None = None, sc0: int | None = None, nt: int | None = None, sc1: int | None = None):
    impl_MTBUF_store(dst_len=1, instruction=instruction, context=context, vdata=vdata, vaddr=vaddr, srsrc=srsrc, soffset=soffset, format=format, idxen=idxen, offen=offen, offset12=offset12, sc0=sc0, nt=nt, sc1=sc1)

# vdst:d8236e, vaddr:b73dc0, srsrc, soffset:4318ca (3 Instructions)
def MTBUF_load_vdst2_vaddr_srsrc_soffset(
        instruction: str, context: Function,
        vdst: BUF_VDATA2, vaddr: BUF_VADDR, srsrc: BUF_SRSRC, soffset: BUF_SOFFSET,
        format: BufFormatMod | int | list[BufDataFormat | BufNumFormat] | None = None, idxen: int | None = None, offen: int | None = None, offset12: int | None = None, sc0: int | None = None, nt: int | None = None, sc1: int | None = None) -> BUF_VDATA2:
    impl_MTBUF_load(dst_len=2, instruction=instruction, context=context, vdst=vdst, vaddr=vaddr, srsrc=srsrc, soffset=soffset, format=format, idxen=idxen, offen=offen, offset12=offset12, sc0=sc0, nt=nt, sc1=sc1)
    return vdst
# vdata:9ad749, vaddr:b73dc0, srsrc, soffset:4318ca (3 Instructions)
def MTBUF_store_vdata2_vaddr_srsrc_soffset(
        instruction: str, context: Function,
        vdata: BUF_VDATA2, vaddr: BUF_VADDR, srsrc: BUF_SRSRC, soffset: BUF_SOFFSET,
        format: BufFormatMod | int | list[BufDataFormat | BufNumFormat] | None = None, idxen: int | None = None, offen: int | None = None, offset12: int | None = None, sc0: int | None = None, nt: int | None = None, sc1: int | None = None):
    impl_MTBUF_store(dst_len=2, instruction=instruction, context=context, vdata=vdata, vaddr=vaddr, srsrc=srsrc, soffset=soffset, format=format, idxen=idxen, offen=offen, offset12=offset12, sc0=sc0, nt=nt, sc1=sc1)

# vdst:e2898f, vaddr:b73dc0, srsrc, soffset:4318ca (1 Instructions) tbuffer_load_format_xyz
def MTBUF_load_vdst3_vaddr_srsrc_soffset(
        instruction: str, context: Function,
        vdst: BUF_VDATA3, vaddr: BUF_VADDR, srsrc: BUF_SRSRC, soffset: BUF_SOFFSET,
        format: BufFormatMod | int | list[BufDataFormat | BufNumFormat] | None = None, idxen: int | None = None, offen: int | None = None, offset12: int | None = None, sc0: int | None = None, nt: int | None = None, sc1: int | None = None) -> BUF_VDATA3:
    impl_MTBUF_load(dst_len=3, instruction=instruction, context=context, vdst=vdst, vaddr=vaddr, srsrc=srsrc, soffset=soffset, format=format, idxen=idxen, offen=offen, offset12=offset12, sc0=sc0, nt=nt, sc1=sc1)
    return vdst
# vdata:cfb402, vaddr:b73dc0, srsrc, soffset:4318ca (1 Instructions) tbuffer_store_format_xyz
def MTBUF_store_vdata3_vaddr_srsrc_soffset(
        instruction: str, context: Function,
        vdata: BUF_VDATA3, vaddr: BUF_VADDR, srsrc: BUF_SRSRC, soffset: BUF_SOFFSET,
        format: BufFormatMod | int | list[BufDataFormat | BufNumFormat] | None = None, idxen: int | None = None, offen: int | None = None, offset12: int | None = None, sc0: int | None = None, nt: int | None = None, sc1: int | None = None):
    impl_MTBUF_store(dst_len=3, instruction=instruction, context=context, vdata=vdata, vaddr=vaddr, srsrc=srsrc, soffset=soffset, format=format, idxen=idxen, offen=offen, offset12=offset12, sc0=sc0, nt=nt, sc1=sc1)

# vdst:a32035, vaddr:b73dc0, srsrc, soffset:4318ca (1 Instructions) # tbuffer_load_format_xyzw
def MTBUF_load_vdst4_vaddr_srsrc_soffset(
        instruction: str, context: Function,
        vdst: BUF_VDATA4, vaddr: BUF_VADDR, srsrc: BUF_SRSRC, soffset: BUF_SOFFSET,
        format: BufFormatMod | int | list[BufDataFormat | BufNumFormat] | None = None, idxen: int | None = None, offen: int | None = None, offset12: int | None = None, sc0: int | None = None, nt: int | None = None, sc1: int | None = None) -> BUF_VDATA4:
    impl_MTBUF_load(dst_len=4, instruction=instruction, context=context, vdst=vdst, vaddr=vaddr, srsrc=srsrc, soffset=soffset, format=format, idxen=idxen, offen=offen, offset12=offset12, sc0=sc0, nt=nt, sc1=sc1)
    return vdst
# vdata:848ff7, vaddr:b73dc0, srsrc, soffset:4318ca (1 Instructions) # tbuffer_store_format_xyzw
def MTBUF_store_vdata4_vaddr_srsrc_soffset(
        instruction: str, context: Function,
        vdata: BUF_VDATA4, vaddr: BUF_VADDR, srsrc: BUF_SRSRC, soffset: BUF_SOFFSET,
        format: BufFormatMod | int | list[BufDataFormat | BufNumFormat] | None = None, idxen: int | None = None, offen: int | None = None, offset12: int | None = None, sc0: int | None = None, nt: int | None = None, sc1: int | None = None):
    impl_MTBUF_store(dst_len=4, instruction=instruction, context=context, vdata=vdata, vaddr=vaddr, srsrc=srsrc, soffset=soffset, format=format, idxen=idxen, offen=offen, offset12=offset12, sc0=sc0, nt=nt, sc1=sc1)

def MTBUF(instruction: str) -> Tuple[FunctionType, str]:
    def prefix(prefix: str | tuple[str, ...]) -> bool:
        return instruction.startswith(prefix)
    def suffix(suffix: str | tuple[str, ...]) -> bool:
        return instruction.endswith(suffix)
    
    if suffix(("_d16_x", "_d16_xy", "_x")): # 1 dword load/store
        if prefix("tbuffer_load_format"):
            return MTBUF_load_vdst32_vaddr_srsrc_soffset, instruction
        if prefix("tbuffer_store_format"):
            return MTBUF_store_vdata32_vaddr_srsrc_soffset, instruction
    
    if suffix(("_d16_xyz", "_d16_xyzw", "_xy")):
        if prefix("tbuffer_load_format"):
            return MTBUF_load_vdst2_vaddr_srsrc_soffset, instruction
        if prefix("tbuffer_store_format"):
            return MTBUF_store_vdata2_vaddr_srsrc_soffset, instruction
        
    if instruction == "tbuffer_load_format_xyz":
        return MTBUF_load_vdst3_vaddr_srsrc_soffset, instruction
    if instruction == "tbuffer_store_format_xyz":
        return MTBUF_store_vdata3_vaddr_srsrc_soffset, instruction
    
    if instruction == "tbuffer_load_format_xyzw":
        return MTBUF_load_vdst4_vaddr_srsrc_soffset, instruction
    if instruction == "tbuffer_store_format_xyzw":
        return MTBUF_store_vdata4_vaddr_srsrc_soffset, instruction
    
    raise ValueError(f"Unsupported instruction {instruction} for MTBUF encoding")

#################################################################################################
#### FLAT https://llvm.org/docs/AMDGPU/AMDGPUAsmGFX940.html#flat
#################################################################################################

class Offset11u(OffsetMod): # https://llvm.org/docs/AMDGPUModifierSyntax.html#offset11
    def __init__(self, offset: int) -> None:
        super().__init__(offset=offset, min=0 , max=2047)
def to_offset11u_mod(offset11: int | None) -> Offset11u | None:
    if offset11 != None:
        return Offset11u(offset=offset11)
    return None

class Offset12s(OffsetMod): # https://llvm.org/docs/AMDGPUModifierSyntax.html#offset12s
    def __init__(self, offset: int) -> None:
        super().__init__(offset=offset, min=-2048 , max=2047)
def to_offset12s_mod(offset12: int | None) -> Offset12s | None:
    if offset12 != None:
        return Offset12s(offset=offset12)
    return None

class Offset13s(OffsetMod): # https://llvm.org/docs/AMDGPUModifierSyntax.html#offset13s
    def __init__(self, offset: int) -> None:
        super().__init__(offset=offset, min=-4096 , max=4095)
def to_offset13s_mod(offset13: int | None) -> Offset13s | None:
    if offset13 != None:
        return Offset13s(offset=offset13)
    return None

type FLAT_VDST32_fa7dbd = VReg | AccReg # Size: 1 dword: v, a
type FLAT_VDST64_0f48d1 = Sequence[VReg] | Sequence[AccReg] # Size: 2 dwords:    v, a
type FLAT_VDST96_260aca = Sequence[VReg] | Sequence[AccReg] # Size: 3 dwords:    v, a
type FLAT_VDST128_180bef = Sequence[VReg] | Sequence[AccReg] # Size: 4 dwords:    v, a

type FLAT_VADDR64_9f7133 = Sequence[VReg] # Size: 2 dwords: v

# vdst:fa7dbd, vaddr:9f7133 offset12, sc0, nt, sc1 (11 Instructions) flat_load_dword .. flat_load_ushort
def FLAT_vdst_fa7dbd_vaddr_9f7133(instruction: str, context: Function, vdst: FLAT_VDST32_fa7dbd, vaddr:FLAT_VADDR64_9f7133, offset12: int | None = None, sc0: int | None = None, nt: int | None = None, sc1: int | None = None) -> FLAT_VDST32_fa7dbd:
    assert_length(vaddr, 2)
    context.add_inst(instruction, vdst, to_opr(vaddr), to_offset12u_mod(offset12=offset12), to_sc0_mod(sc0=sc0), to_nt_mod(nt=nt), to_sc1_mod(sc1=sc1))
    return vdst
# vdst:0f48d1, vaddr:9f7133 offset12, sc0, nt, sc1 (1 Instructions) flat_load_dwordx2
def FLAT_vdst_0f48d1_vaddr_9f7133(instruction: str, context: Function, vdst: FLAT_VDST64_0f48d1, vaddr:FLAT_VADDR64_9f7133, offset12: int | None = None, sc0: int | None = None, nt: int | None = None, sc1: int | None = None) -> FLAT_VDST64_0f48d1:
    assert_length(vdst, 2)
    assert_length(vaddr, 2)
    context.add_inst(instruction, to_opr(vdst), to_opr(vaddr), to_offset12u_mod(offset12=offset12), to_sc0_mod(sc0=sc0), to_nt_mod(nt=nt), to_sc1_mod(sc1=sc1))
    return vdst
# vdst:260aca, vaddr:9f7133 offset12, sc0, nt, sc1 (1 Instructions) flat_load_dwordx3
def FLAT_vdst_260aca_vaddr_9f7133(instruction: str, context: Function, vdst: FLAT_VDST96_260aca, vaddr:FLAT_VADDR64_9f7133, offset12: int | None = None, sc0: int | None = None, nt: int | None = None, sc1: int | None = None) -> FLAT_VDST96_260aca:
    assert_length(vdst, 3)
    assert_length(vaddr, 2)
    context.add_inst(instruction, to_opr(vdst), to_opr(vaddr), to_offset12u_mod(offset12=offset12), to_sc0_mod(sc0=sc0), to_nt_mod(nt=nt), to_sc1_mod(sc1=sc1))
    return vdst
# vdst:180bef, vaddr:9f7133 offset12, sc0, nt, sc1 (1 Instructions) flat_load_dwordx4
def FLAT_vdst_180bef_vaddr_9f7133(instruction: str, context: Function, vdst: FLAT_VDST128_180bef, vaddr:FLAT_VADDR64_9f7133, offset12: int | None = None, sc0: int | None = None, nt: int | None = None, sc1: int | None = None) -> FLAT_VDST128_180bef:
    assert_length(vdst, 4)
    assert_length(vaddr, 2)
    context.add_inst(instruction, to_opr(vdst), to_opr(vaddr), to_offset12u_mod(offset12=offset12), to_sc0_mod(sc0=sc0), to_nt_mod(nt=nt), to_sc1_mod(sc1=sc1))
    return vdst

######################################################

type FLAT_VDATA32_be4895 = VReg | AccReg # Size: 1 dword: v, a
type FLAT_VDATA64_9ad749 = Sequence[VReg] | Sequence[AccReg]  # Size: 2 dwords: v, a
type FLAT_VDATA96_cfb402 = Sequence[VReg] | Sequence[AccReg]  # Size: 3 dwords: v, a
type FLAT_VDATA128_848ff7 = Sequence[VReg] | Sequence[AccReg]  # Size: 4 dwords: v, a

# vaddr:9f7133, vdata:be4895 offset12, sc0, nt, sc1 (5 Instructions) flat_store_byte .. flat_store_short_d16_hi
def FLAT_vaddr_9f7133_vdata_be4895(instruction: str, context: Function, vaddr: FLAT_VADDR64_9f7133, vdata: FLAT_VDATA32_be4895, offset12: int | None = None, sc0: int | None = None, nt: int | None = None, sc1: int | None = None):
    assert_length(vaddr, 2)
    context.add_inst(instruction, to_opr(vaddr), vdata, to_offset12u_mod(offset12=offset12), to_sc0_mod(sc0=sc0), to_nt_mod(nt=nt), to_sc1_mod(sc1=sc1))
# vaddr:9f7133, vdata:9ad749 offset12, sc0, nt, sc1 (1 Instructions) flat_store_dwordx2
def FLAT_vaddr_9f7133_vdata_9ad749(instruction: str, context: Function, vaddr: FLAT_VADDR64_9f7133, vdata: FLAT_VDATA64_9ad749, offset12: int | None = None, sc0: int | None = None, nt: int | None = None, sc1: int | None = None):
    assert_length(vaddr, 2)
    assert_length(vdata, 2)
    context.add_inst(instruction, to_opr(vaddr), to_opr(vdata), to_offset12u_mod(offset12=offset12), to_sc0_mod(sc0=sc0), to_nt_mod(nt=nt), to_sc1_mod(sc1=sc1))
# vaddr:9f7133, vdata:cfb402 offset12, sc0, nt, sc1 (1 Instructions) flat_store_dwordx3
def FLAT_vaddr_9f7133_vdata_cfb402(instruction: str, context: Function, vaddr: FLAT_VADDR64_9f7133, vdata: FLAT_VDATA96_cfb402, offset12: int | None = None, sc0: int | None = None, nt: int | None = None, sc1: int | None = None):
    assert_length(vaddr, 2)
    assert_length(vdata, 3)
    context.add_inst(instruction, to_opr(vaddr), to_opr(vdata), to_offset12u_mod(offset12=offset12), to_sc0_mod(sc0=sc0), to_nt_mod(nt=nt), to_sc1_mod(sc1=sc1))
# vaddr:9f7133, vdata:848ff7 offset12, sc0, nt, sc1 (1 Instructions) flat_store_dwordx4
def FLAT_vaddr_9f7133_vdata_848ff7(instruction: str, context: Function, vaddr: FLAT_VADDR64_9f7133, vdata: FLAT_VDATA128_848ff7, offset12: int | None = None, sc0: int | None = None, nt: int | None = None, sc1: int | None = None):
    assert_length(vaddr, 2)
    assert_length(vdata, 4)
    context.add_inst(instruction, to_opr(vaddr), to_opr(vdata), to_offset12u_mod(offset12=offset12), to_sc0_mod(sc0=sc0), to_nt_mod(nt=nt), to_sc1_mod(sc1=sc1))

######################################################

# | ADDR       | [39:32] | VGPR which holds address or offset. For 64-bit addresses, ADDR has the LSB’s and ADDR+1 has the MSBs. For offset a single VGPR has a 32 bit unsigned offset. For FLAT_*: specifies an address. For GLOBAL_* and SCRATCH_* when SADDR is 0x7f: specifies an address. For GLOBAL_* and SCRATCH_* when SADDR is not 0x7f: specifies an offset. |
# | SADDR      | [54:48] | Scalar SGPR which provides an address of offset (unsigned). Set this field to 0x7f to disable use. Meaning of this field is different for Scratch and Global: FLAT: Unused Scratch: use an SGPR for the address instead of a VGPR Global: use the SGPR to provide a base address and the VGPR provides a 32-bit byte offset.                |

type FLAT_VADDR32or64_0212e3 = VReg | Sequence[VReg]
"""
A 64-bit flat global address or a 32-bit offset depending on addressing mode:

Address = vaddr + offset13s. vaddr is a 64-bit address. This mode is indicated by saddr set to off.

Address = saddr + vaddr + offset13s. vaddr is a 32-bit offset. This mode is used when saddr is not off.

Size: 1 or 2 dwords.

Operands: v
"""

type FLAT_SADDR64_a37373 = Sequence[SReg] | FlatScratch | XNackMask | Vcc | Sequence[TtmpReg] | Off
"""
An optional 64-bit flat global address. Must be specified as off if not used.

See vaddr for description of available addressing modes.

Size: 2 dwords.

Operands: s, flat_scratch, xnack_mask, vcc, ttmp, off
"""

def assert_vaddr_0212e3_saddr_a37373(vaddr: FLAT_VADDR32or64_0212e3, saddr: FLAT_SADDR64_a37373):
    if isinstance(saddr, Off): # Address = vaddr + offset13s. vaddr is a 64-bit address. This mode is indicated by saddr set to off.
        assert_length(vaddr, 2)
    else: # Address = saddr + vaddr + offset13s. vaddr is a 32-bit offset. This mode is used when saddr is not off.
        assert_length(saddr, 2)
        assert isinstance(vaddr, VReg)

# vaddr:0212e3, saddr:a37373 offset13s sc0 nt sc1(5 Instructions) global_load_lds_dword .. global_load_lds_ushort
def FLAT_vaddr_0212e3_saddr_a37373(instruction: str, context: Function, vaddr: FLAT_VADDR32or64_0212e3, saddr: FLAT_SADDR64_a37373, offset13s: int | None = None, sc0: int | None = None, nt: int | None = None, sc1: int | None = None):
    assert_vaddr_0212e3_saddr_a37373(vaddr, saddr)
    context.add_inst(instruction, to_opr(vaddr), to_opr(saddr), to_offset13s_mod(offset13=offset13s), to_sc0_mod(sc0=sc0), to_nt_mod(nt=nt), to_sc1_mod(sc1=sc1))

######################################################

type FLAT_VADDR32_6ab80d = VReg | Off
"""
An optional 32-bit flat scratch offset. Must be specified as off if not used.

Offset = [vaddr] + [saddr] + offset13s.

Size: 1 dword.

Operands: v, off
"""

type FLAT_SADDR32_22dbc1 = SReg | FlatScratchLo | FlatScratchHi | XNackMaskLo | XNackMaskHi | VccLo | VccHi | TtmpReg | Off
"""
An optional 32-bit flat scratch offset. Must be specified as off if not used.

Offset = [vaddr] + [saddr] + offset13s.

Size: 1 dword.

Operands: s, flat_scratch, xnack_mask, vcc, ttmp, off
"""

# vaddr:6ab80d, saddr:22dbc1 offset13s, sc0, nt, sc1 (5 Instructions) scratch_load_lds_dword .. scratch_load_lds_ushort
def FLAT_vaddr_6ab80d_saddr_22dbc1(instruction: str, context: Function, vaddr: FLAT_VADDR32_6ab80d, saddr: FLAT_SADDR32_22dbc1, offset13s: int | None = None, sc0: int | None = None, nt: int | None = None, sc1: int | None = None):
    context.add_inst(instruction, vaddr, saddr, to_offset13s_mod(offset13=offset13s), to_sc0_mod(sc0=sc0), to_nt_mod(nt=nt), to_sc1_mod(sc1=sc1))

######################################################

type FLAT_VDST32_56baf6 = VReg | AccReg | None
"""
Data returned by a 32-bit atomic flat instruction.

This is an optional operand. It must be used if and only if sc0 is specified.

Size: 1 dword.

Operands: v, a
"""

type FLAT_VDST64_bce42a = Sequence[VReg] | Sequence[AccReg] | None
"""
Data returned by a 64-bit atomic flat instruction.

This is an optional operand. It must be used if and only if sc0 is specified.

Size: 2 dwords.

Operands: v, a
"""

def assert_vdst_optional_sc0(instruction: str, vdst: None | Sequence | Gpr, sc0:int | None, dst_dim: int, vdata: Sequence | Gpr):
    assert (vdst!=None) == (sc0==1), f"{instruction}: vdst is an optional operand. It must be used if and only if sc0 is specified."
    if vdst!=None:
        if dst_dim > 1:
            assert_length(vdst, dst_dim)
        else:
            assert_if_length(vdst, dst_dim)
        # assert that vdst v,a regs must match vdata v,a (can't mix v and acc regs)
        if isinstance(vdst, Sequence) and isinstance(vdata, Sequence):
            assert all(isinstance(r, VReg) for r in [*vdst, *vdata]) or all(isinstance(r, AccReg) for r in [*vdst, *vdata]), f"vdst {vdst} type must match vdata {vdata} type"
        elif isinstance(vdata, Sequence):
            assert all(isinstance(r, VReg) for r in [vdst, *vdata]) or all(isinstance(r, AccReg) for r in [vdst, *vdata]), f"vdst {vdst} type must match vdata {vdata} type"
        else:
            assert (isinstance(vdst, VReg) and isinstance(vdata, VReg)) or (isinstance(vdst, AccReg) and isinstance(vdata, AccReg)), f"vdst {vdst} type must match vdata {vdata} type"

# vdst:56baf6:opt, vaddr:9f7133, vdata:be4895 offset12, sc0, nt, sc1 (9 Instructions) flat_atomic_add .. flat_atomic_xor
# vdst:56baf6:opt, vaddr:9f7133, vdata:be4895:u32 offset12, sc0, nt, sc1 (4 Instructions) flat_atomic_dec .. flat_atomic_umin
# vdst:56baf6:opt, vaddr:9f7133, vdata:be4895:i32 offset12, sc0, nt, sc1 (2 Instructions) flat_atomic_smax flat_atomic_smin
def FLAT_vdst_56baf6_vaddr_9f7133_vdata_be4895(instruction: str, context: Function, vdst: FLAT_VDST32_56baf6, vaddr: FLAT_VADDR64_9f7133, vdata: FLAT_VDATA32_be4895, offset12: int | None = None, sc0: int | None = None, nt: int | None = None, sc1: int | None = None) -> FLAT_VDST32_56baf6:
    assert_vdst_optional_sc0(instruction, vdst, sc0, dst_dim=1, vdata=vdata)
    assert_length(vaddr, 2)
    context.add_inst(instruction, vdst if sc0 == 1 else None, to_opr(vaddr), vdata, to_offset12u_mod(offset12=offset12), to_sc0_mod(sc0=sc0), to_nt_mod(nt=nt), to_sc1_mod(sc1=sc1))
    return vdst

# vdst:bce42a:opt, vaddr:9f7133, vdata:9ad749 offset12, sc0, nt, sc1 (9 Instructions) flat_atomic_add_f64 .. flat_atomic_xor_x2
# vdst:bce42a:opt, vaddr:9f7133, vdata:9ad749:u64 offset12, sc0, nt, sc1 (4 Instructions) flat_atomic_dec_x2 .. flat_atomic_umin_x2
# vdst:bce42a:opt, vaddr:9f7133, vdata:9ad749:i64 offset12, sc0, nt, sc1 (2 Instructions) flat_atomic_smax_x2 flat_atomic_smin_x2
def FLAT_vdst_bce42a_vaddr_9f7133_vdata_9ad749(instruction: str, context: Function, vdst: FLAT_VDST64_bce42a, vaddr: FLAT_VADDR64_9f7133, vdata: FLAT_VDATA64_9ad749, offset12: int | None = None, sc0: int | None = None, nt: int | None = None, sc1: int | None = None) -> FLAT_VDST64_bce42a:
    assert_vdst_optional_sc0(instruction, vdst, sc0, dst_dim=2, vdata=vdata)
    assert_length(vaddr, 2)
    assert_length(vdata, 2)
    context.add_inst(instruction, to_opr(vdst) if sc0==1 and vdst!=None else None, to_opr(vaddr), to_opr(vdata), to_offset12u_mod(offset12=offset12), to_sc0_mod(sc0=sc0), to_nt_mod(nt=nt), to_sc1_mod(sc1=sc1))
    return vdst

######################################################

# vdst:56baf6:opt, vaddr:9f7133, vdata:9ad749:b32x2 offset12, sc0, nt, sc1 (1 Instructions) flat_atomic_cmpswap
def FLAT_vdst_56baf6_vaddr_9f7133_vdata_9ad749(instruction: str, context: Function, vdst: FLAT_VDST32_56baf6, vaddr: FLAT_VADDR64_9f7133, vdata: FLAT_VDATA64_9ad749, offset12: int | None = None, sc0: int | None = None, nt: int | None = None, sc1: int | None = None) -> FLAT_VDST32_56baf6:
    assert_vdst_optional_sc0(instruction, vdst, sc0, dst_dim=1, vdata=vdata)
    assert_length(vaddr, 2)
    assert_length(vdata, 2)
    context.add_inst(instruction, vdst if sc0 == 1 else None, to_opr(vaddr), to_opr(vdata), to_offset12u_mod(offset12=offset12), to_sc0_mod(sc0=sc0), to_nt_mod(nt=nt), to_sc1_mod(sc1=sc1))
    return vdst

# vdst:bce42a:opt, vaddr:9f7133, vdata:848ff7:b64x2 offset12, sc0, nt, sc1 (1 Instructions) flat_atomic_cmpswap_x2
def FLAT_vdst_bce42a_vaddr_9f7133_vdata_848ff7(instruction: str, context: Function, vdst: FLAT_VDST64_bce42a, vaddr: FLAT_VADDR64_9f7133, vdata: FLAT_VDATA128_848ff7, offset12: int | None = None, sc0: int | None = None, nt: int | None = None, sc1: int | None = None) -> FLAT_VDST64_bce42a:
    assert_vdst_optional_sc0(instruction, vdst, sc0, dst_dim=2, vdata=vdata)
    assert_length(vaddr, 2)
    assert_length(vdata, 4)
    context.add_inst(instruction, to_opr(vdst) if sc0 == 1 and vdst!=None else None, to_opr(vaddr), to_opr(vdata), to_offset12u_mod(offset12=offset12), to_sc0_mod(sc0=sc0), to_nt_mod(nt=nt), to_sc1_mod(sc1=sc1))
    return vdst

######################################################

# vdst:fa7dbd, vaddr:0212e3, saddr:a37373 offset13s, sc0, nt, sc1 (11 Instructions) global_load_dword .. global_load_ushort
def FLAT_vdst_fa7dbd_vaddr_0212e3_saddr_a37373(instruction: str, context: Function, vdst: FLAT_VDST32_fa7dbd, vaddr: FLAT_VADDR32or64_0212e3, saddr: FLAT_SADDR64_a37373, offset13s: int | None = None, sc0: int | None = None, nt: int | None = None, sc1: int | None = None) -> FLAT_VDST32_fa7dbd:
    assert_vaddr_0212e3_saddr_a37373(vaddr, saddr)
    context.add_inst(instruction, vdst, to_opr(vaddr), to_opr(saddr), to_offset13s_mod(offset13=offset13s), to_sc0_mod(sc0=sc0), to_nt_mod(nt=nt), to_sc1_mod(sc1=sc1))
    return vdst
# vdst:0f48d1, vaddr:0212e3, saddr:a37373 offset13s, sc0, nt, sc1 (1 Instructions) global_load_dwordx2
def FLAT_vdst_0f48d1_vaddr_0212e3_saddr_a37373(instruction: str, context: Function, vdst: FLAT_VDST64_0f48d1, vaddr: FLAT_VADDR32or64_0212e3, saddr: FLAT_SADDR64_a37373, offset13s: int | None = None, sc0: int | None = None, nt: int | None = None, sc1: int | None = None) -> FLAT_VDST64_0f48d1:
    assert_vaddr_0212e3_saddr_a37373(vaddr, saddr)
    assert_length(vdst, 2)
    context.add_inst(instruction, to_opr(vdst), to_opr(vaddr), to_opr(saddr), to_offset13s_mod(offset13=offset13s), to_sc0_mod(sc0=sc0), to_nt_mod(nt=nt), to_sc1_mod(sc1=sc1))
    return vdst
# vdst:260aca, vaddr:0212e3, saddr:a37373 offset13s, sc0, nt, sc1 (1 Instructions) global_load_dwordx3
def FLAT_vdst_260aca_vaddr_0212e3_saddr_a37373(instruction: str, context: Function, vdst: FLAT_VDST96_260aca, vaddr: FLAT_VADDR32or64_0212e3, saddr: FLAT_SADDR64_a37373, offset13s: int | None = None, sc0: int | None = None, nt: int | None = None, sc1: int | None = None) -> FLAT_VDST96_260aca:
    assert_vaddr_0212e3_saddr_a37373(vaddr, saddr)
    assert_length(vdst, 3)
    context.add_inst(instruction, to_opr(vdst), to_opr(vaddr), to_opr(saddr), to_offset13s_mod(offset13=offset13s), to_sc0_mod(sc0=sc0), to_nt_mod(nt=nt), to_sc1_mod(sc1=sc1))
    return vdst
# vdst:180bef, vaddr:0212e3, saddr:a37373 offset13s, sc0, nt, sc1 (1 Instructions) global_load_dwordx4
def FLAT_vdst_180bef_vaddr_0212e3_saddr_a37373(instruction: str, context: Function, vdst: FLAT_VDST128_180bef, vaddr: FLAT_VADDR32or64_0212e3, saddr: FLAT_SADDR64_a37373, offset13s: int | None = None, sc0: int | None = None, nt: int | None = None, sc1: int | None = None) -> FLAT_VDST128_180bef:
    assert_vaddr_0212e3_saddr_a37373(vaddr, saddr)
    assert_length(vdst, 4)
    context.add_inst(instruction, to_opr(vdst), to_opr(vaddr), to_opr(saddr), to_offset13s_mod(offset13=offset13s), to_sc0_mod(sc0=sc0), to_nt_mod(nt=nt), to_sc1_mod(sc1=sc1))
    return vdst

######################################################

# vaddr:0212e3, vdata:be4895, saddr:a37373 offset13s, sc0, nt, sc1 (5 Instructions) global_store_byte .. global_store_short_d16_hi
def FLAT_vaddr_0212e3_vdata_be4895_saddr_a37373(instruction: str, context: Function, vaddr: FLAT_VADDR32or64_0212e3, vdata: FLAT_VDATA32_be4895, saddr: FLAT_SADDR64_a37373, offset13s: int | None = None, sc0: int | None = None, nt: int | None = None, sc1: int | None = None):
    assert_vaddr_0212e3_saddr_a37373(vaddr, saddr)
    context.add_inst(instruction, to_opr(vaddr), vdata, to_opr(saddr), to_offset13s_mod(offset13=offset13s), to_sc0_mod(sc0=sc0), to_nt_mod(nt=nt), to_sc1_mod(sc1=sc1))
# vaddr:0212e3, vdata:9ad749, saddr:a37373 offset13s, sc0, nt, sc1 (1 Instructions) global_store_dwordx2
def FLAT_vaddr_0212e3_vdata_9ad749_saddr_a37373(instruction: str, context: Function, vaddr: FLAT_VADDR32or64_0212e3, vdata: FLAT_VDATA64_9ad749, saddr: FLAT_SADDR64_a37373, offset13s: int | None = None, sc0: int | None = None, nt: int | None = None, sc1: int | None = None):
    assert_vaddr_0212e3_saddr_a37373(vaddr, saddr)
    assert_length(vdata, 2)
    context.add_inst(instruction, to_opr(vaddr), to_opr(vdata), to_opr(saddr), to_offset13s_mod(offset13=offset13s), to_sc0_mod(sc0=sc0), to_nt_mod(nt=nt), to_sc1_mod(sc1=sc1))
# vaddr:0212e3, vdata:cfb402, saddr:a37373 offset13s, sc0, nt, sc1 (1 Instructions) global_store_dwordx3
def FLAT_vaddr_0212e3_vdata_cfb402_saddr_a37373(instruction: str, context: Function, vaddr: FLAT_VADDR32or64_0212e3, vdata: FLAT_VDATA96_cfb402, saddr: FLAT_SADDR64_a37373, offset13s: int | None = None, sc0: int | None = None, nt: int | None = None, sc1: int | None = None):
    assert_vaddr_0212e3_saddr_a37373(vaddr, saddr)
    assert_length(vdata, 3)
    context.add_inst(instruction, to_opr(vaddr), to_opr(vdata), to_opr(saddr), to_offset13s_mod(offset13=offset13s), to_sc0_mod(sc0=sc0), to_nt_mod(nt=nt), to_sc1_mod(sc1=sc1))
# vaddr:0212e3, vdata:848ff7, saddr:a37373 offset13s, sc0, nt, sc1 (1 Instructions) global_store_dwordx4
def FLAT_vaddr_0212e3_vdata_848ff7_saddr_a37373(instruction: str, context: Function, vaddr: FLAT_VADDR32or64_0212e3, vdata: FLAT_VDATA128_848ff7, saddr: FLAT_SADDR64_a37373, offset13s: int | None = None, sc0: int | None = None, nt: int | None = None, sc1: int | None = None):
    assert_vaddr_0212e3_saddr_a37373(vaddr, saddr)
    assert_length(vdata, 4)
    context.add_inst(instruction, to_opr(vaddr), to_opr(vdata), to_opr(saddr), to_offset13s_mod(offset13=offset13s), to_sc0_mod(sc0=sc0), to_nt_mod(nt=nt), to_sc1_mod(sc1=sc1))

######################################################

# vdst:fa7dbd, vaddr:6ab80d, saddr:22dbc1 offset13s, sc0, nt, sc1 (11 Instructions) scratch_load_dword .. scratch_load_ushort
def FLAT_vdst_fa7dbd_vaddr_6ab80d_saddr_22dbc1(instruction: str, context: Function, vdst: FLAT_VDST32_fa7dbd, vaddr: FLAT_VADDR32_6ab80d, saddr: FLAT_SADDR32_22dbc1, offset13s: int | None = None, sc0: int | None = None, nt: int | None = None, sc1: int | None = None) -> FLAT_VDST32_fa7dbd:
    context.add_inst(instruction, vdst, vaddr, saddr, to_offset13s_mod(offset13=offset13s), to_sc0_mod(sc0=sc0), to_nt_mod(nt=nt), to_sc1_mod(sc1=sc1))
    return vdst
# vdst:0f48d1, vaddr:6ab80d, saddr:22dbc1 offset13s, sc0, nt, sc1 (1 Instructions) scratch_load_dwordx2
def FLAT_vdst_0f48d1_vaddr_6ab80d_saddr_22dbc1(instruction: str, context: Function, vdst: FLAT_VDST64_0f48d1, vaddr: FLAT_VADDR32_6ab80d, saddr: FLAT_SADDR32_22dbc1, offset13s: int | None = None, sc0: int | None = None, nt: int | None = None, sc1: int | None = None) -> FLAT_VDST64_0f48d1:
    assert_length(vdst, 2)
    context.add_inst(instruction, to_opr(vdst), vaddr, saddr, to_offset13s_mod(offset13=offset13s), to_sc0_mod(sc0=sc0), to_nt_mod(nt=nt), to_sc1_mod(sc1=sc1))
    return vdst
# vdst:260aca, vaddr:6ab80d, saddr:22dbc1 offset13s, sc0, nt, sc1 (1 Instructions) scratch_load_dwordx3
def FLAT_vdst_260aca_vaddr_6ab80d_saddr_22dbc1(instruction: str, context: Function, vdst: FLAT_VDST96_260aca, vaddr: FLAT_VADDR32_6ab80d, saddr: FLAT_SADDR32_22dbc1, offset13s: int | None = None, sc0: int | None = None, nt: int | None = None, sc1: int | None = None) -> FLAT_VDST96_260aca:
    assert_length(vdst, 3)
    context.add_inst(instruction, to_opr(vdst), vaddr, saddr, to_offset13s_mod(offset13=offset13s), to_sc0_mod(sc0=sc0), to_nt_mod(nt=nt), to_sc1_mod(sc1=sc1))
    return vdst
# vdst:180bef, vaddr:6ab80d, saddr:22dbc1 offset13s, sc0, nt, sc1 (1 Instructions) scratch_load_dwordx4
def FLAT_vdst_180bef_vaddr_6ab80d_saddr_22dbc1(instruction: str, context: Function, vdst: FLAT_VDST128_180bef, vaddr: FLAT_VADDR32_6ab80d, saddr: FLAT_SADDR32_22dbc1, offset13s: int | None = None, sc0: int | None = None, nt: int | None = None, sc1: int | None = None) -> FLAT_VDST128_180bef:
    assert_length(vdst, 4)
    context.add_inst(instruction, to_opr(vdst), vaddr, saddr, to_offset13s_mod(offset13=offset13s), to_sc0_mod(sc0=sc0), to_nt_mod(nt=nt), to_sc1_mod(sc1=sc1))
    return vdst

######################################################

# vaddr:6ab80d, vdata:be4895, saddr:22dbc1 offset13s, sc0, nt, sc1 (5 Instructions) scratch_store_byte .. scratch_store_short_d16_hi
def FLAT_vaddr_6ab80d_vdata_be4895_saddr_22dbc1(instruction: str, context: Function, vaddr: FLAT_VADDR32_6ab80d, vdata: FLAT_VDATA32_be4895, saddr: FLAT_SADDR32_22dbc1, offset13s: int | None = None, sc0: int | None = None, nt: int | None = None, sc1: int | None = None):
    context.add_inst(instruction, vaddr, vdata, saddr, to_offset13s_mod(offset13=offset13s), to_sc0_mod(sc0=sc0), to_nt_mod(nt=nt), to_sc1_mod(sc1=sc1))
# vaddr:6ab80d, vdata:9ad749, saddr:22dbc1 offset13s, sc0, nt, sc1 (1 Instructions) scratch_store_dwordx2
def FLAT_vaddr_6ab80d_vdata_9ad749_saddr_22dbc1(instruction: str, context: Function, vaddr: FLAT_VADDR32_6ab80d, vdata: FLAT_VDATA64_9ad749, saddr: FLAT_SADDR32_22dbc1, offset13s: int | None = None, sc0: int | None = None, nt: int | None = None, sc1: int | None = None):
    assert_length(vdata, 2)
    context.add_inst(instruction, vaddr, to_opr(vdata), saddr, to_offset13s_mod(offset13=offset13s), to_sc0_mod(sc0=sc0), to_nt_mod(nt=nt), to_sc1_mod(sc1=sc1))
# vaddr:6ab80d, vdata:cfb402, saddr:22dbc1 offset13s, sc0, nt, sc1 (1 Instructions) scratch_store_dwordx3
def FLAT_vaddr_6ab80d_vdata_cfb402_saddr_22dbc1(instruction: str, context: Function, vaddr: FLAT_VADDR32_6ab80d, vdata: FLAT_VDATA96_cfb402, saddr: FLAT_SADDR32_22dbc1, offset13s: int | None = None, sc0: int | None = None, nt: int | None = None, sc1: int | None = None):
    assert_length(vdata, 3)
    context.add_inst(instruction, vaddr, to_opr(vdata), saddr, to_offset13s_mod(offset13=offset13s), to_sc0_mod(sc0=sc0), to_nt_mod(nt=nt), to_sc1_mod(sc1=sc1))
# vaddr:6ab80d, vdata:848ff7, saddr:22dbc1 offset13s, sc0, nt, sc1 (1 Instructions) scratch_store_dwordx4
def FLAT_vaddr_6ab80d_vdata_848ff7_saddr_22dbc1(instruction: str, context: Function, vaddr: FLAT_VADDR32_6ab80d, vdata: FLAT_VDATA128_848ff7, saddr: FLAT_SADDR32_22dbc1, offset13s: int | None = None, sc0: int | None = None, nt: int | None = None, sc1: int | None = None):
    assert_length(vdata, 4)
    context.add_inst(instruction, vaddr, to_opr(vdata), saddr, to_offset13s_mod(offset13=offset13s), to_sc0_mod(sc0=sc0), to_nt_mod(nt=nt), to_sc1_mod(sc1=sc1))

######################################################

# vdst:56baf6:opt, vaddr:0212e3, vdata:be4895, saddr:a37373 offset13s, sc0, nt, sc1 (9 Instructions) global_atomic_add .. global_atomic_xor
# vdst:56baf6:opt, vaddr:0212e3, vdata:be4895:u32, saddr:a37373 offset13s, sc0, nt, sc1 (4 Instructions) global_atomic_dec .. global_atomic_umin
# vdst:56baf6:opt, vaddr:0212e3, vdata:be4895:i32, saddr:a37373 offset13s, sc0, nt, sc1 (2 Instructions) global_atomic_smax global_atomic_smin
def FLAT_vdst_56baf6_vaddr_0212e3_vdata_be4895_saddr_a37373(instruction: str, context: Function, vdst: FLAT_VDST32_56baf6, vaddr: FLAT_VADDR32or64_0212e3, vdata: FLAT_VDATA32_be4895, saddr: FLAT_SADDR64_a37373, offset13s: int | None = None, sc0: int | None = None, nt: int | None = None, sc1: int | None = None) -> FLAT_VDST32_56baf6:
    assert_vdst_optional_sc0(instruction, vdst, sc0, dst_dim=1, vdata=vdata)
    assert_vaddr_0212e3_saddr_a37373(vaddr, saddr)
    context.add_inst(instruction, vdst if sc0 == 1 else None, to_opr(vaddr), vdata, to_opr(saddr), to_offset13s_mod(offset13=offset13s), to_sc0_mod(sc0=sc0), to_nt_mod(nt=nt), to_sc1_mod(sc1=sc1))
    return vdst

######################################################

# vdst:bce42a:opt, vaddr:0212e3, vdata:9ad749, saddr:a37373 offset13s, sc0, nt, sc1 (9 Instructions) global_atomic_add_f64 .. global_atomic_xor_x2
# vdst:bce42a:opt, vaddr:0212e3, vdata:9ad749:u64, saddr:a37373 offset13s, sc0, nt, sc1 (4 Instructions) global_atomic_dec_x2 .. global_atomic_umin_x2
# vdst:bce42a:opt, vaddr:0212e3, vdata:9ad749:i64, saddr:a37373 offset13s, sc0, nt, sc1 (2 Instructions) global_atomic_smax_x2 global_atomic_smin_x2
def FLAT_vdst_bce42a_vaddr_0212e3_vdata_9ad749_saddr_a37373(instruction: str, context: Function, vdst: FLAT_VDST64_bce42a, vaddr: FLAT_VADDR32or64_0212e3, vdata: FLAT_VDATA64_9ad749, saddr: FLAT_SADDR64_a37373, offset13s: int | None = None, sc0: int | None = None, nt: int | None = None, sc1: int | None = None) -> FLAT_VDST64_bce42a:
    assert_vdst_optional_sc0(instruction, vdst, sc0, dst_dim=2, vdata=vdata)
    assert_vaddr_0212e3_saddr_a37373(vaddr, saddr)
    assert_length(vdata, 2)
    context.add_inst(instruction, to_opr(vdst) if sc0==1 and vdst!=None else None, to_opr(vaddr), to_opr(vdata), to_opr(saddr), to_offset13s_mod(offset13=offset13s), to_sc0_mod(sc0=sc0), to_nt_mod(nt=nt), to_sc1_mod(sc1=sc1))
    return vdst

######################################################

# vdst:56baf6:opt, vaddr:0212e3, vdata:9ad749:b32x2, saddr:a37373 offset13s, sc0, nt, sc1 (1 Instructions) global_atomic_cmpswap
def FLAT_vdst_56baf6_vaddr_0212e3_vdata_9ad749_saddr_a37373(instruction: str, context: Function, vdst: FLAT_VDST32_56baf6, vaddr: FLAT_VADDR32or64_0212e3, vdata: FLAT_VDATA64_9ad749, saddr: FLAT_SADDR64_a37373, offset13s: int | None = None, sc0: int | None = None, nt: int | None = None, sc1: int | None = None) -> FLAT_VDST32_56baf6:
    assert_vdst_optional_sc0(instruction, vdst, sc0, dst_dim=1, vdata=vdata)
    assert_vaddr_0212e3_saddr_a37373(vaddr, saddr)
    assert_length(vdata, 2)
    context.add_inst(instruction, vdst if sc0==1 else None, to_opr(vaddr), to_opr(vdata), to_opr(saddr), to_offset13s_mod(offset13=offset13s), to_sc0_mod(sc0=sc0), to_nt_mod(nt=nt), to_sc1_mod(sc1=sc1))
    return vdst
# vdst:bce42a:opt, vaddr:0212e3, vdata:848ff7:b64x2, saddr:a37373 offset13s, sc0, nt, sc1 (1 Instructions) global_atomic_cmpswap_x2
def FLAT_vdst_bce42a_vaddr_0212e3_vdata_848ff7_saddr_a37373(instruction: str, context: Function, vdst: FLAT_VDST64_bce42a, vaddr: FLAT_VADDR32or64_0212e3, vdata: FLAT_VDATA128_848ff7, saddr: FLAT_SADDR64_a37373, offset13s: int | None = None, sc0: int | None = None, nt: int | None = None, sc1: int | None = None) -> FLAT_VDST64_bce42a:
    assert_vdst_optional_sc0(instruction, vdst, sc0, dst_dim=2, vdata=vdata)
    assert_vaddr_0212e3_saddr_a37373(vaddr, saddr)
    assert_length(vdata, 4)
    context.add_inst(instruction, to_opr(vdst) if sc0==1 and vdst!=None else None, to_opr(vaddr), to_opr(vdata), to_opr(saddr), to_offset13s_mod(offset13=offset13s), to_sc0_mod(sc0=sc0), to_nt_mod(nt=nt), to_sc1_mod(sc1=sc1))
    return vdst

######################################################

def FLAT(instruction: str) -> Tuple[FunctionType, str]:
    def prefix(prefix: str | tuple[str, ...]) -> bool:
        return instruction.startswith(prefix)
    def suffix(suffix: str | tuple[str, ...]) -> bool:
        return instruction.endswith(suffix)
    
    # VDST VADDR (14 inst)
    if prefix("flat_load"):
        if suffix("_dwordx2"):
            return FLAT_vdst_0f48d1_vaddr_9f7133, instruction # vdst:0f48d1, vaddr:9f7133 offset12 sc0 nt sc1
        if suffix("_dwordx3"):
            return FLAT_vdst_260aca_vaddr_9f7133, instruction # vdst:260aca, vaddr:9f7133 offset12 sc0 nt sc1
        if suffix("_dwordx4"):
            return FLAT_vdst_180bef_vaddr_9f7133, instruction # vdst:180bef, vaddr:9f7133 offset12 sc0 nt sc1
        return FLAT_vdst_fa7dbd_vaddr_9f7133, instruction # vdst:fa7dbd, vaddr:9f7133 offset12 sc0 nt sc1

    # VADDR VDATA (8 inst)
    if prefix("flat_store"):
        if suffix("_dwordx2"):
            return FLAT_vaddr_9f7133_vdata_9ad749, instruction # vaddr:9f7133, vdata:9ad749 offset12 sc0 nt sc1
        if suffix("_dwordx3"):
            return FLAT_vaddr_9f7133_vdata_cfb402, instruction # vaddr:9f7133, vdata:cfb402 offset12 sc0 nt sc1
        if suffix("_dwordx4"):
            return FLAT_vaddr_9f7133_vdata_848ff7, instruction # vaddr:9f7133, vdata:848ff7 offset12 sc0 nt sc1
        return FLAT_vaddr_9f7133_vdata_be4895, instruction # vaddr:9f7133, vdata:be4895 offset12 sc0 nt sc1

    # VDST VADDR VDATA (32 inst)
    if prefix("flat_atomic"):
        # vdst:56baf6:opt, vaddr:9f7133, vdata:be4895 offset12, sc0, nt, sc1 (9 Instructions) flat_atomic_add .. flat_atomic_xor
        # vdst:56baf6:opt, vaddr:9f7133, vdata:be4895:u32 offset12, sc0, nt, sc1 (4 Instructions) flat_atomic_dec .. flat_atomic_umin
        # vdst:56baf6:opt, vaddr:9f7133, vdata:be4895:i32 offset12, sc0, nt, sc1 (2 Instructions) flat_atomic_smax flat_atomic_smin

        # vdst:bce42a:opt, vaddr:9f7133, vdata:9ad749 offset12, sc0, nt, sc1 (9 Instructions) flat_atomic_add_f64 .. flat_atomic_xor_x2
        # vdst:bce42a:opt, vaddr:9f7133, vdata:9ad749:u64 offset12, sc0, nt, sc1 (4 Instructions) flat_atomic_dec_x2 .. flat_atomic_umin_x2
        # vdst:bce42a:opt, vaddr:9f7133, vdata:9ad749:i64 offset12, sc0, nt, sc1 (2 Instructions) flat_atomic_smax_x2 flat_atomic_smin_x2

        # vdst:56baf6:opt, vaddr:9f7133, vdata:9ad749:b32x2 offset12, sc0, nt, sc1 (1 Instructions) flat_atomic_cmpswap
        # vdst:bce42a:opt, vaddr:9f7133, vdata:848ff7:b64x2 offset12, sc0, nt, sc1 (1 Instructions) flat_atomic_cmpswap_x2
        if suffix("cmpswap_x2"): # 1 inst
            return FLAT_vdst_bce42a_vaddr_9f7133_vdata_848ff7, instruction # vdst:bce42a:opt, vaddr:9f7133, vdata:848ff7:b64x2 offset12, sc0, nt, sc1
        if suffix("cmpswap"): # 1 inst
            return FLAT_vdst_56baf6_vaddr_9f7133_vdata_9ad749, instruction # vdst:56baf6:opt, vaddr:9f7133, vdata:9ad749:b32x2 offset12, sc0, nt, sc1
        if suffix(("_f64", "_x2")): # 15 inst
            return FLAT_vdst_bce42a_vaddr_9f7133_vdata_9ad749, instruction # vdst:bce42a:opt, vaddr:9f7133, vdata:9ad749 offset12, sc0, nt, sc1
        return FLAT_vdst_56baf6_vaddr_9f7133_vdata_be4895, instruction # 15 inst vdst:56baf6:opt, vaddr:9f7133, vdata:be4895 offset12, sc0, nt, sc1

    raise ValueError(f"Unsupported instruction {instruction} for FLAT encoding")

def FLAT_GLBL_SCRATCH(instruction: str) -> Tuple[FunctionType, str]:
    def prefix(prefix: str | tuple[str, ...]) -> bool:
        return instruction.startswith(prefix)
    def suffix(suffix: str | tuple[str, ...]) -> bool:
        return instruction.endswith(suffix)
    
    # VADDR SADDR (10 inst)
    if prefix("global_load_lds"):
        return FLAT_vaddr_0212e3_saddr_a37373, instruction # vaddr:0212e3, saddr:a37373 offset13s sc0 nt sc1 (5 Instructions) global_load_lds_dword .. global_load_lds_ushort
    if prefix("scratch_load_lds"):
        return FLAT_vaddr_6ab80d_saddr_22dbc1, instruction # vaddr:6ab80d, saddr:22dbc1 offset13s, sc0, nt, sc1 (5 Instructions) scratch_load_lds_dword .. scratch_load_lds_ushort

    # VADDR VDATA SADDR
    if prefix("global_load"):
        if suffix("_dwordx2"):
            return FLAT_vdst_0f48d1_vaddr_0212e3_saddr_a37373, instruction # vdst:0f48d1, vaddr:0212e3, saddr:a37373 offset13s, sc0, nt, sc1 (1 Instructions) global_load_dwordx2
        if suffix("_dwordx3"):
            return FLAT_vdst_260aca_vaddr_0212e3_saddr_a37373, instruction # vdst:260aca, vaddr:0212e3, saddr:a37373 offset13s, sc0, nt, sc1 (1 Instructions) global_load_dwordx3
        if suffix("_dwordx4"):
            return FLAT_vdst_180bef_vaddr_0212e3_saddr_a37373, instruction # vdst:180bef, vaddr:0212e3, saddr:a37373 offset13s, sc0, nt, sc1 (1 Instructions) global_load_dwordx4
        return FLAT_vdst_fa7dbd_vaddr_0212e3_saddr_a37373, instruction # vdst:fa7dbd, vaddr:0212e3, saddr:a37373 offset13s, sc0, nt, sc1 (11 Instructions) global_load_dword .. global_load_ushort
    
   # VADDR VDATA SADDR
    if prefix("scratch_load"):
        if suffix("_dwordx2"):
            return FLAT_vdst_0f48d1_vaddr_6ab80d_saddr_22dbc1, instruction # vdst:0f48d1, vaddr:6ab80d, saddr:22dbc1 offset13s, sc0, nt, sc1 (1 Instructions) scratch_load_dwordx2
        if suffix("_dwordx3"):
            return FLAT_vdst_260aca_vaddr_6ab80d_saddr_22dbc1, instruction # vdst:260aca, vaddr:6ab80d, saddr:22dbc1 offset13s, sc0, nt, sc1 (1 Instructions) scratch_load_dwordx3
        if suffix("_dwordx4"):
            return FLAT_vdst_180bef_vaddr_6ab80d_saddr_22dbc1, instruction # vdst:180bef, vaddr:6ab80d, saddr:22dbc1 offset13s, sc0, nt, sc1 (1 Instructions) scratch_load_dwordx4
        return FLAT_vdst_fa7dbd_vaddr_6ab80d_saddr_22dbc1, instruction # vdst:fa7dbd, vaddr:6ab80d, saddr:22dbc1 offset13s, sc0, nt, sc1 (11 Instructions) scratch_load_dword .. scratch_load_ushort

    # VADDR VDATA SADDR
    if prefix("global_store"):
        if suffix("_dwordx2"):
            return FLAT_vaddr_0212e3_vdata_9ad749_saddr_a37373, instruction # vaddr:0212e3, vdata:9ad749, saddr:a37373 offset13s, sc0, nt, sc1 (1 Instructions) global_store_dwordx2
        if suffix("_dwordx3"):
            return FLAT_vaddr_0212e3_vdata_cfb402_saddr_a37373, instruction # vaddr:0212e3, vdata:cfb402, saddr:a37373 offset13s, sc0, nt, sc1 (1 Instructions) global_store_dwordx3
        if suffix("_dwordx4"):
            return FLAT_vaddr_0212e3_vdata_848ff7_saddr_a37373, instruction # vaddr:0212e3, vdata:848ff7, saddr:a37373 offset13s, sc0, nt, sc1 (1 Instructions) global_store_dwordx4
        return FLAT_vaddr_0212e3_vdata_be4895_saddr_a37373, instruction # vaddr:0212e3, vdata:be4895, saddr:a37373 offset13s, sc0, nt, sc1 (5 Instructions) global_store_byte .. global_store_short_d16_hi
    
    if prefix("scratch_store"):
        if suffix("_dwordx2"):
            return FLAT_vaddr_6ab80d_vdata_9ad749_saddr_22dbc1, instruction # vaddr:6ab80d, vdata:9ad749, saddr:22dbc1 offset13s, sc0, nt, sc1 (1 Instructions) scratch_store_dwordx2
        if suffix("_dwordx3"):
            return FLAT_vaddr_6ab80d_vdata_cfb402_saddr_22dbc1, instruction # vaddr:6ab80d, vdata:cfb402, saddr:22dbc1 offset13s, sc0, nt, sc1 (1 Instructions) scratch_store_dwordx3
        if suffix("_dwordx4"):
            return FLAT_vaddr_6ab80d_vdata_848ff7_saddr_22dbc1, instruction # vaddr:6ab80d, vdata:848ff7, saddr:22dbc1 offset13s, sc0, nt, sc1 (1 Instructions) scratch_store_dwordx4
        return FLAT_vaddr_6ab80d_vdata_be4895_saddr_22dbc1, instruction # vaddr:6ab80d, vdata:be4895, saddr:22dbc1 offset13s, sc0, nt, sc1 (5 Instructions) scratch_store_byte .. scratch_store_short_d16_hi

    if prefix("global_atomic"):
        if suffix("cmpswap_x2"):
            return FLAT_vdst_bce42a_vaddr_0212e3_vdata_848ff7_saddr_a37373, instruction # vdst:bce42a:opt, vaddr:0212e3, vdata:848ff7:b64x2, saddr:a37373 offset13s, sc0, nt, sc1 (1 Instructions) global_atomic_cmpswap_x2
        if suffix("cmpswap"):
            return FLAT_vdst_56baf6_vaddr_0212e3_vdata_9ad749_saddr_a37373, instruction # vdst:56baf6:opt, vaddr:0212e3, vdata:9ad749:b32x2, saddr:a37373 offset13s, sc0, nt, sc1 (1 Instructions) global_atomic_cmpswap
        if suffix(("_f64", "_x2")):
            return FLAT_vdst_bce42a_vaddr_0212e3_vdata_9ad749_saddr_a37373, instruction # vdst:bce42a:opt, vaddr:0212e3, vdata:9ad749, saddr:a37373 offset13s, sc0, nt, sc1 (9 Instructions) global_atomic_add_f64 .. global_atomic_xor_x2
        return FLAT_vdst_56baf6_vaddr_0212e3_vdata_be4895_saddr_a37373, instruction # vdst:56baf6:opt, vaddr:0212e3, vdata:be4895, saddr:a37373 offset13s, sc0, nt, sc1 (9 Instructions) global_atomic_add .. global_atomic_xor

    raise ValueError(f"Unsupported instruction {instruction} for FLAT SCRATCH/GLOBAL encoding")

#################################################################################################
#### DS https://llvm.org/docs/AMDGPU/AMDGPUAsmGFX940.html#ds
#################################################################################################

type DS_VDST32 = VReg | AccReg # https://llvm.org/docs/AMDGPU/gfx940_vdst_fa7dbd.html#amdgpu-synid-gfx940-vdst-fa7dbd
type DS_VDST = Sequence[VReg] | Sequence[AccReg] # https://llvm.org/docs/AMDGPU/gfx940_vdst_0f48d1.html#amdgpu-synid-gfx940-vdst-0f48d1 vdst-260aca vdst-180bef
type DS_VDATA32 = VReg | AccReg # https://llvm.org/docs/AMDGPU/gfx940_vdata_be4895.html#amdgpu-synid-gfx940-vdata-be4895
type DS_VDATA = Sequence[VReg] | Sequence[AccReg] # https://llvm.org/docs/AMDGPU/gfx940_vdata_9ad749.html#amdgpu-synid-gfx940-vdata-9ad749 vdata-cfb402
type DS_VADDR32 = VReg # https://llvm.org/docs/AMDGPU/gfx940_vaddr_f20ee4.html#amdgpu-synid-gfx940-vaddr-f20ee4

# https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-sw-offset16
class SWPattern(StrEnum):
    BitPattern = "" # offset:{0..0xFFFF}
    QuadPerm = "QUAD_PERM" # offset:swizzle(QUAD_PERM,{0..3},{0..3},{0..3},{0..3})
    BitMaskPerm = "BITMASK_PERM" # offset:swizzle(BITMASK_PERM, “<mask>”)
    Broadcast = "BROADCAST" # offset:swizzle(BROADCAST,{2..32},{0..N})
    Swap = "SWAP" # offset:swizzle(SWAP,{1..16})
    Reverse = "REVERSE" # offset:swizzle(REVERSE,{2..32})
"""
This is a special modifier that may be used with ds_swizzle_b32 instruction only. It specifies a swizzle pattern in numeric or symbolic form. The default value is 0.

Syntax

Description

offset:{0..0xFFFF}

Specifies a 16-bit swizzle pattern.

offset:swizzle(QUAD_PERM,{0..3},{0..3},{0..3},{0..3})

Specifies a quad permute mode pattern

Each number is a lane id.

offset:swizzle(BITMASK_PERM, “<mask>”)

Specifies a bitmask permute mode pattern.

The pattern converts a 5-bit lane id to another lane id with which the lane interacts.

The mask is a 5-character sequence which specifies how to transform the bits of the lane id.

The following characters are allowed:

“0” - set bit to 0.

“1” - set bit to 1.

“p” - preserve bit.

“i” - inverse bit.

offset:swizzle(BROADCAST,{2..32},{0..N})

Specifies a broadcast mode.

Broadcasts the value of any particular lane to all lanes in its group.

The first numeric parameter is a group size and must be equal to 2, 4, 8, 16 or 32.

The second numeric parameter is an index of the lane being broadcast.

The index must not exceed group size.

offset:swizzle(SWAP,{1..16})

Specifies a swap mode.

Swaps the neighboring groups of 1, 2, 4, 8 or 16 lanes.

offset:swizzle(REVERSE,{2..32})

Specifies a reverse mode.

Reverses the lanes for groups of 2, 4, 8, 16 or 32 lanes.

Note: numeric values may be specified as either integer numbers or absolute expressions.

Examples:

offset:255
offset:0xffff
offset:swizzle(QUAD_PERM, 0, 1, 2, 3)
offset:swizzle(BITMASK_PERM, "01pi0")
offset:swizzle(BROADCAST, 2, 0)
offset:swizzle(SWAP, 8)
offset:swizzle(REVERSE, 30 + 2)
"""

class DsSwizzlePatternMod(Mod):
    def __init__(self, type: SWPattern, value: list[int] | str) -> None:
        super().__init__("offset:swizzle")
        self.type: SWPattern = type
        self.value: list[int] | str = value

        match self.type:
            case SWPattern.BitPattern if isinstance(self.value, list) and len(self.value) == 1:
                pattern: int = self.value[0]
                assert 0 <= pattern <= 0xFFFF, f"BitPattern out of bounds 0 <= {pattern} <= {0xFFFF}"
            case SWPattern.QuadPerm if isinstance(self.value, list) and len(self.value) == 4:
                for l in self.value:
                    assert 0 <= l <= 3, f"Invalid lane id {l}, expected [0..3]"
            case SWPattern.BitMaskPerm if isinstance(self.value, str):
                assert len(self.value) == 5, f"Invalid length of mask perm: {self.value}"
                for c in self.value:
                    assert c in "01pi", f"Invalid mask char: {c}, expected 0,1,p,i"
            case SWPattern.Broadcast if isinstance(self.value, list) and len(self.value) == 2:
                gs: int = self.value[0] # group size
                idx: int = self.value[1]
                assert gs in (2,4,8,16,32), "Group size too large, expected 2,4,8,16,32"
                assert 0 <= idx < gs, f"Index {idx} out of group size bounds: {gs}"
            case SWPattern.Swap if isinstance(self.value, list) and len(self.value) == 1:
                swap: int = self.value[0]
                assert swap in (1, 2, 4, 8, 16), f"Invalid swap mode {swap}, expected 1,2,4,8,16"
            case SWPattern.Reverse if isinstance(self.value, list) and len(self.value) == 1:
                reverse: int = self.value[0]
                assert reverse in (2, 4, 8, 16, 32), f"Invalid reverse mode {reverse}, expected 2,4,8,16,32"
            case _:
                assert False, "Invalid DS swizzle pattern"

    def eval(self) -> str:
        match self.type:
            case SWPattern.BitPattern if isinstance(self.value, list) and len(self.value) == 1:
                return f"offset:{self.value[0]}"
            case SWPattern.QuadPerm if isinstance(self.value, list) and len(self.value) == 4:
                return f"offset:swizzle(QUAD_PERM, {', '.join([str(x) for x in self.value])})"
            case SWPattern.BitMaskPerm if isinstance(self.value, str):
                return f"offset:swizzle(BITMASK_PERM, \"{self.value}\")"
            case SWPattern.Broadcast if isinstance(self.value, list) and len(self.value) == 2:
                return f"offset:swizzle(BROADCAST, {self.value[0]}, {self.value[1]})"
            case SWPattern.Swap if isinstance(self.value, list) and len(self.value) == 1:
                return f"offset:swizzle(SWAP, {self.value[0]})"
            case SWPattern.Reverse if isinstance(self.value, list) and len(self.value) == 1:
                return f"offset:swizzle(REVERSE, {self.value[0]})"
            
        assert False, "Invalid DS swizzle pattern"

def ds_swizzle_bitpattern(value: int) -> DsSwizzlePatternMod:
    assert 0 <= value <= 0xFFFF, f"BitPattern out of bounds 0 <= {value} <= {0xFFFF}"
    return DsSwizzlePatternMod(SWPattern.BitPattern, value=[value])
def ds_swizzle_quadperm(l0: int, l1: int, l2: int, l3) -> DsSwizzlePatternMod:
    for l in (l0, l1, l2, l3):
        assert 0 <= l <= 3, f"Invalid lane id {l}, expected [0..3]"
    return DsSwizzlePatternMod(SWPattern.QuadPerm, value=[l0, l1, l2, l3])
def ds_swizzle_maskperm(value: str) -> DsSwizzlePatternMod:
    assert len(value) == 5, f"Invalid length of mask perm: {value}"
    for c in value:
        assert c in "01pi", f"Invalid mask char: {c}, expected 0,1,p,i"
    return DsSwizzlePatternMod(SWPattern.BitMaskPerm, value=value)
def ds_swizzle_broadcast(group_size: int, lane_idx: int) -> DsSwizzlePatternMod:
    assert group_size in (2,4,8,16,32), "Group size too large, expected 2,4,8,16,32"
    assert 0 <= lane_idx < group_size, f"Index {lane_idx} out of group size bounds: {group_size}"
    return DsSwizzlePatternMod(SWPattern.Broadcast, value=[group_size, lane_idx])
def ds_swizzle_swap(swap: int) -> DsSwizzlePatternMod:
    assert swap in (1, 2, 4, 8, 16), f"Invalid swap mode {swap}, expected 1,2,4,8,16"
    return DsSwizzlePatternMod(SWPattern.Swap, value=[swap])
def ds_swizzle_reverse(reverse: int) -> DsSwizzlePatternMod:
    assert reverse in (2, 4, 8, 16, 32), f"Invalid reverse mode {reverse}, expected 2,4,8,16,32"
    return DsSwizzlePatternMod(SWPattern.Reverse, value=[reverse])

class Offset8u0(OffsetMod): # https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-ds-offset80
    def __init__(self, offset: int) -> None:
        super().__init__(offset=offset, min=0, max=255, name="offset0")
def to_offset0_8u_mod(offset0: int | None) -> Offset8u0 | None:
    if offset0 != None:
        return Offset8u0(offset=offset0)
    return None

class Offset8u1(OffsetMod): # https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-ds-offset80
    def __init__(self, offset: int) -> None:
        super().__init__(offset=offset, min=0, max=255, name="offset1")
def to_offset1_8u_mod(offset1: int | None) -> Offset8u1 | None:
    if offset1 != None:
        return Offset8u1(offset=offset1)
    return None

class Offset16u(OffsetMod): # https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-ds-offset16
    def __init__(self, offset: int) -> None:
        super().__init__(offset=offset, min=0, max=0xFFFF)
def to_offset16u_mod(offset16: int | None) -> Offset16u | None:
    if offset16 != None:
        return Offset16u(offset=offset16)
    return None

class GdsMod(Mod): # https://llvm.org/docs/AMDGPUModifierSyntax.html#amdgpu-synid-gds
    def __init__(self) -> None:
        super().__init__("gds")
def to_gds_mod(gds: int | None) -> GdsMod | None:
    if gds == 1:
        return GdsMod()
    return None

# NONE
# ds_nop
# ds_gws_sema_p                                                                 offset gds
def DS_none(instruction: str, context: Function):
    context.add_inst(instruction)
def DS_none_mod(instruction: str, context: Function, offset16: int | None = None, gds: int | None = None):
    context.add_inst(instruction, to_offset16u_mod(offset16=offset16), to_gds_mod(gds=gds))

# VDST
# ds_append                      vdst                                           offset gds
def DS_vdst(instruction: str, context: Function, vdst: DS_VDST32, offset16: int | None = None, gds: int | None = None) -> DS_VDST32:
    context.add_inst(instruction, vdst, to_offset16u_mod(offset16=offset16), to_gds_mod(gds=gds))
    return vdst

# VDATA
# ds_gws_barrier                             vdata                              offset gds

def DS_vdata(instruction: str, context: Function, vdata: DS_VDATA32, offset16: int | None = None, gds: int | None = None):
    context.add_inst(instruction, vdata, to_offset16u_mod(offset16=offset16), to_gds_mod(gds=gds))

# VDST VADDR
# ds_read_b128                   vdst,       vaddr                              offset gds
# ds_swizzle_b32                 vdst,       vaddr                              pattern gds
# ds_read2_b32                   vdst:b32x2, vaddr                              offset0 offset1 gds

def impl_DS_vdst_vaddr(instruction: str, context: Function, dst_dim: int, vdst: DS_VDST32 | DS_VDST, vaddr: DS_VADDR32, offset16: int | None = None, gds: int | None = None):
    assert_if_length(vdst, dst_dim)
    context.add_inst(instruction, to_opr(vdst), vaddr, to_offset16u_mod(offset16=offset16), to_gds_mod(gds=gds))

def DS_vdst_vaddr(instruction: str, context: Function, vdst: DS_VDST32, vaddr: DS_VADDR32, offset16: int | None = None, gds: int | None = None) -> DS_VDST32:
    impl_DS_vdst_vaddr(instruction=instruction, context=context, dst_dim=1, vdst=vdst, vaddr=vaddr,offset16=offset16, gds=gds)
    return vdst
def DS_vdst2_vaddr(instruction: str, context: Function, vdst: DS_VDST, vaddr: DS_VADDR32, offset16: int | None = None, gds: int | None = None) -> DS_VDST:
    impl_DS_vdst_vaddr(instruction=instruction, context=context, dst_dim=2, vdst=vdst, vaddr=vaddr,offset16=offset16, gds=gds)
    return vdst
def DS_vdst3_vaddr(instruction: str, context: Function, vdst: DS_VDST, vaddr: DS_VADDR32, offset16: int | None = None, gds: int | None = None) -> DS_VDST:
    impl_DS_vdst_vaddr(instruction=instruction, context=context, dst_dim=3, vdst=vdst, vaddr=vaddr,offset16=offset16, gds=gds)
    return vdst
def DS_vdst4_vaddr(instruction: str, context: Function, vdst: DS_VDST, vaddr: DS_VADDR32, offset16: int | None = None, gds: int | None = None) -> DS_VDST:
    impl_DS_vdst_vaddr(instruction=instruction, context=context, dst_dim=4, vdst=vdst, vaddr=vaddr,offset16=offset16, gds=gds)
    return vdst

# ds_swizzle_b32                 vdst,       vaddr                              pattern gds
def DS_vdst_vaddr_swizzle(instruction: str, context: Function, vdst: DS_VDST32, vaddr: DS_VADDR32, pattern: DsSwizzlePatternMod, gds: int | None = None) -> DS_VDST32:
    context.add_inst(instruction, vdst, vaddr, pattern, to_gds_mod(gds=gds))
    return vdst
# ds_read2_b32                   vdst:b32x2, vaddr                              offset0 offset1 gds
def DS_vdst2_vaddr_offset01(instruction: str, context: Function, vdst: DS_VDST, vaddr: DS_VADDR32, offset0: int | None = None, offset1: int | None = None, gds: int | None = None) -> DS_VDST:
    assert_length(vdst, 2)
    context.add_inst(instruction, to_opr(vdst), vaddr, to_offset0_8u_mod(offset0=offset0), to_offset1_8u_mod(offset1=offset1), to_gds_mod(gds=gds))
    return vdst
# ds_read2st64_b64               vdst:b64x2, vaddr                              offset0 offset1 gds
def DS_vdst4_vaddr_offset01(instruction: str, context: Function, vdst: DS_VDST, vaddr: DS_VADDR32, offset0: int | None = None, offset1: int | None = None, gds: int | None = None) -> DS_VDST:
    assert_length(vdst, 4)
    context.add_inst(instruction, to_opr(vdst), vaddr, to_offset0_8u_mod(offset0=offset0), to_offset1_8u_mod(offset1=offset1), to_gds_mod(gds=gds))
    return vdst

# VADDR VDATA
def impl_DS_vaddr_vdata(instruction: str, context: Function, data_dim: int, vaddr: DS_VADDR32, vdata: DS_VDATA32 | DS_VDATA, offset16: int | None, gds: int | None):
    assert_if_length(vdata, data_dim)
    context.add_inst(instruction, vaddr, to_opr(vdata), to_offset16u_mod(offset16=offset16), to_gds_mod(gds=gds))

# ds_add_f32                                 vaddr,    vdata                    offset gds
def DS_vaddr_vdata(instruction: str, context: Function, vaddr: DS_VADDR32, vdata: DS_VDATA32, offset16: int | None = None, gds: int | None = None):
    impl_DS_vaddr_vdata(instruction=instruction, context=context, data_dim=1, vaddr=vaddr, vdata=vdata, offset16=offset16, gds=gds)
# ds_add_f64                                 vaddr,    vdata                    offset gds
def DS_vaddr2_vdata(instruction: str, context: Function, vaddr: DS_VADDR32, vdata: DS_VDATA, offset16: int | None = None, gds: int | None = None):
    impl_DS_vaddr_vdata(instruction=instruction, context=context, data_dim=2, vaddr=vaddr, vdata=vdata, offset16=offset16, gds=gds)
# ds_write_b96                               vaddr,    vdata                    offset gds
def DS_vaddr3_vdata(instruction: str, context: Function, vaddr: DS_VADDR32, vdata: DS_VDATA, offset16: int | None = None, gds: int | None = None):
    impl_DS_vaddr_vdata(instruction=instruction, context=context, data_dim=3, vaddr=vaddr, vdata=vdata, offset16=offset16, gds=gds)
# ds_write_b128                              vaddr,    vdata                    offset gds
def DS_vaddr4_vdata(instruction: str, context: Function, vaddr: DS_VADDR32, vdata: DS_VDATA, offset16: int | None = None, gds: int | None = None):
    impl_DS_vaddr_vdata(instruction=instruction, context=context, data_dim=4, vaddr=vaddr, vdata=vdata, offset16=offset16, gds=gds)

# VDST VADDR VDATA
# ds_bpermute_b32                vdst,       vaddr,    vdata                    offset
# ds_add_rtn_f32                 vdst,       vaddr,    vdata                    offset gds

def impl_DS_vdst_vaddr_vdata(instruction: str, context: Function, dst_data_dim: int, vdst: DS_VDST32 | DS_VDST, vaddr: DS_VADDR32, vdata: DS_VDATA32 | DS_VDATA, offset16: int | None, gds: int | None):
    assert_if_length(vdst, dst_data_dim)
    assert_if_length(vdata, dst_data_dim)
    context.add_inst(instruction, to_opr(vdst), vaddr, to_opr(vdata), to_offset16u_mod(offset16=offset16), to_gds_mod(gds=gds))

# ds_bpermute_b32                vdst,       vaddr,    vdata                    offset
def DS_vdst_vaddr_vdata_offset(instruction: str, context: Function, vdst: DS_VDST32, vaddr: DS_VADDR32, vdata: DS_VDATA32, offset16: int | None = None) -> DS_VDST32:
    impl_DS_vdst_vaddr_vdata(instruction=instruction, context=context, dst_data_dim=1, vdst=vdst, vaddr=vaddr, vdata=vdata, offset16=offset16, gds=None)
    return vdst
# ds_add_rtn_f32                 vdst,       vaddr,    vdata                    offset gds
def DS_vdst_vaddr_vdata_offset_gds(instruction: str, context: Function, vdst: DS_VDST32, vaddr: DS_VADDR32, vdata: DS_VDATA32, offset16: int | None = None, gds: int | None = None) -> DS_VDST32:
    impl_DS_vdst_vaddr_vdata(instruction=instruction, context=context, dst_data_dim=1, vdst=vdst, vaddr=vaddr, vdata=vdata, offset16=offset16, gds=gds)
    return vdst
# ds_add_rtn_f64                 vdst,       vaddr,    vdata                    offset gds
def DS_vdst2_vaddr_vdata2_offset_gds(instruction: str, context: Function, vdst: DS_VDST, vaddr: DS_VADDR32, vdata: DS_VDATA, offset16: int | None = None, gds: int | None = None) -> DS_VDST:
    impl_DS_vdst_vaddr_vdata(instruction=instruction, context=context, dst_data_dim=2, vdst=vdst, vaddr=vaddr, vdata=vdata, offset16=offset16, gds=gds)
    return vdst

# ADDR VDATA0 VDATA1
# ds_cmpst_b32                               vaddr,    vdata0,   vdata1         offset gds
# ds_write2_b32                              vaddr,    vdata0,   vdata1         offset0 offset1 gds

# ds_cmpst_b32                               vaddr,    vdata0,   vdata1         offset gds
def impl_DS_vaddr_vdata0_vdata1(instruction: str, context: Function, data_dim: int, vaddr: DS_VADDR32, vdata0: DS_VDATA32 | DS_VDATA, vdata1: DS_VDATA32 | DS_VDATA, offset16: int | None, gds: int | None):
    assert_if_length(vdata0, data_dim)
    assert_if_length(vdata1, data_dim)
    context.add_inst(instruction, vaddr, to_opr(vdata0), to_opr(vdata1),  to_offset16u_mod(offset16=offset16), to_gds_mod(gds=gds))

# ds_cmpst_b32                               vaddr,    vdata0,   vdata1         offset gds
def DS_vaddr_vdata0_vdata1_32(instruction: str, context: Function, vaddr: DS_VADDR32, vdata0: DS_VDATA32, vdata1: DS_VDATA32, offset16: int | None = None, gds: int | None = None):
    impl_DS_vaddr_vdata0_vdata1(instruction=instruction, context=context, data_dim=1, vaddr=vaddr, vdata0=vdata0, vdata1=vdata1, offset16=offset16, gds=gds)

# ds_cmpst_b64                               vaddr,    vdata0,   vdata1         offset gds
def DS_vaddr_vdata0_vdata1_64(instruction: str, context: Function, vaddr: DS_VADDR32, vdata0: DS_VDATA, vdata1: DS_VDATA, offset16: int | None = None, gds: int | None = None):
    impl_DS_vaddr_vdata0_vdata1(instruction=instruction, context=context, data_dim=2, vaddr=vaddr, vdata0=vdata0, vdata1=vdata1, offset16=offset16, gds=gds)

# ds_write2_b32                              vaddr,    vdata0,   vdata1         offset0 offset1 gds
def impl_DS_vaddr_vdata0_vdata1_offset01(instruction: str, context: Function, data_dim: int, vaddr: DS_VADDR32, vdata0: DS_VDATA32 | DS_VDATA, vdata1: DS_VDATA32 | DS_VDATA, offset0: int | None, offset1: int | None, gds: int | None):
    assert_if_length(vdata0, data_dim)
    assert_if_length(vdata1, data_dim)
    context.add_inst(instruction, vaddr, to_opr(vdata0), to_opr(vdata1), to_offset0_8u_mod(offset0=offset0), to_offset1_8u_mod(offset1=offset1), to_gds_mod(gds=gds))

# ds_write2_b32                              vaddr,    vdata0,   vdata1         offset0 offset1 gds
def DS_vaddr_vdata0_vdata1_offset01_32(instruction: str, context: Function, vaddr: DS_VADDR32, vdata0: DS_VDATA32, vdata1: DS_VDATA32, offset0: int | None = None, offset1: int | None = None, gds: int | None = None):
    impl_DS_vaddr_vdata0_vdata1_offset01(instruction=instruction, context=context, data_dim=1, vaddr=vaddr, vdata0=vdata0, vdata1=vdata1, offset0=offset0, offset1=offset1, gds=gds)

# ds_write2_b64                              vaddr,    vdata0,   vdata1         offset0 offset1 gds
def DS_vaddr_vdata0_vdata1_offset01_64(instruction: str, context: Function, vaddr: DS_VADDR32, vdata0: DS_VDATA, vdata1: DS_VDATA, offset0: int | None = None, offset1: int | None = None, gds: int | None = None):
    impl_DS_vaddr_vdata0_vdata1_offset01(instruction=instruction, context=context, data_dim=2, vaddr=vaddr, vdata0=vdata0, vdata1=vdata1, offset0=offset0, offset1=offset1, gds=gds)

# VDST VADDR VDATA0 VDATA1
# ds_cmpst_rtn_b32               vdst,       vaddr,    vdata0,   vdata1         offset gds
# ds_wrxchg2_rtn_b32             vdst:b32x2, vaddr,    vdata0,   vdata1         offset0 offset1 gds

# ds_cmpst_rtn_b32               vdst,       vaddr,    vdata0,   vdata1         offset gds
def impl_DS_vdst_vaddr_vdata0_vdata1(instruction: str, context: Function, dim: int, vdst: DS_VDST32 | DS_VDST, vaddr: DS_VADDR32, vdata0: DS_VDATA32 | DS_VDATA, vdata1: DS_VDATA32 | DS_VDATA, offset16: int | None, gds: int | None):
    assert_if_length(vdst, dim)
    assert_if_length(vdata0, dim)
    assert_if_length(vdata1, dim)
    context.add_inst(instruction, to_opr(vdst), vaddr, to_opr(vdata0), to_opr(vdata1), to_offset16u_mod(offset16=offset16), to_gds_mod(gds=gds))

#ds_cmpst_rtn_f32               vdst,       vaddr,    vdata0,   vdata1         offset gds
def DS_vdst_vaddr_vdata0_vdata1_32(instruction: str, context: Function, vdst: DS_VDST32, vaddr: DS_VADDR32, vdata0: DS_VDATA32, vdata1: DS_VDATA32, offset16: int | None = None, gds: int | None = None) -> DS_VDST32:
    impl_DS_vdst_vaddr_vdata0_vdata1(instruction=instruction, context=context, dim=1, vdst=vdst, vaddr=vaddr, vdata0=vdata0, vdata1=vdata1, offset16=offset16, gds=gds)
    return vdst
#ds_cmpst_rtn_f64               vdst,       vaddr,    vdata0,   vdata1         offset gds
def DS_vdst_vaddr_vdata0_vdata1_64(instruction: str, context: Function, vdst: DS_VDST, vaddr: DS_VADDR32, vdata0: DS_VDST, vdata1: DS_VDST, offset16: int | None = None, gds: int | None = None) -> DS_VDST:
    impl_DS_vdst_vaddr_vdata0_vdata1(instruction=instruction, context=context, dim=2, vdst=vdst, vaddr=vaddr, vdata0=vdata0, vdata1=vdata1, offset16=offset16, gds=gds)
    return vdst

# ds_wrxchg2_rtn_b32             vdst:b32x2, vaddr,    vdata0,   vdata1         offset0 offset1 gds
# ds_wrxchg2_rtn_b64             vdst:b64x2, vaddr,    vdata0,   vdata1         offset0 offset1 gds
def impl_DS_vdst_vaddr_vdata0_vdata1_offset01(instruction: str, context: Function, dim: int, vdst: DS_VDST32 | DS_VDST, vaddr: DS_VADDR32, vdata0: DS_VDATA32 | DS_VDATA, vdata1: DS_VDATA32 | DS_VDATA, offset0: int | None, offset1: int | None, gds: int | None):
    assert_if_length(vdst, dim)
    assert_if_length(vdata0, dim)
    assert_if_length(vdata1, dim)
    context.add_inst(instruction, to_opr(vdst), vaddr, to_opr(vdata0), to_opr(vdata1), to_offset0_8u_mod(offset0=offset0), to_offset1_8u_mod(offset1=offset1), to_gds_mod(gds=gds))

# ds_wrxchg2st64_rtn_b32         vdst:b32x2, vaddr,    vdata0,   vdata1         offset0 offset1 gds
def DS_vdst_vaddr_vdata0_vdata1_offset01_32(instruction: str, context: Function, vdst: DS_VDST32, vaddr: DS_VADDR32, vdata0: DS_VDATA32, vdata1: DS_VDATA32, offset0: int | None = None, offset1: int | None = None, gds: int | None = None) -> DS_VDST32:
    impl_DS_vdst_vaddr_vdata0_vdata1_offset01(instruction=instruction, context=context, dim=1, vdst=vdst, vaddr=vaddr, vdata0=vdata0, vdata1=vdata1, offset0=offset0, offset1=offset1, gds=gds)
    return vdst

# ds_wrxchg2st64_rtn_b64         vdst:b64x2, vaddr,    vdata0,   vdata1         offset0 offset1 gds
def DS_vdst_vaddr_vdata0_vdata1_offset01_64(instruction: str, context: Function, vdst: DS_VDST, vaddr: DS_VADDR32, vdata0: DS_VDATA, vdata1: DS_VDATA, offset0: int | None = None, offset1: int | None = None, gds: int | None = None) -> DS_VDST:
    impl_DS_vdst_vaddr_vdata0_vdata1_offset01(instruction=instruction, context=context, dim=2, vdst=vdst, vaddr=vaddr, vdata0=vdata0, vdata1=vdata1, offset0=offset0, offset1=offset1, gds=gds)
    return vdst

def DS(instruction: str) -> Tuple[FunctionType, str]:
    def prefix(prefix: str | tuple[str, ...]) -> bool:
        return instruction.startswith(prefix)
    def suffix(suffix: str | tuple[str, ...]) -> bool:
        return instruction.endswith(suffix)
    def eq(inst: str | tuple[str, ...]) -> bool:
        if isinstance(inst, str):
            return inst == instruction
        for s in inst:
            if s == instruction:
                return True
        return False
    
    # NONE
    if eq("ds_nop"): # 1 inst
        return DS_none, instruction    
    if eq(("ds_gws_sema_p","ds_gws_sema_release_all","ds_gws_sema_v")): # 3 inst
        return DS_none_mod, instruction
    
    # VDST
    if eq(("ds_append","ds_consume", "ds_read_addtid_b32")): # 3 inst
        return DS_vdst, instruction
    
    # VDATA
    if prefix("ds_gws_") or eq("ds_write_addtid_b32"): # 4 inst
        return DS_vdata, instruction
    
    # VDST VADDR
    if prefix("ds_read_"): # 14 inst
        if suffix("b128"):
            return DS_vdst4_vaddr, instruction
        if suffix("b96"):
            return DS_vdst3_vaddr, instruction
        if suffix("b64"):
            return DS_vdst2_vaddr, instruction
        return DS_vdst_vaddr, instruction

    if eq("ds_swizzle_b32"): # 1 inst
        return DS_vdst_vaddr_swizzle, instruction

    if prefix("ds_read2"): # 4 inst
        if suffix("_b32"):
            return DS_vdst2_vaddr_offset01, instruction
        if suffix("_b64"):
            return DS_vdst4_vaddr_offset01, instruction

    # VDST VADDR VDATA
    if suffix("permute_b32"): # 2 inst
        return DS_vdst_vaddr_vdata_offset, instruction
    
    # ds_add_rtn_f32 .. ds_xor_rtn_b64 (35 inst)
    if prefix(("ds_add_rtn", "ds_and_rtn", "ds_condxchg32_rtn", "ds_dec_rtn", "ds_inc_rtn", "ds_max_rtn", "ds_min_rtn", "ds_or_rtn", "ds_pk_add_rtn", "ds_rsub_rtn", "ds_sub_rtn", "ds_wrxchg_rtn", "ds_xor_rtn")):
        if suffix(("32", "16")):
            return DS_vdst_vaddr_vdata_offset_gds, instruction
        if suffix("64"):
            return DS_vdst2_vaddr_vdata2_offset_gds, instruction

    # VDST VADDR VDATA0 VDATA1
    if prefix(("ds_cmpst_rtn", "ds_mskor_rtn", "ds_wrap_rtn")): # 7 inst
        if suffix("32"):
            return DS_vdst_vaddr_vdata0_vdata1_32, instruction
        if suffix("64"):
            return DS_vdst_vaddr_vdata0_vdata1_64, instruction
    
    if prefix("ds_wrxchg2"): # 4 inst
        if suffix("rtn_b32"):
            return DS_vdst_vaddr_vdata0_vdata1_offset01_32, instruction
        if suffix("rtn_b64"):
            return DS_vdst_vaddr_vdata0_vdata1_offset01_64, instruction

    # ADDR VDATA0 VDATA1
    if prefix(("ds_cmpst_", "ds_mskor_")): # 6 inst
        if suffix("32"):
            return DS_vaddr_vdata0_vdata1_32, instruction
        if suffix("64"):
            return DS_vaddr_vdata0_vdata1_64, instruction
    
    if prefix("ds_write2"): # 4 inst
        if suffix("32"):
            return DS_vaddr_vdata0_vdata1_offset01_32, instruction
        if suffix("64"):
            return DS_vaddr_vdata0_vdata1_offset01_64, instruction

    # VADDR VDATA (40 inst)
    if prefix(("ds_add_", "ds_and_", "ds_dec_", "ds_inc_", "ds_max_", "ds_min_", "ds_or_", "ds_pk_add_", "ds_rsub_", "ds_sub_", "ds_write_", "ds_xor_")):
        if suffix("128"):
            return DS_vaddr4_vdata, instruction
        if suffix("96"):
            return DS_vaddr3_vdata, instruction
        if suffix("64"):
            return DS_vaddr2_vdata, instruction
        return DS_vaddr_vdata, instruction

    raise ValueError(f"Unsupported instruction {instruction} for DS encoding")

ENCODINGS: EncodingLUT = {
            'ENC_DS': DS, 
            'ENC_FLAT': FLAT,
            'ENC_FLAT_GLBL': FLAT_GLBL_SCRATCH,
            'ENC_FLAT_SCRATCH': FLAT_GLBL_SCRATCH,
            'ENC_SOP1': SOP1,
            'SOP1_INST_LITERAL': SOP1,
            'ENC_SOP2': SOP2,
            'SOP2_INST_LITERAL': SOP2,
            'ENC_SOPK': SOPK,
            'SOPK_INST_LITERAL': SOPK,
            'ENC_SOPC': SOPC,
            'SOPC_INST_LITERAL': SOPC,
            'ENC_SOPP': SOPP,
            'ENC_SMEM': SMEM,
            'ENC_VOP1': VOP1,
            'VOP1_INST_LITERAL': VOP1,
            'VOP1_VOP_DPP' : VOP1_dpp,
            'VOP1_VOP_SDWA': VOP1_sdwa,
            'ENC_VOP2': ENC_VOP2_INST_LITERAL,
            'VOP2_INST_LITERAL': ENC_VOP2_INST_LITERAL,
            'VOP2_VOP_DPP' : VOP2_VOP_DPP,
            'VOP2_VOP_SDWA': VOP2_VOP_SDWA,
            'VOP2_VOP_SDWA_SDST_ENC': VOP2_VOP_SDWA_SDST_ENC,
            'ENC_VOP3': VOP3,
            'VOP3_SDST_ENC': VOP3_SDST,
            'ENC_VOP3P': VOP3P,
            'VOP3P_MFMA': VOP3P_MFMA,
            'ENC_VOPC': VOPC,
            'VOPC_INST_LITERAL': VOPC,
            'VOPC_VOP_SDWA_SDST_ENC': VOPC_sdwa,
            'ENC_MUBUF': MUBUF,
            'ENC_MTBUF': MTBUF,
            }

EXPORTS: ExportTypes = {
    IMask.__name__: IMask,
    IMaskEnum.__name__: IMaskEnum,
    gpr_idx.__name__: gpr_idx,
    MsgType.__name__: MsgType,
    MsgOpGS.__name__: MsgOpGS,
    MsgOpGSDone.__name__: MsgOpGSDone,
    MsgOpSysMsg.__name__: MsgOpSysMsg,
    SendMsg.__name__: SendMsg,
    sendmsg.__name__: sendmsg,

    HwRegId.__name__: HwRegId,
    HwReg.__name__: HwReg,
    hwreg.__name__: hwreg,
    
    DppCtrlType.__name__: DppCtrlType,
    QuadPerm.__name__: QuadPerm,
    Select.__name__: Select,
    DstUnused.__name__: DstUnused,

    OpSel.__name__: OpSel,

    BufFormatMod.__name__: BufFormatMod,
    BufDataFormat.__name__: BufDataFormat,
    BufNumFormat.__name__: BufNumFormat,

    SWPattern.__name__: SWPattern,
    DsSwizzlePatternMod.__name__: DsSwizzlePatternMod,

    ds_swizzle_bitpattern.__name__: ds_swizzle_bitpattern,
    ds_swizzle_quadperm.__name__: ds_swizzle_quadperm,
    ds_swizzle_maskperm.__name__: ds_swizzle_maskperm,
    ds_swizzle_broadcast.__name__: ds_swizzle_broadcast,
    ds_swizzle_swap.__name__: ds_swizzle_swap,
    ds_swizzle_reverse.__name__: ds_swizzle_reverse,

    lgkmcnt.__name__: lgkmcnt,
    vmcnt.__name__: vmcnt,
    expcnt.__name__: expcnt,
    lgkmcnt_sat.__name__: lgkmcnt_sat,
    vmcnt_sat.__name__: vmcnt_sat,
    expcnt_sat.__name__: expcnt_sat
}

EXPORT_REGS: ExportRegisters = [M0(), Scc(), VccZ(), VccLo(), VccHi(), Vcc(), ExecZ(), ExecLo(), ExecHi(), Exec(), FlatScratchLo(), FlatScratchHi(), FlatScratch(), XNackMaskLo(), XNackMaskHi(), XNackMask()]
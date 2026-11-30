# Copyright Advanced Micro Devices, Inc.
# SPDX-License-Identifier: MIT

# https://github.com/llvm/llvm-project/pull/184710

# https://github.com/jwanggit86/llvm-project/blob/gfx950-rst-docs/llvm/docs/AMDGPU/AMDGPUAsmGFX950.rst
# https://github.com/jwanggit86/llvm-project/blob/gfx950-rst-docs/llvm/docs/AMDGPU/gfx950_operands.rst

from typing import Sequence
from enum import Enum
from types import FunctionType

from ..encoding import cdna3
from ..function import Function
from ..operands import *
from ..regs import *
from .generic import EncodingLUT, ExportRegisters, ExportTypes

# VOP1_vdst32_89680f_vsrc32_6802ce:
# v_permlane16_swap_b32          :ref:`vdst<amdgpu_synid_gfx950_vdst_89680f>`,     :ref:`src0<amdgpu_synid_gfx950_src0_6802ce>`
# v_permlane32_swap_b32          :ref:`vdst<amdgpu_synid_gfx950_vdst_89680f>`,     :ref:`src0<amdgpu_synid_gfx950_src0_6802ce>`

# VOP1_vdst32_89680f_src32_4de5c6:
# v_cvt_f32_bf16                 :ref:`vdst<amdgpu_synid_gfx950_vdst_89680f>`,     :ref:`src0<amdgpu_synid_gfx950_src0_06ee74>`
# v_exp_legacy_f32               :ref:`vdst<amdgpu_synid_gfx950_vdst_89680f>`,     :ref:`src0<amdgpu_synid_gfx950_src0_06ee74>`
# v_prng_b32                     :ref:`vdst<amdgpu_synid_gfx950_vdst_89680f>`,     :ref:`src0<amdgpu_synid_gfx950_src0_06ee74>`
# v_log_legacy_f32               :ref:`vdst<amdgpu_synid_gfx950_vdst_89680f>`,     :ref:`src0<amdgpu_synid_gfx950_src0_06ee74>`

def VOP1(instruction: str) -> tuple[FunctionType, str]:
    match instruction:
        case "v_permlane16_swap_b32" | "v_permlane32_swap_b32":
            return cdna3.VOP1_vdst32_89680f_vsrc32_6802ce, instruction
        case "v_cvt_f32_bf16" | "v_exp_legacy_f32" | "v_prng_b32" | "v_log_legacy_f32":
            return cdna3.VOP1_vdst32_89680f_src32_4de5c6, instruction

    return cdna3.VOP1(instruction=instruction)

def VOP1_sdwa(instruction: str) -> tuple[FunctionType | None, str]:
    # VOP1_VOP_SDWA: NOTE: current https://github.com/jwanggit86/llvm-project/blob/320fc9a1e9b30508040dd685612156d48e28be38/llvm/docs/AMDGPU/AMDGPUAsmGFX950.rst is still not accurate w.r.t instruction modifiers!
    #         (+)v_log_legacy_f32_sdwa  vdst:89680f, src0:06ee74 src0_sel src1_sel dst_sel dst_unused bank_mask row_mask bound_ctrl quad_perm row_shr row_shl row_ror row_bcast
    #         (+)v_exp_legacy_f32_sdwa  vdst:89680f, src0:06ee74 src0_sel src1_sel dst_sel dst_unused bank_mask row_mask bound_ctrl quad_perm row_shr row_shl row_ror row_bcast
    #         +v_prng_b32_sdwa          vdst:89680f, src0:06ee74 src0_sel src1_sel dst_sel dst_unused bank_mask row_mask bound_ctrl quad_perm row_shr row_shl row_ror row_bcast
    #         +v_cvt_f32_bf16_sdwa      vdst:89680f, src0:06ee74 src0_sel src1_sel dst_sel dst_unused bank_mask row_mask bound_ctrl quad_perm row_shr row_shl row_ror row_bcast 
    # NOTE FW: v_log_legacy_f32_sdwa and v_exp_legacy_f32_sdwa were removed again in last isa\amdgpu_isa_cdna4.xml update 
    match instruction:
        case "v_cvt_f32_bf16_sdwa" | "v_prng_b32_sdwa": # use same as cnda3: v_cvt_f32_f16_sdwa      vdst:89680f, src:d578c4 clamp omod dst_sel dst_unused src0_sel
            return cdna3.VOP1_sdwa_vdst32_89680f_src32_d578c4_clamp_omod_dstsel_dstunused_src0sel, instruction

    return cdna3.VOP1_sdwa(instruction=instruction)

def VOP1_dpp(instruction: str) -> tuple[FunctionType | None, str]:
    # VOP1_VOP_DPP:
    #         (+)v_log_legacy_f32_dpp (not 'new' in cdna4, was just missing from previous spec.xml)
    #         (+)v_exp_legacy_f32_dpp (not 'new' in cdna4, was just missing from previous spec.xml)
    #         +v_prng_b32_dpp  vdst:89680f, src0:06ee74 src0_sel src1_sel dst_sel dst_unused bank_mask row_mask bound_ctrl quad_perm row_shr row_shl row_ror 
    #         +v_cvt_f32_bf16_dpp VOP1_dpp32_vdst32_89680f_vsrc32_6802ce

    match instruction:
        case "v_cvt_f32_bf16_dpp" | "v_prng_b32_dpp": # same as cndna3 v_cvt_f32_f16_dpp       vdst:89680f, vsrc:6802ce dpp32_ctrl row_mask bank_mask bound_ctrl
            return cdna3.VOP1_dpp32_vdst32_89680f_vsrc32_6802ce, instruction

    return cdna3.VOP1_dpp(instruction=instruction)

#  v_dot2c_f32_bf16               :ref:`vdst<amdgpu_synid_gfx950_vdst_89680f>`,               :ref:`src0<amdgpu_synid_gfx950_src0_06ee74>`,     :ref:`vsrc1<amdgpu_synid_gfx950_vsrc1_6802ce>`
def ENC_VOP2_INST_LITERAL(instruction: str) -> tuple[FunctionType, str]:
    if instruction == "v_dot2c_f32_bf16":
        return cdna3.VOP2_vdst32_89680f_src32_e1561c_vsrc32_6802ce, instruction
    return cdna3.ENC_VOP2_INST_LITERAL(instruction=instruction)
    
def VOP2_VOP_DPP(instruction: str) -> tuple[FunctionType, str]:
    if instruction == "v_dot2c_f32_bf16_dpp":
        return cdna3.VOP2_dpp32_vdst32_89680f_vsrc32_6802ce_vsrc32_6802ce, instruction
    return cdna3.VOP2_VOP_DPP(instruction=instruction)

# type VOP3_VSRC_1d4114 = Sequence[VReg] NOTE: v_cvt_scalef32_pk_f32_bf8 uses 1d4114 as 16bit OPR_SRC_NOLIT single VReg, so 1d4114 is not unique here

# https://llvm.org/docs/AMDGPU/gfx950_operands.html#amdgpu-synid-gfx950-src0-14b47a
# Size: 1 dword.
# Operands: v, s, flat_scratch, xnack_mask, vcc, ttmp, m0, exec, vccz, execz, scc, fconst
# https://llvm.org/docs/AMDGPU/gfx950_operands.html#amdgpu-synid-gfx950-src1-14b47a
# Size: 1 dword.
# Operands: v, s, flat_scratch, xnack_mask, vcc, ttmp, m0, exec, vccz, execz, scc, fconst
type VOP3_SRC32_14b47a = VReg | SReg | FlatScratchHi | FlatScratchLo | XNackMaskHi | XNackMaskLo | VccHi | VccLo | TtmpReg | M0 | ExecHi | ExecLo | VccZ | ExecZ | Scc | FConst

# vdst:2eda77, src0:1d4114, src1:14b47a (2 inst) v_cvt_scalef32_pk32_f32_bf6 v_cvt_scalef32_pk32_f32_fp6
# VDST FMT_NUM_PK32_F32 OPR_VGPR            1024    32  eda77
# SRC0 FMT_NUM_PK32_BF6 OPR_SRC_VGPR        192     6   1d4114
# SRC1 FMT_NUM_F32 OPR_SRC_SIMPLE           32      1   14b47a
type VOP3_VDST_2eda77 = Sequence[VReg]
def VOP3_vdst_2eda77_vsrc_1d4114_src_14b47a(instruction: str, context: Function, vdst: VOP3_VDST_2eda77, src0: Sequence[VReg], src1: VOP3_SRC32_14b47a) -> VOP3_VDST_2eda77:
    assert_length(vdst, 32)
    assert_length(src0, 6)
    context.add_inst(instruction, to_opr(vdst), to_opr(src0), to_opr(src1))
    return vdst

# vdst:bdb32f, src0:1d4114, src1:14b47a (3 inst) v_cvt_scalef32_pk_f32_bf8 v_cvt_scalef32_pk_f32_fp4 v_cvt_scalef32_pk_f32_fp8
# VDST FMT_NUM_PK2_F32 OPR_VGPR             64      2 bdb32f
# SRC0 FMT_NUM_PK2_BF8 OPR_SRC_NOLIT        16/8    1 1d4114
# SRC1 FMT_NUM_F32 OPR_SRC_SIMPLE           32      1 14b47a
type VOP3_VDST_bdb32f = Sequence[VReg]
type VOP3_SRC32_OPR_SRC_NOLIT_1d4114 = SReg | VReg | XNackMaskLo | XNackMaskHi | FlatScratchLo | FlatScratchHi | TtmpReg | M0 | VccLo | VccHi | VccZ | ExecLo | ExecHi | ExecZ | Scc | InlineConstValue
def VOP3_vdst_bdb32f_vsrc_1d4114_src_14b47a_opsel(instruction: str, context: Function, vdst: VOP3_VDST_bdb32f, src0: VOP3_SRC32_OPR_SRC_NOLIT_1d4114, src1: VOP3_SRC32_14b47a, op_sel: cdna3.OpSel | None = None) -> VOP3_VDST_bdb32f:
    assert_length(vdst, 2)
    context.add_inst(instruction, to_opr(vdst), to_opr(src0), to_opr(src1), cdna3.to_opsel_mod(op_sel=op_sel, check_cnt=3))
    return vdst

# vdst:5f7812, src0:1d4114, src1:14b47a (4 Inst) v_cvt_scalef32_pk32_bf16_bf6 v_cvt_scalef32_pk32_bf16_fp6 v_cvt_scalef32_pk32_f16_bf6 v_cvt_scalef32_pk32_f16_fp6
# VDST FMT_NUM_PK32_BF16 OPR_VGPR           512     16  5f7812
# SRC0 FMT_NUM_PK32_BF6 OPR_SRC_VGPR        192     6   1d4114
# SRC1 FMT_NUM_F32 OPR_SRC_SIMPLE           32      1   14b47a
type VOP3_VDST_5f7812 = Sequence[VReg]
def VOP3_vdst_5f7812_vsrc_1d4114_src_14b47a(instruction: str, context: Function, vdst: VOP3_VDST_5f7812, src0: Sequence[VReg], src1: VOP3_SRC32_14b47a) -> VOP3_VDST_5f7812:
    assert_length(vdst, 16)
    assert_length(src0, 6)
    context.add_inst(instruction, to_opr(vdst), to_opr(src0), to_opr(src1))
    return vdst

# vdst:363335, src0:1d4114, src1:14b47a (4 Inst) v_cvt_scalef32_pk32_bf6_bf16 v_cvt_scalef32_pk32_bf6_f16 v_cvt_scalef32_pk32_fp6_bf16 v_cvt_scalef32_pk32_fp6_f16
# VDST FMT_NUM_PK32_BF6 OPR_VGPR           192     6    363335
# SRC0 FMT_NUM_PK32_BF16 OPR_SRC_VGPR      512     16   1d4114
# SRC1 FMT_NUM_F32 OPR_SRC_SIMPLE          32      1    14b47a
type VOP3_VDST_363335 = Sequence[VReg]
def VOP3_vdst_363335_vsrc_1d4114_src_14b47a(instruction: str, context: Function, vdst: VOP3_VDST_363335, src0: Sequence[VReg], src1: VOP3_SRC32_14b47a) -> VOP3_VDST_363335:
    assert_length(vdst, 6)
    assert_length(src0, 16)
    context.add_inst(instruction, to_opr(vdst), to_opr(src0), to_opr(src1))
    return vdst

#######################################################################################

# vdst:89680f, src0:1d4114, src1:14b47a (20 Inst) v_cvt_pk_bf16_f32 .. v_cvt_sr_f16_f32
# VDST FMT_NUM_PK2_BF16 OPR_VGPR            32/16/8     1    89680f
# SRC0 FMT_NUM_F32 OPR_SRC_NOLIT            32/16/8     1    1d4114
# SRC1 FMT_NUM_F32 OPR_SRC_SIMPLE           32          1    14b47a
type VOP3_VDST_89680f = VReg
# v_cvt_pk_bf16_f32       vdst:89680f, src0:1d4114, src1:14b47a OPR_VGPR 32 OPR_SRC_NOLIT 32 OPR_SRC_SIMPLE 32 mul, div (not both!)
# v_cvt_pk_f16_f32        vdst:89680f, src0:1d4114, src1:14b47a OPR_VGPR 32 OPR_SRC_NOLIT 32 OPR_SRC_SIMPLE 32 mul, div (not both!)
def VOP3_vdst_89680f_vsrc_1d4114_src_14b47a_clamp_omod(instruction: str, context: Function, vdst: VOP3_VDST_89680f, src0: VOP3_SRC32_OPR_SRC_NOLIT_1d4114, src1: VOP3_SRC32_14b47a, clamp: int | None = None, mul: int | None = None, div: int | None = None) -> VOP3_VDST_89680f:
    assert not (mul != None and div != None), f"{instruction} only supports mul OR div, not both." # unit tests reveiled that llvm-mc does not accept both mul and div modifier for v_cvt_pk_bf16_f32 and v_cvt_pk_f16_f32
    context.add_inst(instruction, to_opr(vdst), to_opr(src0), to_opr(src1), cdna3.to_clamp_mod(clamp=clamp), cdna3.to_mul_mod(mul=mul), cdna3.to_div_mod(div=div))
    return vdst

# v_cvt_scalef32_f32_bf8  vdst:89680f, src0:1d4114, src1:14b47a OPR_VGPR 32 OPR_SRC_NOLIT  8 OPR_SRC_SIMPLE 32 op_sel
# v_cvt_scalef32_f32_fp8  vdst:89680f, src0:1d4114, src1:14b47a OPR_VGPR 32 OPR_SRC_NOLIT  8 OPR_SRC_SIMPLE 32 op_sel
# v_cvt_scalef32_f16_bf8  vdst:89680f, src0:1d4114, src1:14b47a OPR_VGPR 16 OPR_SRC_NOLIT  8 OPR_SRC_SIMPLE 32 op_sel
# v_cvt_scalef32_f16_fp8  vdst:89680f, src0:1d4114, src1:14b47a OPR_VGPR 16 OPR_SRC_NOLIT  8 OPR_SRC_SIMPLE 32 op_sel
# v_cvt_scalef32_pk_bf16_fp4      vdst:89680f, src0:1d4114, src1:14b47a OPR_VGPR 32 OPR_SRC_NOLIT  8 OPR_SRC_SIMPLE 32 op_sel
# v_cvt_scalef32_pk_f16_fp4       vdst:89680f, src0:1d4114, src1:14b47a OPR_VGPR 32 OPR_SRC_NOLIT  8 OPR_SRC_SIMPLE 32 op_sel
# v_cvt_scalef32_pk_bf8_bf16      vdst:89680f, src0:1d4114, src1:14b47a OPR_VGPR 16 OPR_SRC_NOLIT 32 OPR_SRC_SIMPLE 32 op_sel
# v_cvt_scalef32_pk_bf8_f16       vdst:89680f, src0:1d4114, src1:14b47a OPR_VGPR 16 OPR_SRC_NOLIT 32 OPR_SRC_SIMPLE 32 op_sel
# v_cvt_scalef32_pk_fp8_bf16      vdst:89680f, src0:1d4114, src1:14b47a OPR_VGPR 16 OPR_SRC_NOLIT 32 OPR_SRC_SIMPLE 32 op_sel
# v_cvt_scalef32_pk_fp8_f16       vdst:89680f, src0:1d4114, src1:14b47a OPR_VGPR 16 OPR_SRC_NOLIT 32 OPR_SRC_SIMPLE 32 op_sel
def VOP3_vdst_89680f_vsrc_1d4114_src_14b47a_opsel3(instruction: str, context: Function, vdst: VOP3_VDST_89680f, src0: VOP3_SRC32_OPR_SRC_NOLIT_1d4114, src1: VOP3_SRC32_14b47a, op_sel: cdna3.OpSel | None = None) -> VOP3_VDST_89680f:
    context.add_inst(instruction, to_opr(vdst), to_opr(src0), to_opr(src1), cdna3.to_opsel_mod(op_sel=op_sel, check_cnt=3))
    return vdst

# v_cvt_scalef32_pk_fp4_bf16      vdst:89680f, src0:1d4114, src1:14b47a OPR_VGPR  8 OPR_SRC_NOLIT 32 OPR_SRC_SIMPLE 32 op_sel
# v_cvt_scalef32_pk_fp4_f16       vdst:89680f, src0:1d4114, src1:14b47a OPR_VGPR  8 OPR_SRC_NOLIT 32 OPR_SRC_SIMPLE 32 op_sel
def VOP3_vdst_89680f_vsrc_1d4114_src_14b47a_opsel4(instruction: str, context: Function, vdst: VOP3_VDST_89680f, src0: VOP3_SRC32_OPR_SRC_NOLIT_1d4114, src1: VOP3_SRC32_14b47a, op_sel: cdna3.OpSel | None = None) -> VOP3_VDST_89680f:
    context.add_inst(instruction, to_opr(vdst), to_opr(src0), to_opr(src1), cdna3.to_opsel_mod(op_sel=op_sel, check_cnt=4))
    return vdst

################################################ DSTBYTE SELECT
#   v_cvt_scalef32_pk_fp4_bf16
#   v_cvt_scalef32_pk_fp4_f16
#   v_cvt_scalef32_pk_fp4_f32
#   v_cvt_scalef32_sr_bf8_bf16
#   v_cvt_scalef32_sr_bf8_f16
#   v_cvt_scalef32_sr_bf8_f32
#   v_cvt_scalef32_sr_fp8_bf16
#   v_cvt_scalef32_sr_fp8_f16
#   v_cvt_scalef32_sr_fp8_f32
#   v_cvt_scalef32_sr_pk_fp4_bf16
#   v_cvt_scalef32_sr_pk_fp4_f16
#   v_cvt_scalef32_sr_pk_fp4_f32
#   v_cvt_sr_bf8_f32
#   v_cvt_sr_fp8_f32

# vdst:363335, src0:1d4114, src1:d52854, src2:14b47a (2 Inst) v_cvt_scalef32_2xpk16_bf6_f32 v_cvt_scalef32_2xpk16_fp6_f32
# VDST FMT_NUM_PK32_BF6 OPR_VGPR            192     6    363335
# SRC0 FMT_NUM_PK16_F32 OPR_SRC_VGPR        512     16   1d4114
# SRC1 FMT_NUM_PK16_F32 OPR_SRC_VGPR        512     16   d52854
# SRC2 OPR_SRC_SIMPLE OPR_SRC_SIMPLE        32      1    14b47a
# NOTE: here SRC0=1d4114 but SRC1=d52854 even though both are same size OPR_SRC_VGPR.
# type VOP3_VDST_363335 = Sequence[VReg]
def VOP3_vdst_363335_vsrc_1d4114_vsrc_d52854_src_14b47a(instruction: str, context: Function, vdst: VOP3_VDST_363335, src0: Sequence[VReg], src1: Sequence[VReg], src2: VOP3_SRC32_14b47a) -> VOP3_VDST_363335:
    assert_length(vdst, 6)
    assert_length(src0, 16)
    assert_length(src1, 16)
    context.add_inst(instruction, to_opr(vdst), to_opr(src0), to_opr(src1), to_opr(src2))
    return vdst

# vdst:363335, src0:1d4114, src1:14b47a, src2:14b47a (6 Inst) v_cvt_scalef32_sr_pk32_bf6_bf16 v_cvt_scalef32_sr_pk32_bf6_f16 v_cvt_scalef32_sr_pk32_bf6_f32 v_cvt_scalef32_sr_pk32_fp6_bf16 v_cvt_scalef32_sr_pk32_fp6_f16 v_cvt_scalef32_sr_pk32_fp6_f32
# VDST FMT_NUM_PK32_BF6 OPR_VGPR            192         6       363335
# SRC0 FMT_NUM_PK32_BF16 OPR_SRC_VGPR       512/1024    16/32   1d4114
# SRC1 FMT_NUM_U32 OPR_SRC_SIMPLE           32          1       14b47a (UNSIGNED)
# SRC2 FMT_NUM_F32 OPR_SRC_SIMPLE           32          1       14b47a
# v_cvt_scalef32_sr_pk32_bf6_bf16   192 512 32 32
# v_cvt_scalef32_sr_pk32_bf6_f16    192 512 32 32
# v_cvt_scalef32_sr_pk32_fp6_bf16   192 512 32 32
# v_cvt_scalef32_sr_pk32_fp6_f16    192 512 32 32
def VOP3_vdst_363335_vsrc_1d4114_vsrc_14b47a_src_14b47a_512(instruction: str, context: Function, vdst: VOP3_VDST_363335, src0: Sequence[VReg], src1: VOP3_SRC32_14b47a, src2: VOP3_SRC32_14b47a) -> VOP3_VDST_363335:
    assert_length(vdst, 6)
    assert_length(src0, 16)
    context.add_inst(instruction, to_opr(vdst), to_opr(src0), to_opr(src1), to_opr(src2))
    return vdst
# v_cvt_scalef32_sr_pk32_fp6_f32    192 1024 32 32
# v_cvt_scalef32_sr_pk32_bf6_f32    192 1024 32 32
def VOP3_vdst_363335_vsrc_1d4114_vsrc_14b47a_src_14b47a_1024(instruction: str, context: Function, vdst: VOP3_VDST_363335, src0: Sequence[VReg], src1: VOP3_SRC32_14b47a, src2: VOP3_SRC32_14b47a) -> VOP3_VDST_363335:
    assert_length(vdst, 6)
    assert_length(src0, 32)
    context.add_inst(instruction, to_opr(vdst), to_opr(src0), to_opr(src1), to_opr(src2))
    return vdst

# vdst:89680f, src0:1d4114, src1:14b47a, src2:14b47a (18 Inst) v_ashr_pk_i8_i32 .. v_minimum3_f32
# VDST FMT_NUM_PK2_I8 OPR_VGPR                  8/16/32     1       89680f
# SRC0 FMT_NUM_I32 OPR_SRC_NOLIT/OPR_SRC_VGPR   16/32/64    1/2     1d4114
# SRC1 FMT_NUM_I32 OPR_SRC_SIMPLE               16/32       1       14b47a
# SRC2 FMT_NUM_U32 OPR_SRC_SIMPLE               16/32       1       14b47a

# v_ashr_pk_i8_i32              VDST:   FMT_NUM_PK2_I8  OPR_VGPR    16  SRC0:   FMT_NUM_I32         OPR_SRC_NOLIT 32    SRC2:   FMT_NUM_I32 OPR_SRC_SIMPLE  32  SRC2:   FMT_NUM_U32 OPR_SRC_SIMPLE  32 op_sel 4
# v_ashr_pk_u8_i32              VDST:   FMT_NUM_PK2_U8  OPR_VGPR    16  SRC0:   FMT_NUM_I32         OPR_SRC_NOLIT 32    SRC2:   FMT_NUM_I32 OPR_SRC_SIMPLE  32  SRC2:   FMT_NUM_U32 OPR_SRC_SIMPLE  32 op_sel 4
# v_bitop3_b16                  VDST:   FMT_NUM_B16     OPR_VGPR    16  SRC0:   FMT_NUM_B16         OPR_SRC_NOLIT 16    SRC2:   FMT_NUM_B16 OPR_SRC_SIMPLE  16  SRC2:   FMT_NUM_B16 OPR_SRC_SIMPLE  16 op_sel 4
# v_bitop3_b32                  VDST:   FMT_NUM_B32     OPR_VGPR    32  SRC0:   FMT_NUM_B32         OPR_SRC_NOLIT 32    SRC2:   FMT_NUM_B32 OPR_SRC_SIMPLE  32  SRC2:   FMT_NUM_B32 OPR_SRC_SIMPLE  32
# v_cvt_scalef32_pk_bf8_f32     VDST:   FMT_NUM_PK2_BF8 OPR_VGPR    16  SRC0:   FMT_NUM_F32         OPR_SRC_NOLIT 32    SRC2:   FMT_NUM_F32 OPR_SRC_SIMPLE  32  SRC2:   FMT_NUM_F32 OPR_SRC_SIMPLE  32 op_sel 4
# v_cvt_scalef32_pk_fp4_f32     VDST:   FMT_NUM_PK2_FP4 OPR_VGPR     8  SRC0:   FMT_NUM_F32         OPR_SRC_NOLIT 32    SRC2:   FMT_NUM_F32 OPR_SRC_SIMPLE  32  SRC2:   FMT_NUM_F32 OPR_SRC_SIMPLE  32 op_sel 4
# v_cvt_scalef32_pk_fp8_f32     VDST:   FMT_NUM_PK2_FP8 OPR_VGPR    16  SRC0:   FMT_NUM_F32         OPR_SRC_NOLIT 32    SRC2:   FMT_NUM_F32 OPR_SRC_SIMPLE  32  SRC2:   FMT_NUM_F32 OPR_SRC_SIMPLE  32 op_sel 4
# v_cvt_scalef32_sr_bf8_bf16    VDST:   FMT_NUM_BF8     OPR_VGPR     8  SRC0:   FMT_NUM_BF16        OPR_SRC_NOLIT 16    SRC2:   FMT_NUM_U32 OPR_SRC_SIMPLE  32  SRC2:   FMT_NUM_F32 OPR_SRC_SIMPLE  32 op_sel 4
# v_cvt_scalef32_sr_bf8_f16     VDST:   FMT_NUM_BF8     OPR_VGPR     8  SRC0:   FMT_NUM_F16         OPR_SRC_NOLIT 16    SRC2:   FMT_NUM_U32 OPR_SRC_SIMPLE  32  SRC2:   FMT_NUM_F32 OPR_SRC_SIMPLE  32 op_sel 4
# v_cvt_scalef32_sr_bf8_f32     VDST:   FMT_NUM_BF8     OPR_VGPR     8  SRC0:   FMT_NUM_F32         OPR_SRC_NOLIT 32    SRC2:   FMT_NUM_U32 OPR_SRC_SIMPLE  32  SRC2:   FMT_NUM_F32 OPR_SRC_SIMPLE  32 op_sel 4
# v_cvt_scalef32_sr_fp8_bf16    VDST:   FMT_NUM_FP8     OPR_VGPR     8  SRC0:   FMT_NUM_BF16        OPR_SRC_NOLIT 16    SRC2:   FMT_NUM_U32 OPR_SRC_SIMPLE  32  SRC2:   FMT_NUM_F32 OPR_SRC_SIMPLE  32 op_sel 4
# v_cvt_scalef32_sr_fp8_f16     VDST:   FMT_NUM_FP8     OPR_VGPR     8  SRC0:   FMT_NUM_F16         OPR_SRC_NOLIT 16    SRC2:   FMT_NUM_U32 OPR_SRC_SIMPLE  32  SRC2:   FMT_NUM_F32 OPR_SRC_SIMPLE  32 op_sel 4
# v_cvt_scalef32_sr_fp8_f32     VDST:   FMT_NUM_FP8     OPR_VGPR     8  SRC0:   FMT_NUM_F32         OPR_SRC_NOLIT 32    SRC2:   FMT_NUM_U32 OPR_SRC_SIMPLE  32  SRC2:   FMT_NUM_F32 OPR_SRC_SIMPLE  32 op_sel 4
# v_cvt_scalef32_sr_pk_fp4_bf16 VDST:   FMT_NUM_PK2_FP4 OPR_VGPR     8  SRC0:   FMT_NUM_PK2_BF16    OPR_SRC_NOLIT 32    SRC2:   FMT_NUM_U32 OPR_SRC_SIMPLE  32  SRC2:   FMT_NUM_F32 OPR_SRC_SIMPLE  32 op_sel 4
# v_cvt_scalef32_sr_pk_fp4_f16  VDST:   FMT_NUM_PK2_FP4 OPR_VGPR     8  SRC0:   FMT_NUM_PK2_F16     OPR_SRC_NOLIT 32    SRC2:   FMT_NUM_U32 OPR_SRC_SIMPLE  32  SRC2:   FMT_NUM_F32 OPR_SRC_SIMPLE  32 op_sel 4
# v_cvt_scalef32_sr_pk_fp4_f32  VDST:   FMT_NUM_PK2_FP4 OPR_VGPR     8  SRC0:   FMT_NUM_PK2_F32     OPR_SRC_NOLIT 64    SRC2:   FMT_NUM_U32 OPR_SRC_SIMPLE  32  SRC2:   FMT_NUM_F32 OPR_SRC_SIMPLE  32 op_sel 4
# v_maximum3_f32                VDST:   FMT_NUM_F32     OPR_VGPR    32  SRC0:   FMT_NUM_F32         OPR_SRC_NOLIT 32    SRC2:   FMT_NUM_F32 OPR_SRC_SIMPLE  32  SRC2:   FMT_NUM_F32 OPR_SRC_SIMPLE  32 clamp mul div
# v_minimum3_f32                VDST:   FMT_NUM_F32     OPR_VGPR    32  SRC0:   FMT_NUM_F32         OPR_SRC_NOLIT 32    SRC2:   FMT_NUM_F32 OPR_SRC_SIMPLE  32  SRC2:   FMT_NUM_F32 OPR_SRC_SIMPLE  32 clamp mul div

# v_bitop3_b32
def VOP3_vdst_89680f_vsrc_1d4114_vsrc_14b47a_src_14b47a_32(instruction: str, context: Function, vdst: VOP3_VDST_89680f, src0: VOP3_SRC32_OPR_SRC_NOLIT_1d4114, src1: VOP3_SRC32_14b47a, src2: VOP3_SRC32_14b47a) -> VOP3_VDST_89680f:
    context.add_inst(instruction, to_opr(vdst), to_opr(src0), to_opr(src1), to_opr(src2))
    return vdst

# v_maximum3_f32 v_minimum3_f32 clamp mul div
def VOP3_vdst_89680f_vsrc_1d4114_vsrc_14b47a_src_14b47a_32_clamp_omod(instruction: str, context: Function, vdst: VOP3_VDST_89680f, src0: VOP3_SRC32_OPR_SRC_NOLIT_1d4114, src1: VOP3_SRC32_14b47a, src2: VOP3_SRC32_14b47a, clamp: int | None = None, mul: int | None = None, div: int | None = None) -> VOP3_VDST_89680f:
    context.add_inst(instruction, to_opr(vdst), to_opr(src0), to_opr(src1), to_opr(src2), cdna3.to_clamp_mod(clamp), cdna3.to_mul_mod(mul), cdna3.to_div_mod(div))
    return vdst

# v_ashr_pk_i8_i32 v_ashr_pk_u8_i32 v_bitop3_b16 v_cvt_scalef32_pk_bf8_f32 v_cvt_scalef32_pk_fp4_f32 v_cvt_scalef32_pk_fp8_f32 v_cvt_scalef32_sr_bf8_bf16 v_cvt_scalef32_sr_bf8_f16 v_cvt_scalef32_sr_bf8_f32 v_cvt_scalef32_sr_fp8_bf16 v_cvt_scalef32_sr_fp8_f16 v_cvt_scalef32_sr_fp8_f32 v_cvt_scalef32_sr_pk_fp4_bf16 v_cvt_scalef32_sr_pk_fp4_f16 v_cvt_scalef32_sr_pk_fp4_f32
def VOP3_vdst_89680f_vsrc_1d4114_vsrc_14b47a_src_14b47a_32_op_sel(instruction: str, context: Function, vdst: VOP3_VDST_89680f, src0: VOP3_SRC32_OPR_SRC_NOLIT_1d4114, src1: VOP3_SRC32_14b47a, src2: VOP3_SRC32_14b47a, op_sel: cdna3.OpSel | None = None) -> VOP3_VDST_89680f:
    context.add_inst(instruction, to_opr(vdst), to_opr(src0), to_opr(src1), to_opr(src2), cdna3.to_opsel_mod(op_sel=op_sel, check_cnt=4))
    return vdst

# v_cvt_scalef32_sr_pk_fp4_f32: SRC0 FMT_NUM_PK2_F32 OPR_SRC_VGPR        64    2     1d4114
def VOP3_vdst_89680f_vsrc_1d4114_vsrc_14b47a_src_14b47a_64(instruction: str, context: Function, vdst: VOP3_VDST_89680f, src0: Sequence[VReg], src1: VOP3_SRC32_14b47a, src2: VOP3_SRC32_14b47a, op_sel: cdna3.OpSel | None = None) -> VOP3_VDST_89680f:
    assert_length(src0, 2)
    context.add_inst(instruction, to_opr(vdst), to_opr(src0), to_opr(src1), to_opr(src2), cdna3.to_opsel_mod(op_sel=op_sel, check_cnt=4))
    return vdst

def VOP3(instruction: str) -> tuple[FunctionType | None, str]:
    # ENC_VOP3:
    #     +v_prng_b32 (LLVM only encodes it in VOP1)
    #     +v_dot2c_f32_bf16 (LLVM only encodes it in VOP2)
    #     +v_exp_legacy_f32 (LLVM only encodes it in VOP1)
    #     +v_permlane32_swap_b32 (LLVM only encodes it in VOP1)
    #     +v_permlane16_swap_b32 (LLVM only encodes it in VOP1)
    #     +v_cvt_f32_bf16 (LLVM only encodes it in VOP1)
    #     +v_log_legacy_f32 (LLVM only encodes it in VOP1)

    match instruction:
        case "v_prng_b32" | "v_dot2c_f32_bf16" | "v_exp_legacy_f32" | "v_permlane32_swap_b32" | "v_permlane16_swap_b32" | "v_log_legacy_f32":
            return None, instruction # encoded with VOP1 and VOP2
        case "v_cvt_scalef32_pk32_f32_bf6" | "v_cvt_scalef32_pk32_f32_fp6":
            return VOP3_vdst_2eda77_vsrc_1d4114_src_14b47a, instruction
        case "v_cvt_scalef32_pk_f32_bf8" | "v_cvt_scalef32_pk_f32_fp4" | "v_cvt_scalef32_pk_f32_fp8":
            return VOP3_vdst_bdb32f_vsrc_1d4114_src_14b47a_opsel, instruction
        case "v_cvt_scalef32_pk32_bf16_bf6" | "v_cvt_scalef32_pk32_bf16_fp6" | "v_cvt_scalef32_pk32_f16_bf6" | "v_cvt_scalef32_pk32_f16_fp6":
            return VOP3_vdst_5f7812_vsrc_1d4114_src_14b47a, instruction
        case "v_cvt_scalef32_pk32_bf6_bf16" | "v_cvt_scalef32_pk32_bf6_f16" | "v_cvt_scalef32_pk32_fp6_bf16" | "v_cvt_scalef32_pk32_fp6_f16":
            return VOP3_vdst_363335_vsrc_1d4114_src_14b47a, instruction
        case "v_cvt_scalef32_2xpk16_bf6_f32" | "v_cvt_scalef32_2xpk16_fp6_f32":
            return VOP3_vdst_363335_vsrc_1d4114_vsrc_d52854_src_14b47a, instruction
        case "v_cvt_scalef32_sr_pk32_bf6_bf16" | "v_cvt_scalef32_sr_pk32_bf6_f16" | "v_cvt_scalef32_sr_pk32_fp6_bf16" | "v_cvt_scalef32_sr_pk32_fp6_f16":
            return VOP3_vdst_363335_vsrc_1d4114_vsrc_14b47a_src_14b47a_512, instruction
        case "v_cvt_scalef32_sr_pk32_bf6_f32" | "v_cvt_scalef32_sr_pk32_fp6_f32":
            return VOP3_vdst_363335_vsrc_1d4114_vsrc_14b47a_src_14b47a_1024, instruction
        case "v_cvt_scalef32_sr_pk_fp4_f32":
            return VOP3_vdst_89680f_vsrc_1d4114_vsrc_14b47a_src_14b47a_64, instruction
        case "v_bitop3_b32": # no op_sel
            return VOP3_vdst_89680f_vsrc_1d4114_vsrc_14b47a_src_14b47a_32, instruction
        case "v_maximum3_f32" | "v_minimum3_f32":
            return VOP3_vdst_89680f_vsrc_1d4114_vsrc_14b47a_src_14b47a_32_clamp_omod, instruction
        case "v_ashr_pk_i8_i32" | "v_ashr_pk_u8_i32" | "v_bitop3_b16" | "v_cvt_scalef32_pk_bf8_f32" | "v_cvt_scalef32_pk_fp4_f32" | "v_cvt_scalef32_pk_fp8_f32" | "v_cvt_scalef32_sr_bf8_bf16" | "v_cvt_scalef32_sr_bf8_f16" | "v_cvt_scalef32_sr_bf8_f32" | "v_cvt_scalef32_sr_fp8_bf16" | "v_cvt_scalef32_sr_fp8_f16" | "v_cvt_scalef32_sr_fp8_f32" | "v_cvt_scalef32_sr_pk_fp4_bf16" | "v_cvt_scalef32_sr_pk_fp4_f16": # op_sel 4
            return VOP3_vdst_89680f_vsrc_1d4114_vsrc_14b47a_src_14b47a_32_op_sel, instruction
        case "v_cvt_scalef32_pk_fp4_bf16" | "v_cvt_scalef32_pk_fp4_f16":
            return VOP3_vdst_89680f_vsrc_1d4114_src_14b47a_opsel4, instruction
        case "v_cvt_scalef32_f32_bf8" | "v_cvt_scalef32_f32_fp8" | "v_cvt_scalef32_f16_bf8" | "v_cvt_scalef32_f16_fp8" | "v_cvt_scalef32_pk_bf16_fp4" | "v_cvt_scalef32_pk_f16_fp4" | "v_cvt_scalef32_pk_bf8_bf16" | "v_cvt_scalef32_pk_bf8_f16" | "v_cvt_scalef32_pk_fp8_bf16" | "v_cvt_scalef32_pk_fp8_f16" | "v_cvt_scalef32_pk_bf16_bf8" | "v_cvt_scalef32_pk_bf16_fp8" | "v_cvt_scalef32_pk_f16_bf8" | "v_cvt_scalef32_pk_f16_fp8" | "v_cvt_sr_bf16_f32" | "v_cvt_sr_f16_f32":
            return VOP3_vdst_89680f_vsrc_1d4114_src_14b47a_opsel3, instruction
        case "v_cvt_pk_bf16_f32" | "v_cvt_pk_f16_f32":
            return VOP3_vdst_89680f_vsrc_1d4114_src_14b47a_clamp_omod, instruction

    return cdna3.VOP3(instruction=instruction)

def VOP3P(instruction: str) -> tuple[FunctionType, str]:
    # ENC_VOP3P:
    #     +v_pk_maximum3_f16 vdst:89680f, src0:168f33, src1:14b47a, src2:14b47a op_sel op_sel_hi neg_lo neg_hi clamp blgp cbsz abid
    #     +v_pk_minimum3_f16 vdst:89680f, src0:168f33, src1:14b47a, src2:14b47a op_sel op_sel_hi neg_lo neg_hi clamp blgp cbsz abid
    #     +v_dot2_f32_bf16 vdst:89680f, src0:168f33, src1:14b47a, src2:14b47a op_sel op_sel_hi neg_lo neg_hi clamp blgp cbsz abid (same as v_dot2_f32_f16)
    match instruction:
        case "v_pk_maximum3_f16" | "v_pk_minimum3_f16" | "v_dot2_f32_bf16":
            return cdna3.VOP3P_vdst32_src32_src32_src32_fp_neg_clamp, instruction
    return cdna3.VOP3P(instruction=instruction)

class MatrixFormat(int, Enum):
    FP8_E4M3 = 0 # 8
    FP8_E5M2 = 1 # 8
    FP6_E2M3 = 2 # 6
    FP6_E3M1 = 3 # 6
    FP4_E2M1 = 4 # 4

def to_matrix_format(value: MatrixFormat | int | None) -> MatrixFormat | None:
    if isinstance(value, int):
        return MatrixFormat(value=value)
    else:
        return value
    
def matrix_format_bits_per_element(format: MatrixFormat | None) -> int:
    match format:
        case MatrixFormat.FP8_E4M3 | MatrixFormat.FP8_E5M2 | None:
            return 8
        case MatrixFormat.FP6_E2M3 | MatrixFormat.FP6_E3M1:
            return 6
        case MatrixFormat.FP4_E2M1:
            return 4
    return 0

def matrix_format_to_vreg_requirement(m: int, n: int, format: MatrixFormat | int | None, wave_width: int = 64) -> int:
    assert (m*n)%32==0
    return m*n*matrix_format_bits_per_element(to_matrix_format(format)) // (32*wave_width)

class MatrixFormatMod(Mod):
    def __init__(self, name: str, format: MatrixFormat) -> None:
        super().__init__(name)
        self.format: MatrixFormat = format
        assert 0 <= format.value <= 4, f"{name}:{format.value} must be in range [0..4]"
    def eval(self) -> str:
        return f"{self.name}:{self.format.value}"
def to_cbsz_matfmt_mod(format: MatrixFormat | int | None) -> MatrixFormatMod | None:
    if format != None:
        return MatrixFormatMod(name="cbsz", format=MatrixFormat(format))
    return None
def to_blgp_matfmt_mod(format: MatrixFormat | int | None) -> MatrixFormatMod | None:
    if format != None:
        return MatrixFormatMod(name="blgp", format=MatrixFormat(format))
    return None

def impl_VOP3P_MFMA_vdst_vsrc_vsrc_src_f8f6f4(instruction: str, context: Function, dst_dim: int, src0_dim: int, src1_dim: int, vdst: cdna3.VOP3P_MFMA_VDST, vsrc0: cdna3.VOP3P_MFMA_VSRC, vsrc1: cdna3.VOP3P_MFMA_VSRC, src2: cdna3.VOP3P_MFMA_SRC, cbsz: MatrixFormat | int | None, blgp: MatrixFormat | int | None) -> cdna3.VOP3P_MFMA_VDST:
    assert_length(operand=vdst, length=dst_dim)
    assert_if_length(operand=vsrc0, length=src0_dim)
    assert_if_length(operand=vsrc1, length=src1_dim)
    assert_if_length(operand=src2, length=dst_dim)
    context.add_inst(instruction, to_opr(vdst), to_opr(vsrc0), to_opr(vsrc1), to_opr(src2), to_cbsz_matfmt_mod(format=cbsz), to_blgp_matfmt_mod(format=blgp))
    return vdst

# vdst:180bef, src0:ca334d, src1:ca334d, src2:ca14ce (V_MFMA_F32_16X16X128_F8F6F4)
# VDST FMT_NUM_PK4_F32 OPR_VGPR_OR_ACCVGPR                 128 4
# SRC0 FMT_NUM_PK8_B32 OPR_SRC_VGPR_OR_ACCVGPR             256 8
# SRC1 FMT_NUM_PK8_B32 OPR_SRC_VGPR_OR_ACCVGPR             256 8
# SRC2 FMT_NUM_PK4_F32 OPR_SRC_VGPR_OR_ACCVGPR_OR_CONST    128 4
def VOP3P_MFMA_v_mfma_f32_16x16x128_f8f6f4(instruction: str, context: Function, vdst: cdna3.VOP3P_MFMA_VDST, vsrc0: cdna3.VOP3P_MFMA_VSRC, vsrc1: cdna3.VOP3P_MFMA_VSRC, src2: cdna3.VOP3P_MFMA_SRC, cbsz: MatrixFormat | int | None = None, blgp: MatrixFormat | int | None = None) -> cdna3.VOP3P_MFMA_VDST:
    """
    Args:
        vdst: 4 OPR_VGPR_OR_ACCVGPR FMT_NUM_PK4_F32
        vsrc0: 8 OPR_SRC_VGPR_OR_ACCVGPR FMT_NUM_PK8_B32
        vsrc1: 8 OPR_SRC_VGPR_OR_ACCVGPR FMT_NUM_PK8_B32
        src2: 4 OPR_SRC_VGPR_OR_ACCVGPR_OR_CONST FMT_NUM_PK4_F32
        cbsz: MatrixFormat
        blgp: MatrixFormat

    Returns:
        vdst: 4 OPR_VGPR_OR_ACCVGPR
    """
    return impl_VOP3P_MFMA_vdst_vsrc_vsrc_src_f8f6f4(instruction=instruction, context=context, dst_dim=4, src0_dim=matrix_format_to_vreg_requirement(16, 128, cbsz), src1_dim=matrix_format_to_vreg_requirement(16, 128, blgp), vdst=vdst, vsrc0=vsrc0, vsrc1=vsrc1, src2=src2, cbsz=cbsz, blgp=blgp)

# vdst:d6f4bd, src0:ca334d, src1:ca334d, src2:14f1c8 (V_MFMA_F32_32X32X64_F8F6F4)
# VDST FMT_NUM_PK16_F32 OPR_VGPR_OR_ACCVGPR                512 16
# SRC0 FMT_NUM_PK8_B32 OPR_SRC_VGPR_OR_ACCVGPR             256 8
# SRC1 FMT_NUM_PK8_B32 OPR_SRC_VGPR_OR_ACCVGPR             256 8
# SRC2 FMT_NUM_PK16_F32 OPR_SRC_VGPR_OR_ACCVGPR_OR_CONST   512 16
def VOP3P_MFMA_v_mfma_f32_32x32x64_f8f6f4(instruction: str, context: Function, vdst: cdna3.VOP3P_MFMA_VDST, vsrc0: cdna3.VOP3P_MFMA_VSRC, vsrc1: cdna3.VOP3P_MFMA_VSRC, src2: cdna3.VOP3P_MFMA_SRC, cbsz: MatrixFormat | int | None = None, blgp: MatrixFormat | int | None = None) -> cdna3.VOP3P_MFMA_VDST:
    """
    Args:
        vdst: 16 OPR_VGPR_OR_ACCVGPR FMT_NUM_PK16_F32
        vsrc0: 8 OPR_SRC_VGPR_OR_ACCVGPR FMT_NUM_PK8_B32
        vsrc1: 8 OPR_SRC_VGPR_OR_ACCVGPR FMT_NUM_PK8_B32
        src2: 16 OPR_SRC_VGPR_OR_ACCVGPR_OR_CONST FMT_NUM_PK16_F32
        cbsz: MatrixFormat.
        blgp: MatrixFormat.

    Returns:
        vdst: 16 OPR_VGPR_OR_ACCVGPR FMT_NUM_PK16_F32
    """
    return impl_VOP3P_MFMA_vdst_vsrc_vsrc_src_f8f6f4(instruction=instruction, context=context, dst_dim=16, src0_dim=matrix_format_to_vreg_requirement(32, 64, cbsz), src1_dim=matrix_format_to_vreg_requirement(32, 64, blgp), vdst=vdst, vsrc0=vsrc0, vsrc1=vsrc1, src2=src2, cbsz=cbsz, blgp=blgp)

# vdst:d6f4bd, src0:848ff7, src1:ca334d, src2:6802ce. (V_SMFMAC_F32_32X32X32_BF16) Assuming same semantics as v_smfmac_f32_32x32x16_bf16 w.r.t cbsz abid
# VDST FMT_NUM_PK16_F32 OPR_VGPR_OR_ACCVGPR    512 16
# SRC0 FMT_NUM_PK16_BF8 OPR_SRC_VGPR_OR_ACCVGPR 128 4
# SRC1 FMT_NUM_PK32_BF8 OPR_SRC_VGPR_OR_ACCVGPR 256 8
# SRC2 FMT_NUM_B32      OPR_SRC_VGPR            32  1
def VOP3P_SMFMAC_vdst16_vsrc4_vsrc8_vsrc1(instruction: str, context: Function, vdst: cdna3.VOP3P_MFMA_VDST, vsrc0: cdna3.VOP3P_MFMA_VSRC, vsrc1: cdna3.VOP3P_MFMA_VSRC, vsrc2: VReg, cbsz: int | None = None, abid: int | None = None) -> cdna3.VOP3P_MFMA_VDST:
    """
    Args:
        vdst: 16 OPR_VGPR_OR_ACCVGPR FMT_NUM_PK16_F32
        vsrc0: 4 OPR_SRC_VGPR_OR_ACCVGPR FMT_NUM_PK16_BF8
        vsrc1: 8 OPR_SRC_VGPR_OR_ACCVGPR FMT_NUM_PK16_BF8
        vsrc2: 1 OPR_SRC_VGPR FMT_NUM_B32
        cbsz: int
        abid: int

    Returns:
        vdst: 16 OPR_VGPR_OR_ACCVGPR FMT_NUM_PK16_F32
    """    
    assert_length(operand=vdst, length=16)
    assert_length(operand=vsrc0, length=4)
    assert_length(operand=vsrc1, length=8)
    context.add_inst(instruction, to_opr(vdst), to_opr(vsrc0), to_opr(vsrc1), vsrc2, cdna3.to_cbsz_mod(cbsz=cbsz), cdna3.to_abid_mod(abid=abid))
    return vdst

# vdst:180bef, src0:848ff7, src1:ca334d, src2:6802ce (V_SMFMAC_F32_16X16X128_BF8_BF8)
# VDST FMT_NUM_PK4_F32  OPR_VGPR_OR_ACCVGPR     128 4
# SRC0 FMT_NUM_PK16_BF8 OPR_SRC_VGPR_OR_ACCVGPR 128 4
# SRC1 FMT_NUM_PK32_BF8 OPR_SRC_VGPR_OR_ACCVGPR 256 8
# SRC2 FMT_NUM_B32      OPR_SRC_VGPR            32  1
def VOP3P_SMFMAC_vdst4_vsrc4_vsrc8_vsrc1(instruction: str, context: Function, vdst: cdna3.VOP3P_MFMA_VDST, vsrc0: cdna3.VOP3P_MFMA_VSRC, vsrc1: cdna3.VOP3P_MFMA_VSRC, vsrc2: VReg, cbsz: int | None = None, abid: int | None = None) -> cdna3.VOP3P_MFMA_VDST:
    """
    Args:
        vdst: 4 OPR_VGPR_OR_ACCVGPR FMT_NUM_PK4_F32
        vsrc0: 4 OPR_SRC_VGPR_OR_ACCVGPR FMT_NUM_PK16_BF8
        vsrc1: 8 OPR_SRC_VGPR_OR_ACCVGPR FMT_NUM_PK32_BF8
        vsrc2: 1 OPR_SRC_VGPR FMT_NUM_B32
        cbsz: int
        abid: int

    Returns:
        vdst: 4 OPR_VGPR_OR_ACCVGPR FMT_NUM_PK4_F32
    """    
    assert_length(operand=vdst, length=4)
    assert_length(operand=vsrc0, length=4)
    assert_length(operand=vsrc1, length=8)
    context.add_inst(instruction, to_opr(vdst), to_opr(vsrc0), to_opr(vsrc1), vsrc2, cdna3.to_cbsz_mod(cbsz=cbsz), cdna3.to_abid_mod(abid=abid))
    return vdst

# vdst:d6f4bd, src0:848ff7, src1:848ff7, src2:14f1c8 (V_MFMA_F32_32X32X16_BF16) TODO: neg_mod
# VDST FMT_NUM_PK16_F32 OPR_VGPR_OR_ACCVGPR                 512 16
# SRC0 FMT_NUM_PK8_BF16 OPR_SRC_VGPR_OR_ACCVGPR             128 4
# SRC1 FMT_NUM_PK32_BF8 OPR_SRC_VGPR_OR_ACCVGPR             128 4
# SRC2 FMT_NUM_PK16_F32 OPR_SRC_VGPR_OR_ACCVGPR_OR_CONST    512 16
def VOP3P_MFMA_vdst16_vsrc4_vsrc4_src16_cbsz_abid_blgp(instruction: str, context: Function, vdst: cdna3.VOP3P_MFMA_VDST, vsrc0: cdna3.VOP3P_MFMA_VSRC, vsrc1: cdna3.VOP3P_MFMA_VSRC, src2: cdna3.VOP3P_MFMA_SRC, cbsz: int | None = None, abid: int | None = None, blgp: int | None = None) -> cdna3.VOP3P_MFMA_VDST:
    """
    Args:
        vdst: 16 OPR_VGPR_OR_ACCVGPR FMT_NUM_PK16_F32
        vsrc0: 4 OPR_SRC_VGPR_OR_ACCVGPR FMT_NUM_PK8_BF16
        vsrc1: 4 OPR_SRC_VGPR_OR_ACCVGPR FMT_NUM_PK32_BF8
        src2: 16 OPR_SRC_VGPR_OR_ACCVGPR_OR_CONST FMT_NUM_PK16_F32
        cbsz: int
        abid: int
        blgp: int

    Returns:
        vdst: 16 OPR_VGPR_OR_ACCVGPR FMT_NUM_PK16_F32
    """    
    return cdna3.impl_VOP3P_MFMA_vdst_vsrc_vsrc_src(instruction=instruction, context=context, dst_dim=16, src_dim=4, vdst=vdst, vsrc0=vsrc0, vsrc1=vsrc1, src2=src2, cbsz=cbsz, abid=abid, blgp=blgp, neg=None)

# vdst:180bef, src0:848ff7, src1:848ff7, src2:ca14ce (V_MFMA_F32_16X16X32_BF16)
# VDST FMT_NUM_PK4_F32 OPR_VGPR_OR_ACCVGPR                128 4
# SRC0 FMT_NUM_PK8_BF16 OPR_SRC_VGPR_OR_ACCVGPR           128 4
# SRC1 FMT_NUM_PK8_BF16 OPR_SRC_VGPR_OR_ACCVGPR           128 4
# SRC2 FMT_NUM_PK4_F32 OPR_SRC_VGPR_OR_ACCVGPR_OR_CONST   128 4
def VOP3P_MFMA_vdst4_vsrc4_vsrc4_src4_cbsz_abid_blgp(instruction: str, context: Function, vdst: cdna3.VOP3P_MFMA_VDST, vsrc0: cdna3.VOP3P_MFMA_VSRC, vsrc1: cdna3.VOP3P_MFMA_VSRC, src2: cdna3.VOP3P_MFMA_SRC, cbsz: int | None = None, abid: int | None = None, blgp: int | None = None) -> cdna3.VOP3P_MFMA_VDST:
    """
    Args:
        vdst: 4 OPR_VGPR_OR_ACCVGPR FMT_NUM_PK4_F32
        vsrc0: 4 OPR_SRC_VGPR_OR_ACCVGPR FMT_NUM_PK8_BF16
        vsrc1: 4 OPR_SRC_VGPR_OR_ACCVGPR FMT_NUM_PK8_BF16
        src2: 4 OPR_SRC_VGPR_OR_ACCVGPR_OR_CONST FMT_NUM_PK4_F32
        cbsz: int
        abid: int
        blgp: int

    Returns:
        vdst: 4 OPR_VGPR_OR_ACCVGPR FMT_NUM_PK4_F32
    """    
    return cdna3.impl_VOP3P_MFMA_vdst_vsrc_vsrc_src(instruction=instruction, context=context, dst_dim=4, src_dim=4, vdst=vdst, vsrc0=vsrc0, vsrc1=vsrc1, src2=src2, cbsz=cbsz, abid=abid, blgp=blgp, neg=None)

def VOP3P_MFMA(instruction: str) -> tuple[FunctionType, str]:
    # VOP3P_MFMA:
    #     -v_mfma_f32_16x16x8_xf32
    #     -v_mfma_f32_32x32x4_xf32
    #     -v_mfma_f32_32x32x4xf32
    #     -v_mfma_f32_16x16x8xf32

    match instruction:
    # vdst:d6f4bd, src0:848ff7, src1:ca334d, src2:6802ce
    #     +v_smfmac_f32_32x32x32_bf16
    #     +v_smfmac_f32_32x32x32_f16
    #     +v_smfmac_f32_32x32x64_bf8_bf8
    #     +v_smfmac_f32_32x32x64_bf8_fp8
    #     +v_smfmac_f32_32x32x64_fp8_bf8
    #     +v_smfmac_f32_32x32x64_fp8_fp8
    #     +v_smfmac_i32_32x32x64_i8
        case "v_smfmac_f32_32x32x32_bf16" | "v_smfmac_f32_32x32x32_f16" | "v_smfmac_f32_32x32x64_bf8_bf8" | "v_smfmac_f32_32x32x64_bf8_fp8" | "v_smfmac_f32_32x32x64_fp8_bf8" | "v_smfmac_f32_32x32x64_fp8_fp8" | "v_smfmac_i32_32x32x64_i8":
            return VOP3P_SMFMAC_vdst16_vsrc4_vsrc8_vsrc1, instruction

    # vdst:180bef, src0:848ff7, src1:ca334d, src2:6802ce
    #     +v_smfmac_f32_16x16x128_bf8_bf8
    #     +v_smfmac_f32_16x16x128_bf8_fp8
    #     +v_smfmac_f32_16x16x128_fp8_bf8
    #     +v_smfmac_f32_16x16x128_fp8_fp8
    #     +v_smfmac_f32_16x16x64_bf16
    #     +v_smfmac_f32_16x16x64_f16
    #     +v_smfmac_i32_16x16x128_i8
        case "v_smfmac_f32_16x16x128_bf8_bf8" | "v_smfmac_f32_16x16x128_bf8_fp8" | "v_smfmac_f32_16x16x128_fp8_bf8" | "v_smfmac_f32_16x16x128_fp8_fp8" | "v_smfmac_f32_16x16x64_bf16" | "v_smfmac_f32_16x16x64_f16" | "v_smfmac_i32_16x16x128_i8":
            return VOP3P_SMFMAC_vdst4_vsrc4_vsrc8_vsrc1, instruction

    # vdst:d6f4bd, src0:848ff7, src1:848ff7, src2:14f1c8
    #     +v_mfma_f32_32x32x16_bf16
    #     +v_mfma_f32_32x32x16_f16
    #     +v_mfma_i32_32x32x32_i8
        case "v_mfma_f32_32x32x16_bf16" | "v_mfma_f32_32x32x16_f16" | "v_mfma_i32_32x32x32_i8":
            return VOP3P_MFMA_vdst16_vsrc4_vsrc4_src16_cbsz_abid_blgp, instruction

    # vdst:180bef, src0:ca334d, src1:ca334d, src2:ca14ce
    #     +v_mfma_f32_16x16x128_f8f6f4
        case "v_mfma_f32_16x16x128_f8f6f4":
            return VOP3P_MFMA_v_mfma_f32_16x16x128_f8f6f4, instruction

    # vdst:d6f4bd, src0:ca334d, src1:ca334d, src2:14f1c8
    #     +v_mfma_f32_32x32x64_f8f6f4
        case "v_mfma_f32_32x32x64_f8f6f4":
            return VOP3P_MFMA_v_mfma_f32_32x32x64_f8f6f4, instruction

    # vdst:180bef, src0:848ff7, src1:848ff7, src2:ca14ce
    #     +v_mfma_f32_16x16x32_bf16
    #     +v_mfma_f32_16x16x32_f16
    #     +v_mfma_i32_16x16x64_i8
        case "v_mfma_f32_16x16x32_bf16" | "v_mfma_f32_16x16x32_f16" | "v_mfma_i32_16x16x64_i8":
            return VOP3P_MFMA_vdst4_vsrc4_vsrc4_src4_cbsz_abid_blgp, instruction

    return cdna3.VOP3P_MFMA(instruction=instruction)

def DS(instruction: str) -> tuple[FunctionType | None, str]:
    # ENC_DS:
    #     -ds_gws_init
    #     -ds_gws_sema_br
    #     -ds_gws_sema_v
    #     -ds_gws_sema_p
    #     -ds_gws_sema_release_all
    #     -ds_gws_barrier
    #     +ds_read_b64_tr_b4 vdst:0f48d1, addr:c8b8d4 offset0 offset1 offset gds (same as ds_read_b64, DS_vdst2_vaddr? mismatch offset16 vs offset0/1, probably wrong)
    #     +ds_read_b64_tr_b16 vdst:0f48d1, addr:c8b8d4 offset0 offset1 offset gds
    #     +ds_read_b64_tr_b8 vdst:0f48d1, addr:c8b8d4 offset0 offset1 offset gds
    #     +ds_read_b96_tr_b6 vdst:260aca, addr:c8b8d4 offset0 offset1 offset gds (same as ds_read_b96)
    #     +ds_read_b128_tr_b6 (alternate name of ds_read_b96_tr_b6 for comaptibility)
    match instruction:
        case "ds_read_b64_tr_b4" | "ds_read_b64_tr_b16" | "ds_read_b64_tr_b8":
            return cdna3.DS_vdst2_vaddr, instruction
        case "ds_read_b96_tr_b6":
            return cdna3.DS_vdst3_vaddr, instruction
        case "ds_read_b128_tr_b6":
            return None, instruction # don't emit, LLVM doesnt emit it either
    return cdna3.DS(instruction=instruction)

def MUBUF_load_x3(instruction: str, context: Function,
                  vdst: cdna3.BUF_VDATA3 | None, vaddr: cdna3.BUF_VADDR, srsrc: cdna3.BUF_SRSRC, soffset: cdna3.BUF_SOFFSET = 0,
                  idxen: int | None = None, offen: int | None = None, offset12: int | None = None, sc0: int | None = None, nt: int | None = None, sc1: int | None = None, lds: int | None = None) -> cdna3.BUF_VDATA3 | None:
    cdna3.impl_MUBUF_load(dst_len=3,
                    context=context, instruction=instruction,
                    vdst=vdst,vaddr=vaddr,srsrc=srsrc,soffset=soffset,idxen=idxen,offen=offen,offset12=offset12,sc0=sc0,nt=nt,sc1=sc1,lds=lds)
    return vdst

def MUBUF_load_x4(instruction: str, context: Function,
                  vdst: cdna3.BUF_VDATA4 | None, vaddr: cdna3.BUF_VADDR, srsrc: cdna3.BUF_SRSRC, soffset: cdna3.BUF_SOFFSET = 0,
                  idxen: int | None = None, offen: int | None = None, offset12: int | None = None, sc0: int | None = None, nt: int | None = None, sc1: int | None = None, lds: int | None = None) -> cdna3.BUF_VDATA4 | None:
    cdna3.impl_MUBUF_load(dst_len=4,
                    context=context, instruction=instruction,
                    vdst=vdst,vaddr=vaddr,srsrc=srsrc,soffset=soffset,idxen=idxen,offen=offen,offset12=offset12,sc0=sc0,nt=nt,sc1=sc1,lds=lds)
    return vdst

def MUBUF(instruction: str) -> tuple[FunctionType, str]:
    # FLAGS (lds):
    # BUFFER_INV                        {flags}
    # BUFFER_INVL2                      {flags}
    # BUFFER_WBL2                       {flags}

    if instruction == "buffer_load_dwordx3":
        return MUBUF_load_x3, instruction
    if instruction == "buffer_load_dwordx4":
        return MUBUF_load_x4, instruction
    if instruction == "buffer_atomic_pk_add_bf16": # same as buffer_atomic_pk_add_f16
        return cdna3.MUBUF_atomic_x1, instruction

    return cdna3.MUBUF(instruction=instruction)

# global_load_lds_dwordx3 vdst:260aca, addr:f2b449, saddr:ce8216 # NOTE FW: wrong in generated docs, signature stays same, no vdst for direct-to-lds
# global_load_lds_dwordx4 vdst:180bef, addr:f2b449, saddr:ce8216
def FLAT_GLBL_SCRATCH(instruction: str) -> tuple[FunctionType, str]:
    # ENC_FLAT_GLBL:
    #         +global_load_lds_dwordx3
    #         +global_load_lds_dwordx4
    if instruction == "global_load_lds_dwordx3" or instruction == "global_load_lds_dwordx4":
        return cdna3.FLAT_vaddr_0212e3_saddr_a37373, instruction
    return cdna3.FLAT_GLBL_SCRATCH(instruction=instruction)

# v_smfmac_i32_16x16x128_i8      :ref:`vdst<amdgpu_synid_gfx950_vdst_180bef>` VOP3P_SMFMAC_vdst4_vsrc2_vsrc4_vsrc1
# v_smfmac_f32_16x16x32_bf16     vdst:f32x4,  vsrc0:bf16x4, vsrc1:bf16x8, vsrc2:b32    cbsz abid

type VOP3PX2_MFMA_VDST = Sequence[VReg] | Sequence[AccReg]
type VOP3PX2_MFMA_VSRC = Sequence[VReg] | Sequence[AccReg]
type VOP3PX2_MFMA_SRC = Sequence[VReg] | Sequence[AccReg] | IConstLit | IConstEnum | FConst
# https://github.com/jwanggit86/llvm-project/blob/gfx950-rst-docs/llvm/docs/AMDGPU/gfx950_operands.rst#scale_src0
type VOP3PX2_SCALE_SRC32 = VReg | SReg | FlatScratchLo | FlatScratchHi | XNackMaskLo | XNackMaskHi | VccLo | VccHi | TtmpReg | M0 | ExecLo | ExecHi | VccZ | ExecZ | Scc | FConst # | float

# https://github.com/llvm/llvm-project/pull/140183
# OPSEL op_sel:[0,1,0] op_sel_hi:[0,1,0]
# https://github.com/llvm/llvm-project/pull/140183#discussion_r2093460254
# abid is set to 1 default for scaled mfma
# https://github.com/llvm/llvm-project/pull/140183#discussion_r2093461847
# TODO: neg_hi / neg_lo
# https://github.com/llvm/llvm-project/blob/main/llvm/test/MC/AMDGPU/mai-gfx950.s#L376

# https://github.com/llvm/llvm-project/pull/116723/changes
# v_mfma_scale_f32_16x16x128_f8f6f4 :ref:`vdst<amdgpu_synid_gfx950_vdst_180bef>`,     :ref:`src0<amdgpu_synid_gfx950_src0_ca334d>`,     :ref:`src1<amdgpu_synid_gfx950_src1_ca334d>`,     :ref:`src2<amdgpu_synid_gfx950_src2_ca14ce>`,     :ref:`scale_src0<amdgpu_synid_gfx950_scale_src0>`, :ref:`scale_src1<amdgpu_synid_gfx950_scale_src1>`
def VOP3PX2_v_mfma_scale_f32_16x16x128_f8f6f4(instruction: str, context: Function,
                                           vdst: VOP3PX2_MFMA_VDST, # FMT_NUM_PK4_F32, 128 -> 4
                                           src0: VOP3PX2_MFMA_VSRC, # FMT_NUM_PK8_B32, 256 -> 8
                                           src1: VOP3PX2_MFMA_VSRC, # FMT_NUM_PK8_B32, 256 -> 8
                                           src2: VOP3PX2_MFMA_SRC,  # FMT_NUM_PK4_F32, 128 -> 4 OPR_SRC_VGPR_OR_ACCVGPR_OR_CONST
                                           scale_src0: VOP3PX2_SCALE_SRC32, #FMT_NUM_B32
                                           scale_src1: VOP3PX2_SCALE_SRC32, #FMT_NUM_B32
                                           op_sel: cdna3.OpSel | None = None, op_sel_hi: cdna3.OpSel | None = None, cbsz: MatrixFormat | int | None = None, blgp: MatrixFormat | int | None = None # , neg: OpSel | None = None
                                           ) -> VOP3PX2_MFMA_VDST:
    """
    Args:
        vdst: 4 OPR_VGPR_OR_ACCVGPR FMT_NUM_PK4_F32
        src0: 8 OPR_SRC_VGPR_OR_ACCVGPR FMT_NUM_PK8_B32
        src1: 8 OPR_SRC_VGPR_OR_ACCVGPR FMT_NUM_PK8_B32
        src2: 4 OPR_SRC_VGPR_OR_ACCVGPR_OR_CONST FMT_NUM_PK4_F32
        scale_src0: fp32
        scale_src1: fp32
    Returns:
        vdst: 4 OPR_VGPR_OR_ACCVGPR FMT_NUM_PK4_F32
    """    
    assert_length(vdst, 4)
    assert_length(src0, matrix_format_to_vreg_requirement(16, 128, cbsz))
    assert_length(src1, matrix_format_to_vreg_requirement(16, 128, blgp))
    assert_if_length(src2, 4)
    context.add_inst(instruction, to_opr(vdst), to_opr(src0), to_opr(src1), to_opr(src2), to_opr(scale_src0), to_opr(scale_src1), cdna3.to_opsel_mod(op_sel=op_sel, check_cnt=3), cdna3.to_opsel_hi_mod(op_sel=op_sel_hi, check_cnt=3), to_cbsz_matfmt_mod(format=cbsz), to_blgp_matfmt_mod(format=blgp))
    return vdst

# v_mfma_scale_f32_32x32x64_f8f6f4  :ref:`vdst<amdgpu_synid_gfx950_vdst_d6f4bd>`,     :ref:`src0<amdgpu_synid_gfx950_src0_ca334d>`,     :ref:`src1<amdgpu_synid_gfx950_src1_ca334d>`,     :ref:`src2<amdgpu_synid_gfx950_src2_14f1c8>`,     :ref:`scale_src0<amdgpu_synid_gfx950_scale_src0>`, :ref:`scale_src1<amdgpu_synid_gfx950_scale_src1>`
def VOP3PX2_v_mfma_scale_f32_32x32x64_f8f6f4(instruction: str, context: Function,
                                          vdst: VOP3PX2_MFMA_VDST, # FMT_NUM_PK16_F32, 512 -> 16
                                          src0: VOP3PX2_MFMA_VSRC, # FMT_NUM_PK8_B32, 256 -> 8
                                          src1: VOP3PX2_MFMA_VSRC, # FMT_NUM_PK8_B32, 256 -> 8
                                          src2: VOP3PX2_MFMA_SRC,  # FMT_NUM_PK16_F32, 512 -> 16 OPR_SRC_VGPR_OR_ACCVGPR_OR_CONST
                                          scale_src0: VOP3PX2_SCALE_SRC32, #FMT_NUM_B32
                                          scale_src1: VOP3PX2_SCALE_SRC32, #FMT_NUM_B32
                                          op_sel: cdna3.OpSel | None = None, op_sel_hi: cdna3.OpSel | None = None, cbsz: MatrixFormat | int | None = None, blgp: MatrixFormat | int | None = None # , neg: OpSel | None = None
                                          ) -> VOP3PX2_MFMA_VDST:
    """
    Args:
        vdst: 16 OPR_VGPR_OR_ACCVGPR FMT_NUM_PK16_F32
        src0: 8 OPR_SRC_VGPR_OR_ACCVGPR FMT_NUM_PK8_B32
        src1: 8 OPR_SRC_VGPR_OR_ACCVGPR FMT_NUM_PK8_B32
        src2: 16 OPR_SRC_VGPR_OR_ACCVGPR_OR_CONST FMT_NUM_PK4_F32
        scale_src0: fp32
        scale_src1: fp32
    Returns:
        vdst: 16 OPR_VGPR_OR_ACCVGPR FMT_NUM_PK16_F32
    """     
    assert_length(vdst, 16)
    assert_length(src0, matrix_format_to_vreg_requirement(32, 64, cbsz))
    assert_length(src1, matrix_format_to_vreg_requirement(32, 64, blgp))
    assert_if_length(src2, 16)
    context.add_inst(instruction, to_opr(vdst), to_opr(src0), to_opr(src1), to_opr(src2), to_opr(scale_src0), to_opr(scale_src1), cdna3.to_opsel_mod(op_sel=op_sel, check_cnt=3), cdna3.to_opsel_hi_mod(op_sel=op_sel_hi, check_cnt=3), to_cbsz_matfmt_mod(format=cbsz), to_blgp_matfmt_mod(format=blgp))
    return vdst

def VOP3PX2(instruction: str) -> tuple[FunctionType, str]:
    if instruction == "v_mfma_scale_f32_16x16x128_f8f6f4":
        return VOP3PX2_v_mfma_scale_f32_16x16x128_f8f6f4, instruction
    elif instruction == "v_mfma_scale_f32_32x32x64_f8f6f4":
        return VOP3PX2_v_mfma_scale_f32_32x32x64_f8f6f4, instruction
    raise ValueError(f"Unsupported instruction {instruction} for VOP3PX2 encoding")

ENCODINGS: EncodingLUT = {
            'ENC_DS': DS, 
            'ENC_FLAT': cdna3.FLAT,
            'ENC_FLAT_GLBL': FLAT_GLBL_SCRATCH,
            'ENC_FLAT_SCRATCH': FLAT_GLBL_SCRATCH,
            'ENC_SOP1': cdna3.SOP1,
            'SOP1_INST_LITERAL': cdna3.SOP1,
            'ENC_SOP2': cdna3.SOP2,
            'SOP2_INST_LITERAL': cdna3.SOP2,
            'ENC_SOPK': cdna3.SOPK,
            'SOPK_INST_LITERAL': cdna3.SOPK,
            'ENC_SOPC': cdna3.SOPC,
            'SOPC_INST_LITERAL': cdna3.SOPC,
            'ENC_SOPP': cdna3.SOPP,
            'ENC_SMEM': cdna3.SMEM,
            'ENC_VOP1': VOP1,
            'VOP1_INST_LITERAL': VOP1,
            'VOP1_VOP_DPP' : VOP1_dpp,
            'VOP1_VOP_SDWA': VOP1_sdwa,
            'ENC_VOP2': ENC_VOP2_INST_LITERAL,
            'VOP2_INST_LITERAL': ENC_VOP2_INST_LITERAL,
            'VOP2_VOP_DPP' : VOP2_VOP_DPP,
            'VOP2_VOP_SDWA': cdna3.VOP2_VOP_SDWA,
            'VOP2_VOP_SDWA_SDST_ENC': cdna3.VOP2_VOP_SDWA_SDST_ENC,
            'ENC_VOP3': VOP3,
            'VOP3_SDST_ENC': cdna3.VOP3_SDST,
            'ENC_VOP3P': VOP3P,
            'VOP3P_MFMA': VOP3P_MFMA,
            'ENC_VOPC': cdna3.VOPC,
            'VOPC_INST_LITERAL': cdna3.VOPC,
            'VOPC_VOP_SDWA_SDST_ENC': cdna3.VOPC_sdwa,
            'ENC_MUBUF': MUBUF,
            'ENC_MTBUF': cdna3.MTBUF,
            'ENC_VOP3PX2': VOP3PX2
            }

EXPORTS: ExportTypes = {
    cdna3.IMask.__name__: cdna3.IMask,
    cdna3.IMaskEnum.__name__: cdna3.IMaskEnum,
    cdna3.gpr_idx.__name__: cdna3.gpr_idx,
    cdna3.MsgType.__name__: cdna3.MsgType,
    cdna3.MsgOpGS.__name__: cdna3.MsgOpGS,
    cdna3.MsgOpGSDone.__name__:cdna3. MsgOpGSDone,
    cdna3.MsgOpSysMsg.__name__: cdna3.MsgOpSysMsg,
    cdna3.SendMsg.__name__: cdna3.SendMsg,
    cdna3.sendmsg.__name__: cdna3.sendmsg,

    cdna3.HwRegId.__name__: cdna3.HwRegId,
    cdna3.HwReg.__name__: cdna3.HwReg,
    cdna3.hwreg.__name__: cdna3.hwreg,
    
    cdna3.DppCtrlType.__name__: cdna3.DppCtrlType,
    cdna3.QuadPerm.__name__: cdna3.QuadPerm,
    cdna3.Select.__name__: cdna3.Select,
    cdna3.DstUnused.__name__: cdna3.DstUnused,

    cdna3.OpSel.__name__: cdna3.OpSel,

    cdna3.BufFormatMod.__name__: cdna3.BufFormatMod,
    cdna3.BufDataFormat.__name__: cdna3.BufDataFormat,
    cdna3.BufNumFormat.__name__: cdna3.BufNumFormat,

    cdna3.SWPattern.__name__: cdna3.SWPattern,
    cdna3.DsSwizzlePatternMod.__name__: cdna3.DsSwizzlePatternMod,

    cdna3.ds_swizzle_bitpattern.__name__: cdna3.ds_swizzle_bitpattern,
    cdna3.ds_swizzle_quadperm.__name__: cdna3.ds_swizzle_quadperm,
    cdna3.ds_swizzle_maskperm.__name__: cdna3.ds_swizzle_maskperm,
    cdna3.ds_swizzle_broadcast.__name__: cdna3.ds_swizzle_broadcast,
    cdna3.ds_swizzle_swap.__name__: cdna3.ds_swizzle_swap,
    cdna3.ds_swizzle_reverse.__name__: cdna3.ds_swizzle_reverse,

    cdna3.lgkmcnt.__name__: cdna3.lgkmcnt,
    cdna3.vmcnt.__name__: cdna3.vmcnt,
    cdna3.expcnt.__name__: cdna3.expcnt,
    cdna3.lgkmcnt_sat.__name__: cdna3.lgkmcnt_sat,
    cdna3.vmcnt_sat.__name__: cdna3.vmcnt_sat,
    cdna3.expcnt_sat.__name__: cdna3.expcnt_sat,

    # CDNA4
    MatrixFormat.__name__: MatrixFormat,
    MatrixFormatMod.__name__: MatrixFormatMod
}

EXPORT_REGS: ExportRegisters = cdna3.EXPORT_REGS
# Copyright Advanced Micro Devices, Inc.
# SPDX-License-Identifier: MIT

import pytest

from superasm.operands import OFF, Off

pytestmark = pytest.mark.usefixtures("requires_hiprtc")

"""
  no parameter for a modifier the line uses  -  116 results over 11 modifiers
       26  gfx942  clamp         v_cvt_flr_i32_f32_e64, v_cvt_flr_i32_f32_sdwa, v_cvt_pk_u8_f32,
                                 v_cvt_pknorm_i16_f32, v_cvt_pknorm_u16_f32, v_cvt_rpi_i32_f32_e64,
                                 v_cvt_rpi_i32_f32_sdwa, v_div_scale_f32, v_ffbh_i32_sdwa, v_ffbh_u32_sdwa,
                                 v_frexp_exp_i16_f16_e64, v_frexp_exp_i16_f16_sdwa, v_frexp_exp_i32_f32_e64,
                                 v_frexp_exp_i32_f32_sdwa, v_max3_i16, v_max3_u16, v_max_i32_sdwa,
                                 v_max_u32_sdwa, v_med3_i16, v_min3_i16, v_min3_u16, v_min_i32_sdwa,
                                 v_min_u32_sdwa, v_mul_hi_i32_i24_sdwa, v_mul_hi_u32_u24_sdwa, v_pk_min_i16
        1  gfx942  glc           s_buffer_load_dwordx4
        8  gfx942  mul           v_cvt_i16_f16_e64, v_cvt_i32_f32_e64, v_cvt_i32_f64_e64,
                                 v_cvt_norm_i16_f16_e64, v_cvt_norm_u16_f16_e64, v_cvt_u16_f16_e64,
                                 v_cvt_u32_f32_e64, v_cvt_u32_f64_e64
        3  gfx942  neg_lo        v_pk_add_f32, v_pk_fma_f32, v_pk_mul_f32
        2  gfx942  op_sel        v_alignbit_b32, v_alignbyte_b32
        4  gfx942  row_newbcast  v_rcp_f64_dpp, v_rndne_f64_dpp, v_rsq_f64_dpp, v_sqrt_f64_dpp
        1  gfx942  row_shl       v_nop
        1  gfx942  sc0           buffer_inv
        1  gfx942  sc1           buffer_wbl2
        2  gfx950  bound_ctrl    v_permlane16_swap_b32_e64, v_permlane32_swap_b32_e64
       26  gfx950  clamp         v_cvt_flr_i32_f32_e64, v_cvt_flr_i32_f32_sdwa, v_cvt_pk_u8_f32,
                                 v_cvt_pknorm_i16_f32, v_cvt_pknorm_u16_f32, v_cvt_rpi_i32_f32_e64,
                                 v_cvt_rpi_i32_f32_sdwa, v_div_scale_f32, v_ffbh_i32_sdwa, v_ffbh_u32_sdwa,
                                 v_frexp_exp_i16_f16_e64, v_frexp_exp_i16_f16_sdwa, v_frexp_exp_i32_f32_e64,
                                 v_frexp_exp_i32_f32_sdwa, v_max3_i16, v_max3_u16, v_max_i32_sdwa,
                                 v_max_u32_sdwa, v_med3_i16, v_min3_i16, v_min3_u16, v_min_i32_sdwa,
                                 v_min_u32_sdwa, v_mul_hi_i32_i24_sdwa, v_mul_hi_u32_u24_sdwa, v_pk_min_i16
        1  gfx950  glc           s_buffer_load_dwordx4
        8  gfx950  mul           v_cvt_i16_f16_e64, v_cvt_i32_f32_e64, v_cvt_i32_f64_e64,
                                 v_cvt_norm_i16_f16_e64, v_cvt_norm_u16_f16_e64, v_cvt_u16_f16_e64,
                                 v_cvt_u32_f32_e64, v_cvt_u32_f64_e64
        3  gfx950  neg_lo        v_pk_add_f32, v_pk_fma_f32, v_pk_mul_f32
        2  gfx950  op_sel        v_alignbit_b32, v_alignbyte_b32
        2  gfx950  op_sel_hi     v_pk_maximum3_f16, v_pk_minimum3_f16
        4  gfx950  row_newbcast  v_rcp_f64_dpp, v_rndne_f64_dpp, v_rsq_f64_dpp, v_sqrt_f64_dpp
        1  gfx950  row_shl       v_nop
        1  gfx950  sc0           buffer_inv
        1  gfx950  sc1           buffer_wbl2
"""

from typing import Callable, Any

from superasm.gen.cdna3_isa import CDNA3
from superasm.gen.cdna4_isa import CDNA4
from superasm.gen.cdna3_regs import flat_scratch, flat_scratch_hi, s, v, a, vcc, m0
from superasm.kernel import DbgOptions, KernelFile
from superasm.rtc.build_utils import compile
from superasm.rtc.program import Program
from superasm.encoding.cdna4 import to_fconst
from superasm.regs import SReg, VReg, to_opr
from superasm.encoding.cdna3 import Select, DstUnused, OpSelMod, to_mul_mod, to_div_mod, to_clamp_mod, BufDataFormat, BufNumFormat
import inspect

class CDNA3Kernel(CDNA3):
    def __init__(self, check: Callable[[RuntimeError | Program], bool] | None = None, name="test_kernel", dbg_options: DbgOptions = DbgOptions.PrintEmittedInstToStdOut):
        self.check: Callable[[RuntimeError | Program], bool] | None = check
        self.kernel: KernelFile = KernelFile(dbg_options=dbg_options)
        CDNA3.__init__(self, function=self.kernel.function_begin(name=name))

    def __enter__(self):
        return self

    def __exit__(self, exc_type, exc_value, traceback):
        self.kernel.function_end()
        try:
            prog: Program = compile(self.kernel, arch="gfx942")
            if self.check and self.check(prog) == False:
                pytest.fail(f"Compiled, but failed check {self.check}")
        except RuntimeError as e:
            if self.check:
                if self.check(e) == False:
                    pytest.fail(f"Mis-Compiled, and failed check {self.check} on {e}")
            else:
                pytest.fail(f"Mis-Compiled: {e}")
        except Exception as ge:
            pytest.fail(f"Unexpected {type(ge).__name__} raised: {ge}")

def _cdna3_compiles() -> CDNA3Kernel:
    return CDNA3Kernel(lambda ep: isinstance(ep, Program))

def _cdna3_fails(msg: str | None = None) -> CDNA3Kernel:
    def check(ep: RuntimeError | Program) -> bool:
        res: bool = isinstance(ep, RuntimeError)
        if res and msg:
            return msg in str(ep)
        return res
    return CDNA3Kernel(check)

def _cdna3_asm(build: Callable[[CDNA3], Any]) -> str:
    """Serialize a single-instruction CDNA3 kernel to assembly (no assembler run)."""
    kernel: KernelFile = KernelFile()
    inst: CDNA3 = CDNA3(function=kernel.function_begin(name="test_kernel"))
    build(inst)
    kernel.function_end()
    return str(kernel)

INVALID_OPERAND: str = "error: invalid operand for instruction"
INVALID_MODIFIER: str = "error: not a valid operand."
CONSTANT_BUS_RESTRICTION: str = "error: invalid operand (violates constant bus restrictions)"
"""Instruction reads too many SGPRs"""
# https://reviews.llvm.org/D133881?id=460161
# https://github.com/llvm/llvm-project/blob/main/llvm/test/MC/AMDGPU/vop-err.s#L5C7-L5C65

# see https://github.com/llvm/llvm-project/blob/cc11dd4aa650abce746953c4c243427c2a6d16cc/llvm/test/MC/AMDGPU/gfx7_unsupported.s#L1025, v_cmp_eq_i16_e64

def test_src0_d95796_ACCEPT_sreg():
    with _cdna3_compiles() as i:
        i.v_cmp_eq_i16_e64(sdst=s[0:1], src0=s[2], src1=v[2]) # v_cmp_eq_i16_e64 s[0:1], s2, v2

def test_sdst_vcc_src0_d95796_ACCEPT_sreg():
    with _cdna3_compiles() as i:
        i.v_cmp_eq_i16_e64(sdst=vcc, src0=s[2], src1=v[2]) # v_cmp_eq_i16_e64 vcc, s2, v2

def test_src0_d95796_ACCEPT_32bit_flat_scratch_hi():
    with _cdna3_compiles() as i:
        i.v_cmp_eq_i16_e64(sdst=s[0:1], src0=flat_scratch_hi, src1=v[2]) # s[0:1], flat_scratch_hi, v2

def test_src0_d95796_REJECT_64bit_flat_scratch():
    with _cdna3_fails(INVALID_OPERAND) as i:
        i.v_cmp_eq_i16_e64(sdst=s[0:1], src0=flat_scratch, src1=v[2]) # type: ignore[reportArgumentType] # v_cmp_eq_i16_e64 s[0:1], flat_scratch, v2

def test_src0_d95796_REJECT_64bit_vcc():
    with _cdna3_fails(INVALID_OPERAND) as i:
        i.v_cmp_eq_i16_e64(sdst=s[0:1], src0=vcc, src1=v[2]) # type: ignore[reportArgumentType] # v_cmp_eq_i16_e64 s[0:1], vcc, v2

def test_v_add_i16_op_sel():
     with _cdna3_compiles() as i:
        i.v_add_i16(vdst=v[0], src0=s[1], src1=v[1], clamp=0, op_sel=[1, 1, 1]) # v_add_i16 v0, s1, v1 op_sel:[1, 1, 1]

def test_v_add_i16_op_sel_clamp():
     with _cdna3_compiles() as i:
        i.v_add_i16(vdst=v[0], src0=s[1], src1=v[1], op_sel=[1, 1, 1], clamp=1) # v_add_i16 v0, s1, v1 op_sel:[1, 1, 1] clamp

def test_v_add_i16_op_sel_count(): # two operand op_sel -> check_cnt == 3
     with pytest.raises(AssertionError): # check that op_sel only accepts len(op_sel) == 3
        with CDNA3Kernel() as i:
            i.v_add_i16(vdst=v[0], src0=s[1], src1=v[1], op_sel=[1], clamp=1) # v_add_i16 v0, s1, v1 op_sel:[1] clamp

def test_v_mad_u16_op_sel_count_compiles(): # three operand op_sel -> check_cnt == 4
     with _cdna3_compiles() as i:
        i.v_mad_u16(vdst=v[0], src0=s[1], src1=v[2], src2=v[3], op_sel=[1, 1, 1, 1], clamp=1) # v_mad_u16 v0, s1, v2, v3 op_sel:[1, 1, 1, 1] clamp

def test_v_mad_u16_constant_bus_limited():
     with _cdna3_fails(CONSTANT_BUS_RESTRICTION) as i:
        i.v_mad_u16(vdst=v[0], src0=s[1], src1=v[3], src2=s[2], op_sel=[1, 1, 1, 1], clamp=1) # v_mad_u16 v0, s1, v3, s2 op_sel:[1, 1, 1, 1] clamp

def test_v_mad_u16_op_sel_count_asserts(): # three operand op_sel -> check_cnt == 4
     with pytest.raises(AssertionError): # check that op_sel only accepts len(op_sel) == 4
        with CDNA3Kernel() as i:
            i.v_mad_u16(vdst=v[0], src0=s[1], src1=v[3], src2=s[2], op_sel=[1, 1], clamp=1)

@pytest.mark.parametrize("select", [x for x in Select])
def test_v_mov_b32_sdwa_dst_sel(select: Select):
    with _cdna3_compiles() as i:
        i.v_mov_b32_sdwa(v[1], v[2], dst_sel=select, dst_unused=DstUnused.UNUSED_PRESERVE, src0_sel=Select.DWORD)
        assert i._function.instructions[-1].eval() == f"v_mov_b32_sdwa v1, v2 dst_sel:{select.name} dst_unused:UNUSED_PRESERVE src0_sel:DWORD"

@pytest.mark.parametrize("vaddr", [v[0], v[1], Off()])
@pytest.mark.parametrize("saddr", [s[0], s[1], Off()])
@pytest.mark.parametrize("offset13", [None, 0, 1024])
def test_scratch_load_lds_dword_operands(vaddr: VReg | Off, saddr: SReg | Off, offset13: int | None):
    with _cdna3_compiles() as i:
        i.scratch_load_lds_dword(vaddr, saddr, offset13s=offset13)
        i.scratch_load_lds_dword(vaddr, saddr, offset13s=offset13, sc0=0, nt=0, sc1=0)
        i.scratch_load_lds_dword(vaddr, saddr, offset13s=offset13, sc0=1, nt=1, sc1=1)
        i._function.set_lds_size(2048)

# GFX942: flat_atomic_add_f32 a4, v[2:3], a1 sc0                ; encoding: [0x00,0x00,0x35,0xdd,0x02,0x01,0x80,0x04]
# GFX942: flat_atomic_add_f32 v4, v[2:3], v1 sc0                ; encoding: [0x00,0x00,0x35,0xdd,0x02,0x01,0x00,0x04]
# GFX942: flat_atomic_add_f32 v[2:3], a1                        ; encoding: [0x00,0x00,0x34,0xdd,0x02,0x01,0x80,0x00]
# GFX942: flat_atomic_add_f32 v[2:3], v1                        ; encoding: [0x00,0x00,0x34,0xdd,0x02,0x01,0x00,0x00]
# GFX942: flat_atomic_add_f64 v[0:1], v[0:1], v[2:3] sc0 sc1    ; encoding: [0x00,0x00,0x3d,0xdf,0x00,0x02,0x00,0x00]
# GFX942: flat_atomic_add_f64 v[0:1], v[2:3] sc1                ; encoding: [0x00,0x00,0x3c,0xdf,0x00,0x02,0x00,0x00]
def test_flat_atomic_add():
    with _cdna3_compiles() as i:
        i.flat_atomic_add_f32(a[4], v[2:3], a[1], sc0=1)
        i.flat_atomic_add_f32(None, v[2:3], a[1], sc0=0)
        i.flat_atomic_add_f32(None, v[2:3], v[1])

        i.flat_atomic_add_f64(v[0:1], v[0:1], v[2:3], sc0=1, sc1=1)
        i.flat_atomic_add_f64(None, v[0:1], v[2:3], sc1=1)

    with pytest.raises(AssertionError):
        _cdna3_asm(lambda i: i.flat_atomic_add_f32(a[4], v[2:3], a[1], sc0=0)) # using vdst without sc0=1

def test_flat_atomic_cmpswap():
    with _cdna3_compiles() as i:
        i.flat_atomic_cmpswap(None, v[4:5], a[0:1])
        i.flat_atomic_cmpswap(v[2], v[4:5], v[0:1], sc0=1, nt=0, sc1=0)
        i.flat_atomic_cmpswap(None, v[4:5], a[0:1], sc0=0, nt=0, sc1=1)
        i.flat_atomic_cmpswap(v[2], v[4:5], v[0:1], sc0=1, nt=1, sc1=1)

def test_flat_atomic_cmpswap_x2():
    with _cdna3_compiles() as i:
        i.flat_atomic_cmpswap_x2(None, v[4:5], a[0:3])
        i.flat_atomic_cmpswap_x2(v[2:3], v[4:5], v[0:3], sc0=1, nt=0, sc1=0)
        i.flat_atomic_cmpswap_x2(None, v[4:5], a[0:3], sc0=0, nt=0, sc1=1)
        i.flat_atomic_cmpswap_x2(v[2:3], v[4:5], v[0:3], sc0=1, nt=1, sc1=1)

def test_flat_load_dword():
    with _cdna3_compiles() as i:
        i.flat_load_dword(v[1], v[2:3])
        i.flat_load_dword(v[1], v[2:3], offset12=10)
        i.flat_load_dword(v[1], v[2:3], offset12=10, sc0=1, nt=1, sc1=1)
        i.flat_load_dwordx2(v[0:1], v[2:3], offset12=10, sc0=1, nt=1, sc1=1)
        i.flat_load_dwordx3(v[0:2], v[2:3], offset12=10, sc0=1, nt=1, sc1=1)
        i.flat_load_dwordx4(v[0:3], v[2:3], offset12=10, sc0=1, nt=1, sc1=1)

        i.flat_load_dwordx2(a[0:1], v[4:5], offset12=0, sc0=1, nt=1, sc1=1)
        i.flat_load_dwordx3(a[0:2], v[4:5], offset12=0, sc0=1, nt=1, sc1=1)
        i.flat_load_dwordx4(a[0:3], v[4:5], offset12=0, sc0=1, nt=1, sc1=1)

def test_global_load_dword():
    with _cdna3_compiles() as i:
        i.global_load_dword(v[1], v[2:3], OFF)
        i.global_load_dword(v[1], v[2:3], OFF, offset13s=10)
        i.global_load_dword(v[1], v[2:3], OFF, offset13s=10, sc0=1, nt=1, sc1=1)
        i.global_load_dwordx2(v[0:1], v[2:3], OFF, offset13s=10, sc0=1, nt=1, sc1=1)
        i.global_load_dwordx3(v[0:2], v[2:3], OFF, offset13s=10, sc0=1, nt=1, sc1=1)
        i.global_load_dwordx4(v[0:3], v[2:3], OFF, offset13s=10, sc0=1, nt=1, sc1=1)

        i.global_load_dword(a[1], v[2], s[0:1])
        i.global_load_dword(a[1], v[3], s[0:1], offset13s=10)
        i.global_load_dword(a[1], v[3], s[0:1], offset13s=0, sc0=1, nt=1, sc1=1)
        i.global_load_dwordx2(a[0:1], v[3], s[0:1], offset13s=0, sc0=1, nt=1, sc1=1)
        i.global_load_dwordx3(a[0:2], v[3], s[0:1], offset13s=0, sc0=1, nt=1, sc1=1)
        i.global_load_dwordx4(a[0:3], v[3], s[0:1], offset13s=0, sc0=1, nt=1, sc1=1)

def test_global_store():
    with _cdna3_compiles() as i:
        i.global_store_byte(v[0],   v[5], s[0:1], offset13s=123, sc0=0, nt=0, sc1=0)
        i.global_store_byte(v[0],   v[5], s[0:1], offset13s=0, sc0=1, nt=1, sc1=1)
        i.global_store_byte(v[0:1], v[5], OFF, offset13s=123, sc0=0, nt=0, sc1=0)
        i.global_store_byte(v[0:1], v[5], OFF, offset13s=0, sc0=1, nt=1, sc1=1)
        i.global_store_dwordx2(v[0],   v[2:3], s[0:1], offset13s=123, sc0=0, nt=0, sc1=0)
        i.global_store_dwordx2(v[0],   v[2:3], s[0:1], offset13s=0, sc0=1, nt=1, sc1=1)
        i.global_store_dwordx2(v[0:1], v[2:3], OFF, offset13s=123, sc0=0, nt=0, sc1=0)
        i.global_store_dwordx2(v[0:1], v[2:3], OFF, offset13s=0, sc0=1, nt=1, sc1=1)
        i.global_store_dwordx3(v[0],   v[2:4], s[0:1], offset13s=123, sc0=0, nt=0, sc1=0)
        i.global_store_dwordx3(v[0],   v[2:4], s[0:1], offset13s=0, sc0=1, nt=1, sc1=1)
        i.global_store_dwordx3(v[0:1], v[2:4], OFF, offset13s=123, sc0=0, nt=0, sc1=0)
        i.global_store_dwordx3(v[0:1], v[2:4], OFF, offset13s=0, sc0=1, nt=1, sc1=1)
        i.global_store_dwordx4(v[0],   v[2:5], s[0:1], offset13s=123, sc0=0, nt=0, sc1=0)
        i.global_store_dwordx4(v[0],   v[2:5], s[0:1], offset13s=0, sc0=1, nt=1, sc1=1)
        i.global_store_dwordx4(v[0:1], v[2:5], OFF, offset13s=123, sc0=0, nt=0, sc1=0)
        i.global_store_dwordx4(v[0:1], v[2:5], OFF, offset13s=0, sc0=1, nt=1, sc1=1)

def test_scratch_load_dword():
    with _cdna3_compiles() as i:
        i.scratch_load_dword(v[1], v[2], s[1])
        i.scratch_load_dword(v[1], OFF, s[1])
        i.scratch_load_dword(v[1], v[2], OFF)
        i.scratch_load_dword(v[1], OFF, OFF)

        i.scratch_load_dwordx2(v[0:1], v[2], s[1])
        i.scratch_load_dwordx2(v[0:1], OFF, s[1])
        i.scratch_load_dwordx2(v[0:1], v[2], OFF)
        i.scratch_load_dwordx2(v[0:1], OFF, OFF)

        i.scratch_load_dwordx3(v[0:2], v[2], s[1])
        i.scratch_load_dwordx3(v[0:2], OFF, s[1])
        i.scratch_load_dwordx3(v[0:2], v[2], OFF)
        i.scratch_load_dwordx3(v[0:2], OFF, OFF)

        i.scratch_load_dwordx4(v[0:3], v[2], s[1])
        i.scratch_load_dwordx4(v[0:3], OFF, s[1])
        i.scratch_load_dwordx4(v[0:3], v[2], OFF)
        i.scratch_load_dwordx4(v[0:3], OFF, OFF)

def test_scratch_store():
    with _cdna3_compiles() as i:
        i.scratch_store_byte(v[1],  v[6], s[1])
        i.scratch_store_byte(OFF,   v[6], s[1])
        i.scratch_store_byte(v[1],  v[6], OFF)
        i.scratch_store_byte(OFF,   v[6], OFF)

        i.scratch_store_dwordx2(v[1],  v[6:7], s[1])
        i.scratch_store_dwordx2(OFF,   v[6:7], s[1])
        i.scratch_store_dwordx2(v[1],  v[6:7], OFF)
        i.scratch_store_dwordx2(OFF,   v[6:7], OFF)

        i.scratch_store_dwordx3(v[1],  v[6:8], s[1])
        i.scratch_store_dwordx3(OFF,   v[6:8], s[1])
        i.scratch_store_dwordx3(v[1],  v[6:8], OFF)
        i.scratch_store_dwordx3(OFF,   v[6:8], OFF)

        i.scratch_store_dwordx4(v[1],  v[6:9], s[1])
        i.scratch_store_dwordx4(OFF,   v[6:9], s[1])
        i.scratch_store_dwordx4(v[1],  v[6:9], OFF)
        i.scratch_store_dwordx4(OFF,   v[6:9], OFF)

    with pytest.raises(AssertionError):
        _cdna3_asm(lambda i: i.scratch_store_dwordx2(v[1], v[6], s[1])) # type: ignore

def test_flat_atomic_add_dec_smax():
    with _cdna3_compiles() as i:
        i.flat_atomic_add(None, v[0:1], a[0], offset12=123)
        i.flat_atomic_add(v[1], v[0:1], v[0], offset12=123, sc0=1)

        i.flat_atomic_dec(None, v[0:1], a[0], offset12=123)
        i.flat_atomic_dec(a[1], v[0:1], a[0], offset12=123, sc0=1)

        i.flat_atomic_smax(None, v[0:1], a[0], offset12=123)
        i.flat_atomic_smax(v[1], v[0:1], v[0], offset12=123, sc0=1)

    with pytest.raises(AssertionError):
        _cdna3_asm(lambda i:i.flat_atomic_add(v[1], v[0:1], a[0],offset12=123, sc0=1)) # vdst and vdata must be both vreg or accreg, not mixed!

def test_global_atomic_add_dec_smax():
    with _cdna3_compiles() as i:
        i.global_atomic_add(None, v[0], a[0], s[0:1], offset13s=123)
        i.global_atomic_add(a[1], v[0], a[0], s[0:1], offset13s=123, sc0=1)
        i.global_atomic_add(None, v[0:1], a[0], OFF, offset13s=123)
        i.global_atomic_add(v[1], v[0:1], v[0], OFF, offset13s=123, sc0=1)

        i.global_atomic_dec(None, v[0], a[0], s[0:1], offset13s=123)
        i.global_atomic_dec(a[1], v[0], a[0], s[0:1], offset13s=123, sc0=1)
        i.global_atomic_dec(None, v[0:1], a[0], OFF, offset13s=123)
        i.global_atomic_dec(v[1], v[0:1], v[0], OFF, offset13s=123, sc0=1)

        i.global_atomic_smax(None, v[0], a[0], s[0:1], offset13s=123)
        i.global_atomic_smax(a[1], v[0], a[0], s[0:1], offset13s=123, sc0=1)
        i.global_atomic_smax(None, v[0:1], a[0], OFF, offset13s=123)
        i.global_atomic_smax(v[1], v[0:1], v[0], OFF, offset13s=123, sc0=1)

    with pytest.raises(AssertionError):
        _cdna3_asm(lambda i:i.global_atomic_add(v[1], v[0], a[0], s[0:1], offset13s=123, sc0=1)) # vdst and vdata must be both vreg or accreg, not mixed!

def test_global_atomic_add_dec_smax_x2():
    with _cdna3_compiles() as i:
        i.global_atomic_add_x2(None, v[0], a[0:1], s[0:1], offset13s=123)
        i.global_atomic_add_x2(a[0:1], v[0], a[0:1], s[0:1], offset13s=123, sc0=1)
        i.global_atomic_add_x2(None, v[0:1], a[0:1], OFF, offset13s=123)
        i.global_atomic_add_x2(v[0:1], v[0:1], v[0:1], OFF, offset13s=123, sc0=1)

        i.global_atomic_dec_x2(None, v[0], v[0:1], s[0:1], offset13s=123)
        i.global_atomic_dec_x2(a[0:1], v[0], a[0:1], s[0:1], offset13s=123, sc0=1)
        i.global_atomic_dec_x2(None, v[0:1], v[0:1], OFF, offset13s=123)
        i.global_atomic_dec_x2(v[0:1], v[0:1], v[0:1], OFF, offset13s=123, sc0=1)

        i.global_atomic_smax_x2(None, v[0], a[0:1], s[0:1], offset13s=123)
        i.global_atomic_smax_x2(v[0:1], v[0], v[0:1], s[0:1], offset13s=123, sc0=1)
        i.global_atomic_smax_x2(None, v[0:1], a[0:1], OFF, offset13s=123)
        i.global_atomic_smax_x2(a[0:1], v[0:1], a[0:1], OFF, offset13s=123, sc0=1)

def test_global_atomic_cmpswap():
    with _cdna3_compiles() as i:
        i.global_atomic_cmpswap(v[1], v[3], v[2:3], s[0:1], sc0=1)
        i.global_atomic_cmpswap(None, v[3], a[2:3], s[0:1], sc0=0)

        i.global_atomic_cmpswap(a[1], v[2:3], a[2:3], OFF, sc0=1)
        i.global_atomic_cmpswap(None, v[2:3], a[2:3], OFF, sc0=0)

def test_global_atomic_cmpswap_x2():
    with _cdna3_compiles() as i:
        i.global_atomic_cmpswap_x2(v[0:1], v[3], v[2:5], s[0:1], sc0=1)
        i.global_atomic_cmpswap_x2(None, v[3], a[2:5], s[0:1], sc0=0)

        i.global_atomic_cmpswap_x2(a[0:1], v[2:3], a[2:5], OFF, sc0=1)
        i.global_atomic_cmpswap_x2(None, v[2:3], a[2:5], OFF, sc0=0)

def test_mtbuf_formats():
    with _cdna3_compiles() as i:
        i.tbuffer_load_format_xyz(v[4:6], OFF, s[8:11], 0, format=[BufDataFormat.BUF_DATA_FORMAT_10_10_10_2], offset12=4095)
    with _cdna3_compiles() as i:
        i.tbuffer_load_format_xyz(v[4:6], v[1], s[8:11], s[3], format=[BufDataFormat.BUF_DATA_FORMAT_10_10_10_2,BufNumFormat.BUF_NUM_FORMAT_SNORM], offen=1, offset12=52)

    assert  "tbuffer_load_format_xyz v[4:6], off, s[8:11], 0x0 format:[BUF_DATA_FORMAT_10_10_10_2] offset:4095" \
          in _cdna3_asm(lambda i: i.tbuffer_load_format_xyz(v[4:6], OFF, s[8:11], 0x0, format=[BufDataFormat.BUF_DATA_FORMAT_10_10_10_2], offset12=4095))
    assert "tbuffer_load_format_xyz v[4:6], v1, s[8:11], s3 format:[BUF_DATA_FORMAT_10_10_10_2,BUF_NUM_FORMAT_SNORM] offen offset:52" \
        in _cdna3_asm(lambda i: i.tbuffer_load_format_xyz(v[4:6], v[1], s[8:11], s[3], format=[BufDataFormat.BUF_DATA_FORMAT_10_10_10_2,BufNumFormat.BUF_NUM_FORMAT_SNORM], offen=1, offset12=52))

# ---------------------------------------------------------------------------
# CDNA4 (gfx950) VOP3 op_sel.
#
# The packed fp4/fp8 convert-scale ops use OPSEL[3:2] to select which byte of the
# destination register is overwritten, emitted as a trailing
# `op_sel:[s0, s1, s2, dst]` modifier. See
#   https://llvm.org/docs/AMDGPU/AMDGPUAsmGFX950.html#vop3
# ---------------------------------------------------------------------------

class CDNA4Kernel(CDNA4):
    def __init__(self, check: Callable[[RuntimeError | Program], bool] | None = None, name="test_kernel", dbg_options: DbgOptions = DbgOptions.PrintEmittedInstToStdOut):
        self.check: Callable[[RuntimeError | Program], bool] | None = check
        self.kernel: KernelFile = KernelFile(dbg_options=dbg_options)
        CDNA4.__init__(self, function=self.kernel.function_begin(name=name))

    def __enter__(self):
        return self

    def __exit__(self, exc_type, exc_value, traceback):
        self.kernel.function_end()
        try:
            prog: Program = compile(self.kernel, arch="gfx950")
            if self.check and self.check(prog) == False:
                pytest.fail(f"Compiled, but failed check {self.check}")
        except RuntimeError as e:
            if self.check:
                if self.check(e) == False:
                    pytest.fail(f"Mis-Compiled, and failed check {self.check} on {e}")
            else:
                pytest.fail(f"Mis-Compiled: {e}")
        except Exception as ge:
            pytest.fail(f"Unexpected {type(ge).__name__} raised: {ge}")

def _cdna4_compiles() -> CDNA4Kernel:
    return CDNA4Kernel(lambda ep: isinstance(ep, Program))

def _cdna4_fails(msg: str | None = None) -> CDNA4Kernel:
    def check(ep: RuntimeError | Program) -> bool:
        res: bool = isinstance(ep, RuntimeError)
        if res and msg:
            return msg in str(ep)
        return res
    return CDNA4Kernel(check)

def _cdna4_asm(build: Callable[[CDNA4], Any]) -> str:
    """Serialize a single-instruction CDNA4 kernel to assembly (no assembler run)."""
    kernel: KernelFile = KernelFile()
    inst: CDNA4 = CDNA4(function=kernel.function_begin(name="test_kernel"))
    build(inst)
    kernel.function_end()
    return str(kernel)

# vdst:89680f, src0:1d4114, src1:14b47a

vdst_89680f_vsrc_1d4114_src_14b47a_opsel3: list[Callable[..., Any]] = [
    CDNA4.v_cvt_scalef32_f32_bf8,
    CDNA4.v_cvt_scalef32_f32_fp8,
    CDNA4.v_cvt_scalef32_f16_bf8,
    CDNA4.v_cvt_scalef32_f16_fp8,

    CDNA4.v_cvt_scalef32_pk_bf16_fp4,
    CDNA4.v_cvt_scalef32_pk_f16_fp4,
    CDNA4.v_cvt_scalef32_pk_bf8_bf16,
    CDNA4.v_cvt_scalef32_pk_bf8_f16,
    CDNA4.v_cvt_scalef32_pk_fp8_bf16,
    CDNA4.v_cvt_scalef32_pk_fp8_f16,

    CDNA4.v_cvt_scalef32_pk_bf16_bf8,
    CDNA4.v_cvt_scalef32_pk_bf16_fp8,
    CDNA4.v_cvt_scalef32_pk_f16_bf8,
    CDNA4.v_cvt_scalef32_pk_f16_fp8,
    CDNA4.v_cvt_sr_bf16_f32,
    CDNA4.v_cvt_sr_f16_f32
]

@pytest.mark.parametrize("inst", vdst_89680f_vsrc_1d4114_src_14b47a_opsel3)
@pytest.mark.parametrize("check_cnt", [3, 4])
def test_vdst_89680f_vsrc_1d4114_src_14b47a_opsel3_count(inst: Callable, check_cnt: int):
    op_sel: list[int] = [i%2 for i in range(check_cnt)]
    if check_cnt == 3:
        with _cdna4_compiles() as i:
            inst(i, v[2], s[4], v[3], op_sel)

        with _cdna4_fails(INVALID_OPERAND) as i:
            i._function.add_inst(inst.__name__, v[0], v[1], v[2], to_clamp_mod(1))
        with _cdna4_fails(INVALID_MODIFIER) as i:
            i._function.add_inst(inst.__name__, v[0], v[1], v[2], to_mul_mod(2))
    else:
        with pytest.raises(AssertionError):
            _cdna4_asm(lambda i: inst(i, v[2], s[4], v[3], op_sel))

vdst_89680f_vsrc_1d4114_src_14b47a_opsel4: list[Callable[..., Any]] = [
    CDNA4.v_cvt_scalef32_pk_fp4_bf16,
    CDNA4.v_cvt_scalef32_pk_fp4_f16
]

@pytest.mark.parametrize("inst", vdst_89680f_vsrc_1d4114_src_14b47a_opsel4)
@pytest.mark.parametrize("check_cnt", [3, 4])
def test_vdst_89680f_vsrc_1d4114_src_14b47a_opsel4_count(inst: Callable, check_cnt: int):
    op_sel: list[int] = [i%2 for i in range(check_cnt)]
    if check_cnt == 4:
        with _cdna4_compiles() as i:
            inst(i, v[2], s[4], v[3], op_sel)
    else:
        with pytest.raises(AssertionError):
            _cdna4_asm(lambda i: inst(i, v[2], s[4], v[3], op_sel))

vdst_89680f_vsrc_1d4114_src_14b47a_clamp_omod: list[Callable[..., Any]] = [
    CDNA4.v_cvt_pk_bf16_f32,
    CDNA4.v_cvt_pk_f16_f32
]
@pytest.mark.parametrize("inst", vdst_89680f_vsrc_1d4114_src_14b47a_clamp_omod)
def test_vdst_89680f_vsrc_1d4114_src_14b47a_clamp_omod(inst: Callable):
    with _cdna4_compiles() as i:
        inst(i, v[0], v[1], v[2], to_clamp_mod(1))
        inst(i, v[0], v[1], v[2], to_div_mod(2))
        inst(i, v[0], v[1], v[2], to_mul_mod(4))

    with _cdna4_fails(INVALID_MODIFIER) as i:
        i._function.add_inst(inst.__name__, v[0], v[1], v[2], OpSelMod([0,1,1], 3))

####################################################################################

vdst_363335_vsrc_1d4114_src_14b47a: list[Callable[..., Any]] = [
    CDNA4.v_cvt_scalef32_pk32_bf6_bf16,
    CDNA4.v_cvt_scalef32_pk32_bf6_f16,
    CDNA4.v_cvt_scalef32_pk32_fp6_bf16,
    CDNA4.v_cvt_scalef32_pk32_fp6_f16
]

@pytest.mark.parametrize("inst", vdst_363335_vsrc_1d4114_src_14b47a)
def test_vdst_363335_vsrc_1d4114_src_14b47a_compiles(inst: Callable):
    with _cdna4_compiles() as i:
        inst(i, v[2:7], v[4:19], v[3])
        inst(i, v[2:7], v[4:19], s[3])

    with _cdna4_fails(INVALID_MODIFIER) as i:
        i._function.add_inst(inst.__name__,v[2:7], v[4:19], v[3], OpSelMod([0,1,1], 3))

def test_VOP3_vdst_5f7812_vsrc_1d4114_src_14b47a():
    with _cdna4_compiles() as i:
        i.v_cvt_scalef32_pk32_bf16_bf6(v[0:15], v[16:21], s[0])
        i.v_cvt_scalef32_pk32_bf16_fp6(v[0:15], v[16:21], s[0])
        i.v_cvt_scalef32_pk32_f16_bf6(v[0:15], v[16:21], s[0])
        i.v_cvt_scalef32_pk32_f16_fp6(v[0:15], v[16:21], s[0])

    with pytest.raises(AssertionError):
        _cdna4_asm(lambda i: i.v_cvt_scalef32_pk32_bf16_bf6(v[2:5], v[16:21], s[0]))
    with pytest.raises(AssertionError):
        _cdna4_asm(lambda i: i.v_cvt_scalef32_pk32_bf16_fp6(v[0:15], v[16:20], s[0]))

    with _cdna4_fails(INVALID_MODIFIER) as i:
        i._function.add_inst("v_cvt_scalef32_pk32_bf16_bf6", v[0:15], v[16:21], s[0], OpSelMod([0,1,1], 3))
    with _cdna4_fails(INVALID_MODIFIER) as i:
        i._function.add_inst("v_cvt_scalef32_pk32_bf16_fp6", v[0:15], v[16:21], s[0], OpSelMod([0,1,1], 3))
    with _cdna4_fails(INVALID_MODIFIER) as i:
        i._function.add_inst("v_cvt_scalef32_pk32_f16_bf6", v[0:15], v[16:21], s[0], OpSelMod([0,1,1], 3))
    with _cdna4_fails(INVALID_MODIFIER) as i:
        i._function.add_inst("v_cvt_scalef32_pk32_f16_fp6", v[0:15], v[16:21], s[0], OpSelMod([0,1,1], 3))

def test_vdst_363335_vsrc_1d4114_vsrc_d52854_src_14b47a_no_opsel():
    with _cdna4_compiles() as i:
        i.v_cvt_scalef32_2xpk16_bf6_f32(v[0:5], v[0:15], v[0:15], s[0])
        i.v_cvt_scalef32_2xpk16_fp6_f32(v[0:5], v[0:15], v[0:15], s[0])

    with _cdna4_fails(INVALID_MODIFIER) as i:
        i._function.add_inst("v_cvt_scalef32_2xpk16_bf6_f32", v[0:5], v[0:15], v[0:15], s[0], OpSelMod([0,1,1], 3))

    with _cdna4_fails(INVALID_MODIFIER) as i:
        i._function.add_inst("v_cvt_scalef32_2xpk16_fp6_f32", v[0:5], v[0:15], v[0:15], s[0], OpSelMod([1,0,1], 3))

def test_vdst_363335_vsrc_1d4114_vsrc_14b47a_src_14b47a_no_opsel():
    with _cdna4_compiles() as i:
        i.v_cvt_scalef32_sr_pk32_bf6_bf16(v[0:5], v[0:15], v[0], s[0])
        i.v_cvt_scalef32_sr_pk32_bf6_f16(v[0:5], v[0:15], s[0], v[0])
        i.v_cvt_scalef32_sr_pk32_fp6_bf16(v[0:5], v[0:15], s[0], v[0])
        i.v_cvt_scalef32_sr_pk32_fp6_f16(v[0:5], v[0:15], v[0], s[0])

        i.v_cvt_scalef32_sr_pk32_fp6_f32(v[0:5], v[0:31], v[0], s[0])
        i.v_cvt_scalef32_sr_pk32_bf6_f32(v[0:5], v[0:31], v[0], m0)

    with _cdna4_fails(INVALID_MODIFIER) as i:
        i._function.add_inst("v_cvt_scalef32_sr_pk32_bf6_bf16", v[0:5], v[0:15], v[0], s[0], OpSelMod([0,1,1], 3))
    with _cdna4_fails(INVALID_MODIFIER) as i:
        i._function.add_inst("v_cvt_scalef32_sr_pk32_bf6_f16", v[0:5], v[0:15], s[0], v[0], OpSelMod([1,0,1], 3))
    with _cdna4_fails(INVALID_MODIFIER) as i:
        i._function.add_inst("v_cvt_scalef32_sr_pk32_fp6_bf16", v[0:5], v[0:15], s[0], v[0], OpSelMod([0,1,1], 3))
    with _cdna4_fails(INVALID_MODIFIER) as i:
        i._function.add_inst("v_cvt_scalef32_sr_pk32_fp6_f16", v[0:5], v[0:15], v[0], s[0], OpSelMod([1,0,1], 3))
    
    with _cdna4_fails(INVALID_MODIFIER) as i:
        i._function.add_inst("v_cvt_scalef32_sr_pk32_fp6_f32", v[0:5], v[0:31], v[0], s[0], OpSelMod([0,1,1], 3))
    with _cdna4_fails(INVALID_MODIFIER) as i:
        i._function.add_inst("v_cvt_scalef32_sr_pk32_bf6_f32", v[0:5], v[0:31], v[0], m0, OpSelMod([1,0,1], 3))

vdst_89680f_vsrc_1d4114_vsrc_14b47a_src_14b47a_32: list[Callable[..., Any]] = [
    CDNA4.v_bitop3_b32,
    CDNA4.v_maximum3_f32,
    CDNA4.v_minimum3_f32
]

@pytest.mark.parametrize("inst", vdst_89680f_vsrc_1d4114_vsrc_14b47a_src_14b47a_32)
def test_vdst_89680f_vsrc_1d4114_vsrc_14b47a_src_14b47a_32(inst: Callable):
    with _cdna4_compiles() as i:
        inst(i, v[0], v[1], s[0], v[2])
    with _cdna4_fails(INVALID_MODIFIER) as i:
        i._function.add_inst(inst.__name__, v[0], v[1], s[0], v[2], OpSelMod([1,1,1], 3))
    if inst.__name__ != "v_bitop3_b32":
        with _cdna4_compiles() as i:
            inst(i, v[0], v[1], s[0], v[2], to_div_mod(2))
            inst(i, v[0], v[1], s[0], v[2], to_mul_mod(2))

vdst_89680f_vsrc_1d4114_vsrc_14b47a_src_14b47a_32_op_sel: list[Callable[..., Any]] = [
    CDNA4.v_ashr_pk_i8_i32,
    CDNA4.v_ashr_pk_u8_i32,
    CDNA4.v_bitop3_b16,
    CDNA4.v_cvt_scalef32_pk_bf8_f32,
    CDNA4.v_cvt_scalef32_pk_fp4_f32,
    CDNA4.v_cvt_scalef32_pk_fp8_f32,
    CDNA4.v_cvt_scalef32_sr_bf8_bf16,
    CDNA4.v_cvt_scalef32_sr_bf8_f16,
    CDNA4.v_cvt_scalef32_sr_bf8_f32,
    CDNA4.v_cvt_scalef32_sr_fp8_bf16,
    CDNA4.v_cvt_scalef32_sr_fp8_f16,
    CDNA4.v_cvt_scalef32_sr_fp8_f32,
    CDNA4.v_cvt_scalef32_sr_pk_fp4_bf16,
    CDNA4.v_cvt_scalef32_sr_pk_fp4_f16
]
@pytest.mark.parametrize("inst", vdst_89680f_vsrc_1d4114_vsrc_14b47a_src_14b47a_32_op_sel)
def test_vdst_89680f_vsrc_1d4114_vsrc_14b47a_src_14b47a_32_op_sel(inst: Callable):
    with _cdna4_compiles() as i:
        inst(i, v[0], v[1], s[0], v[2], [1, 0, 1, 0])
    with _cdna4_fails(INVALID_MODIFIER) as i:
        i._function.add_inst(inst.__name__, v[0], v[1], s[0], v[2], to_div_mod(2))
    with _cdna4_fails(INVALID_MODIFIER) as i: # no omod
        i._function.add_inst(inst.__name__, v[0], v[1], s[0], v[2], to_mul_mod(2))
    with _cdna4_fails(INVALID_OPERAND) as i: # no clamp
        i._function.add_inst(inst.__name__, v[0], v[1], s[0], v[2], to_clamp_mod(1))

def test_v_cvt_scalef32_sr_pk_fp4_f32_emits_op_sel4():
    asm: str = _cdna4_asm(lambda i: i.v_cvt_scalef32_sr_pk_fp4_f32(vdst=v[0], src0=v[2:3], src1=v[4], src2=v[5], op_sel=[1, 0, 1, 1]))
    assert "v_cvt_scalef32_sr_pk_fp4_f32 v0, v[2:3], v4, v5 op_sel:[1, 0, 1, 1]" in asm
    with _cdna4_compiles() as i:
        i.v_cvt_scalef32_sr_pk_fp4_f32(v[0], v[2:3], v[4], v[5], op_sel=[1, 0, 1, 1])

vdst_89680f_vsrc_1d4114_src_14b47a_opsel4: list[Callable[..., Any]] = [
    CDNA4.v_cvt_scalef32_pk_fp4_bf16,
    CDNA4.v_cvt_scalef32_pk_fp4_f16
]

@pytest.mark.parametrize("inst", vdst_89680f_vsrc_1d4114_src_14b47a_opsel4)
def test_vdst_89680f_vsrc_1d4114_src_14b47a_opsel4(inst: Callable):
    with _cdna4_compiles() as i:
        inst(i, v[0], v[1], v[2], [1, 0, 1, 0])
    with pytest.raises(AssertionError):
        inst(i, v[0], v[1], v[2], [1, 0, 1]) # assert check_cnt 3

    with _cdna4_fails(INVALID_MODIFIER) as i:
        i._function.add_inst(inst.__name__, v[0], v[1], s[0], v[2], to_div_mod(2))
    with _cdna4_fails(INVALID_MODIFIER) as i: # no omod
        i._function.add_inst(inst.__name__, v[0], v[1], s[0], v[2], to_mul_mod(2))
    with _cdna4_fails(INVALID_OPERAND) as i: # no clamp
        i._function.add_inst(inst.__name__, v[0], v[1], s[0], v[2], to_clamp_mod(1))

vdst_89680f_vsrc_1d4114_src_14b47a_opsel3: list[Callable[..., Any]] = [
    CDNA4.v_cvt_scalef32_f32_bf8,
    CDNA4.v_cvt_scalef32_f32_fp8,
    CDNA4.v_cvt_scalef32_f16_bf8,
    CDNA4.v_cvt_scalef32_f16_fp8,
    CDNA4.v_cvt_scalef32_pk_bf16_fp4,
    CDNA4.v_cvt_scalef32_pk_f16_fp4,
    CDNA4.v_cvt_scalef32_pk_bf8_bf16,
    CDNA4.v_cvt_scalef32_pk_bf8_f16,
    CDNA4.v_cvt_scalef32_pk_fp8_bf16,
    CDNA4.v_cvt_scalef32_pk_fp8_f16
]

@pytest.mark.parametrize("inst", vdst_89680f_vsrc_1d4114_src_14b47a_opsel3)
def test_vdst_89680f_vsrc_1d4114_src_14b47a_opsel3(inst: Callable):
    with _cdna4_compiles() as i:
        inst(i, v[0], v[1], v[2], [1, 0, 1])
    with pytest.raises(AssertionError):
        inst(i, v[0], v[1], v[2], [1, 0, 1, 0]) # assert check_cnt 4

    with _cdna4_fails(INVALID_MODIFIER) as i:
        i._function.add_inst(inst.__name__, v[0], v[1], s[0], v[2], to_div_mod(2))
    with _cdna4_fails(INVALID_MODIFIER) as i: # no omod
        i._function.add_inst(inst.__name__, v[0], v[1], s[0], v[2], to_mul_mod(2))
    with _cdna4_fails(INVALID_OPERAND) as i: # no clamp
        i._function.add_inst(inst.__name__, v[0], v[1], s[0], v[2], to_clamp_mod(1))

def test_v_cvt_pk_bf16_f32_mul_compiles():
    with _cdna4_compiles() as i:
        i.v_cvt_pk_bf16_f32(v[0], v[1], v[2], mul=4)

def test_v_cvt_pk_bf16_f32_div_compiles():
    with _cdna4_compiles() as i:
        i.v_cvt_pk_bf16_f32(v[0], v[1], v[2], div=2)

def test_v_cvt_pk_bf16_f32_mul_div_failes():
    with _cdna4_fails() as i:
        i._function.add_inst("v_cvt_pk_bf16_f32", v[0], v[1], v[2], to_mul_mod(2), to_div_mod(2))

    with pytest.raises(AssertionError):
        _cdna4_asm(lambda i: i.v_cvt_pk_bf16_f32(v[0], v[1], v[2], mul=2, div=2)) # mul:2 div:2

@pytest.mark.parametrize("mnemonic", ["v_cvt_scalef32_pk32_f32_fp6", "v_cvt_scalef32_sr_pk32_bf6_f16"])
def test_cdna4_f864_scale_conversion_has_no_op_sel(mnemonic: str):
    assert "op_sel" not in inspect.signature(getattr(CDNA4, mnemonic)).parameters

def test_v_cvt_scalef32_pk_fp4_f32_emits_op_sel():
    asm: str = _cdna4_asm(lambda i: i.v_cvt_scalef32_pk_fp4_f32(vdst=v[0], src0=v[1], src1=v[2], src2=v[3], op_sel=[0, 0, 1, 0]))
    assert "v_cvt_scalef32_pk_fp4_f32 v0, v1, v2, v3 op_sel:[0, 0, 1, 0]" in asm

def test_v_cvt_scalef32_pk_fp4_f32_without_op_sel_has_no_modifier():
    asm: str = _cdna4_asm(lambda i: i.v_cvt_scalef32_pk_fp4_f32(vdst=v[0], src0=v[1], src1=v[2], src2=v[3]))
    assert "v_cvt_scalef32_pk_fp4_f32 v0, v1, v2, v3" in asm
    assert "op_sel" not in asm

@pytest.mark.parametrize("dst_byte", [0, 1, 2, 3])
def test_v_cvt_scalef32_pk_fp4_f32_op_sel_dst_byte_select(dst_byte: int):
    # OPSEL[3:2] chooses the destination byte; encoded as the 4th op_sel entry.
    op_sel: list[int] = [0, 0, dst_byte & 1, (dst_byte >> 1) & 1]
    asm: str = _cdna4_asm(lambda i: i.v_cvt_scalef32_pk_fp4_f32(vdst=v[0], src0=v[1], src1=v[2], src2=v[3], op_sel=op_sel))
    assert f"op_sel:[{', '.join(str(o) for o in op_sel)}]" in asm

def test_v_cvt_scalef32_pk_fp4_f32_op_sel_count_asserts(): # 3-source VOP3 op_sel -> check_cnt == 4
    with pytest.raises(AssertionError): # op_sel must have exactly 4 entries (3 sources + destination)
        _cdna4_asm(lambda i: i.v_cvt_scalef32_pk_fp4_f32(vdst=v[0], src0=v[1], src1=v[2], src2=v[3], op_sel=[0, 0]))

@pytest.mark.parametrize("dst_byte", [0, 1, 2, 3])
def test_v_cvt_scalef32_pk_fp4_bf16_op_sel_dst_byte_select(dst_byte: int):
    op_sel: list[int] = [0, 0, dst_byte & 1, (dst_byte >> 1) & 1]
    asm: str = _cdna4_asm(lambda i: i.v_cvt_scalef32_pk_fp4_bf16(vdst=v[0], src0=v[1], src1=v[2], op_sel=op_sel))
    assert f"v_cvt_scalef32_pk_fp4_bf16 v0, v1, v2 op_sel:[{', '.join(str(o) for o in op_sel)}]" in asm

def test_v_cvt_scalef32_pk_fp4_bf16_op_sel_count_asserts():
    with pytest.raises(AssertionError):
        _cdna4_asm(lambda i: i.v_cvt_scalef32_pk_fp4_bf16(vdst=v[0], src0=v[1], src1=v[2], op_sel=[0, 0, 1]))

def test_v_cvt_scalef32_pk_f32_fp4_emits_three_entry_op_sel():
    asm: str = _cdna4_asm(lambda i: i.v_cvt_scalef32_pk_f32_fp4(vdst=v[0:1], src0=v[2], src1=v[3], op_sel=[1, 0, 1]))
    assert "v_cvt_scalef32_pk_f32_fp4 v[0:1], v2, v3 op_sel:[1, 0, 1]" in asm

def test_v_cvt_scalef32_pk_f32_fp4_op_sel_4_compiles():
    with _cdna4_compiles() as i: # llvm trimps last selector as 00
        i._function.add_inst("v_cvt_scalef32_pk_f32_fp4", to_opr(v[0:1]), to_opr(v[2]), to_opr(v[3]), OpSelMod(op_sel=[1, 0, 1, 1], check_cnt=4))
    with pytest.raises(AssertionError): # superasm enforces explicit / correct count
        i.v_cvt_scalef32_pk_f32_fp4(v[0:1], v[2], v[3], op_sel=[1, 0, 1, 1])
    with _cdna4_compiles() as i:
        i.v_cvt_scalef32_pk_f32_fp4(v[0:1], v[2], v[3], op_sel=[1, 0, 1])

def test_v_cvt_scalef32_f16_fp8_emits_three_entry_op_sel():
    # For two-source VOP3, the third assembler operand maps to architectural OPSEL[3].
    asm: str = _cdna4_asm(lambda i: i.v_cvt_scalef32_f16_fp8(vdst=v[0], src0=v[1], src1=v[2], op_sel=[1, 0, 1]))
    assert "v_cvt_scalef32_f16_fp8 v0, v1, v2 op_sel:[1, 0, 1]" in asm

@pytest.mark.parametrize("dst_byte", [0, 1, 2, 3])
def test_v_cvt_scalef32_pk_fp4_f32_op_sel_compiles(dst_byte: int):
    op_sel: list[int] = [0, 0, dst_byte & 1, (dst_byte >> 1) & 1]
    with _cdna4_compiles() as i:
        i.v_cvt_scalef32_pk_fp4_f32(vdst=v[0], src0=v[1], src1=v[2], src2=v[3], op_sel=op_sel)

def test_v_cvt_scalef32_pk_fp4_f32_no_op_sel_compiles():
    with _cdna4_compiles() as i:
        i.v_cvt_scalef32_pk_fp4_f32(vdst=v[0], src0=v[1], src1=v[2], src2=v[3])

def test_v_cvt_scalef32_pk_fp8_bf16_emits_tied_halves():
    def build(i: CDNA4) -> None:
        i.v_cvt_scalef32_pk_fp8_bf16(vdst=v[0], src0=v[1], src1=to_fconst(1.0))
        i.v_cvt_scalef32_pk_fp8_bf16(vdst=v[0], src0=v[2], src1=to_fconst(1.0), op_sel=[0, 0, 1])

    asm: str = _cdna4_asm(build)
    assert "v_cvt_scalef32_pk_fp8_bf16 v0, v1, 1.0\n" in asm
    assert "v_cvt_scalef32_pk_fp8_bf16 v0, v2, 1.0 op_sel:[0, 0, 1]" in asm

def test_v_cvt_scalef32_pk_fp8_bf16_without_op_sel_has_no_modifier():
    asm: str = _cdna4_asm(lambda i: i.v_cvt_scalef32_pk_fp8_bf16(vdst=v[0], src0=v[1], src1=to_fconst(1.0)))
    assert "op_sel" not in asm

def test_v_cvt_scalef32_pk_fp8_bf16_op_sel_count_asserts():
    with pytest.raises(AssertionError):
        _cdna4_asm(lambda i: i.v_cvt_scalef32_pk_fp8_bf16(vdst=v[0], src0=v[1], src1=to_fconst(1.0), op_sel=[0, 1]))

def test_v_cvt_scalef32_pk_fp8_bf16_op_sel_compiles():
    with _cdna4_compiles() as i:
        i.v_cvt_scalef32_pk_fp8_bf16(vdst=v[0], src0=v[1], src1=to_fconst(1.0), op_sel=[0, 0, 1])

def test_global_load_lds_dwordx3():
    with _cdna4_compiles() as i:
        i.global_load_lds_dword(v[1], s[0:1], offset13s=10)
        i.global_load_lds_dword(v[0:1], OFF, offset13s=10)
        i.global_load_lds_dwordx3(v[1], s[0:1], offset13s=10)
        i.global_load_lds_dwordx3(v[0:1], OFF, offset13s=10)
        i.global_load_lds_dwordx4(v[1], s[0:1], offset13s=10)
        i.global_load_lds_dwordx4(v[0:1], OFF, offset13s=10)
        i._function.set_lds_size(2048)

def test_buffer_load_lds():
    with _cdna3_compiles() as i:
        i.buffer_load_dword(v[0], OFF, s[0:3], lds=0)
        i.buffer_load_dword(None, OFF, s[0:3], lds=1)
        i.buffer_load_dwordx4(v[2:5], OFF, s[0:3])

        i.buffer_load_dword(v[0], v[1], s[0:3], lds=0, offen=1)
        i.buffer_load_dword(None, v[1], s[0:3], lds=1, offen=1)
        i.buffer_load_dwordx4(v[2:5], v[1], s[0:3], offen=1)
        i._function.set_lds_size(1024)

    with _cdna4_compiles() as i:
        i.buffer_load_dword(v[0], v[1], s[0:3], lds=0, offen=1)
        i.buffer_load_dword(None, v[1], s[0:3], lds=1, offen=1)
        i.buffer_load_dwordx4(v[2:5], v[1], s[0:3], offen=1)
        i.buffer_load_dwordx3(None, v[1], s[0:3], lds=1, offen=1)
        i.buffer_load_dwordx4(None, v[1], s[0:3], lds=1, offen=1)

        i.buffer_load_dword(v[0], OFF, s[0:3], lds=0)
        i.buffer_load_dword(None, OFF, s[0:3], lds=1)
        i.buffer_load_dwordx4(v[2:5], OFF, s[0:3])
        i.buffer_load_dwordx3(None, OFF, s[0:3], lds=1)
        i.buffer_load_dwordx4(None, OFF, s[0:3], lds=1)
        i._function.set_lds_size(1024)
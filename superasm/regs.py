# Copyright Advanced Micro Devices, Inc.
# SPDX-License-Identifier: MIT

from typing import Final, Any, ClassVar, Generic, List, Sequence, Tuple, Type, TypeVar, Literal, Callable, Self, overload, get_origin
from .operands import IConstEnum, FConst, IVal, InlineConstValue, LiteralConstValue, Opr, to_literal_const, to_inline_const, assert_sint_bits, assert_uint_bits
import os

ENFORCE_GPR_TUPLE_ALIGNMENT: bool = os.getenv("SUPERASM_ENFORCE_GPR_TUPLE_ALIGNMENT", 'True').lower() in ('true', '1', 't')

class Gpr(Opr): # general purpose register
    regname: str
    def __init__(self, index:int, deleter: Callable[[Self], Any] | None = None, varname: str | None = None) -> None:
        super().__init__()
        self.index: Final[int] = index
        assert self.index >= 0, f"Invalid index {self.index} for {self}: {self.eval()}"
        self._varname: str | None = varname
        self._deleter: Callable[[Self], Any] | None = deleter
    def __repr__(self) -> str:
        return self.eval() if self._varname == None else f"{self.eval()} {self._varname}"
    def free(self) -> None:
        assert self._deleter != None
        self._deleter(self)
        self._deleter = None
    def _detach(self) -> Self:
        return type(self)(index=self.index)
    def __enter__(self) -> Self:
        return self
    def __exit__(self, type, value, traceback) -> bool:
        self.free()
        return False

def get_start_index(regs: Gpr | Sequence[Gpr] | Sequence[Sequence[Gpr]]) -> int:
    """Get first GPR index of regs"""
    if isinstance(regs, Gpr):
        return regs.index
    return get_start_index(regs[0])

def get_end_index(regs: Gpr | Sequence[Gpr] | Sequence[Sequence[Gpr]]) -> int:
    """Get last GPR index of regs"""
    if isinstance(regs, Gpr):
        return regs.index
    return get_end_index(regs[-1])

def get_next_index(regs: Gpr | Sequence[Gpr] | Sequence[Sequence[Gpr]]) -> int:
    """Get next free GPR index after regs"""
    return get_end_index(regs)+1

TGPR = TypeVar("TGPR", bound=Gpr)
class RegArray(Opr, Sequence[TGPR], Generic[TGPR]):
    def __init__(self, regs: Sequence[TGPR], deleter: Callable[[Self], Any] | None = None, varname: str | None = None) -> None:
        super().__init__()
        for i in range(1, len(regs)): # TODO FW since RegArrays are monotonic, we can just save start and end index
            assert regs[i-1].index > -1, "Invalid GPR index"
            assert regs[i].index == regs[i-1].index+1, "Register arrays must be monotonic"
        self.regs: Sequence[TGPR] = [r._detach() for r in regs]
        self._varname: str | None = varname
        self._deleter: Callable[[Self], Any] | None = deleter
    def __len__(self) -> int:
        return len(self.regs)
    @overload
    def __getitem__(self, idx: int) -> TGPR: ...
    @overload
    def __getitem__(self, idx: slice) -> Sequence[TGPR]: ...
    def __getitem__(self, idx: int | slice) -> TGPR | Sequence[TGPR]:
        return self.regs[idx]
    def _detach(self) -> Self:
        return type(self)(regs=self.regs)
    def eval(self) -> str:
        first: TGPR = self.regs[0]
        if len(self.regs) >= 2:
            last: TGPR = self.regs[-1]
            assert first.index > -1 and last.index > -1
            return f"{first.regname}[{first.index}:{last.index}]"
        return first.eval()
    def free(self) -> None:
        assert self._deleter != None
        self._deleter(self)
        self._deleter = None
    def __repr__(self) -> str:
        return self.eval() if self._varname == None else f"{self.eval()} {self._varname}"
    def __enter__(self) -> Self:
        return self
    def __exit__(self, type, value, traceback) -> bool:
        self.free()
        return False

class RegFile(Generic[TGPR]):
    def __init__(self, num_regs: int, reg_type: Type[TGPR]):
        self.regs: Final[List[TGPR]] = [reg_type(i) for i in range(num_regs)]

    def _check_bounds(self, start: int, stop:int):
        if stop < start:
            raise IndexError(f"The stop index ({stop}) before start index {start}")
        if start < 0 or start > len(self.regs):
            raise IndexError(f"The start index ({start}) is out of range[0..{len(self.regs)}], Check RegFile num_gprs.")
        if stop < 0 or stop > len(self.regs):
            raise IndexError(f"The stop index ({stop}) is out of range[0..{len(self.regs)}], Check RegFile num_gprs.")
        
    @overload
    def __getitem__(self, idx: int) -> TGPR: ...
    @overload
    def __getitem__(self, idx: slice) -> RegArray[TGPR]: ...

    def block(self, start: int, count: int) -> RegArray[TGPR]:
        """
        Returns a list of *count* registers from *start* index.
        Note that compared to [start:end] access, this is *not* in inclusive for *end*
        """
        stop: int = start + count
        self._check_bounds(start, stop)
        return RegArray[TGPR](self.regs[start:stop])

    def blocks(self, start: int, count: int, size: int) -> List[RegArray[TGPR]]:
        """Returns *count* lists of *size* registers from *start* index."""
        stop: int = start + count*size
        self._check_bounds(start, stop)
        return [RegArray[TGPR](self.regs[i:i + size]) for i in range(start, stop, size)]

    def __getitem__(self, idx: int | slice) -> TGPR | RegArray[TGPR]:
        if isinstance(idx, int):
            if idx < 0 or idx >= len(self.regs):
                raise IndexError(f"The index ({idx}) is out of range[0..{len(self.regs)}], Check RegFile num_gprs.")
            return self.regs[idx]
        else:
            if idx.step is not None:
                raise IndexError(f"Step {idx.step} is not valid for use with RegFile")

            self._check_bounds(idx.start, idx.stop)
            return RegArray[TGPR](self.regs[idx.start:idx.stop+1]) # v[0:1] inclusive

class M0(Opr): # 32 BIT
    def __init__(self) -> None:
       super().__init__()
    def eval(self) -> str:
        return "m0"

# https://github.com/llvm/llvm-project/blob/main/llvm/test/MC/AMDGPU/gfx9_asm_vop3.s

class Scc(Opr): # 1 BIT
    def __init__(self) -> None:
       super().__init__()
    def eval(self) -> str:
        return "scc" # sp3: src_scc

class VccZ(Opr): # 1 BIT
    def __init__(self) -> None:
       super().__init__()
    def eval(self) -> str:
        return "vccz" # sp3: src_vccz

class VccLo(Opr): # 32 BIT
    def __init__(self) -> None:
       super().__init__()
    def eval(self) -> str:
        return "vcc_lo"

class VccHi(Opr): # 32 BIT
    def __init__(self) -> None:
       super().__init__()
    def eval(self) -> str:
        return "vcc_hi"

TLO = TypeVar("TLO", bound=Opr)
THI = TypeVar("THI", bound=Opr)
class RegPair(Opr,  Sequence[TLO | THI], Generic[TLO, THI]): # 64 Bit Reg pair
    def __init__(self, lo: TLO, hi: THI) -> None:
        super().__init__()
        self.lo = lo
        self.hi = hi

    def __len__(self) -> int:
        return 2

    @overload
    def __getitem__(self, idx: int) -> TLO | THI: ...
    @overload
    def __getitem__(self, idx: slice) -> Sequence[TLO | THI]: ...

    def __getitem__(self, idx: int | slice) -> TLO | THI | Sequence[TLO | THI]:
        if isinstance(idx, int):
            assert idx == 0 or idx == 1 or idx == -1
            return self.lo if idx == 0 else self.hi
        return [self.lo, self.hi][idx]

class Vcc(RegPair[VccLo, VccHi]):
    lo: ClassVar[VccLo] = VccLo()
    hi: ClassVar[VccHi] = VccHi()
    z: ClassVar[VccZ] = VccZ()
    def __init__(self) -> None:
        super().__init__(self.lo, self.hi)
    def eval(self) -> str:
        return "vcc"

class ExecZ(Opr): # 1 BIT
    def __init__(self) -> None:
       super().__init__()
    def eval(self) -> str:
        return "execz" # sp3: src_execz

class ExecLo(Opr):  # 32 BIT
    def __init__(self) -> None:
       super().__init__()
    def eval(self) -> str:
        return "exec_lo"

class ExecHi(Opr):  # 32 BIT
    def __init__(self) -> None:
       super().__init__()
    def eval(self) -> str:
        return "exec_hi"

class Exec(RegPair[ExecLo, ExecHi]): # 64 BIT
    lo: ClassVar[ExecLo] = ExecLo()
    hi: ClassVar[ExecHi] = ExecHi()
    z: ClassVar[ExecZ] = ExecZ()
    def __init__(self) -> None:
        super().__init__(self.lo, self.hi)
    def eval(self) -> str:
        return "exec" # sp3: src_exec
    
class FlatScratchLo(Opr):  # 32 BIT
    def __init__(self) -> None:
       super().__init__()
    def eval(self) -> str:
        return "flat_scratch_lo"
    
class FlatScratchHi(Opr):  # 32 BIT
    def __init__(self) -> None:
       super().__init__()
    def eval(self) -> str:
        return "flat_scratch_hi"

class FlatScratch(RegPair[FlatScratchLo, FlatScratchHi]): # 64 BIT
    lo: ClassVar[FlatScratchLo] = FlatScratchLo()
    hi: ClassVar[FlatScratchHi] = FlatScratchHi()
    def __init__(self) -> None:
        super().__init__(self.lo, self.hi)
    def eval(self) -> str:
        return "flat_scratch"

class XNackMaskLo(Opr):  # 32 BIT
    def __init__(self) -> None:
       super().__init__()
    def eval(self) -> str:
        return "xnack_mask_lo"

class XNackMaskHi(Opr):  # 32 BIT
    def __init__(self) -> None:
       super().__init__()
    def eval(self) -> str:
        return "xnack_mask_hi"

class XNackMask(RegPair[XNackMaskLo, XNackMaskHi]): # 64 BIT
    lo: ClassVar[XNackMaskLo] = XNackMaskLo()
    hi: ClassVar[XNackMaskHi] = XNackMaskHi()
    def __init__(self) -> None:
        super().__init__(self.lo, self.hi)
    def eval(self) -> str:
        return "xnack_mask"

class SReg(Gpr): # 32 BIT
    regname: str = "s"
    def __init__(self, index:int) -> None:
       super().__init__(index)
    def eval(self) -> str:
        assert self.index > -1, f"Invalid GPR index {self.index}"
        return f"s{self.index}"
    def __str__(self) -> str:
        return self.eval()
type SRegs = RegArray[SReg]

class VReg(Gpr): # 32 BIT 
    regname: str = "v"
    def __init__(self, index:int) -> None:
       super().__init__(index)
    def eval(self) -> str:
        assert self.index > -1, f"Invalid GPR index {self.index}"
        return f"v{self.index}"
    def __str__(self) -> str:
        return self.eval()
type VRegs = RegArray[VReg]

class AccReg(Gpr): # 32 BIT
    regname: str = "acc"
    def __init__(self, index:int) -> None:
       super().__init__(index)
    def eval(self) -> str:
        assert self.index > -1, f"Invalid GPR index {self.index}"
        return f"acc{self.index}" # llvm accepts both a and acc (sp3)
    def __str__(self) -> str:
        return self.eval()
type AccRegs = RegArray[AccReg]

class TtmpReg(Gpr): # 32 BIT
    regname: str = "ttmp"
    def __init__(self, index:int) -> None:
       super().__init__(index)
    def eval(self) -> str:
        assert self.index > -1, f"Invalid GPR index {self.index}"
        return f"ttmp{self.index}"
    def __str__(self) -> str:
        return self.eval()
type TtmpRegs = RegArray[TtmpReg]

### Operand modifiers for GPRs only for now

class SRegAbs(SReg):
    def __init__(self, index: int) -> None:
        super().__init__(index)
    def eval(self) -> str:
        return f"abs({super().eval()})"
class SRegNeg(SReg):
    def __init__(self, index: int) -> None:
        super().__init__(index)
    def eval(self) -> str:
        return f"neg({super().eval()})"
class SRegSExt(SReg):
    def __init__(self, index: int) -> None:
        super().__init__(index)
    def eval(self) -> str:
        return f"sext({super().eval()})"

class VRegAbs(VReg):
    def __init__(self, index: int) -> None:
        super().__init__(index)
    def eval(self) -> str:
        return f"abs({super().eval()})"
class VRegNeg(VReg):
    def __init__(self, index: int) -> None:
        super().__init__(index)
    def eval(self) -> str:
        return f"neg({super().eval()})"
class VRegSExt(VReg):
    def __init__(self, index: int) -> None:
        super().__init__(index)
    def eval(self) -> str:
        return f"sext({super().eval()})"

class AccRegAbs(AccReg):
    def __init__(self, index: int) -> None:
        super().__init__(index)
    def eval(self) -> str:
        return f"abs({super().eval()})"
class AccRegNeg(AccReg):
    def __init__(self, index: int) -> None:
        super().__init__(index)
    def eval(self) -> str:
        return f"neg({super().eval()})"
class AccRegSExt(AccReg):
    def __init__(self, index: int) -> None:
        super().__init__(index)
    def eval(self) -> str:
        return f"sext({super().eval()})"

@overload 
def abs(opr: SReg) -> SRegAbs: ...
@overload
def abs(opr: VReg) -> VRegAbs: ...
@overload
def abs(opr: AccReg) -> AccRegAbs: ...
def abs(opr: SReg | VReg | AccReg) -> SRegAbs | VRegAbs | AccRegAbs:
    if isinstance(opr, SReg):
        return SRegAbs(index=opr.index)
    if isinstance(opr, VReg):
        return VRegAbs(index=opr.index)
    else:
        return AccRegAbs(index=opr.index)

@overload 
def neg(opr: SReg) -> SRegNeg: ...
@overload
def neg(opr: VReg) -> VRegNeg: ...
def neg(opr: SReg | VReg | AccReg) -> SRegNeg | VRegNeg | AccRegNeg:
    if isinstance(opr, SReg):
        return SRegNeg(index=opr.index)
    if isinstance(opr, VReg):
        return VRegNeg(index=opr.index)
    else:
        return AccRegNeg(index=opr.index)

@overload 
def sext(opr: SReg) -> SRegSExt: ...
@overload
def sext(opr: VReg) -> VRegSExt: ...
def sext(opr: SReg | VReg | AccReg) -> SRegSExt | VRegSExt | AccRegSExt:
    if isinstance(opr, SReg):
        return SRegSExt(index=opr.index)
    if isinstance(opr, VReg):
        return VRegSExt(index=opr.index)
    else:
        return AccRegSExt(index=opr.index)

### Immediate value operands

class SImm4(Opr):
    def __init__(self, value: int) -> None:
        super().__init__()
        assert_sint_bits(value=value, bits=4)
        self.value: int = value
    def eval(self) -> str:
        return str(self.value)

def to_simm4(value: SImm4 | int ) -> SImm4:
    if isinstance(value, SImm4):
        return value
    else:
        return SImm4(value=value)

class SImm8(Opr):
    def __init__(self, value:int) -> None:
        super().__init__()
        assert_sint_bits(value=value, bits=8)
        self.value: int = value
    def eval(self) -> str:
        return str(self.value)

def to_simm8(value: SImm8 | int ) -> SImm8:
    if isinstance(value, SImm8):
        return value
    else:
        return SImm8(value=value)

# https://llvm.org/docs/AMDGPU/gfx940_imm16_0533c2.html, wrong LLVM value range -32768 to 65535. Should be -32768 to 32,767
class SImm16(Opr):
    def __init__(self, value:int) -> None:
        super().__init__()
        assert_sint_bits(value=value, bits=16)
        self.value: int = value
    def eval(self) -> str:
        return str(self.value)

def to_simm16(value: SImm16 | int ) -> SImm16:
    if isinstance(value, SImm16):
        return value
    else:
        return SImm16(value=value)

class SImm21(Opr):
    def __init__(self, value:int) -> None:
        super().__init__()
        assert_sint_bits(value=value, bits=21)
        self.value: int = value
    def eval(self) -> str:
        return str(self.value)

class SImm32(Opr):
    def __init__(self, value:int) -> None:
        super().__init__()
        assert_sint_bits(value=value, bits=32)
        self.value: int = value
    def eval(self) -> str:
        return str(self.value)

def to_simm32(value: SImm32 | int) -> SImm32:
    if isinstance(value, SImm32):
        return value
    else:
        return SImm32(value=value)

# https://llvm.org/docs/AMDGPU/gfx940_imm16_169952.html imm16 wrong LLVM naming but The value must be in the range from 0 to 65535.
class UImm16(Opr):
    def __init__(self, value:int) -> None:
        super().__init__()
        assert_uint_bits(value=value, bits=16)
        self.value: int = value
    def eval(self) -> str:
        return str(self.value)
    
def to_uimm16(value: UImm16 | int) -> UImm16:
    if isinstance(value, UImm16):
        return value
    else:
        return UImm16(value=value)

# https://llvm.org/docs/AMDGPUOperandSyntax.html#amdgpu-synid-uimm20
class UImm20(Opr):
    def __init__(self, value:int) -> None:
        super().__init__()
        assert_uint_bits(value=value, bits=20)
        self.value: int = value
    def eval(self) -> str:
        return str(self.value)

def to_uimm20(value: UImm20 | int) -> UImm20:
    if isinstance(value, UImm20):
        return value
    else:
        return UImm20(value=value)

class WaitCnt(Opr):
    def __init__(self, counters: list[Tuple[str, int]]) -> None:
        super().__init__()
        self.counters: list[Tuple[str, int]] = counters
    def eval(self) -> str:
        return " & ".join([f"{type}({value})" for type, value in self.counters])
    def __and__(self, other):
        if not isinstance(other, WaitCnt):
            return NotImplemented
        return WaitCnt(self.counters + other.counters)

def to_opr(op: Opr | Sequence[TGPR] | InlineConstValue | LiteralConstValue) -> Opr:
    if isinstance(op, Opr):
        if isinstance(op, Gpr):
            assert op.index > -1, f"Invalid GPR index {op.index}"
        return op
    if isinstance(op, IConstEnum):
        return to_inline_const(op)
    if isinstance(op, FConst):
        return to_inline_const(op)
    if isinstance(op, IVal):
        return to_inline_const(op)
    if isinstance(op, float):
        return to_literal_const(op)
    if isinstance(op, int):
        if get_origin(op) is Literal: # IConstLit, confusing name here but Python Literals != ISA literals
            return to_inline_const(IConstEnum(value=op))
        return to_literal_const(op)
    if isinstance(op, Sequence):
        assert len(op) > 0
        return RegArray[TGPR](op)

    raise TypeError(f"Unable to match {op} type '{type(op)}'")

def assert_length(operand, length: int):
    """Assert operand is Sequence with length"""
    assert isinstance(operand, Sequence) and len(operand) == length, f"{operand} (length {len(operand) if isinstance(operand, Sequence) else "N/A"}) is not Sequence of length {length}"
    if length >= 2 and ENFORCE_GPR_TUPLE_ALIGNMENT:
        first = operand[0]
        last = operand[-1]
        if isinstance(first, Gpr) and isinstance(last, Gpr):
            assert first.index%2==0, f"{operand} must be 64bit aligned"

def assert_if_length(operand: Sequence | Any, length: int):
    """Assert if operand is Sequence that it has length"""
    if isinstance(operand, Sequence):
        assert len(operand) == length, f"{operand} is not Sequence of length {length}"
        if length >= 2 and ENFORCE_GPR_TUPLE_ALIGNMENT:
            first = operand[0]
            last = operand[-1]
            if isinstance(first, Gpr) and isinstance(last, Gpr):
                assert first.index%2==0, f"{operand} must be 64bit aligned"

def check_length(operand, length: int) -> bool:
    return isinstance(operand, Sequence) and len(operand) == length 

def check_one_arg_not_none(*args):
    """Returns True if exactly one argument is not None."""
    return sum(arg is not None for arg in args) == 1

class SRegFile(RegFile[SReg]):
    def __init__(self, num_regs: int):
        super().__init__(num_regs=num_regs, reg_type=SReg)
def sregs(num_regs: int) -> SRegFile:
    return SRegFile(num_regs=num_regs)

class TtmpRegFile(RegFile[TtmpReg]):
    def __init__(self, num_regs: int):
        super().__init__(num_regs=num_regs, reg_type=TtmpReg)
def ttmpregs(num_regs: int) -> TtmpRegFile:
    return TtmpRegFile(num_regs=num_regs)

class VRegFile(RegFile[VReg]):
    def __init__(self, num_regs: int):
        super().__init__(num_regs=num_regs, reg_type=VReg)
def vregs(num_regs: int) -> VRegFile:
    return VRegFile(num_regs=num_regs)

class AccRegFile(RegFile[AccReg]):
    def __init__(self, num_regs: int):
        super().__init__(num_regs=num_regs, reg_type=AccReg)
def accregs(num_regs: int) -> AccRegFile:
    return AccRegFile(num_regs=num_regs)
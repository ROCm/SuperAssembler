# Copyright Advanced Micro Devices, Inc.
# SPDX-License-Identifier: MIT

from abc import abstractmethod
from typing import Final, Literal, Self
from enum import Enum

def sint_min(bits: int) -> int:
    return -2**(bits-1)
def sint_max(bits: int) -> int:
    return 2**(bits-1) - 1
def uint_max(bits: int) -> int:
    return 2**bits

def assert_sint_bits(value:int, bits: int):
    assert sint_min(bits) <= value <= sint_max(bits), f"Value {value} out of {bits}-bit range [{sint_min(bits)}..{sint_max(bits)}]"
def assert_uint_bits(value:int, bits: int):
    assert 0 <= value <= uint_max(bits), f"Value {value} out of {bits}-bit range [0..{uint_max(bits)}]"

class Mod:
    """
    Instruction modifier
    """
    def __init__(self, name: str) -> None:
        self.name: str = name
    def __str__(self) -> str:
        return self.eval()
    def __repr__(self) -> str:
        return self.eval()
    def eval(self) -> str:
        return self.name

class Opr:
    """Instruction Operand"""
    def __init__(self) -> None:
        pass
    def __str__(self) -> str:
        return self.eval()
    def __repr__(self) -> str:
        return self.eval()
    def _detach(self) -> Self:
        return self
    @abstractmethod
    def eval(self) -> str:
        raise NotImplementedError(f"Subclass {type(self)} of Opr does not implement eval() correctly")

class Label(Opr):
    def __init__(self, name: str | int) -> None:
        super().__init__()
        if isinstance(name, int):
            assert_sint_bits(name, 16)
        self.name: str | int = name
    def eval(self) -> str:
        return str(self.name)
    
def to_label(value: Label | str | int) -> Label:
    if isinstance(value, Label):
        return value
    else:
        return Label(value)

# https://llvm.org/docs/AMDGPUOperandSyntax.html#null
# This is a special operand that may be used as a source or a destination.
# When used as a destination, the result of the operation is discarded.
# When used as a source, it supplies zero value.
class Null(Opr):
    def __init__(self) -> None:
       super().__init__()
    def eval(self) -> str:
        return "null"

NULL: Final[Null] = Null()

# https://llvm.org/docs/AMDGPUOperandSyntax.html#off
# A special entity which indicates that the value of this operand is not used.
class Off(Opr): # TODO: document which instruction operands allow this
    def __init__(self) -> None:
       super().__init__()
    def eval(self) -> str:
        return "off"

OFF: Final[Off] = Off()

# https://llvm.org/docs/AMDGPUOperandSyntax.html#inline-constant
class IConstEnum(int, Enum):
    IN16 = -16
    IN15 = -15
    IN14 = -14
    IN13 = -13
    IN12 = -12
    IN11 = -11
    IN10 = -10
    IN9  = -9
    IN8  = -8
    IN7  = -7
    IN6  = -6
    IN5  = -5
    IN4  = -4
    IN3  = -3
    IN2  = -2
    IN1  = -1
    I0  = 0
    I1  = 1
    I2  = 2
    I3  = 3
    I4  = 4
    I5  = 5
    I6  = 6
    I7  = 7
    I8  = 8
    I9  = 9
    I10 = 10
    I11 = 11
    I12 = 12
    I13 = 13
    I14 = 14
    I15 = 15
    I16 = 16
    I17 = 17
    I18 = 18
    I19 = 19
    I20 = 20
    I21 = 21
    I22 = 22
    I23 = 23
    I24 = 24
    I25 = 25
    I26 = 26
    I27 = 27
    I28 = 28
    I29 = 29
    I30 = 30
    I31 = 31
    I32 = 32
    I33 = 33
    I34 = 34
    I35 = 35
    I36 = 36
    I37 = 37
    I38 = 38
    I39 = 39
    I40 = 40
    I41 = 41
    I42 = 42
    I43 = 43
    I44 = 44
    I45 = 45
    I46 = 46
    I47 = 47
    I48 = 48
    I49 = 49
    I50 = 50
    I51 = 51
    I52 = 52
    I53 = 53
    I54 = 54
    I55 = 55
    I56 = 56
    I57 = 57
    I58 = 58
    I59 = 59
    I60 = 60
    I61 = 61
    I62 = 62
    I63 = 63
    I64 = 64

# https://llvm.org/docs/AMDGPUOperandSyntax.html#amdgpu-synid-iconst
type IConstLit = (
    Literal[-16] | Literal[-15] | Literal[-14] | Literal[-13] | Literal[-12] |
    Literal[-11] | Literal[-10] | Literal[-9]  | Literal[-8]  | Literal[-7]  |
    Literal[-6]  | Literal[-5]  | Literal[-4]  | Literal[-3]  | Literal[-2]  |
    Literal[-1]  | Literal[0]   | Literal[1]   | Literal[2]   | Literal[3]   |
    Literal[4]   | Literal[5]   | Literal[6]   | Literal[7]   | Literal[8]   |
    Literal[9]   | Literal[10]  | Literal[11]  | Literal[12]  | Literal[13]  |
    Literal[14]  | Literal[15]  | Literal[16]  | Literal[17]  | Literal[18]  |
    Literal[19]  | Literal[20]  | Literal[21]  | Literal[22]  | Literal[23]  |
    Literal[24]  | Literal[25]  | Literal[26]  | Literal[27]  | Literal[28]  |
    Literal[29]  | Literal[30]  | Literal[31]  | Literal[32]  | Literal[33]  |
    Literal[34]  | Literal[35]  | Literal[36]  | Literal[37]  | Literal[38]  |
    Literal[39]  | Literal[40]  | Literal[41]  | Literal[42]  | Literal[43]  |
    Literal[44]  | Literal[45]  | Literal[46]  | Literal[47]  | Literal[48]  |
    Literal[49]  | Literal[50]  | Literal[51]  | Literal[52]  | Literal[53]  |
    Literal[54]  | Literal[55]  | Literal[56]  | Literal[57]  | Literal[58]  |
    Literal[59]  | Literal[60]  | Literal[61]  | Literal[62]  | Literal[63]  |
    Literal[64]
)

#https://llvm.org/docs/AMDGPUOperandSyntax.html#fconst
#https://llvm.org/docs/AMDGPUOperandSyntax.html#amdgpu-synid-fconst
class FConst(float, Enum):
    HALF = 0.5      # 0x3f000000
    HALF_NEG = -0.5 # 0xbf000000
    ONE = 1.0       # 0x3f800000
    ONE_NEG = -1.0  # 0xbf800000
    TWO = 2.0       # 0x40000000
    TWO_NEG = -2.0  # 0xc0000000
    FOUR = 4.0      # 0x40800000
    FOUR_NEG = -4.0 # 0xc0800000
    ONE_DIV_2PI_16 = 0.1592
    ONE_DIV_2PI_32 = 0.15915494
    ONE_DIV_2PI_64 = 0.15915494309189532 # 1.0/(2.0*math.pi) # 0x3e22f983
    ONE_DIV_2PI = ONE_DIV_2PI_64

#https://llvm.org/docs/AMDGPUOperandSyntax.html#ival
class IVal(str, Enum):
    SHARED_BASE = 'shared_base'
    SHARED_LIMIT = 'shared_limit'
    PRIVATE_BASE = 'private_base'
    PRIVATE_LIMIT = 'privatge_limit'
    POPS_EXITING_WAVE_ID = 'pops_exiting_wave_id'

type InlineConstValue = IConstLit | IConstEnum | FConst | IVal
class InlineConst(Opr):
    def __init__(self, value: InlineConstValue) -> None:
        super().__init__()
        self.value: InlineConstValue = value
    def eval(self) -> str:
        return str(self.value.value) if isinstance(self.value, Enum) else str(self.value)

def to_fconst(value: FConst | float) -> FConst:
    if isinstance(value, FConst):
        return value
    else:
        return FConst(value=value)
    
def to_iconst(value: IConstLit | IConstEnum | int) -> IConstEnum:
    if isinstance(value, IConstEnum):
        return value
    else:
        return IConstEnum(value=value)

def to_inline_const(value: InlineConst | InlineConstValue) -> InlineConst:
    if isinstance(value, InlineConst):
        return value
    else:
        return InlineConst(value=value)

type LiteralConstValue = int | float
class LiteralConst(Opr): # 32 or 64 bit const in instruction stream immediately following a 32bit intstruction
    def __init__(self, value: LiteralConstValue) -> None:
        super().__init__()
        self.value: LiteralConstValue  = value
    def eval(self) -> str:
        if isinstance(self.value, int):
            return hex(self.value)
        return str(self.value)
    
def to_literal_const(value: LiteralConst | LiteralConstValue) -> LiteralConst:
    if isinstance(value, LiteralConst):
        return value
    else:
        return LiteralConst(value=value)
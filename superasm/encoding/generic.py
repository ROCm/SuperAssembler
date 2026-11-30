# Copyright Advanced Micro Devices, Inc.
# SPDX-License-Identifier: MIT

from types import FunctionType
from typing import Callable, ClassVar, Tuple, Type, TypeAliasType

from ..function import Function
from ..operands import Opr

# take instruction, return encoding selector and optionally modified instruction name (llvm syntax)
# def VOPX(instruction: string) -> Tuple[FunctionType | None, str]
type InstrToEncFunc = Callable[[str], Tuple[FunctionType | None, str]]
type EncodingLUT = dict[str, InstrToEncFunc]
type ExportTypes = dict[str, Type | FunctionType | TypeAliasType]
type ExportRegisters = list[Opr]

class Context:
    instance: ClassVar[Function]
    @staticmethod
    def set(context: Function):
        Context.instance=context
    @staticmethod
    def get() -> Function:
        return Context.instance

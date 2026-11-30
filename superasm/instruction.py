# Copyright Advanced Micro Devices, Inc.
# SPDX-License-Identifier: MIT

from .operands import Opr, Mod, Label
from .regs import Gpr
from .debuginfo import DbgInfo

class Instruction:
    def __init__(self, mnemonic: str, dbg_info: DbgInfo | None = None, *args: Opr | Mod | None) -> None:
        self.mnemonic: str = mnemonic
        self.operands: list[Opr] = list()
        self.modifiers: list[Mod] = list()
        self.text: str | None = None
        """Text / comments following operands and modifiers"""
        self.dbg_info: DbgInfo | None = dbg_info
        for arg in args:
            self.add(arg)

    def add(self, opr_mod: Opr | Mod | None) -> None:
        if isinstance(opr_mod, Opr):
            if isinstance(opr_mod, Gpr):
                assert opr_mod.index > -1, f"Invalid GPR index {opr_mod.index}" # NOTE: we verify here that while adding / creating the instruction, the index is valid (from allocator for example)
            self.operands.append(opr_mod._detach()) # Then detach/copy the operand so they can't be modified by any outside references anymore
        elif isinstance(opr_mod, Mod):
            self.modifiers.append(opr_mod) # no need to detach
        elif opr_mod is not None:
            raise TypeError(f"Unexpected operand type {type(opr_mod).__name__} for value {opr_mod!r}. Wrap with to_opr() before passing to add().")

    def comment(self, text: str) -> None:
        self.text = f"// {text}"

    def eval(self) -> str:
        inst: str = self.mnemonic
        if len(self.operands) > 0:
            inst += ' ' + ', '.join([opr.eval() for opr in self.operands])
        if len(self.modifiers) > 0:
            inst += ' ' + ' '.join([mod.eval() for mod in self.modifiers])
        if self.text:
            inst += self.text
        return inst
    
    def __str__(self) -> str:
        return self.eval()
    
    def __repr__(self) -> str:
        return self.eval()
    
class LabelInst(Instruction):
    """Label is a special case of 'instruction', simpler eval() is enough here"""
    def __init__(self, name: str, dbg_info: DbgInfo | None = None) -> None:
        self.label: Label = Label(name)
        super().__init__("label", dbg_info, self.label)

    def eval(self) -> str:
        if self.text:
            return f"{self.label.name}:{self.text}"
        else:
            return f"{self.label.name}:"
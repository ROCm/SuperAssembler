# Copyright Advanced Micro Devices, Inc.
# SPDX-License-Identifier: MIT

from __future__ import annotations

from .operands import Mod, Opr, Label
from .amdhsa import AddressSpaceV3, KernelMetadataMapV3, CodeObjectV3, SGprWorkGroupID, VGprWorkItemID, ValueKindV3
from .kerneldesc import kernelv3, cov3, add_arg
from .regs import SReg, to_opr, assert_length, assert_if_length
from .instruction import Instruction, LabelInst
from .debuginfo import get_dbginfo, DbgOptions, requires_dbg_info, emit_dbg_line
from .analysis.gfx9_func_finalize import _gfx9_finalize_func

from typing import Sequence, Callable, Any

def _print_inst_to_stdout(inst: Instruction, inst_index: int, dbg_options: DbgOptions):
    if DbgOptions.PrintEmittedInstToStdOutWithLineNumber in dbg_options:
        if inst.dbg_info != None:
            print(f"[{inst_index}|{inst.dbg_info.line}]\t{inst.eval()}")
        else:
            print(f"[{inst_index}]\t{inst.eval()}")
    elif DbgOptions.PrintEmittedInstToStdOut in dbg_options:
        print(inst.eval())

type FinalizeFunc = Callable[[list[Instruction], KernelMetadataMapV3, CodeObjectV3], Any]

class Function:
    def __init__(self,
                 name: str,
                 enable_tid: VGprWorkItemID = VGprWorkItemID.X,
                 enable_bid: SGprWorkGroupID = SGprWorkGroupID.X,
                 workgroup_size: int = 64,
                 lds_size: int = 0,
                 dbg_options: DbgOptions = DbgOptions.Non,
                 on_finalize: FinalizeFunc = _gfx9_finalize_func,
                 ) -> None:
        self.dbg_options: DbgOptions = dbg_options
        self.instructions: list[Instruction] = list()
        self.metadata: KernelMetadataMapV3 = kernelv3(kernel_name=name, workgroup_size=workgroup_size, lds_size=lds_size) # or CodeObjectMetadataV4
        # TODO FW: upgrade to CodeObjectMetadataV4 or CodeObjectMetadataV5 to include 'target' so we can do per-arch register init & validation
        self.codeobject: CodeObjectV3 = cov3(sgpr_count=0, vgpr_count=0, accvgpr_count=0, ttmp_count=0, lds_size=lds_size, enable_tid=enable_tid, enable_bid=enable_bid)
        self.on_finalize: FinalizeFunc = on_finalize

    def get_name(self) -> str:
        return self.metadata['name']

    def set_workgroup_size(self, threads: int):
        self.metadata['max_flat_workgroup_size'] = threads

    def get_workgroup_size(self) -> int:
        return self.metadata['max_flat_workgroup_size']

    def enable_tid(self, tid: VGprWorkItemID):
        """Enable work-item (thread) ID in vgpr(0)"""
        self.codeobject['amdhsa_kernel']['amdhsa_system_vgpr_workitem_id'] = tid

    def enable_bid(self, bid: SGprWorkGroupID):
        """Enable work-group (block) ID in sgprs(2,3,4)"""
        self.codeobject['amdhsa_kernel']['amdhsa_system_sgpr_workgroup_id_x'] = 1 if bid & SGprWorkGroupID.X else 0
        self.codeobject['amdhsa_kernel']['amdhsa_system_sgpr_workgroup_id_y'] = 1 if bid & SGprWorkGroupID.Y else 0
        self.codeobject['amdhsa_kernel']['amdhsa_system_sgpr_workgroup_id_z'] = 1 if bid & SGprWorkGroupID.Z else 0

    def set_lds_size(self, size_in_bytes: int):
        self.metadata['group_segment_fixed_size'] = size_in_bytes
        self.codeobject['amdhsa_kernel']['amdhsa_group_segment_fixed_size'] = size_in_bytes

    def get_lds_size(self) -> int:
        return self.codeobject['amdhsa_kernel'].get('amdhsa_group_segment_fixed_size', 0)

    def add_arg(self, name: str, kind: ValueKindV3, size: int, address_space: AddressSpaceV3 | None = None, padBytes: int = 0, is_const: bool | None = None) -> int:
        offset: int = add_arg(kernel=self.metadata, name=name, kind=kind, size=size, address_space=address_space, is_const=is_const)
        if padBytes > 0:
            add_arg(kernel=self.metadata, name=f"_{name}_pad", kind= ValueKindV3.ByValue, size=padBytes)
        return offset
    
    def arg_int32(self, name: str, padBytes: int = 0) -> int:
        return self.add_arg(name=name, kind=ValueKindV3.ByValue, size=4, padBytes=padBytes)
    def arg_int64(self, name: str, padBytes: int = 0) -> int:
        return self.add_arg(name=name, kind=ValueKindV3.ByValue, size=8, padBytes=padBytes)
    def arg_srsrc(self, name: str, padBytes: int = 0) -> int:
        return self.add_arg(name=name, kind=ValueKindV3.ByValue, size=16, padBytes=padBytes)
    def arg_ptr64(self, name: str, padBytes: int = 0, is_const: bool = False) -> int:
        return self.add_arg(name=name, kind=ValueKindV3.GlobalBuffer, size=8, address_space=AddressSpaceV3.Global, is_const=is_const, padBytes=padBytes)
    def arg_ptr64_const(self, name: str, padBytes: int = 0) -> int:
        return self.arg_ptr64(name=name, padBytes=padBytes, is_const=True)
    
    def ld_int32(self, name: str, sdst: SReg, kargptr: Sequence[SReg], padBytes: int = 0):
        assert_if_length(kargptr, 2)
        self.add_inst("s_load_dword", sdst, to_opr(kargptr), to_opr(self.arg_int32(name)))
        if padBytes > 0:
            self.add_arg(f"_{name}_pad", ValueKindV3.ByValue, padBytes)
    def ld_int64(self, name: str, sdst: Sequence[SReg], kargptr: Sequence[SReg], padBytes: int = 0):
        assert_if_length(kargptr, 2)
        assert_length(sdst, 2)
        self.add_inst("s_load_dwordx2", to_opr(sdst), to_opr(kargptr), to_opr(self.arg_int64(name)))
        if padBytes > 0:
            self.add_arg(f"_{name}_pad", ValueKindV3.ByValue, padBytes)
    def ld_srsrc(self, name: str, sdst: Sequence[SReg], kargptr: Sequence[SReg], padBytes: int = 0):
        assert_if_length(kargptr, 2)
        assert_length(sdst, 4)
        self.add_inst("s_load_dwordx4", to_opr(sdst), to_opr(kargptr), to_opr(self.arg_srsrc(name)))
        if padBytes > 0:
            self.add_arg(f"_{name}_pad", ValueKindV3.ByValue, padBytes)
    def ld_ptr64(self, name: str, sdst: Sequence[SReg], kargptr: Sequence[SReg], padBytes: int = 0, is_const: bool = False):
        assert_if_length(kargptr, 2)
        assert_length(sdst, 2)
        self.add_inst("s_load_dwordx2", to_opr(sdst), to_opr(kargptr), to_opr(self.arg_ptr64(name, is_const=is_const)))
        if padBytes > 0:
            self.add_arg(f"_{name}_pad", ValueKindV3.ByValue, padBytes)
    def ld_ptr64_const(self, name: str, sdst: Sequence[SReg], kargptr: Sequence[SReg], padBytes: int = 0):
        assert_if_length(kargptr, 2)
        assert_length(sdst, 2)
        self.add_inst("s_load_dwordx2", to_opr(sdst), to_opr(kargptr), to_opr(self.arg_ptr64_const(name)))
        if padBytes > 0:
            self.add_arg(f"_{name}_pad", ValueKindV3.ByValue, padBytes)
    
    def add_inst(self, mnemonic: str, *args: Opr | Mod | None) -> Instruction:
        inst: Instruction = Instruction(mnemonic, get_dbginfo() if requires_dbg_info(self.dbg_options) else None, *args)
        _print_inst_to_stdout(inst, len(self.instructions), self.dbg_options)
        self.instructions.append(inst)
        return inst
    
    def label(self, name: str) -> Label:
        inst: LabelInst = LabelInst(name, get_dbginfo() if requires_dbg_info(self.dbg_options) else None)
        if inst.dbg_info and emit_dbg_line(self.dbg_options):
            inst.comment(f"{inst.dbg_info.file}:{inst.dbg_info.line}")
        _print_inst_to_stdout(inst, len(self.instructions), self.dbg_options)
        self.instructions.append(inst)
        return inst.label
        
    def finalize(self):
        self.on_finalize(self.instructions, self.metadata, self.codeobject)
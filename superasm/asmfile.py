# Copyright Advanced Micro Devices, Inc.
# SPDX-License-Identifier: MIT

from io import TextIOBase
import os
import yaml
from typing import Any, Dict, Sequence
from enum import Enum

from . import YamlQuotedStr

from .function import Function
from .amdhsa import CodeObjectMetadataV3, CodeObjectMetadataV4, CodeObjectV3
from .kerneldesc import metav3
from .debuginfo import DbgInfo, emit_dbg_line, emit_dbg_stack, SUPERASM_MODULE_EXCLUSION
from .dwarf import DW_AT, DW_CHILDREN, DW_FORM, DW_LANG, DW_TAG

# Extends SUPERASM_MODULE_EXCLUSION with superasm.kernel so that write_debug_sections
# resolves the CU source to the user's file, not to kernel.py (which adds
# the label/s_endpgm wrapper).  Cannot widen SUPERASM_MODULE_EXCLUSION itself
# because that would also skip superasm.kernel frames in the per-instruction
# stack trace used by .file/.loc directives.
_INTERNAL_MODULE_PREFIXES: tuple[str, ...] = SUPERASM_MODULE_EXCLUSION + ("superasm.kernel",)

class AsmFile:
    def __init__(self, file: TextIOBase) -> None:
        self.file: TextIOBase = file
        self.fileids: dict[str, int] = dict()
        self.stack: str | None = None

    def write_line(self, indent: str, text: str):
        self.file.write(indent)
        self.file.write(text)
        self.file.write('\n')

    def write_dbgstack(self, indent: str, dbg: DbgInfo):
        if self.stack != dbg.stack:
            self.write_line(indent=indent, text=f"// {dbg.stack}:")
            self.stack = dbg.stack

    def write_dbginfo(self, indent: str, dbg: DbgInfo):
        fileid: int | None = self.fileids.get(dbg.file)
        if fileid == None:
            fileid = len(self.fileids)
            self.fileids[dbg.file] = fileid
            src_dir:str = os.path.dirname(os.path.realpath(dbg.file))
            src_file: str = os.path.basename(dbg.file)
            self.write_line(indent=indent, text=f".file\t{fileid} \"{src_dir}\" \"{src_file}\"")

        self.write_line(indent=indent, text=f".loc\t{fileid} {dbg.line} {dbg.col}")

    def write_enter_textsection(self, indent: str, dbg_info: bool):
        self.write_line(indent=indent, text=".text")
        if dbg_info:
            self.write_line(indent=indent, text=".Lbegin:")

    def write_exit_textsection(self, indent: str, dbg_info: bool):
        if dbg_info:
            self.write_line(indent=indent, text=".Lend:")

    def write_debug_sections(self, indent: str, functions: Sequence[Function]):
        first_user_dbg: DbgInfo | None = next(
            (inst.dbg_info for func in functions for inst in func.instructions
             if inst.dbg_info is not None
             and not inst.dbg_info.stack.startswith(_INTERNAL_MODULE_PREFIXES)),
            None,
        )
        src_name: str = os.path.basename(first_user_dbg.file) if first_user_dbg else "unknown"
        src_dir: str = os.path.dirname(os.path.realpath(first_user_dbg.file)) if first_user_dbg else "."
        has_subprograms: bool = len(functions) > 0

        # .debug_abbrev
        self.write_line(indent=indent, text=".section .debug_abbrev,\"\",@progbits")
        # Abbrev 1: DW_TAG_compile_unit
        children: DW_CHILDREN = DW_CHILDREN.yes if has_subprograms else DW_CHILDREN.no
        self.write_line(indent=indent, text=".byte  1")
        self.write_line(indent=indent, text=f".byte  {DW_TAG.compile_unit}")
        self.write_line(indent=indent, text=f".byte  {children}")
        self.write_line(indent=indent, text=f".byte  {DW_AT.stmt_list}")
        self.write_line(indent=indent, text=f".byte  {DW_FORM.sec_offset}")
        self.write_line(indent=indent, text=f".byte  {DW_AT.low_pc}")
        self.write_line(indent=indent, text=f".byte  {DW_FORM.addrx}")
        self.write_line(indent=indent, text=f".byte  {DW_AT.high_pc}")
        self.write_line(indent=indent, text=f".byte  {DW_FORM.data4}")
        self.write_line(indent=indent, text=f".byte  {DW_AT.addr_base}")
        self.write_line(indent=indent, text=f".byte  {DW_FORM.sec_offset}")
        self.write_line(indent=indent, text=f".byte  {DW_AT.name}")
        self.write_line(indent=indent, text=f".byte  {DW_FORM.string}")
        self.write_line(indent=indent, text=f".byte  {DW_AT.comp_dir}")
        self.write_line(indent=indent, text=f".byte  {DW_FORM.string}")
        self.write_line(indent=indent, text=f".byte  {DW_AT.producer}")
        self.write_line(indent=indent, text=f".byte  {DW_FORM.string}")
        self.write_line(indent=indent, text=f".byte  {DW_AT.language}")
        self.write_line(indent=indent, text=f".byte  {DW_FORM.data1}")
        self.write_line(indent=indent, text=".byte  0")
        self.write_line(indent=indent, text=".byte  0")
        if has_subprograms:
            # Abbrev 2: DW_TAG_subprogram
            self.write_line(indent=indent, text=".byte  2")
            self.write_line(indent=indent, text=f".byte  {DW_TAG.subprogram}")
            self.write_line(indent=indent, text=f".byte  {DW_CHILDREN.no}")
            self.write_line(indent=indent, text=f".byte  {DW_AT.name}")
            self.write_line(indent=indent, text=f".byte  {DW_FORM.string}")
            self.write_line(indent=indent, text=f".byte  {DW_AT.low_pc}")
            self.write_line(indent=indent, text=f".byte  {DW_FORM.addr}")
            self.write_line(indent=indent, text=f".byte  {DW_AT.high_pc}")
            self.write_line(indent=indent, text=f".byte  {DW_FORM.data4}")
            self.write_line(indent=indent, text=".byte  0")
            self.write_line(indent=indent, text=".byte  0")
        self.write_line(indent=indent, text=".byte  0")

        # .debug_info
        self.write_line(indent=indent, text=".section .debug_info,\"\",@progbits")
        self.write_line(indent=indent, text=".long  .Ldebug_info_end-.Ldebug_info_start")
        self.write_line(indent=indent, text=".Ldebug_info_start:")
        self.write_line(indent=indent, text="  .short 5")
        self.write_line(indent=indent, text="  .byte  1")
        self.write_line(indent=indent, text="  .byte  8")
        self.write_line(indent=indent, text="  .long  .debug_abbrev")
        # CU DIE (abbrev 1)
        self.write_line(indent=indent, text="  .byte  1")
        self.write_line(indent=indent, text="  .long  .Lline_table_start")
        self.write_line(indent=indent, text="  .byte  0")
        self.write_line(indent=indent, text="  .long  .Lend-.Lbegin")
        self.write_line(indent=indent, text="  .long  .Laddr_table_base")
        self.write_line(indent=indent, text=f"  .asciz \"{src_name}\"")
        self.write_line(indent=indent, text=f"  .asciz \"{src_dir}\"")
        self.write_line(indent=indent, text="  .asciz \"ROCmSuperAssembler\"")
        self.write_line(indent=indent, text=f"  .byte  {DW_LANG.Python}")
        # Subprogram DIEs (abbrev 2)
        for func in functions:
            func_name: str = func.get_name()
            self.write_line(indent=indent, text="  .byte  2")
            self.write_line(indent=indent, text=f"  .asciz \"{func_name}\"")
            self.write_line(indent=indent, text=f"  .quad {func_name}")
            self.write_line(indent=indent, text=f"  .long .Lfunc_end_{func_name} - {func_name}")
        if has_subprograms:
            self.write_line(indent=indent, text="  .byte  0") # end of CU children
        self.write_line(indent=indent, text=".Ldebug_info_end:")

        # .debug_addr
        self.write_line(indent=indent, text=".section .debug_addr,\"\",@progbits")
        self.write_line(indent=indent, text=".long  .Ldebug_addr_end-.Ldebug_addr_start")
        self.write_line(indent=indent, text=".Ldebug_addr_start:")
        self.write_line(indent=indent, text="  .short  5") # DWARF version number
        self.write_line(indent=indent, text="  .byte  8") # Address size
        self.write_line(indent=indent, text="  .byte  0") # Segment selector size
        self.write_line(indent=indent, text=".Laddr_table_base:")
        self.write_line(indent=indent, text="  .quad .Lbegin")
        self.write_line(indent=indent, text=".Ldebug_addr_end:")

        # .debug_line
        self.write_line(indent=indent, text=".section .debug_line,\"\",@progbits")
        self.write_line(indent=indent, text=".Lline_table_start:")

    def write_function_header(self, indent: str, func_name: str):
        self.write_line(indent=indent, text=f".globl {func_name}")
        self.write_line(indent=indent, text=".p2align 8")
        self.write_line(indent=indent, text=f".type {func_name},@function")

    def write_code_object_v3(self, indent: str, co: CodeObjectV3, kernel_name: str):
        self.write_line(indent=indent, text=".rodata")
        self.write_line(indent=indent, text=".p2align 6")
        
        for co_k, co_v in co.items():
            if isinstance(co_v, dict):# amdhsa_kernel
                self.write_line(indent=indent, text=f".{co_k} {kernel_name}")
                for k, v in co_v.items():
                    if isinstance(v, Enum):
                        self.write_line(indent=indent, text=f"  .{k} {v.value}")
                    else:
                        self.write_line(indent=indent, text=f"  .{k} {v}")
                self.write_line(indent=indent, text=f".end_{co_k}")
            else:
                self.write_line(indent=indent, text=f".{co_k} {co_v}")
    
    def write_yaml(self, converted: dict):
        yaml.safe_dump(data=converted, stream=self.file, sort_keys=False, default_flow_style=False)

    def write_metadata_v3(self, indent: str, metadata: CodeObjectMetadataV3):
        self.write_line(indent=indent, text=".rodata")
        self.write_line(indent=indent, text=".p2align 6")
        self.write_line(indent=indent, text=".amdgpu_metadata")

        major, minor = metadata["version"]
        assert major == 1 and minor == 0

        converted: dict =  {
            'amdhsa.version': metadata["version"],
            'amdhsa.kernels': prefix_keys(metadata["kernels"])
        }

        self.write_yaml(converted=converted)
        self.write_line(indent=indent, text=".end_amdgpu_metadata")

    def write_metadata_v4(self, indent: str, metadata: CodeObjectMetadataV4):
        self.write_line(indent=indent, text=".rodata")
        self.write_line(indent=indent, text=".p2align 6")
        self.write_line(indent=indent, text=".amdgpu_metadata")

        major, minor = metadata["version"]
        assert major == 1 and minor == 1

        # TODO more validation

        converted: dict = {
            'amdhsa.version': metadata["version"],
            'amdhsa.kernels': prefix_keys(metadata["kernels"]),
            'amdhsa.target': metadata["target"]
        }

        self.write_yaml(converted=converted)
        self.write_line(indent=indent, text=".end_amdgpu_metadata")

    def write_kernel(self, functions: Sequence[Function], text_indent: str = "", inst_indent: str = "  "):
        write_dbg_info: bool = any([emit_dbg_line(f.dbg_options) for f in functions])
        self.write_enter_textsection(indent=text_indent, dbg_info=write_dbg_info)
        for func in functions:
            func_name: str = func.get_name()
            self.write_function_header(indent=text_indent, func_name=func_name)
            for inst in func.instructions:
                if inst.dbg_info:
                    if emit_dbg_stack(func.dbg_options):
                        self.write_dbgstack(indent=text_indent, dbg=inst.dbg_info)
                    if emit_dbg_line(func.dbg_options):
                        self.write_dbginfo(indent=text_indent, dbg=inst.dbg_info)
                self.write_line(indent=inst_indent, text=inst.eval())
            if write_dbg_info:
                self.write_line(indent=text_indent, text=f".Lfunc_end_{func_name}:")
                self.write_line(indent=text_indent, text=f".size {func_name}, .Lfunc_end_{func_name} - {func_name}")
        self.write_exit_textsection(indent=text_indent, dbg_info=write_dbg_info)

        metas: CodeObjectMetadataV3 = metav3()
        for func in functions:
            self.write_code_object_v3(indent=text_indent, co=func.codeobject, kernel_name=func.get_name())
            metas['kernels'].append(func.metadata)
        self.write_metadata_v3(indent=text_indent, metadata=metas)

        if write_dbg_info:
            self.write_debug_sections(indent=text_indent, functions=functions)

def prefix_keys(data: Any, prefix: str = '.') -> Any:
    if isinstance(data, dict):
        result: Dict[str, Any] = {}
        for key, value in data.items():
            # NOTE FW: we need to make sure that names such as 'on', 'off', 'n', 'y' don't get converted to boolean by the yaml dumper
            result[f'.{key}'] = prefix_keys(data=YamlQuotedStr(value) if key == 'name' else value, prefix=prefix)
        return result    
    elif isinstance(data, list):
        return [prefix_keys(data=item, prefix=prefix) for item in data]
    else: # identity values
        return data
    

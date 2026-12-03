# Copyright Advanced Micro Devices, Inc.
# SPDX-License-Identifier: MIT

"""Tests for DWARF debug section generation in AsmFile.write_debug_sections.

Expected byte sequences and attribute values validated against
llvm-dwarfdump --debug-info / --debug-line on ELF objects assembled with:
  clang -x assembler -target amdgcn-amd-amdhsa -mcpu=gfx942 -g -c
"""

from io import StringIO
from typing import Sequence

import pytest

from superasm.asmfile import AsmFile
from superasm.debuginfo import DbgInfo, DbgOptions
from superasm.function import Function
from superasm.instruction import Instruction

from superasm.dwarf import DW_AT, DW_CHILDREN, DW_FORM, DW_LANG, DW_TAG


def _make_dbginfo(file: str, line: int = 1, col: int = 0, func: str = "test_kernel",
                  module: str = "__main__") -> DbgInfo:
    return DbgInfo(file=file, func=func, line=line, col=col,
                   stack=f"{module}.{func}")


def _make_function(name: str,
                   instructions_with_dbg: Sequence[tuple[str, DbgInfo]] | None = None) -> Function:
    func: Function = Function(name=name, dbg_options=DbgOptions.EmitDwarfDebugLineInfo)
    if instructions_with_dbg:
        for mnemonic, dbg in instructions_with_dbg:
            inst: Instruction = Instruction(mnemonic)
            inst.dbg_info = dbg
            func.instructions.append(inst)
    return func


def _emit_debug_sections(functions: Sequence[Function]) -> str:
    buf: StringIO = StringIO()
    asm: AsmFile = AsmFile(file=buf)
    asm.write_debug_sections(indent="", functions=functions)
    return buf.getvalue()


def _extract_abbrev_bytes(output: str) -> list[int]:
    """Extract raw .byte values from the .debug_abbrev section."""
    lines: list[str] = output.splitlines()
    in_abbrev: bool = False
    bytes_list: list[int] = []
    for line in lines:
        if '.section .debug_abbrev' in line:
            in_abbrev = True
            continue
        if in_abbrev and '.section ' in line:
            break
        if in_abbrev and '.byte' in line:
            val: int = int(line.split('.byte')[1].strip().split()[0])
            bytes_list.append(val)
    return bytes_list


class TestDebugAbbrevEncoding:
    """Verify .debug_abbrev byte encoding matches DWARF5 spec.
    Golden data validated with: llvm-dwarfdump --debug-info on assembled ELF.
    """

    # Expected abbrev 1 (DW_TAG_compile_unit) byte sequence, validated via llvm-dwarfdump
    ABBREV1_CU_WITH_CHILDREN: list[int] = [
        1,                            # abbrev number
        DW_TAG.compile_unit,          # tag
        DW_CHILDREN.yes,              # has children
        DW_AT.stmt_list, DW_FORM.sec_offset,
        DW_AT.low_pc, DW_FORM.addrx,
        DW_AT.high_pc, DW_FORM.data4,
        DW_AT.addr_base, DW_FORM.sec_offset,
        DW_AT.name, DW_FORM.string,   # type: ignore[reportAssignmentType]
        DW_AT.comp_dir, DW_FORM.string,
        DW_AT.producer, DW_FORM.string,
        DW_AT.language, DW_FORM.data1,
        0, 0,                         # end attr/form pairs
    ]

    ABBREV2_SUBPROGRAM: list[int] = [
        2,                            # abbrev number
        DW_TAG.subprogram,            # tag
        DW_CHILDREN.no,               # no children
        DW_AT.name, DW_FORM.string,   # type: ignore[reportAssignmentType]
        DW_AT.low_pc, DW_FORM.addr,
        DW_AT.high_pc, DW_FORM.data4,
        0, 0,                         # end attr/form pairs
    ]

    def test_cu_abbrev_encoding(self) -> None:
        func: Function = _make_function("kern")
        output: str = _emit_debug_sections([func])
        abbrev_bytes: list[int] = _extract_abbrev_bytes(output)
        cu_len: int = len(self.ABBREV1_CU_WITH_CHILDREN)
        assert abbrev_bytes[:cu_len] == self.ABBREV1_CU_WITH_CHILDREN

    def test_subprogram_abbrev_encoding(self) -> None:
        func: Function = _make_function("kern")
        output: str = _emit_debug_sections([func])
        abbrev_bytes: list[int] = _extract_abbrev_bytes(output)
        cu_len: int = len(self.ABBREV1_CU_WITH_CHILDREN)
        sp_len: int = len(self.ABBREV2_SUBPROGRAM)
        assert abbrev_bytes[cu_len:cu_len + sp_len] == self.ABBREV2_SUBPROGRAM

    def test_abbrev_terminator(self) -> None:
        func: Function = _make_function("kern")
        output: str = _emit_debug_sections([func])
        abbrev_bytes: list[int] = _extract_abbrev_bytes(output)
        assert abbrev_bytes[-1] == 0

    def test_no_subprogram_abbrev_without_functions(self) -> None:
        output: str = _emit_debug_sections([])
        abbrev_bytes: list[int] = _extract_abbrev_bytes(output)
        assert DW_TAG.subprogram not in abbrev_bytes

    def test_children_no_without_functions(self) -> None:
        output: str = _emit_debug_sections([])
        abbrev_bytes: list[int] = _extract_abbrev_bytes(output)
        assert abbrev_bytes[2] == DW_CHILDREN.no


class TestDebugInfoDIEs:
    """Verify .debug_info CU and subprogram DIEs.
    Expected attribute values validated with: llvm-dwarfdump --debug-info.
    """

    def test_dwarf_version_5(self) -> None:
        func: Function = _make_function("kern")
        output: str = _emit_debug_sections([func])
        assert ".short 5" in output

    def test_address_size_8(self) -> None:
        func: Function = _make_function("kern")
        output: str = _emit_debug_sections([func])
        lines: list[str] = output.splitlines()
        info_lines: list[str] = []
        in_info: bool = False
        for l in lines:
            if '.section .debug_info' in l:
                in_info = True
            elif in_info and '.section ' in l:
                break
            elif in_info:
                info_lines.append(l)
        byte_lines: list[str] = [l for l in info_lines if '.byte  8' in l]
        assert len(byte_lines) >= 1

    def test_producer_is_rocm_superassembler(self) -> None:
        """llvm-dwarfdump shows: DW_AT_producer ("ROCmSuperAssembler")"""
        func: Function = _make_function("kern")
        output: str = _emit_debug_sections([func])
        assert '.asciz "ROCmSuperAssembler"' in output

    def test_language_is_python(self) -> None:
        """llvm-dwarfdump shows: DW_AT_language (DW_LANG_Python)"""
        func: Function = _make_function("kern")
        output: str = _emit_debug_sections([func])
        assert f".byte  {DW_LANG.Python}" in output

    def test_subprogram_die_name_and_pc(self) -> None:
        """llvm-dwarfdump shows: DW_TAG_subprogram with DW_AT_name, DW_AT_low_pc, DW_AT_high_pc"""
        func: Function = _make_function("my_kernel")
        output: str = _emit_debug_sections([func])
        assert '.asciz "my_kernel"' in output
        assert ".quad my_kernel" in output
        assert ".long .Lfunc_end_my_kernel - my_kernel" in output

    def test_multiple_subprogram_dies(self) -> None:
        f1: Function = _make_function("kern_a")
        f2: Function = _make_function("kern_b")
        output: str = _emit_debug_sections([f1, f2])
        for name in ["kern_a", "kern_b"]:
            assert f'.asciz "{name}"' in output
            assert f".quad {name}" in output
            assert f".long .Lfunc_end_{name} - {name}" in output

    def test_cu_children_null_terminator(self) -> None:
        """llvm-dwarfdump shows NULL entry after last subprogram"""
        func: Function = _make_function("kern")
        output: str = _emit_debug_sections([func])
        lines: list[str] = output.splitlines()
        end_idx: int = next(i for i, l in enumerate(lines) if ".Ldebug_info_end:" in l)
        assert ".byte  0" in lines[end_idx - 1]

    def test_no_null_terminator_without_functions(self) -> None:
        output: str = _emit_debug_sections([])
        lines: list[str] = output.splitlines()
        end_idx: int = next(i for i, l in enumerate(lines) if ".Ldebug_info_end:" in l)
        assert ".byte  0" not in lines[end_idx - 1]


class TestSourceFileResolution:
    """Verify source file/directory resolution for DW_AT_name and DW_AT_comp_dir.
    llvm-dwarfdump shows: DW_AT_name ("unknown"), DW_AT_comp_dir (".") when
    all instructions come from superasm internals.
    """

    def test_source_from_user_code(self) -> None:
        dbg: DbgInfo = _make_dbginfo(file="/home/user/project/my_kernel.py", line=42)
        func: Function = _make_function("my_kernel", [("s_mov_b32", dbg)])
        output: str = _emit_debug_sections([func])
        assert '.asciz "my_kernel.py"' in output
        assert '.asciz "/home/user/project"' in output

    def test_superasm_internal_modules_skipped(self) -> None:
        """Instructions from superasm internal modules should be skipped."""
        internal_dbg: DbgInfo = _make_dbginfo(file="/any/path/function.py", line=10,
                                                      module="superasm.function")
        user_dbg: DbgInfo = _make_dbginfo(file="/home/user/my_kernel.py", line=5)
        func: Function = _make_function("kern", [
            ("s_nop", internal_dbg),
            ("s_mov_b32", user_dbg),
        ])
        output: str = _emit_debug_sections([func])
        assert '.asciz "my_kernel.py"' in output

    def test_kernel_module_skipped(self) -> None:
        """Instructions from superasm.kernel (e.g. label in function_begin) should be skipped."""
        kernel_dbg: DbgInfo = _make_dbginfo(file="/any/path/kernel.py", line=33,
                                                     module="superasm.kernel", func="function_begin")
        user_dbg: DbgInfo = _make_dbginfo(file="/home/user/my_kernel.py", line=5)
        func: Function = _make_function("kern", [
            ("kern:", kernel_dbg),
            ("s_mov_b32", user_dbg),
        ])
        output: str = _emit_debug_sections([func])
        assert '.asciz "my_kernel.py"' in output

    def test_gen_module_skipped(self) -> None:
        """Instructions from superasm.gen.* ISA modules should be skipped."""
        gen_dbg: DbgInfo = _make_dbginfo(file="/any/path/cdna3_isa.py", line=1,
                                                  module="superasm.gen.cdna3_isa")
        user_dbg: DbgInfo = _make_dbginfo(file="/home/user/my_kernel.py", line=5)
        func: Function = _make_function("kern", [
            ("s_nop", gen_dbg),
            ("s_mov_b32", user_dbg),
        ])
        output: str = _emit_debug_sections([func])
        assert '.asciz "my_kernel.py"' in output

    def test_samples_module_not_skipped(self) -> None:
        """Instructions from a module that is not in the exclusion list should NOT be filtered out, also when its name starts with superasm.
        The module name of this test is an example. The samples are in samples/, there is no package superasm.samples.
        Validated with llvm-dwarfdump: DW_AT_name ("simple_cdna3_test.py")
        """
        sample_dbg: DbgInfo = _make_dbginfo(
            file="/home/user/superassembler/superasm/samples/simple_cdna3_test.py", line=9,
            module="superasm.samples.simple_cdna3_test")
        func: Function = _make_function("kern", [("s_mov_b32", sample_dbg)])
        output: str = _emit_debug_sections([func])
        assert '.asciz "simple_cdna3_test.py"' in output

    def test_all_internal_modules_gives_unknown(self) -> None:
        """Matches llvm-dwarfdump: DW_AT_name ("unknown") when only internal modules."""
        internal_dbg: DbgInfo = _make_dbginfo(file="/any/path/cdna3_isa.py", line=1,
                                                      module="superasm.gen.cdna3_isa")
        func: Function = _make_function("kern", [("s_nop", internal_dbg)])
        output: str = _emit_debug_sections([func])
        assert '.asciz "unknown"' in output
        assert '.asciz "."' in output

    def test_no_instructions_gives_unknown(self) -> None:
        func: Function = _make_function("empty_kern")
        output: str = _emit_debug_sections([func])
        assert '.asciz "unknown"' in output

    def test_no_dbginfo_gives_unknown(self) -> None:
        func: Function = _make_function("kern")
        inst: Instruction = Instruction("s_endpgm")
        func.instructions.append(inst)
        output: str = _emit_debug_sections([func])
        assert '.asciz "unknown"' in output


class TestDebugSections:
    """Verify all four DWARF sections are emitted."""

    @pytest.mark.parametrize("section", [
        '.section .debug_abbrev,"",@progbits',
        '.section .debug_info,"",@progbits',
        '.section .debug_addr,"",@progbits',
        '.section .debug_line,"",@progbits',
    ])
    def test_section_present(self, section: str) -> None:
        func: Function = _make_function("kern")
        output: str = _emit_debug_sections([func])
        assert section in output

    def test_addr_table_references_lbegin(self) -> None:
        func: Function = _make_function("kern")
        output: str = _emit_debug_sections([func])
        assert ".quad .Lbegin" in output

    def test_line_table_start_label(self) -> None:
        func: Function = _make_function("kern")
        output: str = _emit_debug_sections([func])
        assert ".Lline_table_start:" in output


class TestFuncEndLabels:
    """Verify .Lfunc_end labels and .size directives in write_kernel.
    These are required for DW_AT_high_pc to resolve correctly.
    """

    def test_func_end_label_emitted(self) -> None:
        dbg: DbgInfo = _make_dbginfo(file="/home/user/k.py")
        func: Function = _make_function("my_kern", [("s_endpgm", dbg)])
        buf: StringIO = StringIO()
        asm: AsmFile = AsmFile(file=buf)
        asm.write_kernel(functions=[func])
        output: str = buf.getvalue()
        assert ".Lfunc_end_my_kern:" in output
        assert ".size my_kern, .Lfunc_end_my_kern - my_kern" in output

    def test_multiple_func_end_labels(self) -> None:
        dbg: DbgInfo = _make_dbginfo(file="/home/user/k.py")
        f1: Function = _make_function("kern_a", [("s_endpgm", dbg)])
        f2: Function = _make_function("kern_b", [("s_endpgm", dbg)])
        buf: StringIO = StringIO()
        asm: AsmFile = AsmFile(file=buf)
        asm.write_kernel(functions=[f1, f2])
        output: str = buf.getvalue()
        assert ".Lfunc_end_kern_a:" in output
        assert ".Lfunc_end_kern_b:" in output


class TestDbgInfoDirectives:
    """Verify .file and .loc directives.
    llvm-dwarfdump --debug-line shows file_names and line table entries
    matching these directives.
    """

    def test_file_directive(self) -> None:
        buf: StringIO = StringIO()
        asm: AsmFile = AsmFile(file=buf)
        dbg: DbgInfo = _make_dbginfo(file="/home/user/project/kernel.py", line=10, col=4)
        asm.write_dbginfo(indent="", dbg=dbg)
        output: str = buf.getvalue()
        assert '.file\t0 "/home/user/project" "kernel.py"' in output
        assert ".loc\t0 10 4" in output

    def test_same_file_not_repeated(self) -> None:
        """llvm-dwarfdump shows single file_names entry for repeated .file directives"""
        buf: StringIO = StringIO()
        asm: AsmFile = AsmFile(file=buf)
        dbg1: DbgInfo = _make_dbginfo(file="/home/user/k.py", line=1)
        dbg2: DbgInfo = _make_dbginfo(file="/home/user/k.py", line=2)
        asm.write_dbginfo(indent="", dbg=dbg1)
        asm.write_dbginfo(indent="", dbg=dbg2)
        output: str = buf.getvalue()
        assert output.count(".file") == 1
        assert ".loc\t0 1 0" in output
        assert ".loc\t0 2 0" in output

    def test_different_files_get_different_ids(self) -> None:
        """llvm-dwarfdump shows file_names[0] and file_names[1] for two source files"""
        buf: StringIO = StringIO()
        asm: AsmFile = AsmFile(file=buf)
        dbg1: DbgInfo = _make_dbginfo(file="/home/user/a.py", line=1)
        dbg2: DbgInfo = _make_dbginfo(file="/home/user/b.py", line=1)
        asm.write_dbginfo(indent="", dbg=dbg1)
        asm.write_dbginfo(indent="", dbg=dbg2)
        output: str = buf.getvalue()
        assert ".file\t0" in output
        assert ".file\t1" in output
        assert ".loc\t0 1 0" in output
        assert ".loc\t1 1 0" in output

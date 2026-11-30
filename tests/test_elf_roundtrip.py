# Copyright Advanced Micro Devices, Inc.
# SPDX-License-Identifier: MIT

"""ELF roundtrip tests: generate assembly -> compile with hiprtc -> parse DWARF with pyelftools.

Verifies that DWARF5 debug info emitted by ROCm Super Assembler survives compilation and
ends up correctly in the ELF binary.  Requires hiprtc (ROCm);
tests are skipped automatically when unavailable.
"""

from typing import Sequence
from io import BytesIO, StringIO

import pytest

from elftools.dwarf.dwarfinfo import DWARFInfo
from elftools.elf.elffile import ELFFile

from superasm.asmfile import AsmFile
from superasm.debuginfo import DbgInfo, DbgOptions
from superasm.dwarf import DW_LANG
from superasm.function import Function
from superasm.gen.cdna3_isa import CDNA3

pytestmark = pytest.mark.usefixtures("requires_hiprtc")


# ---------------------------------------------------------------------------
# Helpers
# ---------------------------------------------------------------------------

def _make_dbginfo(file: str, line: int = 1, col: int = 0,
                  func: str = "test_kernel",
                  module: str = "__main__") -> DbgInfo:
    return DbgInfo(file=file, func=func, line=line, col=col,
                   stack=f"{module}.{func}")


def _make_elf_function(
    name: str,
    dbg_entries: Sequence[DbgInfo] | None = None,
) -> Function:
    func: Function = Function(name=name, dbg_options=DbgOptions.EmitDwarfDebugLineInfo)
    isa: CDNA3 = CDNA3(func)

    func.label(name)
    if dbg_entries:
        func.instructions[-1].dbg_info = dbg_entries[0]
        for dbg in dbg_entries:
            isa.s_nop(0)
            func.instructions[-1].dbg_info = dbg
    isa.s_endpgm()

    func.codeobject["amdhsa_kernel"]["amdhsa_accum_offset"] = 4
    func.codeobject["amdhsa_kernel"]["amdhsa_next_free_vgpr"] = 4
    return func


def _build_and_parse(functions: Sequence[Function]) -> tuple[ELFFile, DWARFInfo]:
    from superasm.rtc.program import Program
    buf: StringIO = StringIO()
    asm: AsmFile = AsmFile(file=buf)
    asm.write_kernel(functions=list(functions))
    prog: Program = Program(
        name="test", source=buf.getvalue().encode(),
        cflags=Program.asm_flags(arch="gfx942"),
    )
    elf_bytes: bytes = bytes(prog.code_obj)
    elf: ELFFile = ELFFile(BytesIO(elf_bytes))
    return elf, elf.get_dwarf_info(relocate_dwarf_sections=False)


def _build_single_kernel(file: str = "/home/user/project/my_kernel.py",
                         name: str = "my_kernel",
                         line: int = 42) -> tuple[ELFFile, DWARFInfo]:
    dbg: DbgInfo = _make_dbginfo(file=file, line=line)
    func: Function = _make_elf_function(name, [dbg])
    return _build_and_parse([func])


# ---------------------------------------------------------------------------
# Tests
# ---------------------------------------------------------------------------

class TestElfStructure:
    """Verify ELF format and presence of debug sections."""

    def test_elf_is_amdgpu(self) -> None:
        elf, _ = _build_single_kernel()
        assert elf["e_machine"] == "EM_AMDGPU"

    @pytest.mark.parametrize("section", [
        ".debug_abbrev", ".debug_info", ".debug_addr", ".debug_line",
    ])
    def test_debug_section_present(self, section: str) -> None:
        elf, _ = _build_single_kernel()
        assert elf.get_section_by_name(section) is not None


class TestCompileUnit:
    """Verify DW_TAG_compile_unit attributes in parsed DWARF."""

    def test_cu_dwarf_version_5(self) -> None:
        _, dwarf = _build_single_kernel()
        for cu in dwarf.iter_CUs():
            assert cu["version"] == 5

    def test_cu_name(self) -> None:
        _, dwarf = _build_single_kernel()
        cu_die = next(dwarf.iter_CUs()).get_top_DIE()
        assert cu_die.attributes["DW_AT_name"].value == b"my_kernel.py"

    def test_cu_comp_dir(self) -> None:
        _, dwarf = _build_single_kernel()
        cu_die = next(dwarf.iter_CUs()).get_top_DIE()
        assert cu_die.attributes["DW_AT_comp_dir"].value == b"/home/user/project"

    def test_cu_producer(self) -> None:
        _, dwarf = _build_single_kernel()
        cu_die = next(dwarf.iter_CUs()).get_top_DIE()
        assert cu_die.attributes["DW_AT_producer"].value == b"ROCmSuperAssembler"

    def test_cu_language_python(self) -> None:
        _, dwarf = _build_single_kernel()
        cu_die = next(dwarf.iter_CUs()).get_top_DIE()
        assert cu_die.attributes["DW_AT_language"].value == DW_LANG.Python


class TestSubprograms:
    """Verify DW_TAG_subprogram DIEs."""

    def test_subprogram_name(self) -> None:
        _, dwarf = _build_single_kernel()
        cu_die = next(dwarf.iter_CUs()).get_top_DIE()
        subprograms: list[str] = [
            child.attributes["DW_AT_name"].value.decode()
            for child in cu_die.iter_children()
            if child.tag == "DW_TAG_subprogram"
        ]
        assert "my_kernel" in subprograms

    def test_multiple_subprograms(self) -> None:
        dbg: DbgInfo = _make_dbginfo(file="/home/user/k.py")
        f1: Function = _make_elf_function("kern_a", [dbg])
        f2: Function = _make_elf_function("kern_b", [dbg])
        _, dwarf = _build_and_parse([f1, f2])
        cu_die = next(dwarf.iter_CUs()).get_top_DIE()
        names: set[str] = {
            child.attributes["DW_AT_name"].value.decode()
            for child in cu_die.iter_children()
            if child.tag == "DW_TAG_subprogram"
        }
        assert names == {"kern_a", "kern_b"}

    def test_subprogram_high_pc_nonzero(self) -> None:
        _, dwarf = _build_single_kernel()
        cu_die = next(dwarf.iter_CUs()).get_top_DIE()
        for child in cu_die.iter_children():
            if child.tag == "DW_TAG_subprogram":
                assert child.attributes["DW_AT_high_pc"].value > 0


class TestLineTable:
    """Verify DWARF line table entries."""

    def test_line_entries_present(self) -> None:
        _, dwarf = _build_single_kernel()
        cu = next(dwarf.iter_CUs())
        lp = dwarf.line_program_for_CU(cu)
        assert lp is not None
        lines: list[int] = [
            e.state.line for e in lp.get_entries()
            if e.state and not e.state.end_sequence
        ]
        assert len(lines) > 0

    def test_line_numbers_match(self) -> None:
        dbg10: DbgInfo = _make_dbginfo(file="/home/user/k.py", line=10)
        dbg20: DbgInfo = _make_dbginfo(file="/home/user/k.py", line=20)
        func: Function = _make_elf_function("kern", [dbg10, dbg20])
        _, dwarf = _build_and_parse([func])
        cu = next(dwarf.iter_CUs())
        lp = dwarf.line_program_for_CU(cu)
        assert lp is not None
        lines: list[int] = [
            e.state.line for e in lp.get_entries()
            if e.state and not e.state.end_sequence
        ]
        idx10: int = lines.index(10)
        idx20: int = lines.index(20)
        assert idx10 < idx20

    def test_file_names_in_debug_line_str(self) -> None:
        dbg_a: DbgInfo = _make_dbginfo(file="/home/user/a.py", line=5)
        dbg_b: DbgInfo = _make_dbginfo(file="/home/user/b.py", line=10)
        func: Function = _make_elf_function("kern", [dbg_a, dbg_b])
        elf, _ = _build_and_parse([func])
        sec = elf.get_section_by_name(".debug_line_str")
        assert sec is not None
        line_str_data: bytes = sec.data()
        assert b"a.py" in line_str_data
        assert b"b.py" in line_str_data

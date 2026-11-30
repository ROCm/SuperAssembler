# Copyright Advanced Micro Devices, Inc.
# SPDX-License-Identifier: MIT

"""DWARF5 constants as IntEnums.

Values match the DWARF5 spec and are validated against llvm-dwarfdump output
on ELF objects assembled with:
  clang -x assembler -target amdgcn-amd-amdhsa -mcpu=gfx942 -g -c
"""

from enum import IntEnum

class DW_TAG(IntEnum):
    compile_unit = 17
    subprogram = 46

class DW_CHILDREN(IntEnum):
    no = 0
    yes = 1

class DW_AT(IntEnum):
    name = 3  # type: ignore[reportAssignmentType]  # shadows Enum.name property, but DW_AT_name=3 is a required DWARF5 constant
    stmt_list = 16
    low_pc = 17
    high_pc = 18
    language = 19
    comp_dir = 27
    producer = 37
    addr_base = 115

class DW_FORM(IntEnum):
    addr = 1
    data4 = 6
    string = 8
    data1 = 11
    sec_offset = 23
    addrx = 27

class DW_LANG(IntEnum):
    Python = 20

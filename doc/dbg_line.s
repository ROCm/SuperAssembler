// Copyright Advanced Micro Devices, Inc.
// SPDX-License-Identifier: MIT

  .text
  .globl kernl

.Lbegin:
kernl:

  .file 0 "a.in"
  .loc 0 1
  s_mov_b32 s0, 10

  .loc 0 2
  s_mov_b32 s1, 11

  .loc 0 3
  s_mov_b32 s1, 12

.Lfunc_end_kernl:
  .size kernl, .Lfunc_end_kernl - kernl

.Lend:

  // Minimum glue necessary to have a usable line table.  This
  // assumes that the current file defines the CU entirely.
  // This only relies on the main part of the file defining the
  // .Lbegin and .Lend labels, indicating the start and end of the
  // current CU.
  //
  // Assemble with:
  //  clang -x assembler -target amdgcn-amd-amdhsa -mcpu=gfxXXXX

  ////////////////////
  //                //
  // .debug_abbrev  //
  //                //
  ////////////////////
  .section .debug_abbrev,"",@progbits
  // Abbrev 1: DW_TAG_compile_unit
  .byte  1   // Abbrev number 1
  .byte  17   // DW_TAG_compile_unit
  .byte  1   // DW_CHILDREN_yes
  .byte  16   // DW_AT_stmt_list
  .byte  23   // DW_FORM_sec_offset
  .byte  17   // DW_AT_low_pc
  .byte  27   // DW_FORM_addrx
  .byte  18   // DW_AT_high_pc
  .byte  6   // DW_FORM_data4
  .byte  115   // DW_AT_addr_base
  .byte  23   // DW_FORM_sec_offset
  .byte  3   // DW_AT_name
  .byte  8   // DW_FORM_string
  .byte  27   // DW_AT_comp_dir
  .byte  8   // DW_FORM_string
  .byte  37   // DW_AT_producer
  .byte  8   // DW_FORM_string
  .byte  19   // DW_AT_language
  .byte  11   // DW_FORM_data1
  .byte  0   // end attr/form pairs
  .byte  0
  // Abbrev 2: DW_TAG_subprogram
  .byte  2   // Abbrev number 2
  .byte  46   // DW_TAG_subprogram
  .byte  0   // DW_CHILDREN_no
  .byte  3   // DW_AT_name
  .byte  8   // DW_FORM_string
  .byte  17   // DW_AT_low_pc
  .byte  1   // DW_FORM_addr
  .byte  18   // DW_AT_high_pc
  .byte  6   // DW_FORM_data4
  .byte  0   // end attr/form pairs
  .byte  0
  .byte  0   // End of the abbrevs for the current CU

  //////////////////
  //              //
  // .debug_info  //
  //              //
  //////////////////
  .section .debug_info,"",@progbits
  .long  .Ldebug_info_end-.Ldebug_info_start
.Ldebug_info_start:
  .short 5   // DWARF version number
  .byte  1   // DWARF Unit Type
  .byte  8   // Address Size (in bytes)
  .long  .debug_abbrev  // Offset Into Abbrev. Section
  // CU DIE (abbrev 1)
  .byte  1   // Abbrev [1] DW_TAG_compile_unit
  .long  .Lline_table_start // DW_AT_stmt_list
  .byte  0   // DW_AT_low_pc
  .long  .Lend-.Lbegin  // DW_AT_high_pc
  .long  .Laddr_table_base // DW_AT_addr_base
  .asciz "a.in"   // DW_AT_name
  .asciz "."   // DW_AT_comp_dir
  .asciz "ROCmSuperAssembler"   // DW_AT_producer
  .byte  20   // DW_AT_language = DW_LANG_Python
  // Subprogram DIE (abbrev 2)
  .byte  2   // Abbrev [2] DW_TAG_subprogram
  .asciz "kernl"   // DW_AT_name
  .quad  kernl   // DW_AT_low_pc
  .long  .Lfunc_end_kernl - kernl // DW_AT_high_pc
  .byte  0   // end of CU children
.Ldebug_info_end:

  //////////////////
  //              //
  // .debug_addr  //
  //              //
  //////////////////
  .section .debug_addr,"",@progbits
  .long .Ldebug_addr_end-.Ldebug_addr_start
.Ldebug_addr_start:
  .short 5   // DWARF version number
  .byte  8   // Address size
  .byte  0   // Segment selector size
.Laddr_table_base:
  .quad .Lbegin
.Ldebug_addr_end:

  //////////////////
  //              //
  // .debug_line  //
  //              //
  //////////////////
  .section .debug_line,"",@progbits
.Lline_table_start:


// Copyright Advanced Micro Devices, Inc.
// SPDX-License-Identifier: MIT
// THIS FILE IS GENERATED. DO NOT MODIFY MANUALLY!

.text
.globl write_dword_index_xor_valu_lds
.p2align 8
.type write_dword_index_xor_valu_lds,@function
  write_dword_index_xor_valu_lds:
  s_mul_i32 s3, s2, 0xa000
  s_load_dword s4, s[0:1], 0x0
  s_waitcnt lgkmcnt(0)
  s_mov_b32 s5, 0x0
  v_lshlrev_b32 v1, 0x2, v0
  v_add_u32 v3, s3, v0
  loop_init:
  v_xor_b32 v2, s4, v3
  ds_write_b32 v1, v2
  v_add_u32 v3, 0x40, v3
  v_add_u32 v1, 0x100, v1
  s_add_u32 s5, s5, 0x1
  s_cmp_lt_u32 s5, 0x280
  s_cbranch_scc1 loop_init
  s_waitcnt lgkmcnt(0)
  s_endpgm
.rodata
.p2align 6
.amdhsa_kernel write_dword_index_xor_valu_lds
  .amdhsa_next_free_sgpr 6
  .amdhsa_next_free_vgpr 4
  .amdhsa_accum_offset 4
  .amdhsa_group_segment_fixed_size 163840
  .amdhsa_user_sgpr_kernarg_segment_ptr 1
  .amdhsa_system_sgpr_workgroup_id_x 1
  .amdhsa_system_sgpr_workgroup_id_y 0
  .amdhsa_system_sgpr_workgroup_id_z 0
  .amdhsa_system_vgpr_workitem_id 0
.end_amdhsa_kernel
.rodata
.p2align 6
.amdgpu_metadata
amdhsa.version:
- 1
- 0
amdhsa.kernels:
- .name: 'write_dword_index_xor_valu_lds'
  .symbol: write_dword_index_xor_valu_lds.kd
  .kernarg_segment_size: 4
  .group_segment_fixed_size: 163840
  .private_segment_fixed_size: 0
  .kernarg_segment_align: 4
  .wavefront_size: 64
  .sgpr_count: 6
  .vgpr_count: 4
  .agpr_count: 0
  .max_flat_workgroup_size: 64
  .args:
  - .name: 'value'
    .size: 4
    .value_kind: by_value
    .offset: 0
.end_amdgpu_metadata

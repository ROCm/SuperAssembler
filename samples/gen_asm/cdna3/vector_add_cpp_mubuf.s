
// Copyright Advanced Micro Devices, Inc.
// SPDX-License-Identifier: MIT
// THIS FILE IS GENERATED. DO NOT MODIFY MANUALLY!

.text
.globl vector_add_cpp_mubuf
.p2align 8
.type vector_add_cpp_mubuf,@function
  vector_add_cpp_mubuf:
  s_load_dwordx4 s[4:7], s[0:1], 0x0
  s_load_dwordx4 s[8:11], s[0:1], 0x10
  s_load_dwordx4 s[12:15], s[0:1], 0x20
  s_mul_i32 m0, s2, 0x100
  v_lshl_add_u32 v1, v0, 0x2, m0
  s_waitcnt lgkmcnt(0)
  buffer_load_dword v2, v1, s[4:7], 0x0 offen
  buffer_load_dword v3, v1, s[8:11], 0x0 offen
  s_waitcnt vmcnt(0)
  v_add_f32 v4, v2, v3
  buffer_store_dword v4, v1, s[12:15], 0x0 offen
  s_endpgm
.rodata
.p2align 6
.amdhsa_kernel vector_add_cpp_mubuf
  .amdhsa_next_free_sgpr 16
  .amdhsa_next_free_vgpr 8
  .amdhsa_accum_offset 8
  .amdhsa_group_segment_fixed_size 0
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
- .name: 'vector_add_cpp_mubuf'
  .symbol: vector_add_cpp_mubuf.kd
  .kernarg_segment_size: 48
  .group_segment_fixed_size: 0
  .private_segment_fixed_size: 0
  .kernarg_segment_align: 4
  .wavefront_size: 64
  .sgpr_count: 16
  .vgpr_count: 5
  .agpr_count: 0
  .max_flat_workgroup_size: 64
  .args:
  - .name: 'a'
    .size: 16
    .value_kind: by_value
    .offset: 0
  - .name: 'b'
    .size: 16
    .value_kind: by_value
    .offset: 16
  - .name: 'c'
    .size: 16
    .value_kind: by_value
    .offset: 32
.end_amdgpu_metadata

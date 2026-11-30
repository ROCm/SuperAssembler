
// Copyright Advanced Micro Devices, Inc.
// SPDX-License-Identifier: MIT
// THIS FILE IS GENERATED. DO NOT MODIFY MANUALLY!

.text
.globl vector_add_global_load
.p2align 8
.type vector_add_global_load,@function
  vector_add_global_load:
  s_load_dwordx2 s[4:5], s[0:1], 0x0
  s_load_dwordx2 s[6:7], s[0:1], 0x8
  s_load_dwordx2 s[8:9], s[0:1], 0x10
  s_load_dword s10, s[0:1], 0x18
  s_waitcnt lgkmcnt(0)
  v_mul_u32_u24_e64 v2, 64, s2
  v_add_u32 v2, v2, v0
  v_mov_b32 v3, 0x0
  s_mov_b64 s[12:13], exec
  v_cmpx_lt_u32_e64 vcc, v2, s10
  s_cbranch_execz exit
  v_lshl_add_u64 v[4:5], v[2:3], 0x2, s[4:5]
  global_load_dword v10, v[4:5], off nt
  v_lshl_add_u64 v[6:7], v[2:3], 0x2, s[6:7]
  global_load_dword v11, v[6:7], off nt
  v_lshl_add_u64 v[12:13], v[2:3], 0x2, s[8:9]
  s_waitcnt vmcnt(0)
  v_add_f32 v14, v10, v11
  global_store_dword v[12:13], v14, off
  s_mov_b64 exec, s[12:13]
  exit:
  s_endpgm
.rodata
.p2align 6
.amdhsa_kernel vector_add_global_load
  .amdhsa_next_free_sgpr 14
  .amdhsa_next_free_vgpr 16
  .amdhsa_accum_offset 16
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
- .name: 'vector_add_global_load'
  .symbol: vector_add_global_load.kd
  .kernarg_segment_size: 28
  .group_segment_fixed_size: 0
  .private_segment_fixed_size: 0
  .kernarg_segment_align: 4
  .wavefront_size: 64
  .sgpr_count: 16
  .vgpr_count: 15
  .agpr_count: 0
  .max_flat_workgroup_size: 64
  .args:
  - .name: 'a'
    .size: 8
    .value_kind: global_buffer
    .offset: 0
    .address_space: global
    .is_const: true
  - .name: 'b'
    .size: 8
    .value_kind: global_buffer
    .offset: 8
    .address_space: global
    .is_const: true
  - .name: 'c'
    .size: 8
    .value_kind: global_buffer
    .offset: 16
    .address_space: global
    .is_const: false
  - .name: 'num'
    .size: 4
    .value_kind: by_value
    .offset: 24
.end_amdgpu_metadata

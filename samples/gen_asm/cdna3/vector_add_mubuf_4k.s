
// Copyright Advanced Micro Devices, Inc.
// SPDX-License-Identifier: MIT
// THIS FILE IS GENERATED. DO NOT MODIFY MANUALLY!

.text
.globl vector_add_mubuf_4k
.p2align 8
.type vector_add_mubuf_4k,@function
// superasm.kernel.function_begin:
  vector_add_mubuf_4k:
// samples.cdna3.vector_add_mubuf_4k.vector_add_mubuf_4k:
  s_load_dwordx4 s[4:7], s[0:1], 0x0
  s_load_dwordx4 s[8:11], s[0:1], 0x10
  s_load_dwordx4 s[12:15], s[0:1], 0x20
  s_mul_i32 m0, s2, 0x1000
  v_lshl_add_u32 v1, v0, 0x4, m0
  s_waitcnt lgkmcnt(0)
  buffer_load_dwordx4 v[2:5], v1, s[4:7], 0x0 offen offset:0
  buffer_load_dwordx4 v[18:21], v1, s[8:11], 0x0 offen offset:0
  buffer_load_dwordx4 v[6:9], v1, s[4:7], 0x0 offen offset:1024
  buffer_load_dwordx4 v[22:25], v1, s[8:11], 0x0 offen offset:1024
  buffer_load_dwordx4 v[10:13], v1, s[4:7], 0x0 offen offset:2048
  buffer_load_dwordx4 v[26:29], v1, s[8:11], 0x0 offen offset:2048
  buffer_load_dwordx4 v[14:17], v1, s[4:7], 0x0 offen offset:3072
  buffer_load_dwordx4 v[30:33], v1, s[8:11], 0x0 offen offset:3072
  s_waitcnt vmcnt(4)
  v_pk_add_f32 v[2:3], v[2:3], v[18:19]
  v_pk_add_f32 v[4:5], v[4:5], v[20:21]
  v_pk_add_f32 v[6:7], v[6:7], v[22:23]
  v_pk_add_f32 v[8:9], v[8:9], v[24:25]
  s_waitcnt vmcnt(0)
  v_pk_add_f32 v[10:11], v[10:11], v[26:27]
  v_pk_add_f32 v[12:13], v[12:13], v[28:29]
  v_pk_add_f32 v[14:15], v[14:15], v[30:31]
  v_pk_add_f32 v[16:17], v[16:17], v[32:33]
  buffer_store_dwordx4 v[2:5], v1, s[12:15], 0x0 offen offset:0
  buffer_store_dwordx4 v[6:9], v1, s[12:15], 0x0 offen offset:1024
  buffer_store_dwordx4 v[10:13], v1, s[12:15], 0x0 offen offset:2048
  buffer_store_dwordx4 v[14:17], v1, s[12:15], 0x0 offen offset:3072
  s_endpgm
.rodata
.p2align 6
.amdhsa_kernel vector_add_mubuf_4k
  .amdhsa_next_free_sgpr 16
  .amdhsa_next_free_vgpr 36
  .amdhsa_accum_offset 36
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
- .name: 'vector_add_mubuf_4k'
  .symbol: vector_add_mubuf_4k.kd
  .kernarg_segment_size: 48
  .group_segment_fixed_size: 0
  .private_segment_fixed_size: 0
  .kernarg_segment_align: 4
  .wavefront_size: 64
  .sgpr_count: 16
  .vgpr_count: 34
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

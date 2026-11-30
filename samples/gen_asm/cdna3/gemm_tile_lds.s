
// Copyright Advanced Micro Devices, Inc.
// SPDX-License-Identifier: MIT
// THIS FILE IS GENERATED. DO NOT MODIFY MANUALLY!

.text
.globl gemm_tile_lds
.p2align 8
.type gemm_tile_lds,@function
  gemm_tile_lds:
  s_load_dwordx2 s[4:5], s[0:1], 0x0
  s_load_dwordx2 s[6:7], s[0:1], 0x8
  s_load_dwordx2 s[8:9], s[0:1], 0x10
  s_waitcnt lgkmcnt(0)
  s_mul_i32 s11, s3, 0x4
  v_lshlrev_b32 v1, 0x2, v0
  s_mul_i32 s10, s2, 0x400
  v_add_u32 v2, s10, v1
  v_mov_b32 v3, 0.0
  v_mov_b32 v4, 0.0
  v_mov_b32 v5, 0.0
  v_mov_b32 v6, 0.0
  s_add_u32 s10, s11, 0x0
  s_mul_i32 s10, s10, 0x1000
  s_add_u32 s10, s10, 0x0
  v_add_u32 v7, s10, v1
  global_load_dword v8, v7, s[4:5]
  s_waitcnt vmcnt(0)
  ds_write_b32 v1, v8 offset:0
  s_add_u32 s10, s11, 0x0
  s_mul_i32 s10, s10, 0x1000
  s_add_u32 s10, s10, 0x400
  v_add_u32 v9, s10, v1
  global_load_dword v10, v9, s[4:5]
  s_waitcnt vmcnt(0)
  ds_write_b32 v1, v10 offset:1024
  s_add_u32 s10, s11, 0x0
  s_mul_i32 s10, s10, 0x1000
  s_add_u32 s10, s10, 0x800
  v_add_u32 v11, s10, v1
  global_load_dword v12, v11, s[4:5]
  s_waitcnt vmcnt(0)
  ds_write_b32 v1, v12 offset:2048
  s_add_u32 s10, s11, 0x0
  s_mul_i32 s10, s10, 0x1000
  s_add_u32 s10, s10, 0xc00
  v_add_u32 v13, s10, v1
  global_load_dword v14, v13, s[4:5]
  s_waitcnt vmcnt(0)
  ds_write_b32 v1, v14 offset:3072
  s_add_u32 s10, s11, 0x1
  s_mul_i32 s10, s10, 0x1000
  s_add_u32 s10, s10, 0x0
  v_add_u32 v15, s10, v1
  global_load_dword v16, v15, s[4:5]
  s_waitcnt vmcnt(0)
  ds_write_b32 v1, v16 offset:4352
  s_add_u32 s10, s11, 0x1
  s_mul_i32 s10, s10, 0x1000
  s_add_u32 s10, s10, 0x400
  v_add_u32 v17, s10, v1
  global_load_dword v18, v17, s[4:5]
  s_waitcnt vmcnt(0)
  ds_write_b32 v1, v18 offset:5376
  s_add_u32 s10, s11, 0x1
  s_mul_i32 s10, s10, 0x1000
  s_add_u32 s10, s10, 0x800
  v_add_u32 v19, s10, v1
  global_load_dword v20, v19, s[4:5]
  s_waitcnt vmcnt(0)
  ds_write_b32 v1, v20 offset:6400
  s_add_u32 s10, s11, 0x1
  s_mul_i32 s10, s10, 0x1000
  s_add_u32 s10, s10, 0xc00
  v_add_u32 v21, s10, v1
  global_load_dword v22, v21, s[4:5]
  s_waitcnt vmcnt(0)
  ds_write_b32 v1, v22 offset:7424
  s_add_u32 s10, s11, 0x2
  s_mul_i32 s10, s10, 0x1000
  s_add_u32 s10, s10, 0x0
  v_add_u32 v23, s10, v1
  global_load_dword v24, v23, s[4:5]
  s_waitcnt vmcnt(0)
  ds_write_b32 v1, v24 offset:8704
  s_add_u32 s10, s11, 0x2
  s_mul_i32 s10, s10, 0x1000
  s_add_u32 s10, s10, 0x400
  v_add_u32 v25, s10, v1
  global_load_dword v26, v25, s[4:5]
  s_waitcnt vmcnt(0)
  ds_write_b32 v1, v26 offset:9728
  s_add_u32 s10, s11, 0x2
  s_mul_i32 s10, s10, 0x1000
  s_add_u32 s10, s10, 0x800
  v_add_u32 v27, s10, v1
  global_load_dword v28, v27, s[4:5]
  s_waitcnt vmcnt(0)
  ds_write_b32 v1, v28 offset:10752
  s_add_u32 s10, s11, 0x2
  s_mul_i32 s10, s10, 0x1000
  s_add_u32 s10, s10, 0xc00
  v_add_u32 v29, s10, v1
  global_load_dword v30, v29, s[4:5]
  s_waitcnt vmcnt(0)
  ds_write_b32 v1, v30 offset:11776
  s_add_u32 s10, s11, 0x3
  s_mul_i32 s10, s10, 0x1000
  s_add_u32 s10, s10, 0x0
  v_add_u32 v31, s10, v1
  global_load_dword v32, v31, s[4:5]
  s_waitcnt vmcnt(0)
  ds_write_b32 v1, v32 offset:13056
  s_add_u32 s10, s11, 0x3
  s_mul_i32 s10, s10, 0x1000
  s_add_u32 s10, s10, 0x400
  v_add_u32 v33, s10, v1
  global_load_dword v34, v33, s[4:5]
  s_waitcnt vmcnt(0)
  ds_write_b32 v1, v34 offset:14080
  s_add_u32 s10, s11, 0x3
  s_mul_i32 s10, s10, 0x1000
  s_add_u32 s10, s10, 0x800
  v_add_u32 v35, s10, v1
  global_load_dword v36, v35, s[4:5]
  s_waitcnt vmcnt(0)
  ds_write_b32 v1, v36 offset:15104
  s_add_u32 s10, s11, 0x3
  s_mul_i32 s10, s10, 0x1000
  s_add_u32 s10, s10, 0xc00
  v_add_u32 v37, s10, v1
  global_load_dword v38, v37, s[4:5]
  s_waitcnt vmcnt(0)
  ds_write_b32 v1, v38 offset:16128
  s_waitcnt lgkmcnt(0)
  s_barrier
  s_mov_b32 s12, 0x0
  k_loop:
  s_mul_i32 s10, s12, 0x1000
  v_add_u32 v8, s10, v2
  global_load_dword v9, v8, s[6:7]
  s_waitcnt vmcnt(0)
  v_mov_b32 v7, s12
  ds_read_b32 v10, v7 offset:0
  s_waitcnt lgkmcnt(0)
  v_fma_f32 v3, v10, v9, v3
  ds_read_b32 v11, v7 offset:4352
  s_waitcnt lgkmcnt(0)
  v_fma_f32 v4, v11, v9, v4
  ds_read_b32 v12, v7 offset:8704
  s_waitcnt lgkmcnt(0)
  v_fma_f32 v5, v12, v9, v5
  ds_read_b32 v13, v7 offset:13056
  s_waitcnt lgkmcnt(0)
  v_fma_f32 v6, v13, v9, v6
  s_add_u32 s12, s12, 0x4
  s_cmp_lt_u32 s12, 0x1000
  s_cbranch_scc1 k_loop
  s_add_u32 s10, s11, 0x0
  s_mul_i32 s10, s10, 0x4000
  v_add_u32 v14, s10, v2
  global_store_dword v14, v3, s[8:9]
  s_add_u32 s10, s11, 0x1
  s_mul_i32 s10, s10, 0x4000
  v_add_u32 v14, s10, v2
  global_store_dword v14, v4, s[8:9]
  s_add_u32 s10, s11, 0x2
  s_mul_i32 s10, s10, 0x4000
  v_add_u32 v14, s10, v2
  global_store_dword v14, v5, s[8:9]
  s_add_u32 s10, s11, 0x3
  s_mul_i32 s10, s10, 0x4000
  v_add_u32 v14, s10, v2
  global_store_dword v14, v6, s[8:9]
  s_endpgm
.rodata
.p2align 6
.amdhsa_kernel gemm_tile_lds
  .amdhsa_next_free_sgpr 13
  .amdhsa_next_free_vgpr 40
  .amdhsa_accum_offset 40
  .amdhsa_group_segment_fixed_size 17408
  .amdhsa_user_sgpr_kernarg_segment_ptr 1
  .amdhsa_system_sgpr_workgroup_id_x 1
  .amdhsa_system_sgpr_workgroup_id_y 1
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
- .name: 'gemm_tile_lds'
  .symbol: gemm_tile_lds.kd
  .kernarg_segment_size: 24
  .group_segment_fixed_size: 17408
  .private_segment_fixed_size: 0
  .kernarg_segment_align: 4
  .wavefront_size: 64
  .sgpr_count: 13
  .vgpr_count: 39
  .agpr_count: 0
  .max_flat_workgroup_size: 256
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
.end_amdgpu_metadata

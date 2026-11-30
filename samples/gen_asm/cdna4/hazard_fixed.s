
// Copyright Advanced Micro Devices, Inc.
// SPDX-License-Identifier: MIT
// THIS FILE IS GENERATED. DO NOT MODIFY MANUALLY!

.text
.globl hazard_fixed
.p2align 8
.type hazard_fixed,@function
  hazard_fixed:
  s_load_dwordx2 s[4:5], s[0:1], 0x0
  s_load_dwordx4 s[8:11], s[0:1], 0x8
  s_load_dwordx2 s[6:7], s[0:1], 0x18
  s_waitcnt lgkmcnt(0)
  v_lshlrev_b32 v1, 0x2, v0
  v_mov_b32 v2, v0
  v_mov_b32 v3, 0x0
  v_lshl_add_u64 v[4:5], v[2:3], 0x2, s[4:5]
  v_lshl_add_u64 v[6:7], v[2:3], 0x2, s[6:7]
  global_load_dword v8, v[4:5], off
  s_waitcnt vmcnt(0) & lgkmcnt(0)// fixed 1: wait for the load before the add reads it
  v_add_u32 v9, 0x1, v8
  buffer_load_dword v10, v1, s[8:11], 0x0 offen
  s_waitcnt vmcnt(0)// fixed 2: wait for the load before overwriting its VGPR
  v_mov_b32 v10, 0x0
  s_load_dword s3, s[0:1], 0x20
  s_waitcnt lgkmcnt(0)// fixed 3: wait for the scalar load before the add reads it
  s_add_u32 s12, s3, 0x1
  s_load_dword s13, s[0:1], 0x24
  s_waitcnt lgkmcnt(0)// fixed 4: wait for the first scalar load before the second
  s_load_dword s13, s[0:1], 0x28
  s_waitcnt lgkmcnt(0)
  v_lshlrev_b32 v11, 0x2, v0
  v_mov_b32 v12, v0
  ds_write_b32 v11, v12
  s_waitcnt lgkmcnt(0)// fixed 5: wait for this wave's LDS write before the barrier
  s_barrier// fixed 5: barrier, so the other wave's LDS write is done
  v_xor_b32 v13, 0x40, v0
  v_lshlrev_b32 v14, 0x2, v13
  ds_read_b32 v15, v14
  s_waitcnt lgkmcnt(0)// fixed 5: wait for the LDS read before using the value
  v_rcp_f32 v16, 1.0
  s_nop 2// fixed 6: s_nop 2 = 3 wait states after v_rcp_f32
  v_add_f32 v17, v16, v16
  v_mov_b32 v18, 0x3f803f80
  v_mov_b32 v19, 0x3f803f80
  v_mov_b32 v20, 0x3f803f80
  v_mov_b32 v21, 0x3f803f80
  v_accvgpr_write_b32 acc0, 0
  v_accvgpr_write_b32 acc1, 0
  v_accvgpr_write_b32 acc2, 0
  v_accvgpr_write_b32 acc3, 0
  v_mov_b32 v18, v0
  s_nop 1// fixed 7: s_nop 1 = 2 wait states before the MFMA reads the VGPR
  v_mfma_f32_16x16x16_bf16 acc[0:3], v[18:19], v[20:21], acc[0:3]
  v_accvgpr_write_b32 acc4, 0
  v_accvgpr_write_b32 acc5, 0
  v_accvgpr_write_b32 acc6, 0
  v_accvgpr_write_b32 acc7, 0
  v_mfma_f32_16x16x16_bf16 acc[4:7], v[20:21], v[20:21], acc[4:7]
  s_nop 7// fixed 8: s_nop 7 = 8 wait states before the AGPR read
  v_accvgpr_read_b32 v22, acc4
  global_store_dword v[6:7], v15, off
  s_waitcnt vmcnt(0)
  s_endpgm
.rodata
.p2align 6
.amdhsa_kernel hazard_fixed
  .amdhsa_next_free_sgpr 14
  .amdhsa_next_free_vgpr 32
  .amdhsa_accum_offset 24
  .amdhsa_group_segment_fixed_size 512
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
- .name: 'hazard_fixed'
  .symbol: hazard_fixed.kd
  .kernarg_segment_size: 44
  .group_segment_fixed_size: 512
  .private_segment_fixed_size: 0
  .kernarg_segment_align: 4
  .wavefront_size: 64
  .sgpr_count: 14
  .vgpr_count: 23
  .agpr_count: 8
  .max_flat_workgroup_size: 128
  .args:
  - .name: 'in_ptr'
    .size: 8
    .value_kind: global_buffer
    .offset: 0
    .address_space: global
    .is_const: true
  - .name: 'in_srsrc'
    .size: 16
    .value_kind: by_value
    .offset: 8
  - .name: 'out_ptr'
    .size: 8
    .value_kind: global_buffer
    .offset: 24
    .address_space: global
    .is_const: false
  - .name: 'sgpr_raw'
    .size: 4
    .value_kind: by_value
    .offset: 32
  - .name: 'sgpr_waw_lo'
    .size: 4
    .value_kind: by_value
    .offset: 36
  - .name: 'sgpr_waw_hi'
    .size: 4
    .value_kind: by_value
    .offset: 40
.end_amdgpu_metadata

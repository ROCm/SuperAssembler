
// Copyright Advanced Micro Devices, Inc.
// SPDX-License-Identifier: MIT
// THIS FILE IS GENERATED. DO NOT MODIFY MANUALLY!

.text
.globl f8f6f4_format_test
.p2align 8
.type f8f6f4_format_test,@function
  f8f6f4_format_test:
  v_mfma_f32_16x16x128_f8f6f4 v[16:19], v[0:7], v[8:15], v[16:19] cbsz:0 blgp:0
  v_mfma_scale_f32_16x16x128_f8f6f4 v[16:19], v[0:7], v[8:15], v[16:19], v20, v21 cbsz:0 blgp:0
  v_mfma_f32_32x32x64_f8f6f4 v[16:31], v[0:7], v[8:15], v[16:31] cbsz:0 blgp:0
  v_mfma_scale_f32_32x32x64_f8f6f4 v[16:31], v[0:7], v[8:15], 0x4, v32, v33 cbsz:0 blgp:0
  v_mfma_f32_16x16x128_f8f6f4 v[16:19], v[0:7], v[8:15], v[16:19] cbsz:0 blgp:1
  v_mfma_scale_f32_16x16x128_f8f6f4 v[16:19], v[0:7], v[8:15], v[16:19], v20, v21 cbsz:0 blgp:1
  v_mfma_f32_32x32x64_f8f6f4 v[16:31], v[0:7], v[8:15], v[16:31] cbsz:0 blgp:1
  v_mfma_scale_f32_32x32x64_f8f6f4 v[16:31], v[0:7], v[8:15], 0x4, v32, v33 cbsz:0 blgp:1
  v_mfma_f32_16x16x128_f8f6f4 v[14:17], v[0:7], v[8:13], v[14:17] cbsz:0 blgp:2
  v_mfma_scale_f32_16x16x128_f8f6f4 v[14:17], v[0:7], v[8:13], v[14:17], v18, v19 cbsz:0 blgp:2
  v_mfma_f32_32x32x64_f8f6f4 v[14:29], v[0:7], v[8:13], v[14:29] cbsz:0 blgp:2
  v_mfma_scale_f32_32x32x64_f8f6f4 v[14:29], v[0:7], v[8:13], 0x4, v30, v31 cbsz:0 blgp:2
  v_mfma_f32_16x16x128_f8f6f4 v[14:17], v[0:7], v[8:13], v[14:17] cbsz:0 blgp:3
  v_mfma_scale_f32_16x16x128_f8f6f4 v[14:17], v[0:7], v[8:13], v[14:17], v18, v19 cbsz:0 blgp:3
  v_mfma_f32_32x32x64_f8f6f4 v[14:29], v[0:7], v[8:13], v[14:29] cbsz:0 blgp:3
  v_mfma_scale_f32_32x32x64_f8f6f4 v[14:29], v[0:7], v[8:13], 0x4, v30, v31 cbsz:0 blgp:3
  v_mfma_f32_16x16x128_f8f6f4 v[12:15], v[0:7], v[8:11], v[12:15] cbsz:0 blgp:4
  v_mfma_scale_f32_16x16x128_f8f6f4 v[12:15], v[0:7], v[8:11], v[12:15], v16, v17 cbsz:0 blgp:4
  v_mfma_f32_32x32x64_f8f6f4 v[12:27], v[0:7], v[8:11], v[12:27] cbsz:0 blgp:4
  v_mfma_scale_f32_32x32x64_f8f6f4 v[12:27], v[0:7], v[8:11], 0x4, v28, v29 cbsz:0 blgp:4
  v_mfma_f32_16x16x128_f8f6f4 v[16:19], v[0:7], v[8:15], v[16:19] cbsz:1 blgp:0
  v_mfma_scale_f32_16x16x128_f8f6f4 v[16:19], v[0:7], v[8:15], v[16:19], v20, v21 cbsz:1 blgp:0
  v_mfma_f32_32x32x64_f8f6f4 v[16:31], v[0:7], v[8:15], v[16:31] cbsz:1 blgp:0
  v_mfma_scale_f32_32x32x64_f8f6f4 v[16:31], v[0:7], v[8:15], 0x4, v32, v33 cbsz:1 blgp:0
  v_mfma_f32_16x16x128_f8f6f4 v[16:19], v[0:7], v[8:15], v[16:19] cbsz:1 blgp:1
  v_mfma_scale_f32_16x16x128_f8f6f4 v[16:19], v[0:7], v[8:15], v[16:19], v20, v21 cbsz:1 blgp:1
  v_mfma_f32_32x32x64_f8f6f4 v[16:31], v[0:7], v[8:15], v[16:31] cbsz:1 blgp:1
  v_mfma_scale_f32_32x32x64_f8f6f4 v[16:31], v[0:7], v[8:15], 0x4, v32, v33 cbsz:1 blgp:1
  v_mfma_f32_16x16x128_f8f6f4 v[14:17], v[0:7], v[8:13], v[14:17] cbsz:1 blgp:2
  v_mfma_scale_f32_16x16x128_f8f6f4 v[14:17], v[0:7], v[8:13], v[14:17], v18, v19 cbsz:1 blgp:2
  v_mfma_f32_32x32x64_f8f6f4 v[14:29], v[0:7], v[8:13], v[14:29] cbsz:1 blgp:2
  v_mfma_scale_f32_32x32x64_f8f6f4 v[14:29], v[0:7], v[8:13], 0x4, v30, v31 cbsz:1 blgp:2
  v_mfma_f32_16x16x128_f8f6f4 v[14:17], v[0:7], v[8:13], v[14:17] cbsz:1 blgp:3
  v_mfma_scale_f32_16x16x128_f8f6f4 v[14:17], v[0:7], v[8:13], v[14:17], v18, v19 cbsz:1 blgp:3
  v_mfma_f32_32x32x64_f8f6f4 v[14:29], v[0:7], v[8:13], v[14:29] cbsz:1 blgp:3
  v_mfma_scale_f32_32x32x64_f8f6f4 v[14:29], v[0:7], v[8:13], 0x4, v30, v31 cbsz:1 blgp:3
  v_mfma_f32_16x16x128_f8f6f4 v[12:15], v[0:7], v[8:11], v[12:15] cbsz:1 blgp:4
  v_mfma_scale_f32_16x16x128_f8f6f4 v[12:15], v[0:7], v[8:11], v[12:15], v16, v17 cbsz:1 blgp:4
  v_mfma_f32_32x32x64_f8f6f4 v[12:27], v[0:7], v[8:11], v[12:27] cbsz:1 blgp:4
  v_mfma_scale_f32_32x32x64_f8f6f4 v[12:27], v[0:7], v[8:11], 0x4, v28, v29 cbsz:1 blgp:4
  v_mfma_f32_16x16x128_f8f6f4 v[14:17], v[0:5], v[6:13], v[14:17] cbsz:2 blgp:0
  v_mfma_scale_f32_16x16x128_f8f6f4 v[14:17], v[0:5], v[6:13], v[14:17], v18, v19 cbsz:2 blgp:0
  v_mfma_f32_32x32x64_f8f6f4 v[14:29], v[0:5], v[6:13], v[14:29] cbsz:2 blgp:0
  v_mfma_scale_f32_32x32x64_f8f6f4 v[14:29], v[0:5], v[6:13], 0x4, v30, v31 cbsz:2 blgp:0
  v_mfma_f32_16x16x128_f8f6f4 v[14:17], v[0:5], v[6:13], v[14:17] cbsz:2 blgp:1
  v_mfma_scale_f32_16x16x128_f8f6f4 v[14:17], v[0:5], v[6:13], v[14:17], v18, v19 cbsz:2 blgp:1
  v_mfma_f32_32x32x64_f8f6f4 v[14:29], v[0:5], v[6:13], v[14:29] cbsz:2 blgp:1
  v_mfma_scale_f32_32x32x64_f8f6f4 v[14:29], v[0:5], v[6:13], 0x4, v30, v31 cbsz:2 blgp:1
  v_mfma_f32_16x16x128_f8f6f4 v[12:15], v[0:5], v[6:11], v[12:15] cbsz:2 blgp:2
  v_mfma_scale_f32_16x16x128_f8f6f4 v[12:15], v[0:5], v[6:11], v[12:15], v16, v17 cbsz:2 blgp:2
  v_mfma_f32_32x32x64_f8f6f4 v[12:27], v[0:5], v[6:11], v[12:27] cbsz:2 blgp:2
  v_mfma_scale_f32_32x32x64_f8f6f4 v[12:27], v[0:5], v[6:11], 0x4, v28, v29 cbsz:2 blgp:2
  v_mfma_f32_16x16x128_f8f6f4 v[12:15], v[0:5], v[6:11], v[12:15] cbsz:2 blgp:3
  v_mfma_scale_f32_16x16x128_f8f6f4 v[12:15], v[0:5], v[6:11], v[12:15], v16, v17 cbsz:2 blgp:3
  v_mfma_f32_32x32x64_f8f6f4 v[12:27], v[0:5], v[6:11], v[12:27] cbsz:2 blgp:3
  v_mfma_scale_f32_32x32x64_f8f6f4 v[12:27], v[0:5], v[6:11], 0x4, v28, v29 cbsz:2 blgp:3
  v_mfma_f32_16x16x128_f8f6f4 v[10:13], v[0:5], v[6:9], v[10:13] cbsz:2 blgp:4
  v_mfma_scale_f32_16x16x128_f8f6f4 v[10:13], v[0:5], v[6:9], v[10:13], v14, v15 cbsz:2 blgp:4
  v_mfma_f32_32x32x64_f8f6f4 v[10:25], v[0:5], v[6:9], v[10:25] cbsz:2 blgp:4
  v_mfma_scale_f32_32x32x64_f8f6f4 v[10:25], v[0:5], v[6:9], 0x4, v26, v27 cbsz:2 blgp:4
  v_mfma_f32_16x16x128_f8f6f4 v[14:17], v[0:5], v[6:13], v[14:17] cbsz:3 blgp:0
  v_mfma_scale_f32_16x16x128_f8f6f4 v[14:17], v[0:5], v[6:13], v[14:17], v18, v19 cbsz:3 blgp:0
  v_mfma_f32_32x32x64_f8f6f4 v[14:29], v[0:5], v[6:13], v[14:29] cbsz:3 blgp:0
  v_mfma_scale_f32_32x32x64_f8f6f4 v[14:29], v[0:5], v[6:13], 0x4, v30, v31 cbsz:3 blgp:0
  v_mfma_f32_16x16x128_f8f6f4 v[14:17], v[0:5], v[6:13], v[14:17] cbsz:3 blgp:1
  v_mfma_scale_f32_16x16x128_f8f6f4 v[14:17], v[0:5], v[6:13], v[14:17], v18, v19 cbsz:3 blgp:1
  v_mfma_f32_32x32x64_f8f6f4 v[14:29], v[0:5], v[6:13], v[14:29] cbsz:3 blgp:1
  v_mfma_scale_f32_32x32x64_f8f6f4 v[14:29], v[0:5], v[6:13], 0x4, v30, v31 cbsz:3 blgp:1
  v_mfma_f32_16x16x128_f8f6f4 v[12:15], v[0:5], v[6:11], v[12:15] cbsz:3 blgp:2
  v_mfma_scale_f32_16x16x128_f8f6f4 v[12:15], v[0:5], v[6:11], v[12:15], v16, v17 cbsz:3 blgp:2
  v_mfma_f32_32x32x64_f8f6f4 v[12:27], v[0:5], v[6:11], v[12:27] cbsz:3 blgp:2
  v_mfma_scale_f32_32x32x64_f8f6f4 v[12:27], v[0:5], v[6:11], 0x4, v28, v29 cbsz:3 blgp:2
  v_mfma_f32_16x16x128_f8f6f4 v[12:15], v[0:5], v[6:11], v[12:15] cbsz:3 blgp:3
  v_mfma_scale_f32_16x16x128_f8f6f4 v[12:15], v[0:5], v[6:11], v[12:15], v16, v17 cbsz:3 blgp:3
  v_mfma_f32_32x32x64_f8f6f4 v[12:27], v[0:5], v[6:11], v[12:27] cbsz:3 blgp:3
  v_mfma_scale_f32_32x32x64_f8f6f4 v[12:27], v[0:5], v[6:11], 0x4, v28, v29 cbsz:3 blgp:3
  v_mfma_f32_16x16x128_f8f6f4 v[10:13], v[0:5], v[6:9], v[10:13] cbsz:3 blgp:4
  v_mfma_scale_f32_16x16x128_f8f6f4 v[10:13], v[0:5], v[6:9], v[10:13], v14, v15 cbsz:3 blgp:4
  v_mfma_f32_32x32x64_f8f6f4 v[10:25], v[0:5], v[6:9], v[10:25] cbsz:3 blgp:4
  v_mfma_scale_f32_32x32x64_f8f6f4 v[10:25], v[0:5], v[6:9], 0x4, v26, v27 cbsz:3 blgp:4
  v_mfma_f32_16x16x128_f8f6f4 v[12:15], v[0:3], v[4:11], v[12:15] cbsz:4 blgp:0
  v_mfma_scale_f32_16x16x128_f8f6f4 v[12:15], v[0:3], v[4:11], v[12:15], v16, v17 cbsz:4 blgp:0
  v_mfma_f32_32x32x64_f8f6f4 v[12:27], v[0:3], v[4:11], v[12:27] cbsz:4 blgp:0
  v_mfma_scale_f32_32x32x64_f8f6f4 v[12:27], v[0:3], v[4:11], 0x4, v28, v29 cbsz:4 blgp:0
  v_mfma_f32_16x16x128_f8f6f4 v[12:15], v[0:3], v[4:11], v[12:15] cbsz:4 blgp:1
  v_mfma_scale_f32_16x16x128_f8f6f4 v[12:15], v[0:3], v[4:11], v[12:15], v16, v17 cbsz:4 blgp:1
  v_mfma_f32_32x32x64_f8f6f4 v[12:27], v[0:3], v[4:11], v[12:27] cbsz:4 blgp:1
  v_mfma_scale_f32_32x32x64_f8f6f4 v[12:27], v[0:3], v[4:11], 0x4, v28, v29 cbsz:4 blgp:1
  v_mfma_f32_16x16x128_f8f6f4 v[10:13], v[0:3], v[4:9], v[10:13] cbsz:4 blgp:2
  v_mfma_scale_f32_16x16x128_f8f6f4 v[10:13], v[0:3], v[4:9], v[10:13], v14, v15 cbsz:4 blgp:2
  v_mfma_f32_32x32x64_f8f6f4 v[10:25], v[0:3], v[4:9], v[10:25] cbsz:4 blgp:2
  v_mfma_scale_f32_32x32x64_f8f6f4 v[10:25], v[0:3], v[4:9], 0x4, v26, v27 cbsz:4 blgp:2
  v_mfma_f32_16x16x128_f8f6f4 v[10:13], v[0:3], v[4:9], v[10:13] cbsz:4 blgp:3
  v_mfma_scale_f32_16x16x128_f8f6f4 v[10:13], v[0:3], v[4:9], v[10:13], v14, v15 cbsz:4 blgp:3
  v_mfma_f32_32x32x64_f8f6f4 v[10:25], v[0:3], v[4:9], v[10:25] cbsz:4 blgp:3
  v_mfma_scale_f32_32x32x64_f8f6f4 v[10:25], v[0:3], v[4:9], 0x4, v26, v27 cbsz:4 blgp:3
  v_mfma_f32_16x16x128_f8f6f4 v[8:11], v[0:3], v[4:7], v[8:11] cbsz:4 blgp:4
  v_mfma_scale_f32_16x16x128_f8f6f4 v[8:11], v[0:3], v[4:7], v[8:11], v12, v13 cbsz:4 blgp:4
  v_mfma_f32_32x32x64_f8f6f4 v[8:23], v[0:3], v[4:7], v[8:23] cbsz:4 blgp:4
  v_mfma_scale_f32_32x32x64_f8f6f4 v[8:23], v[0:3], v[4:7], 0x4, v24, v25 cbsz:4 blgp:4
  s_endpgm
.rodata
.p2align 6
.amdhsa_kernel f8f6f4_format_test
  .amdhsa_next_free_sgpr 0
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
- .name: 'f8f6f4_format_test'
  .symbol: f8f6f4_format_test.kd
  .kernarg_segment_size: 0
  .group_segment_fixed_size: 0
  .private_segment_fixed_size: 0
  .kernarg_segment_align: 4
  .wavefront_size: 64
  .sgpr_count: 0
  .vgpr_count: 34
  .agpr_count: 0
  .max_flat_workgroup_size: 64
.end_amdgpu_metadata

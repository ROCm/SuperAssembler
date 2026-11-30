
// Copyright Advanced Micro Devices, Inc.
// SPDX-License-Identifier: MIT
// THIS FILE IS GENERATED. DO NOT MODIFY MANUALLY!

.text
.globl write_b32_lds
.p2align 8
.type write_b32_lds,@function
  write_b32_lds:
  s_load_dword s3, s[0:1], 0x0
  s_waitcnt lgkmcnt(0)
  v_mov_b32 v2, s3
  v_mov_b32 v3, s3
  v_mov_b32 v4, s3
  v_mov_b32 v5, s3
  v_lshlrev_b32 v1, 0x4, v0
  ds_write_b128 v1, v[2:5] offset:0
  ds_write_b128 v1, v[2:5] offset:1024
  ds_write_b128 v1, v[2:5] offset:2048
  ds_write_b128 v1, v[2:5] offset:3072
  ds_write_b128 v1, v[2:5] offset:4096
  ds_write_b128 v1, v[2:5] offset:5120
  ds_write_b128 v1, v[2:5] offset:6144
  ds_write_b128 v1, v[2:5] offset:7168
  ds_write_b128 v1, v[2:5] offset:8192
  ds_write_b128 v1, v[2:5] offset:9216
  ds_write_b128 v1, v[2:5] offset:10240
  ds_write_b128 v1, v[2:5] offset:11264
  ds_write_b128 v1, v[2:5] offset:12288
  ds_write_b128 v1, v[2:5] offset:13312
  ds_write_b128 v1, v[2:5] offset:14336
  ds_write_b128 v1, v[2:5] offset:15360
  ds_write_b128 v1, v[2:5] offset:16384
  ds_write_b128 v1, v[2:5] offset:17408
  ds_write_b128 v1, v[2:5] offset:18432
  ds_write_b128 v1, v[2:5] offset:19456
  ds_write_b128 v1, v[2:5] offset:20480
  ds_write_b128 v1, v[2:5] offset:21504
  ds_write_b128 v1, v[2:5] offset:22528
  ds_write_b128 v1, v[2:5] offset:23552
  ds_write_b128 v1, v[2:5] offset:24576
  ds_write_b128 v1, v[2:5] offset:25600
  ds_write_b128 v1, v[2:5] offset:26624
  ds_write_b128 v1, v[2:5] offset:27648
  ds_write_b128 v1, v[2:5] offset:28672
  ds_write_b128 v1, v[2:5] offset:29696
  ds_write_b128 v1, v[2:5] offset:30720
  ds_write_b128 v1, v[2:5] offset:31744
  ds_write_b128 v1, v[2:5] offset:32768
  ds_write_b128 v1, v[2:5] offset:33792
  ds_write_b128 v1, v[2:5] offset:34816
  ds_write_b128 v1, v[2:5] offset:35840
  ds_write_b128 v1, v[2:5] offset:36864
  ds_write_b128 v1, v[2:5] offset:37888
  ds_write_b128 v1, v[2:5] offset:38912
  ds_write_b128 v1, v[2:5] offset:39936
  ds_write_b128 v1, v[2:5] offset:40960
  ds_write_b128 v1, v[2:5] offset:41984
  ds_write_b128 v1, v[2:5] offset:43008
  ds_write_b128 v1, v[2:5] offset:44032
  ds_write_b128 v1, v[2:5] offset:45056
  ds_write_b128 v1, v[2:5] offset:46080
  ds_write_b128 v1, v[2:5] offset:47104
  ds_write_b128 v1, v[2:5] offset:48128
  ds_write_b128 v1, v[2:5] offset:49152
  ds_write_b128 v1, v[2:5] offset:50176
  ds_write_b128 v1, v[2:5] offset:51200
  ds_write_b128 v1, v[2:5] offset:52224
  ds_write_b128 v1, v[2:5] offset:53248
  ds_write_b128 v1, v[2:5] offset:54272
  ds_write_b128 v1, v[2:5] offset:55296
  ds_write_b128 v1, v[2:5] offset:56320
  ds_write_b128 v1, v[2:5] offset:57344
  ds_write_b128 v1, v[2:5] offset:58368
  ds_write_b128 v1, v[2:5] offset:59392
  ds_write_b128 v1, v[2:5] offset:60416
  ds_write_b128 v1, v[2:5] offset:61440
  ds_write_b128 v1, v[2:5] offset:62464
  ds_write_b128 v1, v[2:5] offset:63488
  ds_write_b128 v1, v[2:5] offset:64512
  v_add_u32 v1, 0x10000, v1
  ds_write_b128 v1, v[2:5] offset:0
  ds_write_b128 v1, v[2:5] offset:1024
  ds_write_b128 v1, v[2:5] offset:2048
  ds_write_b128 v1, v[2:5] offset:3072
  ds_write_b128 v1, v[2:5] offset:4096
  ds_write_b128 v1, v[2:5] offset:5120
  ds_write_b128 v1, v[2:5] offset:6144
  ds_write_b128 v1, v[2:5] offset:7168
  ds_write_b128 v1, v[2:5] offset:8192
  ds_write_b128 v1, v[2:5] offset:9216
  ds_write_b128 v1, v[2:5] offset:10240
  ds_write_b128 v1, v[2:5] offset:11264
  ds_write_b128 v1, v[2:5] offset:12288
  ds_write_b128 v1, v[2:5] offset:13312
  ds_write_b128 v1, v[2:5] offset:14336
  ds_write_b128 v1, v[2:5] offset:15360
  ds_write_b128 v1, v[2:5] offset:16384
  ds_write_b128 v1, v[2:5] offset:17408
  ds_write_b128 v1, v[2:5] offset:18432
  ds_write_b128 v1, v[2:5] offset:19456
  ds_write_b128 v1, v[2:5] offset:20480
  ds_write_b128 v1, v[2:5] offset:21504
  ds_write_b128 v1, v[2:5] offset:22528
  ds_write_b128 v1, v[2:5] offset:23552
  ds_write_b128 v1, v[2:5] offset:24576
  ds_write_b128 v1, v[2:5] offset:25600
  ds_write_b128 v1, v[2:5] offset:26624
  ds_write_b128 v1, v[2:5] offset:27648
  ds_write_b128 v1, v[2:5] offset:28672
  ds_write_b128 v1, v[2:5] offset:29696
  ds_write_b128 v1, v[2:5] offset:30720
  ds_write_b128 v1, v[2:5] offset:31744
  ds_write_b128 v1, v[2:5] offset:32768
  ds_write_b128 v1, v[2:5] offset:33792
  ds_write_b128 v1, v[2:5] offset:34816
  ds_write_b128 v1, v[2:5] offset:35840
  ds_write_b128 v1, v[2:5] offset:36864
  ds_write_b128 v1, v[2:5] offset:37888
  ds_write_b128 v1, v[2:5] offset:38912
  ds_write_b128 v1, v[2:5] offset:39936
  ds_write_b128 v1, v[2:5] offset:40960
  ds_write_b128 v1, v[2:5] offset:41984
  ds_write_b128 v1, v[2:5] offset:43008
  ds_write_b128 v1, v[2:5] offset:44032
  ds_write_b128 v1, v[2:5] offset:45056
  ds_write_b128 v1, v[2:5] offset:46080
  ds_write_b128 v1, v[2:5] offset:47104
  ds_write_b128 v1, v[2:5] offset:48128
  ds_write_b128 v1, v[2:5] offset:49152
  ds_write_b128 v1, v[2:5] offset:50176
  ds_write_b128 v1, v[2:5] offset:51200
  ds_write_b128 v1, v[2:5] offset:52224
  ds_write_b128 v1, v[2:5] offset:53248
  ds_write_b128 v1, v[2:5] offset:54272
  ds_write_b128 v1, v[2:5] offset:55296
  ds_write_b128 v1, v[2:5] offset:56320
  ds_write_b128 v1, v[2:5] offset:57344
  ds_write_b128 v1, v[2:5] offset:58368
  ds_write_b128 v1, v[2:5] offset:59392
  ds_write_b128 v1, v[2:5] offset:60416
  ds_write_b128 v1, v[2:5] offset:61440
  ds_write_b128 v1, v[2:5] offset:62464
  ds_write_b128 v1, v[2:5] offset:63488
  ds_write_b128 v1, v[2:5] offset:64512
  v_add_u32 v1, 0x10000, v1
  ds_write_b128 v1, v[2:5] offset:0
  ds_write_b128 v1, v[2:5] offset:1024
  ds_write_b128 v1, v[2:5] offset:2048
  ds_write_b128 v1, v[2:5] offset:3072
  ds_write_b128 v1, v[2:5] offset:4096
  ds_write_b128 v1, v[2:5] offset:5120
  ds_write_b128 v1, v[2:5] offset:6144
  ds_write_b128 v1, v[2:5] offset:7168
  ds_write_b128 v1, v[2:5] offset:8192
  ds_write_b128 v1, v[2:5] offset:9216
  ds_write_b128 v1, v[2:5] offset:10240
  ds_write_b128 v1, v[2:5] offset:11264
  ds_write_b128 v1, v[2:5] offset:12288
  ds_write_b128 v1, v[2:5] offset:13312
  ds_write_b128 v1, v[2:5] offset:14336
  ds_write_b128 v1, v[2:5] offset:15360
  ds_write_b128 v1, v[2:5] offset:16384
  ds_write_b128 v1, v[2:5] offset:17408
  ds_write_b128 v1, v[2:5] offset:18432
  ds_write_b128 v1, v[2:5] offset:19456
  ds_write_b128 v1, v[2:5] offset:20480
  ds_write_b128 v1, v[2:5] offset:21504
  ds_write_b128 v1, v[2:5] offset:22528
  ds_write_b128 v1, v[2:5] offset:23552
  ds_write_b128 v1, v[2:5] offset:24576
  ds_write_b128 v1, v[2:5] offset:25600
  ds_write_b128 v1, v[2:5] offset:26624
  ds_write_b128 v1, v[2:5] offset:27648
  ds_write_b128 v1, v[2:5] offset:28672
  ds_write_b128 v1, v[2:5] offset:29696
  ds_write_b128 v1, v[2:5] offset:30720
  ds_write_b128 v1, v[2:5] offset:31744
  s_waitcnt lgkmcnt(0)
  s_endpgm
.rodata
.p2align 6
.amdhsa_kernel write_b32_lds
  .amdhsa_next_free_sgpr 4
  .amdhsa_next_free_vgpr 8
  .amdhsa_accum_offset 8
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
- .name: 'write_b32_lds'
  .symbol: write_b32_lds.kd
  .kernarg_segment_size: 4
  .group_segment_fixed_size: 163840
  .private_segment_fixed_size: 0
  .kernarg_segment_align: 4
  .wavefront_size: 64
  .sgpr_count: 4
  .vgpr_count: 6
  .agpr_count: 0
  .max_flat_workgroup_size: 64
  .args:
  - .name: 'value'
    .size: 4
    .value_kind: by_value
    .offset: 0
.end_amdgpu_metadata


// Copyright Advanced Micro Devices, Inc.
// SPDX-License-Identifier: MIT
// THIS FILE IS GENERATED. DO NOT MODIFY MANUALLY!

.text
.globl gemm_tile_mfma_cdna4
.p2align 8
.type gemm_tile_mfma_cdna4,@function
  gemm_tile_mfma_cdna4:
  s_load_dwordx4 s[8:11], s[0:1], 0x0
  s_load_dwordx4 s[12:15], s[0:1], 0x10
  s_load_dwordx4 s[16:19], s[0:1], 0x20
  s_waitcnt lgkmcnt(0)
  v_readfirstlane_b32 s24, v0
  s_lshr_b32 s24, s24, 0x6
  s_mov_b32 s0, 0x0
  s_mov_b32 s1, s24
  s_mul_i32 s25, s1, 0x1000
  s_lshl_b32 s1, s1, 0x4
  s_add_u32 s20, s0, 0x0
  s_mul_i32 s20, s20, 0x10000
  s_add_u32 s20, s20, s1
  s_add_u32 s21, s0, 0x1
  s_mul_i32 s21, s21, 0x10000
  s_add_u32 s21, s21, s1
  s_add_u32 s22, s0, 0x2
  s_mul_i32 s22, s22, 0x10000
  s_add_u32 s22, s22, s1
  s_add_u32 s23, s0, 0x3
  s_mul_i32 s23, s23, 0x10000
  s_add_u32 s23, s23, s1
  s_lshl_b32 s0, s0, 0xa
  s_add_u32 s25, s25, s0
  s_mov_b32 s0, 0x0
  s_mov_b32 s1, s24
  s_mul_i32 s26, s1, 0x800
  s_lshl_b32 s1, s1, 0x4
  s_add_u32 s5, s0, 0x0
  s_mul_i32 s5, s5, 0x40000
  s_add_u32 s5, s5, s1
  s_add_u32 s6, s0, 0x1
  s_mul_i32 s6, s6, 0x40000
  s_add_u32 s6, s6, s1
  s_lshl_b32 s0, s0, 0xa
  s_add_u32 s26, s26, s0
  v_and_b32 v8, 0x3f, v0
  v_mul_u32_u24 v1, 0x400, v8
  v_mul_u32_u24 v2, 0x1000, v8
  v_bfe_u32 v9, v0, 0x3, 0x1
  v_bfe_u32 v10, v0, 0x5, 0x1
  v_sub_u32 v9, v9, v10
  v_mul_i32_i24 v9, 0x18000, v9
  v_add_u32 v2, v2, v9
  s_mul_i32 s1, s4, 0x10
  s_add_u32 s1, s1, s2
  s_mul_i32 s1, s1, 0x100
  s_mul_i32 s0, s3, 0x40000
  s_add_u32 s20, s20, s0
  s_add_u32 s21, s21, s0
  s_add_u32 s22, s22, s0
  s_add_u32 s23, s23, s0
  s_add_u32 s5, s5, s1
  s_add_u32 s6, s6, s1
  s_mul_i32 s7, s3, 0x100000
  s_add_u32 s7, s7, s1
  s_lshl_b32 s7, s7, 0x1
  v_lshrrev_b32 v8, 0x7, v0
  v_mul_u32_u24 v8, 0x80, v8
  v_lshrrev_b32 v9, 0x6, v0
  v_and_b32 v9, 0x1, v9
  v_mul_u32_u24 v9, 0x80, v9
  v_and_b32 v10, 0xf, v0
  v_add_u32 v8, v8, v10
  v_mul_u32_u24 v7, 0x1000, v8
  v_add_u32 v7, v7, v9
  v_bfe_u32 v11, v0, 0x4, 0x1
  v_mad_u32_u24 v7, v11, 0x10, v7
  v_bfe_u32 v11, v0, 0x5, 0x1
  v_mad_u32_u24 v7, v11, 0x8, v7
  v_lshlrev_b32 v7, 0x1, v7
  v_bfe_u32 v11, v0, 0x4, 0x2
  v_mul_u32_u24 v11, 0x2000, v11
  v_mad_u32_u24 v8, v8, 0x10, v11
  v_mul_u32_u24 v9, 0x80, v9
  v_and_b32 v10, 0x1f, v0
  v_and_b32 v11, 0x20, v0
  v_mad_u32_u24 v10, v11, 0x4, v10
  v_mad_u32_u24 v9, v10, 0x8, v9
  v_add_u32 v3, 0x0, v8
  v_add_u32 v5, 0x8000, v9
  v_add_u32 v4, 0x10000, v8
  v_add_u32 v6, 0x18000, v9
  s_add_u32 m0, s25, 0x0
  buffer_load_dwordx4 v1, s[8:11], s20 offen offset:0 lds
  s_add_u32 m0, s25, 0x3fc0
  buffer_load_dwordx4 v1, s[8:11], s20 offen offset:64 lds
  s_add_u32 m0, s25, 0x400
  buffer_load_dwordx4 v1, s[8:11], s21 offen offset:0 lds
  s_add_u32 m0, s25, 0x43c0
  buffer_load_dwordx4 v1, s[8:11], s21 offen offset:64 lds
  s_add_u32 m0, s25, 0x800
  buffer_load_dwordx4 v1, s[8:11], s22 offen offset:0 lds
  s_add_u32 m0, s25, 0x47c0
  buffer_load_dwordx4 v1, s[8:11], s22 offen offset:64 lds
  s_add_u32 m0, s25, 0xc00
  buffer_load_dwordx4 v1, s[8:11], s23 offen offset:0 lds
  s_add_u32 m0, s25, 0x4bc0
  buffer_load_dwordx4 v1, s[8:11], s23 offen offset:64 lds
  s_add_u32 m0, s26, 0x8000
  buffer_load_dwordx4 v2, s[12:15], s5 offen offset:0 lds
  s_add_u32 m0, s26, 0x9fc0
  buffer_load_dwordx4 v2, s[12:15], s5 offen offset:64 lds
  s_add_u32 m0, s26, 0xbf80
  buffer_load_dwordx4 v2, s[12:15], s5 offen offset:128 lds
  s_add_u32 m0, s26, 0xdf40
  buffer_load_dwordx4 v2, s[12:15], s5 offen offset:192 lds
  s_add_u32 m0, s26, 0x8400
  buffer_load_dwordx4 v2, s[12:15], s6 offen offset:0 lds
  s_add_u32 m0, s26, 0xa3c0
  buffer_load_dwordx4 v2, s[12:15], s6 offen offset:64 lds
  s_add_u32 m0, s26, 0xc380
  buffer_load_dwordx4 v2, s[12:15], s6 offen offset:128 lds
  s_add_u32 m0, s26, 0xe340
  buffer_load_dwordx4 v2, s[12:15], s6 offen offset:192 lds
  s_add_u32 s20, s20, 0x80
  s_add_u32 s21, s21, 0x80
  s_add_u32 s22, s22, 0x80
  s_add_u32 s23, s23, 0x80
  s_add_u32 s5, s5, 0x80000
  s_add_u32 s6, s6, 0x80000
  s_waitcnt vmcnt(0)
  s_barrier
  s_add_u32 m0, s25, 0x10000
  buffer_load_dwordx4 v1, s[8:11], s20 offen offset:0 lds
  s_add_u32 m0, s25, 0x13fc0
  buffer_load_dwordx4 v1, s[8:11], s20 offen offset:64 lds
  s_add_u32 m0, s25, 0x10400
  buffer_load_dwordx4 v1, s[8:11], s21 offen offset:0 lds
  s_add_u32 m0, s25, 0x143c0
  buffer_load_dwordx4 v1, s[8:11], s21 offen offset:64 lds
  s_add_u32 m0, s25, 0x10800
  buffer_load_dwordx4 v1, s[8:11], s22 offen offset:0 lds
  s_add_u32 m0, s25, 0x147c0
  buffer_load_dwordx4 v1, s[8:11], s22 offen offset:64 lds
  s_add_u32 m0, s25, 0x10c00
  buffer_load_dwordx4 v1, s[8:11], s23 offen offset:0 lds
  s_add_u32 m0, s25, 0x14bc0
  buffer_load_dwordx4 v1, s[8:11], s23 offen offset:64 lds
  s_add_u32 m0, s26, 0x18000
  buffer_load_dwordx4 v2, s[12:15], s5 offen offset:0 lds
  s_add_u32 m0, s26, 0x19fc0
  buffer_load_dwordx4 v2, s[12:15], s5 offen offset:64 lds
  s_add_u32 m0, s26, 0x1bf80
  buffer_load_dwordx4 v2, s[12:15], s5 offen offset:128 lds
  s_add_u32 m0, s26, 0x1df40
  buffer_load_dwordx4 v2, s[12:15], s5 offen offset:192 lds
  s_add_u32 m0, s26, 0x18400
  buffer_load_dwordx4 v2, s[12:15], s6 offen offset:0 lds
  s_add_u32 m0, s26, 0x1a3c0
  buffer_load_dwordx4 v2, s[12:15], s6 offen offset:64 lds
  s_add_u32 m0, s26, 0x1c380
  buffer_load_dwordx4 v2, s[12:15], s6 offen offset:128 lds
  s_add_u32 m0, s26, 0x1e340
  buffer_load_dwordx4 v2, s[12:15], s6 offen offset:192 lds
  s_add_u32 s20, s20, 0x80
  s_add_u32 s21, s21, 0x80
  s_add_u32 s22, s22, 0x80
  s_add_u32 s23, s23, 0x80
  s_add_u32 s5, s5, 0x80000
  s_add_u32 s6, s6, 0x80000
  ds_read_b128 v[8:11], v3 offset:0
  ds_read_b128 v[12:15], v3 offset:4096
  ds_read_b64_tr_b8 v[72:73], v5 offset:0
  ds_read_b64_tr_b8 v[74:75], v5 offset:512
  ds_read_b64_tr_b8 v[76:77], v5 offset:256
  ds_read_b64_tr_b8 v[78:79], v5 offset:768
  ds_read_b64_tr_b8 v[80:81], v5 offset:2048
  ds_read_b64_tr_b8 v[82:83], v5 offset:2560
  ds_read_b64_tr_b8 v[84:85], v5 offset:2304
  ds_read_b64_tr_b8 v[86:87], v5 offset:2816
  ds_read_b64_tr_b8 v[88:89], v5 offset:4096
  ds_read_b64_tr_b8 v[90:91], v5 offset:4608
  ds_read_b64_tr_b8 v[92:93], v5 offset:4352
  ds_read_b64_tr_b8 v[94:95], v5 offset:4864
  ds_read_b64_tr_b8 v[96:97], v5 offset:6144
  ds_read_b64_tr_b8 v[98:99], v5 offset:6656
  ds_read_b64_tr_b8 v[100:101], v5 offset:6400
  ds_read_b64_tr_b8 v[102:103], v5 offset:6912
  ds_read_b64_tr_b8 v[104:105], v5 offset:8192
  ds_read_b64_tr_b8 v[106:107], v5 offset:8704
  ds_read_b64_tr_b8 v[108:109], v5 offset:8448
  ds_read_b64_tr_b8 v[110:111], v5 offset:8960
  ds_read_b64_tr_b8 v[112:113], v5 offset:10240
  ds_read_b64_tr_b8 v[114:115], v5 offset:10752
  ds_read_b64_tr_b8 v[116:117], v5 offset:10496
  ds_read_b64_tr_b8 v[118:119], v5 offset:11008
  ds_read_b64_tr_b8 v[120:121], v5 offset:12288
  ds_read_b64_tr_b8 v[122:123], v5 offset:12800
  ds_read_b64_tr_b8 v[124:125], v5 offset:12544
  ds_read_b64_tr_b8 v[126:127], v5 offset:13056
  ds_read_b64_tr_b8 v[128:129], v5 offset:14336
  ds_read_b64_tr_b8 v[130:131], v5 offset:14848
  ds_read_b64_tr_b8 v[132:133], v5 offset:14592
  ds_read_b64_tr_b8 v[134:135], v5 offset:15104
  ds_read_b128 v[16:19], v3 offset:256
  ds_read_b128 v[20:23], v3 offset:4352
  ds_read_b128 v[24:27], v3 offset:512
  ds_read_b128 v[28:31], v3 offset:4608
  ds_read_b128 v[32:35], v3 offset:768
  ds_read_b128 v[36:39], v3 offset:4864
  ds_read_b128 v[40:43], v3 offset:1024
  ds_read_b128 v[44:47], v3 offset:5120
  ds_read_b128 v[48:51], v3 offset:1280
  ds_read_b128 v[52:55], v3 offset:5376
  ds_read_b128 v[56:59], v3 offset:1536
  ds_read_b128 v[60:63], v3 offset:5632
  s_waitcnt lgkmcnt(14)
  v_mfma_f32_16x16x128_f8f6f4 acc[0:3], v[72:79], v[8:15], 0x0 cbsz:0 blgp:0
  ds_read_b128 v[64:67], v3 offset:1792
  ds_read_b128 v[68:71], v3 offset:5888
  v_mfma_f32_16x16x128_f8f6f4 acc[4:7], v[80:87], v[8:15], 0x0 cbsz:0 blgp:0
  v_mfma_f32_16x16x128_f8f6f4 acc[8:11], v[88:95], v[8:15], 0x0 cbsz:0 blgp:0
  v_mfma_f32_16x16x128_f8f6f4 acc[12:15], v[96:103], v[8:15], 0x0 cbsz:0 blgp:0
  v_mfma_f32_16x16x128_f8f6f4 acc[16:19], v[104:111], v[8:15], 0x0 cbsz:0 blgp:0
  v_mfma_f32_16x16x128_f8f6f4 acc[20:23], v[112:119], v[8:15], 0x0 cbsz:0 blgp:0
  v_mfma_f32_16x16x128_f8f6f4 acc[24:27], v[120:127], v[8:15], 0x0 cbsz:0 blgp:0
  s_waitcnt lgkmcnt(14)
  v_mfma_f32_16x16x128_f8f6f4 acc[28:31], v[128:135], v[8:15], 0x0 cbsz:0 blgp:0
  s_waitcnt lgkmcnt(0) & vmcnt(0)
  s_barrier
  s_add_u32 m0, s25, 0x0
  v_mfma_f32_16x16x128_f8f6f4 acc[32:35], v[72:79], v[16:23], 0x0 cbsz:0 blgp:0
  buffer_load_dwordx4 v1, s[8:11], s20 offen offset:0 lds
  ds_read_b128 v[8:11], v4 offset:0
  ds_read_b128 v[12:15], v4 offset:4096
  s_add_u32 m0, s25, 0x3fc0
  v_mfma_f32_16x16x128_f8f6f4 acc[36:39], v[80:87], v[16:23], 0x0 cbsz:0 blgp:0
  buffer_load_dwordx4 v1, s[8:11], s20 offen offset:64 lds
  s_add_u32 m0, s25, 0x400
  v_mfma_f32_16x16x128_f8f6f4 acc[40:43], v[88:95], v[16:23], 0x0 cbsz:0 blgp:0
  buffer_load_dwordx4 v1, s[8:11], s21 offen offset:0 lds
  s_add_u32 m0, s25, 0x43c0
  v_mfma_f32_16x16x128_f8f6f4 acc[44:47], v[96:103], v[16:23], 0x0 cbsz:0 blgp:0
  buffer_load_dwordx4 v1, s[8:11], s21 offen offset:64 lds
  s_add_u32 m0, s25, 0x800
  v_mfma_f32_16x16x128_f8f6f4 acc[48:51], v[104:111], v[16:23], 0x0 cbsz:0 blgp:0
  buffer_load_dwordx4 v1, s[8:11], s22 offen offset:0 lds
  s_add_u32 m0, s25, 0x47c0
  v_mfma_f32_16x16x128_f8f6f4 acc[52:55], v[112:119], v[16:23], 0x0 cbsz:0 blgp:0
  buffer_load_dwordx4 v1, s[8:11], s22 offen offset:64 lds
  s_add_u32 m0, s25, 0xc00
  v_mfma_f32_16x16x128_f8f6f4 acc[56:59], v[120:127], v[16:23], 0x0 cbsz:0 blgp:0
  buffer_load_dwordx4 v1, s[8:11], s23 offen offset:0 lds
  s_add_u32 m0, s25, 0x4bc0
  v_mfma_f32_16x16x128_f8f6f4 acc[60:63], v[128:135], v[16:23], 0x0 cbsz:0 blgp:0
  buffer_load_dwordx4 v1, s[8:11], s23 offen offset:64 lds
  s_add_u32 m0, s26, 0x8000
  v_mfma_f32_16x16x128_f8f6f4 acc[64:67], v[72:79], v[24:31], 0x0 cbsz:0 blgp:0
  buffer_load_dwordx4 v2, s[12:15], s5 offen offset:0 lds
  ds_read_b128 v[16:19], v4 offset:256
  ds_read_b128 v[20:23], v4 offset:4352
  s_add_u32 m0, s26, 0x9fc0
  v_mfma_f32_16x16x128_f8f6f4 acc[68:71], v[80:87], v[24:31], 0x0 cbsz:0 blgp:0
  buffer_load_dwordx4 v2, s[12:15], s5 offen offset:64 lds
  s_add_u32 m0, s26, 0xbf80
  v_mfma_f32_16x16x128_f8f6f4 acc[72:75], v[88:95], v[24:31], 0x0 cbsz:0 blgp:0
  buffer_load_dwordx4 v2, s[12:15], s5 offen offset:128 lds
  s_add_u32 m0, s26, 0xdf40
  v_mfma_f32_16x16x128_f8f6f4 acc[76:79], v[96:103], v[24:31], 0x0 cbsz:0 blgp:0
  buffer_load_dwordx4 v2, s[12:15], s5 offen offset:192 lds
  s_add_u32 m0, s26, 0x8400
  v_mfma_f32_16x16x128_f8f6f4 acc[80:83], v[104:111], v[24:31], 0x0 cbsz:0 blgp:0
  buffer_load_dwordx4 v2, s[12:15], s6 offen offset:0 lds
  s_add_u32 m0, s26, 0xa3c0
  v_mfma_f32_16x16x128_f8f6f4 acc[84:87], v[112:119], v[24:31], 0x0 cbsz:0 blgp:0
  buffer_load_dwordx4 v2, s[12:15], s6 offen offset:64 lds
  s_add_u32 m0, s26, 0xc380
  v_mfma_f32_16x16x128_f8f6f4 acc[88:91], v[120:127], v[24:31], 0x0 cbsz:0 blgp:0
  buffer_load_dwordx4 v2, s[12:15], s6 offen offset:128 lds
  s_add_u32 m0, s26, 0xe340
  v_mfma_f32_16x16x128_f8f6f4 acc[92:95], v[128:135], v[24:31], 0x0 cbsz:0 blgp:0
  buffer_load_dwordx4 v2, s[12:15], s6 offen offset:192 lds
  s_add_u32 s20, s20, 0x80
  s_add_u32 s21, s21, 0x80
  s_add_u32 s22, s22, 0x80
  s_add_u32 s23, s23, 0x80
  s_add_u32 s5, s5, 0x80000
  s_add_u32 s6, s6, 0x80000
  v_mfma_f32_16x16x128_f8f6f4 acc[96:99], v[72:79], v[32:39], 0x0 cbsz:0 blgp:0
  ds_read_b128 v[24:27], v4 offset:512
  ds_read_b128 v[28:31], v4 offset:4608
  v_mfma_f32_16x16x128_f8f6f4 acc[100:103], v[80:87], v[32:39], 0x0 cbsz:0 blgp:0
  v_mfma_f32_16x16x128_f8f6f4 acc[104:107], v[88:95], v[32:39], 0x0 cbsz:0 blgp:0
  v_mfma_f32_16x16x128_f8f6f4 acc[108:111], v[96:103], v[32:39], 0x0 cbsz:0 blgp:0
  v_mfma_f32_16x16x128_f8f6f4 acc[112:115], v[104:111], v[32:39], 0x0 cbsz:0 blgp:0
  v_mfma_f32_16x16x128_f8f6f4 acc[116:119], v[112:119], v[32:39], 0x0 cbsz:0 blgp:0
  v_mfma_f32_16x16x128_f8f6f4 acc[120:123], v[120:127], v[32:39], 0x0 cbsz:0 blgp:0
  v_mfma_f32_16x16x128_f8f6f4 acc[124:127], v[128:135], v[32:39], 0x0 cbsz:0 blgp:0
  v_mfma_f32_16x16x128_f8f6f4 acc[128:131], v[72:79], v[40:47], 0x0 cbsz:0 blgp:0
  ds_read_b128 v[32:35], v4 offset:768
  ds_read_b128 v[36:39], v4 offset:4864
  v_mfma_f32_16x16x128_f8f6f4 acc[132:135], v[80:87], v[40:47], 0x0 cbsz:0 blgp:0
  v_mfma_f32_16x16x128_f8f6f4 acc[136:139], v[88:95], v[40:47], 0x0 cbsz:0 blgp:0
  v_mfma_f32_16x16x128_f8f6f4 acc[140:143], v[96:103], v[40:47], 0x0 cbsz:0 blgp:0
  v_mfma_f32_16x16x128_f8f6f4 acc[144:147], v[104:111], v[40:47], 0x0 cbsz:0 blgp:0
  v_mfma_f32_16x16x128_f8f6f4 acc[148:151], v[112:119], v[40:47], 0x0 cbsz:0 blgp:0
  v_mfma_f32_16x16x128_f8f6f4 acc[152:155], v[120:127], v[40:47], 0x0 cbsz:0 blgp:0
  v_mfma_f32_16x16x128_f8f6f4 acc[156:159], v[128:135], v[40:47], 0x0 cbsz:0 blgp:0
  v_mfma_f32_16x16x128_f8f6f4 acc[160:163], v[72:79], v[48:55], 0x0 cbsz:0 blgp:0
  ds_read_b128 v[40:43], v4 offset:1024
  ds_read_b128 v[44:47], v4 offset:5120
  v_mfma_f32_16x16x128_f8f6f4 acc[164:167], v[80:87], v[48:55], 0x0 cbsz:0 blgp:0
  v_mfma_f32_16x16x128_f8f6f4 acc[168:171], v[88:95], v[48:55], 0x0 cbsz:0 blgp:0
  v_mfma_f32_16x16x128_f8f6f4 acc[172:175], v[96:103], v[48:55], 0x0 cbsz:0 blgp:0
  v_mfma_f32_16x16x128_f8f6f4 acc[176:179], v[104:111], v[48:55], 0x0 cbsz:0 blgp:0
  v_mfma_f32_16x16x128_f8f6f4 acc[180:183], v[112:119], v[48:55], 0x0 cbsz:0 blgp:0
  v_mfma_f32_16x16x128_f8f6f4 acc[184:187], v[120:127], v[48:55], 0x0 cbsz:0 blgp:0
  v_mfma_f32_16x16x128_f8f6f4 acc[188:191], v[128:135], v[48:55], 0x0 cbsz:0 blgp:0
  v_mfma_f32_16x16x128_f8f6f4 acc[192:195], v[72:79], v[56:63], 0x0 cbsz:0 blgp:0
  ds_read_b128 v[48:51], v4 offset:1280
  ds_read_b128 v[52:55], v4 offset:5376
  v_mfma_f32_16x16x128_f8f6f4 acc[196:199], v[80:87], v[56:63], 0x0 cbsz:0 blgp:0
  v_mfma_f32_16x16x128_f8f6f4 acc[200:203], v[88:95], v[56:63], 0x0 cbsz:0 blgp:0
  v_mfma_f32_16x16x128_f8f6f4 acc[204:207], v[96:103], v[56:63], 0x0 cbsz:0 blgp:0
  v_mfma_f32_16x16x128_f8f6f4 acc[208:211], v[104:111], v[56:63], 0x0 cbsz:0 blgp:0
  v_mfma_f32_16x16x128_f8f6f4 acc[212:215], v[112:119], v[56:63], 0x0 cbsz:0 blgp:0
  v_mfma_f32_16x16x128_f8f6f4 acc[216:219], v[120:127], v[56:63], 0x0 cbsz:0 blgp:0
  v_mfma_f32_16x16x128_f8f6f4 acc[220:223], v[128:135], v[56:63], 0x0 cbsz:0 blgp:0
  v_mfma_f32_16x16x128_f8f6f4 acc[224:227], v[72:79], v[64:71], 0x0 cbsz:0 blgp:0
  ds_read_b128 v[56:59], v4 offset:1536
  ds_read_b128 v[60:63], v4 offset:5632
  v_mfma_f32_16x16x128_f8f6f4 acc[228:231], v[80:87], v[64:71], 0x0 cbsz:0 blgp:0
  ds_read_b64_tr_b8 v[72:73], v6 offset:0
  ds_read_b64_tr_b8 v[74:75], v6 offset:512
  ds_read_b64_tr_b8 v[76:77], v6 offset:256
  ds_read_b64_tr_b8 v[78:79], v6 offset:768
  v_mfma_f32_16x16x128_f8f6f4 acc[232:235], v[88:95], v[64:71], 0x0 cbsz:0 blgp:0
  ds_read_b64_tr_b8 v[80:81], v6 offset:2048
  ds_read_b64_tr_b8 v[82:83], v6 offset:2560
  ds_read_b64_tr_b8 v[84:85], v6 offset:2304
  ds_read_b64_tr_b8 v[86:87], v6 offset:2816
  v_mfma_f32_16x16x128_f8f6f4 acc[236:239], v[96:103], v[64:71], 0x0 cbsz:0 blgp:0
  ds_read_b64_tr_b8 v[88:89], v6 offset:4096
  ds_read_b64_tr_b8 v[90:91], v6 offset:4608
  ds_read_b64_tr_b8 v[92:93], v6 offset:4352
  ds_read_b64_tr_b8 v[94:95], v6 offset:4864
  v_mfma_f32_16x16x128_f8f6f4 acc[240:243], v[104:111], v[64:71], 0x0 cbsz:0 blgp:0
  ds_read_b64_tr_b8 v[96:97], v6 offset:6144
  ds_read_b64_tr_b8 v[98:99], v6 offset:6656
  ds_read_b64_tr_b8 v[100:101], v6 offset:6400
  ds_read_b64_tr_b8 v[102:103], v6 offset:6912
  v_mfma_f32_16x16x128_f8f6f4 acc[244:247], v[112:119], v[64:71], 0x0 cbsz:0 blgp:0
  ds_read_b64_tr_b8 v[104:105], v6 offset:8192
  ds_read_b64_tr_b8 v[106:107], v6 offset:8704
  ds_read_b64_tr_b8 v[108:109], v6 offset:8448
  ds_read_b64_tr_b8 v[110:111], v6 offset:8960
  v_mfma_f32_16x16x128_f8f6f4 acc[248:251], v[120:127], v[64:71], 0x0 cbsz:0 blgp:0
  ds_read_b64_tr_b8 v[112:113], v6 offset:10240
  ds_read_b64_tr_b8 v[114:115], v6 offset:10752
  ds_read_b64_tr_b8 v[116:117], v6 offset:10496
  ds_read_b64_tr_b8 v[118:119], v6 offset:11008
  v_mfma_f32_16x16x128_f8f6f4 acc[252:255], v[128:135], v[64:71], 0x0 cbsz:0 blgp:0
  ds_read_b64_tr_b8 v[120:121], v6 offset:12288
  ds_read_b64_tr_b8 v[122:123], v6 offset:12800
  ds_read_b64_tr_b8 v[124:125], v6 offset:12544
  ds_read_b64_tr_b8 v[126:127], v6 offset:13056
  s_mov_b32 s0, 0x2
  loop:
  s_waitcnt lgkmcnt(14)
  v_mfma_f32_16x16x128_f8f6f4 acc[0:3], v[72:79], v[8:15], acc[0:3] cbsz:0 blgp:0
  ds_read_b64_tr_b8 v[128:129], v6 offset:14336
  ds_read_b64_tr_b8 v[130:131], v6 offset:14848
  ds_read_b64_tr_b8 v[132:133], v6 offset:14592
  ds_read_b64_tr_b8 v[134:135], v6 offset:15104
  ds_read_b128 v[64:67], v4 offset:1792
  ds_read_b128 v[68:71], v4 offset:5888
  v_mfma_f32_16x16x128_f8f6f4 acc[4:7], v[80:87], v[8:15], acc[4:7] cbsz:0 blgp:0
  v_mfma_f32_16x16x128_f8f6f4 acc[8:11], v[88:95], v[8:15], acc[8:11] cbsz:0 blgp:0
  s_waitcnt lgkmcnt(14)
  v_mfma_f32_16x16x128_f8f6f4 acc[12:15], v[96:103], v[8:15], acc[12:15] cbsz:0 blgp:0
  v_mfma_f32_16x16x128_f8f6f4 acc[16:19], v[104:111], v[8:15], acc[16:19] cbsz:0 blgp:0
  s_waitcnt lgkmcnt(10)
  v_mfma_f32_16x16x128_f8f6f4 acc[20:23], v[112:119], v[8:15], acc[20:23] cbsz:0 blgp:0
  s_waitcnt lgkmcnt(6)
  v_mfma_f32_16x16x128_f8f6f4 acc[24:27], v[120:127], v[8:15], acc[24:27] cbsz:0 blgp:0
  s_waitcnt lgkmcnt(2)
  v_mfma_f32_16x16x128_f8f6f4 acc[28:31], v[128:135], v[8:15], acc[28:31] cbsz:0 blgp:0
  s_waitcnt lgkmcnt(0) & vmcnt(0)
  s_barrier
  s_add_u32 m0, s25, 0x10000
  v_mfma_f32_16x16x128_f8f6f4 acc[32:35], v[72:79], v[16:23], acc[32:35] cbsz:0 blgp:0
  buffer_load_dwordx4 v1, s[8:11], s20 offen offset:0 lds
  ds_read_b128 v[8:11], v3 offset:0
  ds_read_b128 v[12:15], v3 offset:4096
  s_add_u32 m0, s25, 0x13fc0
  v_mfma_f32_16x16x128_f8f6f4 acc[36:39], v[80:87], v[16:23], acc[36:39] cbsz:0 blgp:0
  buffer_load_dwordx4 v1, s[8:11], s20 offen offset:64 lds
  s_add_u32 m0, s25, 0x10400
  v_mfma_f32_16x16x128_f8f6f4 acc[40:43], v[88:95], v[16:23], acc[40:43] cbsz:0 blgp:0
  buffer_load_dwordx4 v1, s[8:11], s21 offen offset:0 lds
  s_add_u32 m0, s25, 0x143c0
  v_mfma_f32_16x16x128_f8f6f4 acc[44:47], v[96:103], v[16:23], acc[44:47] cbsz:0 blgp:0
  buffer_load_dwordx4 v1, s[8:11], s21 offen offset:64 lds
  s_add_u32 m0, s25, 0x10800
  v_mfma_f32_16x16x128_f8f6f4 acc[48:51], v[104:111], v[16:23], acc[48:51] cbsz:0 blgp:0
  buffer_load_dwordx4 v1, s[8:11], s22 offen offset:0 lds
  s_add_u32 m0, s25, 0x147c0
  v_mfma_f32_16x16x128_f8f6f4 acc[52:55], v[112:119], v[16:23], acc[52:55] cbsz:0 blgp:0
  buffer_load_dwordx4 v1, s[8:11], s22 offen offset:64 lds
  s_add_u32 m0, s25, 0x10c00
  v_mfma_f32_16x16x128_f8f6f4 acc[56:59], v[120:127], v[16:23], acc[56:59] cbsz:0 blgp:0
  buffer_load_dwordx4 v1, s[8:11], s23 offen offset:0 lds
  s_add_u32 m0, s25, 0x14bc0
  v_mfma_f32_16x16x128_f8f6f4 acc[60:63], v[128:135], v[16:23], acc[60:63] cbsz:0 blgp:0
  buffer_load_dwordx4 v1, s[8:11], s23 offen offset:64 lds
  s_add_u32 m0, s26, 0x18000
  v_mfma_f32_16x16x128_f8f6f4 acc[64:67], v[72:79], v[24:31], acc[64:67] cbsz:0 blgp:0
  buffer_load_dwordx4 v2, s[12:15], s5 offen offset:0 lds
  ds_read_b128 v[16:19], v3 offset:256
  ds_read_b128 v[20:23], v3 offset:4352
  s_add_u32 m0, s26, 0x19fc0
  v_mfma_f32_16x16x128_f8f6f4 acc[68:71], v[80:87], v[24:31], acc[68:71] cbsz:0 blgp:0
  buffer_load_dwordx4 v2, s[12:15], s5 offen offset:64 lds
  s_add_u32 m0, s26, 0x1bf80
  v_mfma_f32_16x16x128_f8f6f4 acc[72:75], v[88:95], v[24:31], acc[72:75] cbsz:0 blgp:0
  buffer_load_dwordx4 v2, s[12:15], s5 offen offset:128 lds
  s_add_u32 m0, s26, 0x1df40
  v_mfma_f32_16x16x128_f8f6f4 acc[76:79], v[96:103], v[24:31], acc[76:79] cbsz:0 blgp:0
  buffer_load_dwordx4 v2, s[12:15], s5 offen offset:192 lds
  s_add_u32 m0, s26, 0x18400
  v_mfma_f32_16x16x128_f8f6f4 acc[80:83], v[104:111], v[24:31], acc[80:83] cbsz:0 blgp:0
  buffer_load_dwordx4 v2, s[12:15], s6 offen offset:0 lds
  s_add_u32 m0, s26, 0x1a3c0
  v_mfma_f32_16x16x128_f8f6f4 acc[84:87], v[112:119], v[24:31], acc[84:87] cbsz:0 blgp:0
  buffer_load_dwordx4 v2, s[12:15], s6 offen offset:64 lds
  s_add_u32 m0, s26, 0x1c380
  v_mfma_f32_16x16x128_f8f6f4 acc[88:91], v[120:127], v[24:31], acc[88:91] cbsz:0 blgp:0
  buffer_load_dwordx4 v2, s[12:15], s6 offen offset:128 lds
  s_add_u32 m0, s26, 0x1e340
  v_mfma_f32_16x16x128_f8f6f4 acc[92:95], v[128:135], v[24:31], acc[92:95] cbsz:0 blgp:0
  buffer_load_dwordx4 v2, s[12:15], s6 offen offset:192 lds
  s_add_u32 s20, s20, 0x80
  s_add_u32 s21, s21, 0x80
  s_add_u32 s22, s22, 0x80
  s_add_u32 s23, s23, 0x80
  s_add_u32 s5, s5, 0x80000
  s_add_u32 s6, s6, 0x80000
  v_mfma_f32_16x16x128_f8f6f4 acc[96:99], v[72:79], v[32:39], acc[96:99] cbsz:0 blgp:0
  ds_read_b128 v[24:27], v3 offset:512
  ds_read_b128 v[28:31], v3 offset:4608
  v_mfma_f32_16x16x128_f8f6f4 acc[100:103], v[80:87], v[32:39], acc[100:103] cbsz:0 blgp:0
  v_mfma_f32_16x16x128_f8f6f4 acc[104:107], v[88:95], v[32:39], acc[104:107] cbsz:0 blgp:0
  v_mfma_f32_16x16x128_f8f6f4 acc[108:111], v[96:103], v[32:39], acc[108:111] cbsz:0 blgp:0
  v_mfma_f32_16x16x128_f8f6f4 acc[112:115], v[104:111], v[32:39], acc[112:115] cbsz:0 blgp:0
  v_mfma_f32_16x16x128_f8f6f4 acc[116:119], v[112:119], v[32:39], acc[116:119] cbsz:0 blgp:0
  v_mfma_f32_16x16x128_f8f6f4 acc[120:123], v[120:127], v[32:39], acc[120:123] cbsz:0 blgp:0
  v_mfma_f32_16x16x128_f8f6f4 acc[124:127], v[128:135], v[32:39], acc[124:127] cbsz:0 blgp:0
  v_mfma_f32_16x16x128_f8f6f4 acc[128:131], v[72:79], v[40:47], acc[128:131] cbsz:0 blgp:0
  ds_read_b128 v[32:35], v3 offset:768
  ds_read_b128 v[36:39], v3 offset:4864
  v_mfma_f32_16x16x128_f8f6f4 acc[132:135], v[80:87], v[40:47], acc[132:135] cbsz:0 blgp:0
  v_mfma_f32_16x16x128_f8f6f4 acc[136:139], v[88:95], v[40:47], acc[136:139] cbsz:0 blgp:0
  v_mfma_f32_16x16x128_f8f6f4 acc[140:143], v[96:103], v[40:47], acc[140:143] cbsz:0 blgp:0
  v_mfma_f32_16x16x128_f8f6f4 acc[144:147], v[104:111], v[40:47], acc[144:147] cbsz:0 blgp:0
  v_mfma_f32_16x16x128_f8f6f4 acc[148:151], v[112:119], v[40:47], acc[148:151] cbsz:0 blgp:0
  v_mfma_f32_16x16x128_f8f6f4 acc[152:155], v[120:127], v[40:47], acc[152:155] cbsz:0 blgp:0
  v_mfma_f32_16x16x128_f8f6f4 acc[156:159], v[128:135], v[40:47], acc[156:159] cbsz:0 blgp:0
  v_mfma_f32_16x16x128_f8f6f4 acc[160:163], v[72:79], v[48:55], acc[160:163] cbsz:0 blgp:0
  ds_read_b128 v[40:43], v3 offset:1024
  ds_read_b128 v[44:47], v3 offset:5120
  v_mfma_f32_16x16x128_f8f6f4 acc[164:167], v[80:87], v[48:55], acc[164:167] cbsz:0 blgp:0
  v_mfma_f32_16x16x128_f8f6f4 acc[168:171], v[88:95], v[48:55], acc[168:171] cbsz:0 blgp:0
  v_mfma_f32_16x16x128_f8f6f4 acc[172:175], v[96:103], v[48:55], acc[172:175] cbsz:0 blgp:0
  v_mfma_f32_16x16x128_f8f6f4 acc[176:179], v[104:111], v[48:55], acc[176:179] cbsz:0 blgp:0
  v_mfma_f32_16x16x128_f8f6f4 acc[180:183], v[112:119], v[48:55], acc[180:183] cbsz:0 blgp:0
  v_mfma_f32_16x16x128_f8f6f4 acc[184:187], v[120:127], v[48:55], acc[184:187] cbsz:0 blgp:0
  v_mfma_f32_16x16x128_f8f6f4 acc[188:191], v[128:135], v[48:55], acc[188:191] cbsz:0 blgp:0
  v_mfma_f32_16x16x128_f8f6f4 acc[192:195], v[72:79], v[56:63], acc[192:195] cbsz:0 blgp:0
  ds_read_b128 v[48:51], v3 offset:1280
  ds_read_b128 v[52:55], v3 offset:5376
  v_mfma_f32_16x16x128_f8f6f4 acc[196:199], v[80:87], v[56:63], acc[196:199] cbsz:0 blgp:0
  v_mfma_f32_16x16x128_f8f6f4 acc[200:203], v[88:95], v[56:63], acc[200:203] cbsz:0 blgp:0
  v_mfma_f32_16x16x128_f8f6f4 acc[204:207], v[96:103], v[56:63], acc[204:207] cbsz:0 blgp:0
  v_mfma_f32_16x16x128_f8f6f4 acc[208:211], v[104:111], v[56:63], acc[208:211] cbsz:0 blgp:0
  v_mfma_f32_16x16x128_f8f6f4 acc[212:215], v[112:119], v[56:63], acc[212:215] cbsz:0 blgp:0
  v_mfma_f32_16x16x128_f8f6f4 acc[216:219], v[120:127], v[56:63], acc[216:219] cbsz:0 blgp:0
  v_mfma_f32_16x16x128_f8f6f4 acc[220:223], v[128:135], v[56:63], acc[220:223] cbsz:0 blgp:0
  v_mfma_f32_16x16x128_f8f6f4 acc[224:227], v[72:79], v[64:71], acc[224:227] cbsz:0 blgp:0
  ds_read_b128 v[56:59], v3 offset:1536
  ds_read_b128 v[60:63], v3 offset:5632
  v_mfma_f32_16x16x128_f8f6f4 acc[228:231], v[80:87], v[64:71], acc[228:231] cbsz:0 blgp:0
  ds_read_b64_tr_b8 v[72:73], v5 offset:0
  ds_read_b64_tr_b8 v[74:75], v5 offset:512
  ds_read_b64_tr_b8 v[76:77], v5 offset:256
  ds_read_b64_tr_b8 v[78:79], v5 offset:768
  v_mfma_f32_16x16x128_f8f6f4 acc[232:235], v[88:95], v[64:71], acc[232:235] cbsz:0 blgp:0
  ds_read_b64_tr_b8 v[80:81], v5 offset:2048
  ds_read_b64_tr_b8 v[82:83], v5 offset:2560
  ds_read_b64_tr_b8 v[84:85], v5 offset:2304
  ds_read_b64_tr_b8 v[86:87], v5 offset:2816
  v_mfma_f32_16x16x128_f8f6f4 acc[236:239], v[96:103], v[64:71], acc[236:239] cbsz:0 blgp:0
  ds_read_b64_tr_b8 v[88:89], v5 offset:4096
  ds_read_b64_tr_b8 v[90:91], v5 offset:4608
  ds_read_b64_tr_b8 v[92:93], v5 offset:4352
  ds_read_b64_tr_b8 v[94:95], v5 offset:4864
  v_mfma_f32_16x16x128_f8f6f4 acc[240:243], v[104:111], v[64:71], acc[240:243] cbsz:0 blgp:0
  ds_read_b64_tr_b8 v[96:97], v5 offset:6144
  ds_read_b64_tr_b8 v[98:99], v5 offset:6656
  ds_read_b64_tr_b8 v[100:101], v5 offset:6400
  ds_read_b64_tr_b8 v[102:103], v5 offset:6912
  v_mfma_f32_16x16x128_f8f6f4 acc[244:247], v[112:119], v[64:71], acc[244:247] cbsz:0 blgp:0
  ds_read_b64_tr_b8 v[104:105], v5 offset:8192
  ds_read_b64_tr_b8 v[106:107], v5 offset:8704
  ds_read_b64_tr_b8 v[108:109], v5 offset:8448
  ds_read_b64_tr_b8 v[110:111], v5 offset:8960
  v_mfma_f32_16x16x128_f8f6f4 acc[248:251], v[120:127], v[64:71], acc[248:251] cbsz:0 blgp:0
  ds_read_b64_tr_b8 v[112:113], v5 offset:10240
  ds_read_b64_tr_b8 v[114:115], v5 offset:10752
  ds_read_b64_tr_b8 v[116:117], v5 offset:10496
  ds_read_b64_tr_b8 v[118:119], v5 offset:11008
  v_mfma_f32_16x16x128_f8f6f4 acc[252:255], v[128:135], v[64:71], acc[252:255] cbsz:0 blgp:0
  ds_read_b64_tr_b8 v[120:121], v5 offset:12288
  ds_read_b64_tr_b8 v[122:123], v5 offset:12800
  ds_read_b64_tr_b8 v[124:125], v5 offset:12544
  ds_read_b64_tr_b8 v[126:127], v5 offset:13056
  s_waitcnt lgkmcnt(14)
  v_mfma_f32_16x16x128_f8f6f4 acc[0:3], v[72:79], v[8:15], acc[0:3] cbsz:0 blgp:0
  ds_read_b64_tr_b8 v[128:129], v5 offset:14336
  ds_read_b64_tr_b8 v[130:131], v5 offset:14848
  ds_read_b64_tr_b8 v[132:133], v5 offset:14592
  ds_read_b64_tr_b8 v[134:135], v5 offset:15104
  ds_read_b128 v[64:67], v3 offset:1792
  ds_read_b128 v[68:71], v3 offset:5888
  v_mfma_f32_16x16x128_f8f6f4 acc[4:7], v[80:87], v[8:15], acc[4:7] cbsz:0 blgp:0
  v_mfma_f32_16x16x128_f8f6f4 acc[8:11], v[88:95], v[8:15], acc[8:11] cbsz:0 blgp:0
  s_waitcnt lgkmcnt(14)
  v_mfma_f32_16x16x128_f8f6f4 acc[12:15], v[96:103], v[8:15], acc[12:15] cbsz:0 blgp:0
  v_mfma_f32_16x16x128_f8f6f4 acc[16:19], v[104:111], v[8:15], acc[16:19] cbsz:0 blgp:0
  s_waitcnt lgkmcnt(10)
  v_mfma_f32_16x16x128_f8f6f4 acc[20:23], v[112:119], v[8:15], acc[20:23] cbsz:0 blgp:0
  s_waitcnt lgkmcnt(6)
  v_mfma_f32_16x16x128_f8f6f4 acc[24:27], v[120:127], v[8:15], acc[24:27] cbsz:0 blgp:0
  s_waitcnt lgkmcnt(2)
  v_mfma_f32_16x16x128_f8f6f4 acc[28:31], v[128:135], v[8:15], acc[28:31] cbsz:0 blgp:0
  s_waitcnt lgkmcnt(0) & vmcnt(0)
  s_barrier
  s_add_u32 m0, s25, 0x0
  v_mfma_f32_16x16x128_f8f6f4 acc[32:35], v[72:79], v[16:23], acc[32:35] cbsz:0 blgp:0
  buffer_load_dwordx4 v1, s[8:11], s20 offen offset:0 lds
  ds_read_b128 v[8:11], v4 offset:0
  ds_read_b128 v[12:15], v4 offset:4096
  s_add_u32 m0, s25, 0x3fc0
  v_mfma_f32_16x16x128_f8f6f4 acc[36:39], v[80:87], v[16:23], acc[36:39] cbsz:0 blgp:0
  buffer_load_dwordx4 v1, s[8:11], s20 offen offset:64 lds
  s_add_u32 m0, s25, 0x400
  v_mfma_f32_16x16x128_f8f6f4 acc[40:43], v[88:95], v[16:23], acc[40:43] cbsz:0 blgp:0
  buffer_load_dwordx4 v1, s[8:11], s21 offen offset:0 lds
  s_add_u32 m0, s25, 0x43c0
  v_mfma_f32_16x16x128_f8f6f4 acc[44:47], v[96:103], v[16:23], acc[44:47] cbsz:0 blgp:0
  buffer_load_dwordx4 v1, s[8:11], s21 offen offset:64 lds
  s_add_u32 m0, s25, 0x800
  v_mfma_f32_16x16x128_f8f6f4 acc[48:51], v[104:111], v[16:23], acc[48:51] cbsz:0 blgp:0
  buffer_load_dwordx4 v1, s[8:11], s22 offen offset:0 lds
  s_add_u32 m0, s25, 0x47c0
  v_mfma_f32_16x16x128_f8f6f4 acc[52:55], v[112:119], v[16:23], acc[52:55] cbsz:0 blgp:0
  buffer_load_dwordx4 v1, s[8:11], s22 offen offset:64 lds
  s_add_u32 m0, s25, 0xc00
  v_mfma_f32_16x16x128_f8f6f4 acc[56:59], v[120:127], v[16:23], acc[56:59] cbsz:0 blgp:0
  buffer_load_dwordx4 v1, s[8:11], s23 offen offset:0 lds
  s_add_u32 m0, s25, 0x4bc0
  v_mfma_f32_16x16x128_f8f6f4 acc[60:63], v[128:135], v[16:23], acc[60:63] cbsz:0 blgp:0
  buffer_load_dwordx4 v1, s[8:11], s23 offen offset:64 lds
  s_add_u32 m0, s26, 0x8000
  v_mfma_f32_16x16x128_f8f6f4 acc[64:67], v[72:79], v[24:31], acc[64:67] cbsz:0 blgp:0
  buffer_load_dwordx4 v2, s[12:15], s5 offen offset:0 lds
  ds_read_b128 v[16:19], v4 offset:256
  ds_read_b128 v[20:23], v4 offset:4352
  s_add_u32 m0, s26, 0x9fc0
  v_mfma_f32_16x16x128_f8f6f4 acc[68:71], v[80:87], v[24:31], acc[68:71] cbsz:0 blgp:0
  buffer_load_dwordx4 v2, s[12:15], s5 offen offset:64 lds
  s_add_u32 m0, s26, 0xbf80
  v_mfma_f32_16x16x128_f8f6f4 acc[72:75], v[88:95], v[24:31], acc[72:75] cbsz:0 blgp:0
  buffer_load_dwordx4 v2, s[12:15], s5 offen offset:128 lds
  s_add_u32 m0, s26, 0xdf40
  v_mfma_f32_16x16x128_f8f6f4 acc[76:79], v[96:103], v[24:31], acc[76:79] cbsz:0 blgp:0
  buffer_load_dwordx4 v2, s[12:15], s5 offen offset:192 lds
  s_add_u32 m0, s26, 0x8400
  v_mfma_f32_16x16x128_f8f6f4 acc[80:83], v[104:111], v[24:31], acc[80:83] cbsz:0 blgp:0
  buffer_load_dwordx4 v2, s[12:15], s6 offen offset:0 lds
  s_add_u32 m0, s26, 0xa3c0
  v_mfma_f32_16x16x128_f8f6f4 acc[84:87], v[112:119], v[24:31], acc[84:87] cbsz:0 blgp:0
  buffer_load_dwordx4 v2, s[12:15], s6 offen offset:64 lds
  s_add_u32 m0, s26, 0xc380
  v_mfma_f32_16x16x128_f8f6f4 acc[88:91], v[120:127], v[24:31], acc[88:91] cbsz:0 blgp:0
  buffer_load_dwordx4 v2, s[12:15], s6 offen offset:128 lds
  s_add_u32 m0, s26, 0xe340
  v_mfma_f32_16x16x128_f8f6f4 acc[92:95], v[128:135], v[24:31], acc[92:95] cbsz:0 blgp:0
  buffer_load_dwordx4 v2, s[12:15], s6 offen offset:192 lds
  s_add_u32 s20, s20, 0x80
  s_add_u32 s21, s21, 0x80
  s_add_u32 s22, s22, 0x80
  s_add_u32 s23, s23, 0x80
  s_add_u32 s5, s5, 0x80000
  s_add_u32 s6, s6, 0x80000
  v_mfma_f32_16x16x128_f8f6f4 acc[96:99], v[72:79], v[32:39], acc[96:99] cbsz:0 blgp:0
  ds_read_b128 v[24:27], v4 offset:512
  ds_read_b128 v[28:31], v4 offset:4608
  v_mfma_f32_16x16x128_f8f6f4 acc[100:103], v[80:87], v[32:39], acc[100:103] cbsz:0 blgp:0
  v_mfma_f32_16x16x128_f8f6f4 acc[104:107], v[88:95], v[32:39], acc[104:107] cbsz:0 blgp:0
  v_mfma_f32_16x16x128_f8f6f4 acc[108:111], v[96:103], v[32:39], acc[108:111] cbsz:0 blgp:0
  v_mfma_f32_16x16x128_f8f6f4 acc[112:115], v[104:111], v[32:39], acc[112:115] cbsz:0 blgp:0
  v_mfma_f32_16x16x128_f8f6f4 acc[116:119], v[112:119], v[32:39], acc[116:119] cbsz:0 blgp:0
  v_mfma_f32_16x16x128_f8f6f4 acc[120:123], v[120:127], v[32:39], acc[120:123] cbsz:0 blgp:0
  v_mfma_f32_16x16x128_f8f6f4 acc[124:127], v[128:135], v[32:39], acc[124:127] cbsz:0 blgp:0
  v_mfma_f32_16x16x128_f8f6f4 acc[128:131], v[72:79], v[40:47], acc[128:131] cbsz:0 blgp:0
  ds_read_b128 v[32:35], v4 offset:768
  ds_read_b128 v[36:39], v4 offset:4864
  v_mfma_f32_16x16x128_f8f6f4 acc[132:135], v[80:87], v[40:47], acc[132:135] cbsz:0 blgp:0
  v_mfma_f32_16x16x128_f8f6f4 acc[136:139], v[88:95], v[40:47], acc[136:139] cbsz:0 blgp:0
  v_mfma_f32_16x16x128_f8f6f4 acc[140:143], v[96:103], v[40:47], acc[140:143] cbsz:0 blgp:0
  v_mfma_f32_16x16x128_f8f6f4 acc[144:147], v[104:111], v[40:47], acc[144:147] cbsz:0 blgp:0
  v_mfma_f32_16x16x128_f8f6f4 acc[148:151], v[112:119], v[40:47], acc[148:151] cbsz:0 blgp:0
  v_mfma_f32_16x16x128_f8f6f4 acc[152:155], v[120:127], v[40:47], acc[152:155] cbsz:0 blgp:0
  v_mfma_f32_16x16x128_f8f6f4 acc[156:159], v[128:135], v[40:47], acc[156:159] cbsz:0 blgp:0
  v_mfma_f32_16x16x128_f8f6f4 acc[160:163], v[72:79], v[48:55], acc[160:163] cbsz:0 blgp:0
  ds_read_b128 v[40:43], v4 offset:1024
  ds_read_b128 v[44:47], v4 offset:5120
  v_mfma_f32_16x16x128_f8f6f4 acc[164:167], v[80:87], v[48:55], acc[164:167] cbsz:0 blgp:0
  v_mfma_f32_16x16x128_f8f6f4 acc[168:171], v[88:95], v[48:55], acc[168:171] cbsz:0 blgp:0
  v_mfma_f32_16x16x128_f8f6f4 acc[172:175], v[96:103], v[48:55], acc[172:175] cbsz:0 blgp:0
  v_mfma_f32_16x16x128_f8f6f4 acc[176:179], v[104:111], v[48:55], acc[176:179] cbsz:0 blgp:0
  v_mfma_f32_16x16x128_f8f6f4 acc[180:183], v[112:119], v[48:55], acc[180:183] cbsz:0 blgp:0
  v_mfma_f32_16x16x128_f8f6f4 acc[184:187], v[120:127], v[48:55], acc[184:187] cbsz:0 blgp:0
  v_mfma_f32_16x16x128_f8f6f4 acc[188:191], v[128:135], v[48:55], acc[188:191] cbsz:0 blgp:0
  v_mfma_f32_16x16x128_f8f6f4 acc[192:195], v[72:79], v[56:63], acc[192:195] cbsz:0 blgp:0
  ds_read_b128 v[48:51], v4 offset:1280
  ds_read_b128 v[52:55], v4 offset:5376
  v_mfma_f32_16x16x128_f8f6f4 acc[196:199], v[80:87], v[56:63], acc[196:199] cbsz:0 blgp:0
  v_mfma_f32_16x16x128_f8f6f4 acc[200:203], v[88:95], v[56:63], acc[200:203] cbsz:0 blgp:0
  v_mfma_f32_16x16x128_f8f6f4 acc[204:207], v[96:103], v[56:63], acc[204:207] cbsz:0 blgp:0
  v_mfma_f32_16x16x128_f8f6f4 acc[208:211], v[104:111], v[56:63], acc[208:211] cbsz:0 blgp:0
  v_mfma_f32_16x16x128_f8f6f4 acc[212:215], v[112:119], v[56:63], acc[212:215] cbsz:0 blgp:0
  v_mfma_f32_16x16x128_f8f6f4 acc[216:219], v[120:127], v[56:63], acc[216:219] cbsz:0 blgp:0
  v_mfma_f32_16x16x128_f8f6f4 acc[220:223], v[128:135], v[56:63], acc[220:223] cbsz:0 blgp:0
  v_mfma_f32_16x16x128_f8f6f4 acc[224:227], v[72:79], v[64:71], acc[224:227] cbsz:0 blgp:0
  ds_read_b128 v[56:59], v4 offset:1536
  ds_read_b128 v[60:63], v4 offset:5632
  v_mfma_f32_16x16x128_f8f6f4 acc[228:231], v[80:87], v[64:71], acc[228:231] cbsz:0 blgp:0
  ds_read_b64_tr_b8 v[72:73], v6 offset:0
  ds_read_b64_tr_b8 v[74:75], v6 offset:512
  ds_read_b64_tr_b8 v[76:77], v6 offset:256
  ds_read_b64_tr_b8 v[78:79], v6 offset:768
  v_mfma_f32_16x16x128_f8f6f4 acc[232:235], v[88:95], v[64:71], acc[232:235] cbsz:0 blgp:0
  ds_read_b64_tr_b8 v[80:81], v6 offset:2048
  ds_read_b64_tr_b8 v[82:83], v6 offset:2560
  ds_read_b64_tr_b8 v[84:85], v6 offset:2304
  ds_read_b64_tr_b8 v[86:87], v6 offset:2816
  v_mfma_f32_16x16x128_f8f6f4 acc[236:239], v[96:103], v[64:71], acc[236:239] cbsz:0 blgp:0
  ds_read_b64_tr_b8 v[88:89], v6 offset:4096
  ds_read_b64_tr_b8 v[90:91], v6 offset:4608
  ds_read_b64_tr_b8 v[92:93], v6 offset:4352
  ds_read_b64_tr_b8 v[94:95], v6 offset:4864
  v_mfma_f32_16x16x128_f8f6f4 acc[240:243], v[104:111], v[64:71], acc[240:243] cbsz:0 blgp:0
  ds_read_b64_tr_b8 v[96:97], v6 offset:6144
  ds_read_b64_tr_b8 v[98:99], v6 offset:6656
  ds_read_b64_tr_b8 v[100:101], v6 offset:6400
  ds_read_b64_tr_b8 v[102:103], v6 offset:6912
  v_mfma_f32_16x16x128_f8f6f4 acc[244:247], v[112:119], v[64:71], acc[244:247] cbsz:0 blgp:0
  ds_read_b64_tr_b8 v[104:105], v6 offset:8192
  ds_read_b64_tr_b8 v[106:107], v6 offset:8704
  ds_read_b64_tr_b8 v[108:109], v6 offset:8448
  ds_read_b64_tr_b8 v[110:111], v6 offset:8960
  v_mfma_f32_16x16x128_f8f6f4 acc[248:251], v[120:127], v[64:71], acc[248:251] cbsz:0 blgp:0
  ds_read_b64_tr_b8 v[112:113], v6 offset:10240
  ds_read_b64_tr_b8 v[114:115], v6 offset:10752
  ds_read_b64_tr_b8 v[116:117], v6 offset:10496
  ds_read_b64_tr_b8 v[118:119], v6 offset:11008
  v_mfma_f32_16x16x128_f8f6f4 acc[252:255], v[128:135], v[64:71], acc[252:255] cbsz:0 blgp:0
  ds_read_b64_tr_b8 v[120:121], v6 offset:12288
  ds_read_b64_tr_b8 v[122:123], v6 offset:12800
  ds_read_b64_tr_b8 v[124:125], v6 offset:12544
  ds_read_b64_tr_b8 v[126:127], v6 offset:13056
  s_sub_u32 s0, s0, 0x1
  s_cmp_lg_u32 s0, 0x0
  s_cbranch_scc1 loop
  s_waitcnt lgkmcnt(14)
  v_mfma_f32_16x16x128_f8f6f4 acc[0:3], v[72:79], v[8:15], acc[0:3] cbsz:0 blgp:0
  ds_read_b64_tr_b8 v[128:129], v6 offset:14336
  ds_read_b64_tr_b8 v[130:131], v6 offset:14848
  ds_read_b64_tr_b8 v[132:133], v6 offset:14592
  ds_read_b64_tr_b8 v[134:135], v6 offset:15104
  ds_read_b128 v[64:67], v4 offset:1792
  ds_read_b128 v[68:71], v4 offset:5888
  v_mfma_f32_16x16x128_f8f6f4 acc[4:7], v[80:87], v[8:15], acc[4:7] cbsz:0 blgp:0
  v_mfma_f32_16x16x128_f8f6f4 acc[8:11], v[88:95], v[8:15], acc[8:11] cbsz:0 blgp:0
  s_waitcnt lgkmcnt(14)
  v_mfma_f32_16x16x128_f8f6f4 acc[12:15], v[96:103], v[8:15], acc[12:15] cbsz:0 blgp:0
  v_mfma_f32_16x16x128_f8f6f4 acc[16:19], v[104:111], v[8:15], acc[16:19] cbsz:0 blgp:0
  s_waitcnt lgkmcnt(10)
  v_mfma_f32_16x16x128_f8f6f4 acc[20:23], v[112:119], v[8:15], acc[20:23] cbsz:0 blgp:0
  s_waitcnt lgkmcnt(6)
  v_mfma_f32_16x16x128_f8f6f4 acc[24:27], v[120:127], v[8:15], acc[24:27] cbsz:0 blgp:0
  s_waitcnt lgkmcnt(2)
  v_mfma_f32_16x16x128_f8f6f4 acc[28:31], v[128:135], v[8:15], acc[28:31] cbsz:0 blgp:0
  s_waitcnt lgkmcnt(0) & vmcnt(0)
  s_barrier
  s_add_u32 m0, s25, 0x10000
  v_mfma_f32_16x16x128_f8f6f4 acc[32:35], v[72:79], v[16:23], acc[32:35] cbsz:0 blgp:0
  buffer_load_dwordx4 v1, s[8:11], s20 offen offset:0 lds
  ds_read_b128 v[8:11], v3 offset:0
  ds_read_b128 v[12:15], v3 offset:4096
  s_add_u32 m0, s25, 0x13fc0
  v_mfma_f32_16x16x128_f8f6f4 acc[36:39], v[80:87], v[16:23], acc[36:39] cbsz:0 blgp:0
  buffer_load_dwordx4 v1, s[8:11], s20 offen offset:64 lds
  s_add_u32 m0, s25, 0x10400
  v_mfma_f32_16x16x128_f8f6f4 acc[40:43], v[88:95], v[16:23], acc[40:43] cbsz:0 blgp:0
  buffer_load_dwordx4 v1, s[8:11], s21 offen offset:0 lds
  s_add_u32 m0, s25, 0x143c0
  v_mfma_f32_16x16x128_f8f6f4 acc[44:47], v[96:103], v[16:23], acc[44:47] cbsz:0 blgp:0
  buffer_load_dwordx4 v1, s[8:11], s21 offen offset:64 lds
  s_add_u32 m0, s25, 0x10800
  v_mfma_f32_16x16x128_f8f6f4 acc[48:51], v[104:111], v[16:23], acc[48:51] cbsz:0 blgp:0
  buffer_load_dwordx4 v1, s[8:11], s22 offen offset:0 lds
  s_add_u32 m0, s25, 0x147c0
  v_mfma_f32_16x16x128_f8f6f4 acc[52:55], v[112:119], v[16:23], acc[52:55] cbsz:0 blgp:0
  buffer_load_dwordx4 v1, s[8:11], s22 offen offset:64 lds
  s_add_u32 m0, s25, 0x10c00
  v_mfma_f32_16x16x128_f8f6f4 acc[56:59], v[120:127], v[16:23], acc[56:59] cbsz:0 blgp:0
  buffer_load_dwordx4 v1, s[8:11], s23 offen offset:0 lds
  s_add_u32 m0, s25, 0x14bc0
  v_mfma_f32_16x16x128_f8f6f4 acc[60:63], v[128:135], v[16:23], acc[60:63] cbsz:0 blgp:0
  buffer_load_dwordx4 v1, s[8:11], s23 offen offset:64 lds
  s_add_u32 m0, s26, 0x18000
  v_mfma_f32_16x16x128_f8f6f4 acc[64:67], v[72:79], v[24:31], acc[64:67] cbsz:0 blgp:0
  buffer_load_dwordx4 v2, s[12:15], s5 offen offset:0 lds
  ds_read_b128 v[16:19], v3 offset:256
  ds_read_b128 v[20:23], v3 offset:4352
  s_add_u32 m0, s26, 0x19fc0
  v_mfma_f32_16x16x128_f8f6f4 acc[68:71], v[80:87], v[24:31], acc[68:71] cbsz:0 blgp:0
  buffer_load_dwordx4 v2, s[12:15], s5 offen offset:64 lds
  s_add_u32 m0, s26, 0x1bf80
  v_mfma_f32_16x16x128_f8f6f4 acc[72:75], v[88:95], v[24:31], acc[72:75] cbsz:0 blgp:0
  buffer_load_dwordx4 v2, s[12:15], s5 offen offset:128 lds
  s_add_u32 m0, s26, 0x1df40
  v_mfma_f32_16x16x128_f8f6f4 acc[76:79], v[96:103], v[24:31], acc[76:79] cbsz:0 blgp:0
  buffer_load_dwordx4 v2, s[12:15], s5 offen offset:192 lds
  s_add_u32 m0, s26, 0x18400
  v_mfma_f32_16x16x128_f8f6f4 acc[80:83], v[104:111], v[24:31], acc[80:83] cbsz:0 blgp:0
  buffer_load_dwordx4 v2, s[12:15], s6 offen offset:0 lds
  s_add_u32 m0, s26, 0x1a3c0
  v_mfma_f32_16x16x128_f8f6f4 acc[84:87], v[112:119], v[24:31], acc[84:87] cbsz:0 blgp:0
  buffer_load_dwordx4 v2, s[12:15], s6 offen offset:64 lds
  s_add_u32 m0, s26, 0x1c380
  v_mfma_f32_16x16x128_f8f6f4 acc[88:91], v[120:127], v[24:31], acc[88:91] cbsz:0 blgp:0
  buffer_load_dwordx4 v2, s[12:15], s6 offen offset:128 lds
  s_add_u32 m0, s26, 0x1e340
  v_mfma_f32_16x16x128_f8f6f4 acc[92:95], v[128:135], v[24:31], acc[92:95] cbsz:0 blgp:0
  buffer_load_dwordx4 v2, s[12:15], s6 offen offset:192 lds
  s_add_u32 s20, s20, 0x80
  s_add_u32 s21, s21, 0x80
  s_add_u32 s22, s22, 0x80
  s_add_u32 s23, s23, 0x80
  s_add_u32 s5, s5, 0x80000
  s_add_u32 s6, s6, 0x80000
  v_mfma_f32_16x16x128_f8f6f4 acc[96:99], v[72:79], v[32:39], acc[96:99] cbsz:0 blgp:0
  ds_read_b128 v[24:27], v3 offset:512
  ds_read_b128 v[28:31], v3 offset:4608
  v_mfma_f32_16x16x128_f8f6f4 acc[100:103], v[80:87], v[32:39], acc[100:103] cbsz:0 blgp:0
  v_mfma_f32_16x16x128_f8f6f4 acc[104:107], v[88:95], v[32:39], acc[104:107] cbsz:0 blgp:0
  v_mfma_f32_16x16x128_f8f6f4 acc[108:111], v[96:103], v[32:39], acc[108:111] cbsz:0 blgp:0
  v_mfma_f32_16x16x128_f8f6f4 acc[112:115], v[104:111], v[32:39], acc[112:115] cbsz:0 blgp:0
  v_mfma_f32_16x16x128_f8f6f4 acc[116:119], v[112:119], v[32:39], acc[116:119] cbsz:0 blgp:0
  v_mfma_f32_16x16x128_f8f6f4 acc[120:123], v[120:127], v[32:39], acc[120:123] cbsz:0 blgp:0
  v_mfma_f32_16x16x128_f8f6f4 acc[124:127], v[128:135], v[32:39], acc[124:127] cbsz:0 blgp:0
  v_mfma_f32_16x16x128_f8f6f4 acc[128:131], v[72:79], v[40:47], acc[128:131] cbsz:0 blgp:0
  ds_read_b128 v[32:35], v3 offset:768
  ds_read_b128 v[36:39], v3 offset:4864
  v_mfma_f32_16x16x128_f8f6f4 acc[132:135], v[80:87], v[40:47], acc[132:135] cbsz:0 blgp:0
  v_mfma_f32_16x16x128_f8f6f4 acc[136:139], v[88:95], v[40:47], acc[136:139] cbsz:0 blgp:0
  v_mfma_f32_16x16x128_f8f6f4 acc[140:143], v[96:103], v[40:47], acc[140:143] cbsz:0 blgp:0
  v_mfma_f32_16x16x128_f8f6f4 acc[144:147], v[104:111], v[40:47], acc[144:147] cbsz:0 blgp:0
  v_mfma_f32_16x16x128_f8f6f4 acc[148:151], v[112:119], v[40:47], acc[148:151] cbsz:0 blgp:0
  v_mfma_f32_16x16x128_f8f6f4 acc[152:155], v[120:127], v[40:47], acc[152:155] cbsz:0 blgp:0
  v_mfma_f32_16x16x128_f8f6f4 acc[156:159], v[128:135], v[40:47], acc[156:159] cbsz:0 blgp:0
  v_mfma_f32_16x16x128_f8f6f4 acc[160:163], v[72:79], v[48:55], acc[160:163] cbsz:0 blgp:0
  ds_read_b128 v[40:43], v3 offset:1024
  ds_read_b128 v[44:47], v3 offset:5120
  v_mfma_f32_16x16x128_f8f6f4 acc[164:167], v[80:87], v[48:55], acc[164:167] cbsz:0 blgp:0
  v_mfma_f32_16x16x128_f8f6f4 acc[168:171], v[88:95], v[48:55], acc[168:171] cbsz:0 blgp:0
  v_mfma_f32_16x16x128_f8f6f4 acc[172:175], v[96:103], v[48:55], acc[172:175] cbsz:0 blgp:0
  v_mfma_f32_16x16x128_f8f6f4 acc[176:179], v[104:111], v[48:55], acc[176:179] cbsz:0 blgp:0
  v_mfma_f32_16x16x128_f8f6f4 acc[180:183], v[112:119], v[48:55], acc[180:183] cbsz:0 blgp:0
  v_mfma_f32_16x16x128_f8f6f4 acc[184:187], v[120:127], v[48:55], acc[184:187] cbsz:0 blgp:0
  v_mfma_f32_16x16x128_f8f6f4 acc[188:191], v[128:135], v[48:55], acc[188:191] cbsz:0 blgp:0
  v_mfma_f32_16x16x128_f8f6f4 acc[192:195], v[72:79], v[56:63], acc[192:195] cbsz:0 blgp:0
  ds_read_b128 v[48:51], v3 offset:1280
  ds_read_b128 v[52:55], v3 offset:5376
  v_mfma_f32_16x16x128_f8f6f4 acc[196:199], v[80:87], v[56:63], acc[196:199] cbsz:0 blgp:0
  v_mfma_f32_16x16x128_f8f6f4 acc[200:203], v[88:95], v[56:63], acc[200:203] cbsz:0 blgp:0
  v_mfma_f32_16x16x128_f8f6f4 acc[204:207], v[96:103], v[56:63], acc[204:207] cbsz:0 blgp:0
  v_mfma_f32_16x16x128_f8f6f4 acc[208:211], v[104:111], v[56:63], acc[208:211] cbsz:0 blgp:0
  v_mfma_f32_16x16x128_f8f6f4 acc[212:215], v[112:119], v[56:63], acc[212:215] cbsz:0 blgp:0
  v_mfma_f32_16x16x128_f8f6f4 acc[216:219], v[120:127], v[56:63], acc[216:219] cbsz:0 blgp:0
  v_mfma_f32_16x16x128_f8f6f4 acc[220:223], v[128:135], v[56:63], acc[220:223] cbsz:0 blgp:0
  v_mfma_f32_16x16x128_f8f6f4 acc[224:227], v[72:79], v[64:71], acc[224:227] cbsz:0 blgp:0
  ds_read_b128 v[56:59], v3 offset:1536
  ds_read_b128 v[60:63], v3 offset:5632
  v_mfma_f32_16x16x128_f8f6f4 acc[228:231], v[80:87], v[64:71], acc[228:231] cbsz:0 blgp:0
  ds_read_b64_tr_b8 v[72:73], v5 offset:0
  ds_read_b64_tr_b8 v[74:75], v5 offset:512
  ds_read_b64_tr_b8 v[76:77], v5 offset:256
  ds_read_b64_tr_b8 v[78:79], v5 offset:768
  v_mfma_f32_16x16x128_f8f6f4 acc[232:235], v[88:95], v[64:71], acc[232:235] cbsz:0 blgp:0
  ds_read_b64_tr_b8 v[80:81], v5 offset:2048
  ds_read_b64_tr_b8 v[82:83], v5 offset:2560
  ds_read_b64_tr_b8 v[84:85], v5 offset:2304
  ds_read_b64_tr_b8 v[86:87], v5 offset:2816
  v_mfma_f32_16x16x128_f8f6f4 acc[236:239], v[96:103], v[64:71], acc[236:239] cbsz:0 blgp:0
  ds_read_b64_tr_b8 v[88:89], v5 offset:4096
  ds_read_b64_tr_b8 v[90:91], v5 offset:4608
  ds_read_b64_tr_b8 v[92:93], v5 offset:4352
  ds_read_b64_tr_b8 v[94:95], v5 offset:4864
  v_mfma_f32_16x16x128_f8f6f4 acc[240:243], v[104:111], v[64:71], acc[240:243] cbsz:0 blgp:0
  ds_read_b64_tr_b8 v[96:97], v5 offset:6144
  ds_read_b64_tr_b8 v[98:99], v5 offset:6656
  ds_read_b64_tr_b8 v[100:101], v5 offset:6400
  ds_read_b64_tr_b8 v[102:103], v5 offset:6912
  v_mfma_f32_16x16x128_f8f6f4 acc[244:247], v[112:119], v[64:71], acc[244:247] cbsz:0 blgp:0
  ds_read_b64_tr_b8 v[104:105], v5 offset:8192
  ds_read_b64_tr_b8 v[106:107], v5 offset:8704
  ds_read_b64_tr_b8 v[108:109], v5 offset:8448
  ds_read_b64_tr_b8 v[110:111], v5 offset:8960
  v_mfma_f32_16x16x128_f8f6f4 acc[248:251], v[120:127], v[64:71], acc[248:251] cbsz:0 blgp:0
  ds_read_b64_tr_b8 v[112:113], v5 offset:10240
  ds_read_b64_tr_b8 v[114:115], v5 offset:10752
  ds_read_b64_tr_b8 v[116:117], v5 offset:10496
  ds_read_b64_tr_b8 v[118:119], v5 offset:11008
  v_mfma_f32_16x16x128_f8f6f4 acc[252:255], v[128:135], v[64:71], acc[252:255] cbsz:0 blgp:0
  ds_read_b64_tr_b8 v[120:121], v5 offset:12288
  ds_read_b64_tr_b8 v[122:123], v5 offset:12800
  ds_read_b64_tr_b8 v[124:125], v5 offset:12544
  ds_read_b64_tr_b8 v[126:127], v5 offset:13056
  s_waitcnt lgkmcnt(14)
  v_mfma_f32_16x16x128_f8f6f4 acc[0:3], v[72:79], v[8:15], acc[0:3] cbsz:0 blgp:0
  ds_read_b64_tr_b8 v[128:129], v5 offset:14336
  ds_read_b64_tr_b8 v[130:131], v5 offset:14848
  ds_read_b64_tr_b8 v[132:133], v5 offset:14592
  ds_read_b64_tr_b8 v[134:135], v5 offset:15104
  ds_read_b128 v[64:67], v3 offset:1792
  ds_read_b128 v[68:71], v3 offset:5888
  v_mfma_f32_16x16x128_f8f6f4 acc[4:7], v[80:87], v[8:15], acc[4:7] cbsz:0 blgp:0
  v_mfma_f32_16x16x128_f8f6f4 acc[8:11], v[88:95], v[8:15], acc[8:11] cbsz:0 blgp:0
  s_waitcnt lgkmcnt(14)
  v_mfma_f32_16x16x128_f8f6f4 acc[12:15], v[96:103], v[8:15], acc[12:15] cbsz:0 blgp:0
  v_mfma_f32_16x16x128_f8f6f4 acc[16:19], v[104:111], v[8:15], acc[16:19] cbsz:0 blgp:0
  s_waitcnt lgkmcnt(10)
  v_mfma_f32_16x16x128_f8f6f4 acc[20:23], v[112:119], v[8:15], acc[20:23] cbsz:0 blgp:0
  s_waitcnt lgkmcnt(6)
  v_mfma_f32_16x16x128_f8f6f4 acc[24:27], v[120:127], v[8:15], acc[24:27] cbsz:0 blgp:0
  s_waitcnt lgkmcnt(2)
  v_mfma_f32_16x16x128_f8f6f4 acc[28:31], v[128:135], v[8:15], acc[28:31] cbsz:0 blgp:0
  s_waitcnt lgkmcnt(0) & vmcnt(0)
  s_barrier
  v_mfma_f32_16x16x128_f8f6f4 acc[32:35], v[72:79], v[16:23], acc[32:35] cbsz:0 blgp:0
  ds_read_b128 v[8:11], v4 offset:0
  ds_read_b128 v[12:15], v4 offset:4096
  v_mfma_f32_16x16x128_f8f6f4 acc[36:39], v[80:87], v[16:23], acc[36:39] cbsz:0 blgp:0
  v_mfma_f32_16x16x128_f8f6f4 acc[40:43], v[88:95], v[16:23], acc[40:43] cbsz:0 blgp:0
  v_mfma_f32_16x16x128_f8f6f4 acc[44:47], v[96:103], v[16:23], acc[44:47] cbsz:0 blgp:0
  v_mfma_f32_16x16x128_f8f6f4 acc[48:51], v[104:111], v[16:23], acc[48:51] cbsz:0 blgp:0
  v_mfma_f32_16x16x128_f8f6f4 acc[52:55], v[112:119], v[16:23], acc[52:55] cbsz:0 blgp:0
  v_mfma_f32_16x16x128_f8f6f4 acc[56:59], v[120:127], v[16:23], acc[56:59] cbsz:0 blgp:0
  v_mfma_f32_16x16x128_f8f6f4 acc[60:63], v[128:135], v[16:23], acc[60:63] cbsz:0 blgp:0
  v_mfma_f32_16x16x128_f8f6f4 acc[64:67], v[72:79], v[24:31], acc[64:67] cbsz:0 blgp:0
  ds_read_b128 v[16:19], v4 offset:256
  ds_read_b128 v[20:23], v4 offset:4352
  v_mfma_f32_16x16x128_f8f6f4 acc[68:71], v[80:87], v[24:31], acc[68:71] cbsz:0 blgp:0
  v_mfma_f32_16x16x128_f8f6f4 acc[72:75], v[88:95], v[24:31], acc[72:75] cbsz:0 blgp:0
  v_mfma_f32_16x16x128_f8f6f4 acc[76:79], v[96:103], v[24:31], acc[76:79] cbsz:0 blgp:0
  v_mfma_f32_16x16x128_f8f6f4 acc[80:83], v[104:111], v[24:31], acc[80:83] cbsz:0 blgp:0
  v_mfma_f32_16x16x128_f8f6f4 acc[84:87], v[112:119], v[24:31], acc[84:87] cbsz:0 blgp:0
  v_mfma_f32_16x16x128_f8f6f4 acc[88:91], v[120:127], v[24:31], acc[88:91] cbsz:0 blgp:0
  v_mfma_f32_16x16x128_f8f6f4 acc[92:95], v[128:135], v[24:31], acc[92:95] cbsz:0 blgp:0
  v_mfma_f32_16x16x128_f8f6f4 acc[96:99], v[72:79], v[32:39], acc[96:99] cbsz:0 blgp:0
  ds_read_b128 v[24:27], v4 offset:512
  ds_read_b128 v[28:31], v4 offset:4608
  v_mfma_f32_16x16x128_f8f6f4 acc[100:103], v[80:87], v[32:39], acc[100:103] cbsz:0 blgp:0
  v_mfma_f32_16x16x128_f8f6f4 acc[104:107], v[88:95], v[32:39], acc[104:107] cbsz:0 blgp:0
  v_mfma_f32_16x16x128_f8f6f4 acc[108:111], v[96:103], v[32:39], acc[108:111] cbsz:0 blgp:0
  v_mfma_f32_16x16x128_f8f6f4 acc[112:115], v[104:111], v[32:39], acc[112:115] cbsz:0 blgp:0
  v_mfma_f32_16x16x128_f8f6f4 acc[116:119], v[112:119], v[32:39], acc[116:119] cbsz:0 blgp:0
  v_mfma_f32_16x16x128_f8f6f4 acc[120:123], v[120:127], v[32:39], acc[120:123] cbsz:0 blgp:0
  v_mfma_f32_16x16x128_f8f6f4 acc[124:127], v[128:135], v[32:39], acc[124:127] cbsz:0 blgp:0
  v_mfma_f32_16x16x128_f8f6f4 acc[128:131], v[72:79], v[40:47], acc[128:131] cbsz:0 blgp:0
  ds_read_b128 v[32:35], v4 offset:768
  ds_read_b128 v[36:39], v4 offset:4864
  v_mfma_f32_16x16x128_f8f6f4 acc[132:135], v[80:87], v[40:47], acc[132:135] cbsz:0 blgp:0
  v_mfma_f32_16x16x128_f8f6f4 acc[136:139], v[88:95], v[40:47], acc[136:139] cbsz:0 blgp:0
  v_mfma_f32_16x16x128_f8f6f4 acc[140:143], v[96:103], v[40:47], acc[140:143] cbsz:0 blgp:0
  v_mfma_f32_16x16x128_f8f6f4 acc[144:147], v[104:111], v[40:47], acc[144:147] cbsz:0 blgp:0
  v_mfma_f32_16x16x128_f8f6f4 acc[148:151], v[112:119], v[40:47], acc[148:151] cbsz:0 blgp:0
  v_mfma_f32_16x16x128_f8f6f4 acc[152:155], v[120:127], v[40:47], acc[152:155] cbsz:0 blgp:0
  v_mfma_f32_16x16x128_f8f6f4 acc[156:159], v[128:135], v[40:47], acc[156:159] cbsz:0 blgp:0
  v_mfma_f32_16x16x128_f8f6f4 acc[160:163], v[72:79], v[48:55], acc[160:163] cbsz:0 blgp:0
  ds_read_b128 v[40:43], v4 offset:1024
  ds_read_b128 v[44:47], v4 offset:5120
  v_mfma_f32_16x16x128_f8f6f4 acc[164:167], v[80:87], v[48:55], acc[164:167] cbsz:0 blgp:0
  v_mfma_f32_16x16x128_f8f6f4 acc[168:171], v[88:95], v[48:55], acc[168:171] cbsz:0 blgp:0
  v_mfma_f32_16x16x128_f8f6f4 acc[172:175], v[96:103], v[48:55], acc[172:175] cbsz:0 blgp:0
  v_mfma_f32_16x16x128_f8f6f4 acc[176:179], v[104:111], v[48:55], acc[176:179] cbsz:0 blgp:0
  v_mfma_f32_16x16x128_f8f6f4 acc[180:183], v[112:119], v[48:55], acc[180:183] cbsz:0 blgp:0
  v_mfma_f32_16x16x128_f8f6f4 acc[184:187], v[120:127], v[48:55], acc[184:187] cbsz:0 blgp:0
  v_mfma_f32_16x16x128_f8f6f4 acc[188:191], v[128:135], v[48:55], acc[188:191] cbsz:0 blgp:0
  v_mfma_f32_16x16x128_f8f6f4 acc[192:195], v[72:79], v[56:63], acc[192:195] cbsz:0 blgp:0
  ds_read_b128 v[48:51], v4 offset:1280
  ds_read_b128 v[52:55], v4 offset:5376
  v_mfma_f32_16x16x128_f8f6f4 acc[196:199], v[80:87], v[56:63], acc[196:199] cbsz:0 blgp:0
  v_mfma_f32_16x16x128_f8f6f4 acc[200:203], v[88:95], v[56:63], acc[200:203] cbsz:0 blgp:0
  v_mfma_f32_16x16x128_f8f6f4 acc[204:207], v[96:103], v[56:63], acc[204:207] cbsz:0 blgp:0
  v_mfma_f32_16x16x128_f8f6f4 acc[208:211], v[104:111], v[56:63], acc[208:211] cbsz:0 blgp:0
  v_mfma_f32_16x16x128_f8f6f4 acc[212:215], v[112:119], v[56:63], acc[212:215] cbsz:0 blgp:0
  v_mfma_f32_16x16x128_f8f6f4 acc[216:219], v[120:127], v[56:63], acc[216:219] cbsz:0 blgp:0
  v_mfma_f32_16x16x128_f8f6f4 acc[220:223], v[128:135], v[56:63], acc[220:223] cbsz:0 blgp:0
  v_mfma_f32_16x16x128_f8f6f4 acc[224:227], v[72:79], v[64:71], acc[224:227] cbsz:0 blgp:0
  ds_read_b128 v[56:59], v4 offset:1536
  ds_read_b128 v[60:63], v4 offset:5632
  v_mfma_f32_16x16x128_f8f6f4 acc[228:231], v[80:87], v[64:71], acc[228:231] cbsz:0 blgp:0
  ds_read_b64_tr_b8 v[72:73], v6 offset:0
  ds_read_b64_tr_b8 v[74:75], v6 offset:512
  ds_read_b64_tr_b8 v[76:77], v6 offset:256
  ds_read_b64_tr_b8 v[78:79], v6 offset:768
  v_mfma_f32_16x16x128_f8f6f4 acc[232:235], v[88:95], v[64:71], acc[232:235] cbsz:0 blgp:0
  ds_read_b64_tr_b8 v[80:81], v6 offset:2048
  ds_read_b64_tr_b8 v[82:83], v6 offset:2560
  ds_read_b64_tr_b8 v[84:85], v6 offset:2304
  ds_read_b64_tr_b8 v[86:87], v6 offset:2816
  v_mfma_f32_16x16x128_f8f6f4 acc[236:239], v[96:103], v[64:71], acc[236:239] cbsz:0 blgp:0
  ds_read_b64_tr_b8 v[88:89], v6 offset:4096
  ds_read_b64_tr_b8 v[90:91], v6 offset:4608
  ds_read_b64_tr_b8 v[92:93], v6 offset:4352
  ds_read_b64_tr_b8 v[94:95], v6 offset:4864
  v_mfma_f32_16x16x128_f8f6f4 acc[240:243], v[104:111], v[64:71], acc[240:243] cbsz:0 blgp:0
  ds_read_b64_tr_b8 v[96:97], v6 offset:6144
  ds_read_b64_tr_b8 v[98:99], v6 offset:6656
  ds_read_b64_tr_b8 v[100:101], v6 offset:6400
  ds_read_b64_tr_b8 v[102:103], v6 offset:6912
  v_mfma_f32_16x16x128_f8f6f4 acc[244:247], v[112:119], v[64:71], acc[244:247] cbsz:0 blgp:0
  ds_read_b64_tr_b8 v[104:105], v6 offset:8192
  ds_read_b64_tr_b8 v[106:107], v6 offset:8704
  ds_read_b64_tr_b8 v[108:109], v6 offset:8448
  ds_read_b64_tr_b8 v[110:111], v6 offset:8960
  v_mfma_f32_16x16x128_f8f6f4 acc[248:251], v[120:127], v[64:71], acc[248:251] cbsz:0 blgp:0
  ds_read_b64_tr_b8 v[112:113], v6 offset:10240
  ds_read_b64_tr_b8 v[114:115], v6 offset:10752
  ds_read_b64_tr_b8 v[116:117], v6 offset:10496
  ds_read_b64_tr_b8 v[118:119], v6 offset:11008
  v_mfma_f32_16x16x128_f8f6f4 acc[252:255], v[128:135], v[64:71], acc[252:255] cbsz:0 blgp:0
  ds_read_b64_tr_b8 v[120:121], v6 offset:12288
  ds_read_b64_tr_b8 v[122:123], v6 offset:12800
  ds_read_b64_tr_b8 v[124:125], v6 offset:12544
  ds_read_b64_tr_b8 v[126:127], v6 offset:13056
  s_waitcnt lgkmcnt(14)
  v_mfma_f32_16x16x128_f8f6f4 acc[0:3], v[72:79], v[8:15], acc[0:3] cbsz:0 blgp:0
  ds_read_b64_tr_b8 v[128:129], v6 offset:14336
  ds_read_b64_tr_b8 v[130:131], v6 offset:14848
  ds_read_b64_tr_b8 v[132:133], v6 offset:14592
  ds_read_b64_tr_b8 v[134:135], v6 offset:15104
  ds_read_b128 v[64:67], v4 offset:1792
  ds_read_b128 v[68:71], v4 offset:5888
  v_mfma_f32_16x16x128_f8f6f4 acc[4:7], v[80:87], v[8:15], acc[4:7] cbsz:0 blgp:0
  v_mfma_f32_16x16x128_f8f6f4 acc[8:11], v[88:95], v[8:15], acc[8:11] cbsz:0 blgp:0
  s_waitcnt lgkmcnt(14)
  v_mfma_f32_16x16x128_f8f6f4 acc[12:15], v[96:103], v[8:15], acc[12:15] cbsz:0 blgp:0
  v_mfma_f32_16x16x128_f8f6f4 acc[16:19], v[104:111], v[8:15], acc[16:19] cbsz:0 blgp:0
  s_waitcnt lgkmcnt(10)
  v_mfma_f32_16x16x128_f8f6f4 acc[20:23], v[112:119], v[8:15], acc[20:23] cbsz:0 blgp:0
  s_waitcnt lgkmcnt(6)
  v_mfma_f32_16x16x128_f8f6f4 acc[24:27], v[120:127], v[8:15], acc[24:27] cbsz:0 blgp:0
  s_waitcnt lgkmcnt(2)
  v_mfma_f32_16x16x128_f8f6f4 acc[28:31], v[128:135], v[8:15], acc[28:31] cbsz:0 blgp:0
  v_mfma_f32_16x16x128_f8f6f4 acc[32:35], v[72:79], v[16:23], acc[32:35] cbsz:0 blgp:0
  v_mfma_f32_16x16x128_f8f6f4 acc[36:39], v[80:87], v[16:23], acc[36:39] cbsz:0 blgp:0
  v_mfma_f32_16x16x128_f8f6f4 acc[40:43], v[88:95], v[16:23], acc[40:43] cbsz:0 blgp:0
  v_mfma_f32_16x16x128_f8f6f4 acc[44:47], v[96:103], v[16:23], acc[44:47] cbsz:0 blgp:0
  v_mfma_f32_16x16x128_f8f6f4 acc[48:51], v[104:111], v[16:23], acc[48:51] cbsz:0 blgp:0
  v_accvgpr_read_b32 v136, acc0
  v_accvgpr_read_b32 v137, acc1
  v_accvgpr_read_b32 v138, acc2
  v_accvgpr_read_b32 v139, acc3
  v_accvgpr_read_b32 v140, acc4
  v_accvgpr_read_b32 v141, acc5
  v_accvgpr_read_b32 v142, acc6
  v_accvgpr_read_b32 v143, acc7
  v_cvt_pk_bf16_f32 v136, v136, v137
  v_cvt_pk_bf16_f32 v137, v138, v139
  v_cvt_pk_bf16_f32 v138, v140, v141
  v_cvt_pk_bf16_f32 v139, v142, v143
  v_mfma_f32_16x16x128_f8f6f4 acc[52:55], v[112:119], v[16:23], acc[52:55] cbsz:0 blgp:0
  v_mfma_f32_16x16x128_f8f6f4 acc[56:59], v[120:127], v[16:23], acc[56:59] cbsz:0 blgp:0
  v_permlane16_swap_b32 v136, v138
  v_permlane16_swap_b32 v137, v139
  buffer_store_dwordx4 v[136:139], v7, s[16:19], s7 offen offset:0 nt
  v_accvgpr_read_b32 v136, acc8
  v_accvgpr_read_b32 v137, acc9
  v_accvgpr_read_b32 v138, acc10
  v_accvgpr_read_b32 v139, acc11
  v_accvgpr_read_b32 v140, acc12
  v_accvgpr_read_b32 v141, acc13
  v_accvgpr_read_b32 v142, acc14
  v_accvgpr_read_b32 v143, acc15
  v_cvt_pk_bf16_f32 v136, v136, v137
  v_cvt_pk_bf16_f32 v137, v138, v139
  v_cvt_pk_bf16_f32 v138, v140, v141
  v_cvt_pk_bf16_f32 v139, v142, v143
  v_mfma_f32_16x16x128_f8f6f4 acc[60:63], v[128:135], v[16:23], acc[60:63] cbsz:0 blgp:0
  v_mfma_f32_16x16x128_f8f6f4 acc[64:67], v[72:79], v[24:31], acc[64:67] cbsz:0 blgp:0
  v_permlane16_swap_b32 v136, v138
  v_permlane16_swap_b32 v137, v139
  buffer_store_dwordx4 v[136:139], v7, s[16:19], s7 offen offset:64 nt
  v_accvgpr_read_b32 v136, acc16
  v_accvgpr_read_b32 v137, acc17
  v_accvgpr_read_b32 v138, acc18
  v_accvgpr_read_b32 v139, acc19
  v_accvgpr_read_b32 v140, acc20
  v_accvgpr_read_b32 v141, acc21
  v_accvgpr_read_b32 v142, acc22
  v_accvgpr_read_b32 v143, acc23
  v_cvt_pk_bf16_f32 v136, v136, v137
  v_cvt_pk_bf16_f32 v137, v138, v139
  v_cvt_pk_bf16_f32 v138, v140, v141
  v_cvt_pk_bf16_f32 v139, v142, v143
  v_mfma_f32_16x16x128_f8f6f4 acc[68:71], v[80:87], v[24:31], acc[68:71] cbsz:0 blgp:0
  v_mfma_f32_16x16x128_f8f6f4 acc[72:75], v[88:95], v[24:31], acc[72:75] cbsz:0 blgp:0
  v_permlane16_swap_b32 v136, v138
  v_permlane16_swap_b32 v137, v139
  buffer_store_dwordx4 v[136:139], v7, s[16:19], s7 offen offset:128 nt
  v_accvgpr_read_b32 v136, acc24
  v_accvgpr_read_b32 v137, acc25
  v_accvgpr_read_b32 v138, acc26
  v_accvgpr_read_b32 v139, acc27
  v_accvgpr_read_b32 v140, acc28
  v_accvgpr_read_b32 v141, acc29
  v_accvgpr_read_b32 v142, acc30
  v_accvgpr_read_b32 v143, acc31
  v_cvt_pk_bf16_f32 v136, v136, v137
  v_cvt_pk_bf16_f32 v137, v138, v139
  v_cvt_pk_bf16_f32 v138, v140, v141
  v_cvt_pk_bf16_f32 v139, v142, v143
  v_mfma_f32_16x16x128_f8f6f4 acc[76:79], v[96:103], v[24:31], acc[76:79] cbsz:0 blgp:0
  v_mfma_f32_16x16x128_f8f6f4 acc[80:83], v[104:111], v[24:31], acc[80:83] cbsz:0 blgp:0
  v_permlane16_swap_b32 v136, v138
  v_permlane16_swap_b32 v137, v139
  buffer_store_dwordx4 v[136:139], v7, s[16:19], s7 offen offset:192 nt
  s_add_u32 s7, s7, 0x20000
  v_accvgpr_read_b32 v136, acc32
  v_accvgpr_read_b32 v137, acc33
  v_accvgpr_read_b32 v138, acc34
  v_accvgpr_read_b32 v139, acc35
  v_accvgpr_read_b32 v140, acc36
  v_accvgpr_read_b32 v141, acc37
  v_accvgpr_read_b32 v142, acc38
  v_accvgpr_read_b32 v143, acc39
  v_cvt_pk_bf16_f32 v136, v136, v137
  v_cvt_pk_bf16_f32 v137, v138, v139
  v_cvt_pk_bf16_f32 v138, v140, v141
  v_cvt_pk_bf16_f32 v139, v142, v143
  v_mfma_f32_16x16x128_f8f6f4 acc[84:87], v[112:119], v[24:31], acc[84:87] cbsz:0 blgp:0
  v_mfma_f32_16x16x128_f8f6f4 acc[88:91], v[120:127], v[24:31], acc[88:91] cbsz:0 blgp:0
  v_permlane16_swap_b32 v136, v138
  v_permlane16_swap_b32 v137, v139
  buffer_store_dwordx4 v[136:139], v7, s[16:19], s7 offen offset:0 nt
  v_accvgpr_read_b32 v136, acc40
  v_accvgpr_read_b32 v137, acc41
  v_accvgpr_read_b32 v138, acc42
  v_accvgpr_read_b32 v139, acc43
  v_accvgpr_read_b32 v140, acc44
  v_accvgpr_read_b32 v141, acc45
  v_accvgpr_read_b32 v142, acc46
  v_accvgpr_read_b32 v143, acc47
  v_cvt_pk_bf16_f32 v136, v136, v137
  v_cvt_pk_bf16_f32 v137, v138, v139
  v_cvt_pk_bf16_f32 v138, v140, v141
  v_cvt_pk_bf16_f32 v139, v142, v143
  v_mfma_f32_16x16x128_f8f6f4 acc[92:95], v[128:135], v[24:31], acc[92:95] cbsz:0 blgp:0
  v_mfma_f32_16x16x128_f8f6f4 acc[96:99], v[72:79], v[32:39], acc[96:99] cbsz:0 blgp:0
  v_permlane16_swap_b32 v136, v138
  v_permlane16_swap_b32 v137, v139
  buffer_store_dwordx4 v[136:139], v7, s[16:19], s7 offen offset:64 nt
  v_accvgpr_read_b32 v136, acc48
  v_accvgpr_read_b32 v137, acc49
  v_accvgpr_read_b32 v138, acc50
  v_accvgpr_read_b32 v139, acc51
  v_accvgpr_read_b32 v140, acc52
  v_accvgpr_read_b32 v141, acc53
  v_accvgpr_read_b32 v142, acc54
  v_accvgpr_read_b32 v143, acc55
  v_cvt_pk_bf16_f32 v136, v136, v137
  v_cvt_pk_bf16_f32 v137, v138, v139
  v_cvt_pk_bf16_f32 v138, v140, v141
  v_cvt_pk_bf16_f32 v139, v142, v143
  v_mfma_f32_16x16x128_f8f6f4 acc[100:103], v[80:87], v[32:39], acc[100:103] cbsz:0 blgp:0
  v_mfma_f32_16x16x128_f8f6f4 acc[104:107], v[88:95], v[32:39], acc[104:107] cbsz:0 blgp:0
  v_permlane16_swap_b32 v136, v138
  v_permlane16_swap_b32 v137, v139
  buffer_store_dwordx4 v[136:139], v7, s[16:19], s7 offen offset:128 nt
  v_accvgpr_read_b32 v136, acc56
  v_accvgpr_read_b32 v137, acc57
  v_accvgpr_read_b32 v138, acc58
  v_accvgpr_read_b32 v139, acc59
  v_accvgpr_read_b32 v140, acc60
  v_accvgpr_read_b32 v141, acc61
  v_accvgpr_read_b32 v142, acc62
  v_accvgpr_read_b32 v143, acc63
  v_cvt_pk_bf16_f32 v136, v136, v137
  v_cvt_pk_bf16_f32 v137, v138, v139
  v_cvt_pk_bf16_f32 v138, v140, v141
  v_cvt_pk_bf16_f32 v139, v142, v143
  v_mfma_f32_16x16x128_f8f6f4 acc[108:111], v[96:103], v[32:39], acc[108:111] cbsz:0 blgp:0
  v_mfma_f32_16x16x128_f8f6f4 acc[112:115], v[104:111], v[32:39], acc[112:115] cbsz:0 blgp:0
  v_permlane16_swap_b32 v136, v138
  v_permlane16_swap_b32 v137, v139
  buffer_store_dwordx4 v[136:139], v7, s[16:19], s7 offen offset:192 nt
  s_add_u32 s7, s7, 0x20000
  v_accvgpr_read_b32 v136, acc64
  v_accvgpr_read_b32 v137, acc65
  v_accvgpr_read_b32 v138, acc66
  v_accvgpr_read_b32 v139, acc67
  v_accvgpr_read_b32 v140, acc68
  v_accvgpr_read_b32 v141, acc69
  v_accvgpr_read_b32 v142, acc70
  v_accvgpr_read_b32 v143, acc71
  v_cvt_pk_bf16_f32 v136, v136, v137
  v_cvt_pk_bf16_f32 v137, v138, v139
  v_cvt_pk_bf16_f32 v138, v140, v141
  v_cvt_pk_bf16_f32 v139, v142, v143
  v_mfma_f32_16x16x128_f8f6f4 acc[116:119], v[112:119], v[32:39], acc[116:119] cbsz:0 blgp:0
  v_mfma_f32_16x16x128_f8f6f4 acc[120:123], v[120:127], v[32:39], acc[120:123] cbsz:0 blgp:0
  v_permlane16_swap_b32 v136, v138
  v_permlane16_swap_b32 v137, v139
  buffer_store_dwordx4 v[136:139], v7, s[16:19], s7 offen offset:0 nt
  v_accvgpr_read_b32 v136, acc72
  v_accvgpr_read_b32 v137, acc73
  v_accvgpr_read_b32 v138, acc74
  v_accvgpr_read_b32 v139, acc75
  v_accvgpr_read_b32 v140, acc76
  v_accvgpr_read_b32 v141, acc77
  v_accvgpr_read_b32 v142, acc78
  v_accvgpr_read_b32 v143, acc79
  v_cvt_pk_bf16_f32 v136, v136, v137
  v_cvt_pk_bf16_f32 v137, v138, v139
  v_cvt_pk_bf16_f32 v138, v140, v141
  v_cvt_pk_bf16_f32 v139, v142, v143
  v_mfma_f32_16x16x128_f8f6f4 acc[124:127], v[128:135], v[32:39], acc[124:127] cbsz:0 blgp:0
  v_mfma_f32_16x16x128_f8f6f4 acc[128:131], v[72:79], v[40:47], acc[128:131] cbsz:0 blgp:0
  v_permlane16_swap_b32 v136, v138
  v_permlane16_swap_b32 v137, v139
  buffer_store_dwordx4 v[136:139], v7, s[16:19], s7 offen offset:64 nt
  v_accvgpr_read_b32 v136, acc80
  v_accvgpr_read_b32 v137, acc81
  v_accvgpr_read_b32 v138, acc82
  v_accvgpr_read_b32 v139, acc83
  v_accvgpr_read_b32 v140, acc84
  v_accvgpr_read_b32 v141, acc85
  v_accvgpr_read_b32 v142, acc86
  v_accvgpr_read_b32 v143, acc87
  v_cvt_pk_bf16_f32 v136, v136, v137
  v_cvt_pk_bf16_f32 v137, v138, v139
  v_cvt_pk_bf16_f32 v138, v140, v141
  v_cvt_pk_bf16_f32 v139, v142, v143
  v_mfma_f32_16x16x128_f8f6f4 acc[132:135], v[80:87], v[40:47], acc[132:135] cbsz:0 blgp:0
  v_mfma_f32_16x16x128_f8f6f4 acc[136:139], v[88:95], v[40:47], acc[136:139] cbsz:0 blgp:0
  v_permlane16_swap_b32 v136, v138
  v_permlane16_swap_b32 v137, v139
  buffer_store_dwordx4 v[136:139], v7, s[16:19], s7 offen offset:128 nt
  v_accvgpr_read_b32 v136, acc88
  v_accvgpr_read_b32 v137, acc89
  v_accvgpr_read_b32 v138, acc90
  v_accvgpr_read_b32 v139, acc91
  v_accvgpr_read_b32 v140, acc92
  v_accvgpr_read_b32 v141, acc93
  v_accvgpr_read_b32 v142, acc94
  v_accvgpr_read_b32 v143, acc95
  v_cvt_pk_bf16_f32 v136, v136, v137
  v_cvt_pk_bf16_f32 v137, v138, v139
  v_cvt_pk_bf16_f32 v138, v140, v141
  v_cvt_pk_bf16_f32 v139, v142, v143
  v_mfma_f32_16x16x128_f8f6f4 acc[140:143], v[96:103], v[40:47], acc[140:143] cbsz:0 blgp:0
  v_mfma_f32_16x16x128_f8f6f4 acc[144:147], v[104:111], v[40:47], acc[144:147] cbsz:0 blgp:0
  v_permlane16_swap_b32 v136, v138
  v_permlane16_swap_b32 v137, v139
  buffer_store_dwordx4 v[136:139], v7, s[16:19], s7 offen offset:192 nt
  s_add_u32 s7, s7, 0x20000
  v_accvgpr_read_b32 v136, acc96
  v_accvgpr_read_b32 v137, acc97
  v_accvgpr_read_b32 v138, acc98
  v_accvgpr_read_b32 v139, acc99
  v_accvgpr_read_b32 v140, acc100
  v_accvgpr_read_b32 v141, acc101
  v_accvgpr_read_b32 v142, acc102
  v_accvgpr_read_b32 v143, acc103
  v_cvt_pk_bf16_f32 v136, v136, v137
  v_cvt_pk_bf16_f32 v137, v138, v139
  v_cvt_pk_bf16_f32 v138, v140, v141
  v_cvt_pk_bf16_f32 v139, v142, v143
  v_mfma_f32_16x16x128_f8f6f4 acc[148:151], v[112:119], v[40:47], acc[148:151] cbsz:0 blgp:0
  v_mfma_f32_16x16x128_f8f6f4 acc[152:155], v[120:127], v[40:47], acc[152:155] cbsz:0 blgp:0
  v_permlane16_swap_b32 v136, v138
  v_permlane16_swap_b32 v137, v139
  buffer_store_dwordx4 v[136:139], v7, s[16:19], s7 offen offset:0 nt
  v_accvgpr_read_b32 v136, acc104
  v_accvgpr_read_b32 v137, acc105
  v_accvgpr_read_b32 v138, acc106
  v_accvgpr_read_b32 v139, acc107
  v_accvgpr_read_b32 v140, acc108
  v_accvgpr_read_b32 v141, acc109
  v_accvgpr_read_b32 v142, acc110
  v_accvgpr_read_b32 v143, acc111
  v_cvt_pk_bf16_f32 v136, v136, v137
  v_cvt_pk_bf16_f32 v137, v138, v139
  v_cvt_pk_bf16_f32 v138, v140, v141
  v_cvt_pk_bf16_f32 v139, v142, v143
  v_mfma_f32_16x16x128_f8f6f4 acc[156:159], v[128:135], v[40:47], acc[156:159] cbsz:0 blgp:0
  v_mfma_f32_16x16x128_f8f6f4 acc[160:163], v[72:79], v[48:55], acc[160:163] cbsz:0 blgp:0
  v_permlane16_swap_b32 v136, v138
  v_permlane16_swap_b32 v137, v139
  buffer_store_dwordx4 v[136:139], v7, s[16:19], s7 offen offset:64 nt
  v_accvgpr_read_b32 v136, acc112
  v_accvgpr_read_b32 v137, acc113
  v_accvgpr_read_b32 v138, acc114
  v_accvgpr_read_b32 v139, acc115
  v_accvgpr_read_b32 v140, acc116
  v_accvgpr_read_b32 v141, acc117
  v_accvgpr_read_b32 v142, acc118
  v_accvgpr_read_b32 v143, acc119
  v_cvt_pk_bf16_f32 v136, v136, v137
  v_cvt_pk_bf16_f32 v137, v138, v139
  v_cvt_pk_bf16_f32 v138, v140, v141
  v_cvt_pk_bf16_f32 v139, v142, v143
  v_mfma_f32_16x16x128_f8f6f4 acc[164:167], v[80:87], v[48:55], acc[164:167] cbsz:0 blgp:0
  v_mfma_f32_16x16x128_f8f6f4 acc[168:171], v[88:95], v[48:55], acc[168:171] cbsz:0 blgp:0
  v_permlane16_swap_b32 v136, v138
  v_permlane16_swap_b32 v137, v139
  buffer_store_dwordx4 v[136:139], v7, s[16:19], s7 offen offset:128 nt
  v_accvgpr_read_b32 v136, acc120
  v_accvgpr_read_b32 v137, acc121
  v_accvgpr_read_b32 v138, acc122
  v_accvgpr_read_b32 v139, acc123
  v_accvgpr_read_b32 v140, acc124
  v_accvgpr_read_b32 v141, acc125
  v_accvgpr_read_b32 v142, acc126
  v_accvgpr_read_b32 v143, acc127
  v_cvt_pk_bf16_f32 v136, v136, v137
  v_cvt_pk_bf16_f32 v137, v138, v139
  v_cvt_pk_bf16_f32 v138, v140, v141
  v_cvt_pk_bf16_f32 v139, v142, v143
  v_mfma_f32_16x16x128_f8f6f4 acc[172:175], v[96:103], v[48:55], acc[172:175] cbsz:0 blgp:0
  v_mfma_f32_16x16x128_f8f6f4 acc[176:179], v[104:111], v[48:55], acc[176:179] cbsz:0 blgp:0
  v_permlane16_swap_b32 v136, v138
  v_permlane16_swap_b32 v137, v139
  buffer_store_dwordx4 v[136:139], v7, s[16:19], s7 offen offset:192 nt
  s_add_u32 s7, s7, 0x20000
  v_accvgpr_read_b32 v136, acc128
  v_accvgpr_read_b32 v137, acc129
  v_accvgpr_read_b32 v138, acc130
  v_accvgpr_read_b32 v139, acc131
  v_accvgpr_read_b32 v140, acc132
  v_accvgpr_read_b32 v141, acc133
  v_accvgpr_read_b32 v142, acc134
  v_accvgpr_read_b32 v143, acc135
  v_cvt_pk_bf16_f32 v136, v136, v137
  v_cvt_pk_bf16_f32 v137, v138, v139
  v_cvt_pk_bf16_f32 v138, v140, v141
  v_cvt_pk_bf16_f32 v139, v142, v143
  v_mfma_f32_16x16x128_f8f6f4 acc[180:183], v[112:119], v[48:55], acc[180:183] cbsz:0 blgp:0
  v_mfma_f32_16x16x128_f8f6f4 acc[184:187], v[120:127], v[48:55], acc[184:187] cbsz:0 blgp:0
  v_permlane16_swap_b32 v136, v138
  v_permlane16_swap_b32 v137, v139
  buffer_store_dwordx4 v[136:139], v7, s[16:19], s7 offen offset:0 nt
  v_accvgpr_read_b32 v136, acc136
  v_accvgpr_read_b32 v137, acc137
  v_accvgpr_read_b32 v138, acc138
  v_accvgpr_read_b32 v139, acc139
  v_accvgpr_read_b32 v140, acc140
  v_accvgpr_read_b32 v141, acc141
  v_accvgpr_read_b32 v142, acc142
  v_accvgpr_read_b32 v143, acc143
  v_cvt_pk_bf16_f32 v136, v136, v137
  v_cvt_pk_bf16_f32 v137, v138, v139
  v_cvt_pk_bf16_f32 v138, v140, v141
  v_cvt_pk_bf16_f32 v139, v142, v143
  v_mfma_f32_16x16x128_f8f6f4 acc[188:191], v[128:135], v[48:55], acc[188:191] cbsz:0 blgp:0
  v_mfma_f32_16x16x128_f8f6f4 acc[192:195], v[72:79], v[56:63], acc[192:195] cbsz:0 blgp:0
  v_permlane16_swap_b32 v136, v138
  v_permlane16_swap_b32 v137, v139
  buffer_store_dwordx4 v[136:139], v7, s[16:19], s7 offen offset:64 nt
  v_accvgpr_read_b32 v136, acc144
  v_accvgpr_read_b32 v137, acc145
  v_accvgpr_read_b32 v138, acc146
  v_accvgpr_read_b32 v139, acc147
  v_accvgpr_read_b32 v140, acc148
  v_accvgpr_read_b32 v141, acc149
  v_accvgpr_read_b32 v142, acc150
  v_accvgpr_read_b32 v143, acc151
  v_cvt_pk_bf16_f32 v136, v136, v137
  v_cvt_pk_bf16_f32 v137, v138, v139
  v_cvt_pk_bf16_f32 v138, v140, v141
  v_cvt_pk_bf16_f32 v139, v142, v143
  v_mfma_f32_16x16x128_f8f6f4 acc[196:199], v[80:87], v[56:63], acc[196:199] cbsz:0 blgp:0
  v_mfma_f32_16x16x128_f8f6f4 acc[200:203], v[88:95], v[56:63], acc[200:203] cbsz:0 blgp:0
  v_permlane16_swap_b32 v136, v138
  v_permlane16_swap_b32 v137, v139
  buffer_store_dwordx4 v[136:139], v7, s[16:19], s7 offen offset:128 nt
  v_accvgpr_read_b32 v136, acc152
  v_accvgpr_read_b32 v137, acc153
  v_accvgpr_read_b32 v138, acc154
  v_accvgpr_read_b32 v139, acc155
  v_accvgpr_read_b32 v140, acc156
  v_accvgpr_read_b32 v141, acc157
  v_accvgpr_read_b32 v142, acc158
  v_accvgpr_read_b32 v143, acc159
  v_cvt_pk_bf16_f32 v136, v136, v137
  v_cvt_pk_bf16_f32 v137, v138, v139
  v_cvt_pk_bf16_f32 v138, v140, v141
  v_cvt_pk_bf16_f32 v139, v142, v143
  v_mfma_f32_16x16x128_f8f6f4 acc[204:207], v[96:103], v[56:63], acc[204:207] cbsz:0 blgp:0
  v_mfma_f32_16x16x128_f8f6f4 acc[208:211], v[104:111], v[56:63], acc[208:211] cbsz:0 blgp:0
  v_permlane16_swap_b32 v136, v138
  v_permlane16_swap_b32 v137, v139
  buffer_store_dwordx4 v[136:139], v7, s[16:19], s7 offen offset:192 nt
  s_add_u32 s7, s7, 0x20000
  v_accvgpr_read_b32 v136, acc160
  v_accvgpr_read_b32 v137, acc161
  v_accvgpr_read_b32 v138, acc162
  v_accvgpr_read_b32 v139, acc163
  v_accvgpr_read_b32 v140, acc164
  v_accvgpr_read_b32 v141, acc165
  v_accvgpr_read_b32 v142, acc166
  v_accvgpr_read_b32 v143, acc167
  v_cvt_pk_bf16_f32 v136, v136, v137
  v_cvt_pk_bf16_f32 v137, v138, v139
  v_cvt_pk_bf16_f32 v138, v140, v141
  v_cvt_pk_bf16_f32 v139, v142, v143
  v_mfma_f32_16x16x128_f8f6f4 acc[212:215], v[112:119], v[56:63], acc[212:215] cbsz:0 blgp:0
  v_mfma_f32_16x16x128_f8f6f4 acc[216:219], v[120:127], v[56:63], acc[216:219] cbsz:0 blgp:0
  v_permlane16_swap_b32 v136, v138
  v_permlane16_swap_b32 v137, v139
  buffer_store_dwordx4 v[136:139], v7, s[16:19], s7 offen offset:0 nt
  v_accvgpr_read_b32 v136, acc168
  v_accvgpr_read_b32 v137, acc169
  v_accvgpr_read_b32 v138, acc170
  v_accvgpr_read_b32 v139, acc171
  v_accvgpr_read_b32 v140, acc172
  v_accvgpr_read_b32 v141, acc173
  v_accvgpr_read_b32 v142, acc174
  v_accvgpr_read_b32 v143, acc175
  v_cvt_pk_bf16_f32 v136, v136, v137
  v_cvt_pk_bf16_f32 v137, v138, v139
  v_cvt_pk_bf16_f32 v138, v140, v141
  v_cvt_pk_bf16_f32 v139, v142, v143
  v_mfma_f32_16x16x128_f8f6f4 acc[220:223], v[128:135], v[56:63], acc[220:223] cbsz:0 blgp:0
  s_waitcnt lgkmcnt(0)
  v_mfma_f32_16x16x128_f8f6f4 acc[224:227], v[72:79], v[64:71], acc[224:227] cbsz:0 blgp:0
  v_permlane16_swap_b32 v136, v138
  v_permlane16_swap_b32 v137, v139
  buffer_store_dwordx4 v[136:139], v7, s[16:19], s7 offen offset:64 nt
  v_accvgpr_read_b32 v136, acc176
  v_accvgpr_read_b32 v137, acc177
  v_accvgpr_read_b32 v138, acc178
  v_accvgpr_read_b32 v139, acc179
  v_accvgpr_read_b32 v140, acc180
  v_accvgpr_read_b32 v141, acc181
  v_accvgpr_read_b32 v142, acc182
  v_accvgpr_read_b32 v143, acc183
  v_cvt_pk_bf16_f32 v136, v136, v137
  v_cvt_pk_bf16_f32 v137, v138, v139
  v_cvt_pk_bf16_f32 v138, v140, v141
  v_cvt_pk_bf16_f32 v139, v142, v143
  v_mfma_f32_16x16x128_f8f6f4 acc[228:231], v[80:87], v[64:71], acc[228:231] cbsz:0 blgp:0
  v_mfma_f32_16x16x128_f8f6f4 acc[232:235], v[88:95], v[64:71], acc[232:235] cbsz:0 blgp:0
  v_permlane16_swap_b32 v136, v138
  v_permlane16_swap_b32 v137, v139
  buffer_store_dwordx4 v[136:139], v7, s[16:19], s7 offen offset:128 nt
  v_accvgpr_read_b32 v136, acc184
  v_accvgpr_read_b32 v137, acc185
  v_accvgpr_read_b32 v138, acc186
  v_accvgpr_read_b32 v139, acc187
  v_accvgpr_read_b32 v140, acc188
  v_accvgpr_read_b32 v141, acc189
  v_accvgpr_read_b32 v142, acc190
  v_accvgpr_read_b32 v143, acc191
  v_cvt_pk_bf16_f32 v136, v136, v137
  v_cvt_pk_bf16_f32 v137, v138, v139
  v_cvt_pk_bf16_f32 v138, v140, v141
  v_cvt_pk_bf16_f32 v139, v142, v143
  v_mfma_f32_16x16x128_f8f6f4 acc[236:239], v[96:103], v[64:71], acc[236:239] cbsz:0 blgp:0
  v_mfma_f32_16x16x128_f8f6f4 acc[240:243], v[104:111], v[64:71], acc[240:243] cbsz:0 blgp:0
  v_permlane16_swap_b32 v136, v138
  v_permlane16_swap_b32 v137, v139
  buffer_store_dwordx4 v[136:139], v7, s[16:19], s7 offen offset:192 nt
  s_add_u32 s7, s7, 0x20000
  v_accvgpr_read_b32 v136, acc192
  v_accvgpr_read_b32 v137, acc193
  v_accvgpr_read_b32 v138, acc194
  v_accvgpr_read_b32 v139, acc195
  v_accvgpr_read_b32 v140, acc196
  v_accvgpr_read_b32 v141, acc197
  v_accvgpr_read_b32 v142, acc198
  v_accvgpr_read_b32 v143, acc199
  v_cvt_pk_bf16_f32 v136, v136, v137
  v_cvt_pk_bf16_f32 v137, v138, v139
  v_cvt_pk_bf16_f32 v138, v140, v141
  v_cvt_pk_bf16_f32 v139, v142, v143
  v_mfma_f32_16x16x128_f8f6f4 acc[244:247], v[112:119], v[64:71], acc[244:247] cbsz:0 blgp:0
  v_mfma_f32_16x16x128_f8f6f4 acc[248:251], v[120:127], v[64:71], acc[248:251] cbsz:0 blgp:0
  v_permlane16_swap_b32 v136, v138
  v_permlane16_swap_b32 v137, v139
  buffer_store_dwordx4 v[136:139], v7, s[16:19], s7 offen offset:0 nt
  v_accvgpr_read_b32 v136, acc200
  v_accvgpr_read_b32 v137, acc201
  v_accvgpr_read_b32 v138, acc202
  v_accvgpr_read_b32 v139, acc203
  v_accvgpr_read_b32 v140, acc204
  v_accvgpr_read_b32 v141, acc205
  v_accvgpr_read_b32 v142, acc206
  v_accvgpr_read_b32 v143, acc207
  v_cvt_pk_bf16_f32 v136, v136, v137
  v_cvt_pk_bf16_f32 v137, v138, v139
  v_cvt_pk_bf16_f32 v138, v140, v141
  v_cvt_pk_bf16_f32 v139, v142, v143
  v_mfma_f32_16x16x128_f8f6f4 acc[252:255], v[128:135], v[64:71], acc[252:255] cbsz:0 blgp:0
  v_permlane16_swap_b32 v136, v138
  v_permlane16_swap_b32 v137, v139
  buffer_store_dwordx4 v[136:139], v7, s[16:19], s7 offen offset:64 nt
  v_accvgpr_read_b32 v136, acc208
  v_accvgpr_read_b32 v137, acc209
  v_accvgpr_read_b32 v138, acc210
  v_accvgpr_read_b32 v139, acc211
  v_accvgpr_read_b32 v140, acc212
  v_accvgpr_read_b32 v141, acc213
  v_accvgpr_read_b32 v142, acc214
  v_accvgpr_read_b32 v143, acc215
  v_cvt_pk_bf16_f32 v136, v136, v137
  v_cvt_pk_bf16_f32 v137, v138, v139
  v_cvt_pk_bf16_f32 v138, v140, v141
  v_cvt_pk_bf16_f32 v139, v142, v143
  s_nop 0
  v_permlane16_swap_b32 v136, v138
  v_permlane16_swap_b32 v137, v139
  buffer_store_dwordx4 v[136:139], v7, s[16:19], s7 offen offset:128 nt
  v_accvgpr_read_b32 v136, acc216
  v_accvgpr_read_b32 v137, acc217
  v_accvgpr_read_b32 v138, acc218
  v_accvgpr_read_b32 v139, acc219
  v_accvgpr_read_b32 v140, acc220
  v_accvgpr_read_b32 v141, acc221
  v_accvgpr_read_b32 v142, acc222
  v_accvgpr_read_b32 v143, acc223
  v_cvt_pk_bf16_f32 v136, v136, v137
  v_cvt_pk_bf16_f32 v137, v138, v139
  v_cvt_pk_bf16_f32 v138, v140, v141
  v_cvt_pk_bf16_f32 v139, v142, v143
  s_nop 0
  v_permlane16_swap_b32 v136, v138
  v_permlane16_swap_b32 v137, v139
  buffer_store_dwordx4 v[136:139], v7, s[16:19], s7 offen offset:192 nt
  s_add_u32 s7, s7, 0x20000
  v_accvgpr_read_b32 v136, acc224
  v_accvgpr_read_b32 v137, acc225
  v_accvgpr_read_b32 v138, acc226
  v_accvgpr_read_b32 v139, acc227
  v_accvgpr_read_b32 v140, acc228
  v_accvgpr_read_b32 v141, acc229
  v_accvgpr_read_b32 v142, acc230
  v_accvgpr_read_b32 v143, acc231
  v_cvt_pk_bf16_f32 v136, v136, v137
  v_cvt_pk_bf16_f32 v137, v138, v139
  v_cvt_pk_bf16_f32 v138, v140, v141
  v_cvt_pk_bf16_f32 v139, v142, v143
  s_nop 0
  v_permlane16_swap_b32 v136, v138
  v_permlane16_swap_b32 v137, v139
  buffer_store_dwordx4 v[136:139], v7, s[16:19], s7 offen offset:0 nt
  v_accvgpr_read_b32 v136, acc232
  v_accvgpr_read_b32 v137, acc233
  v_accvgpr_read_b32 v138, acc234
  v_accvgpr_read_b32 v139, acc235
  v_accvgpr_read_b32 v140, acc236
  v_accvgpr_read_b32 v141, acc237
  v_accvgpr_read_b32 v142, acc238
  v_accvgpr_read_b32 v143, acc239
  v_cvt_pk_bf16_f32 v136, v136, v137
  v_cvt_pk_bf16_f32 v137, v138, v139
  v_cvt_pk_bf16_f32 v138, v140, v141
  v_cvt_pk_bf16_f32 v139, v142, v143
  s_nop 0
  v_permlane16_swap_b32 v136, v138
  v_permlane16_swap_b32 v137, v139
  buffer_store_dwordx4 v[136:139], v7, s[16:19], s7 offen offset:64 nt
  v_accvgpr_read_b32 v136, acc240
  v_accvgpr_read_b32 v137, acc241
  v_accvgpr_read_b32 v138, acc242
  v_accvgpr_read_b32 v139, acc243
  v_accvgpr_read_b32 v140, acc244
  v_accvgpr_read_b32 v141, acc245
  v_accvgpr_read_b32 v142, acc246
  v_accvgpr_read_b32 v143, acc247
  v_cvt_pk_bf16_f32 v136, v136, v137
  v_cvt_pk_bf16_f32 v137, v138, v139
  v_cvt_pk_bf16_f32 v138, v140, v141
  v_cvt_pk_bf16_f32 v139, v142, v143
  s_nop 0
  v_permlane16_swap_b32 v136, v138
  v_permlane16_swap_b32 v137, v139
  buffer_store_dwordx4 v[136:139], v7, s[16:19], s7 offen offset:128 nt
  v_accvgpr_read_b32 v136, acc248
  v_accvgpr_read_b32 v137, acc249
  v_accvgpr_read_b32 v138, acc250
  v_accvgpr_read_b32 v139, acc251
  v_accvgpr_read_b32 v140, acc252
  v_accvgpr_read_b32 v141, acc253
  v_accvgpr_read_b32 v142, acc254
  v_accvgpr_read_b32 v143, acc255
  v_cvt_pk_bf16_f32 v136, v136, v137
  v_cvt_pk_bf16_f32 v137, v138, v139
  v_cvt_pk_bf16_f32 v138, v140, v141
  v_cvt_pk_bf16_f32 v139, v142, v143
  s_nop 0
  v_permlane16_swap_b32 v136, v138
  v_permlane16_swap_b32 v137, v139
  buffer_store_dwordx4 v[136:139], v7, s[16:19], s7 offen offset:192 nt
  s_add_u32 s7, s7, 0x20000
  s_endpgm
.rodata
.p2align 6
.amdhsa_kernel gemm_tile_mfma_cdna4
  .amdhsa_next_free_sgpr 27
  .amdhsa_next_free_vgpr 400
  .amdhsa_accum_offset 144
  .amdhsa_group_segment_fixed_size 131072
  .amdhsa_user_sgpr_kernarg_segment_ptr 1
  .amdhsa_system_sgpr_workgroup_id_x 1
  .amdhsa_system_sgpr_workgroup_id_y 1
  .amdhsa_system_sgpr_workgroup_id_z 1
  .amdhsa_system_vgpr_workitem_id 0
.end_amdhsa_kernel
.rodata
.p2align 6
.amdgpu_metadata
amdhsa.version:
- 1
- 0
amdhsa.kernels:
- .name: 'gemm_tile_mfma_cdna4'
  .symbol: gemm_tile_mfma_cdna4.kd
  .kernarg_segment_size: 48
  .group_segment_fixed_size: 131072
  .private_segment_fixed_size: 0
  .kernarg_segment_align: 4
  .wavefront_size: 64
  .sgpr_count: 27
  .vgpr_count: 144
  .agpr_count: 256
  .max_flat_workgroup_size: 256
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

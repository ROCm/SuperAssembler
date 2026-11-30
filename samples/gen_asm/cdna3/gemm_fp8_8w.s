
// Copyright Advanced Micro Devices, Inc.
// SPDX-License-Identifier: MIT
// THIS FILE IS GENERATED. DO NOT MODIFY MANUALLY!

.text
.globl gemm_fp8_8w
.p2align 8
.type gemm_fp8_8w,@function
  gemm_fp8_8w:
  s_load_dwordx2 s[4:5], s[0:1], 0x0
  s_load_dwordx2 s[6:7], s[0:1], 0x8
  s_load_dwordx2 s[8:9], s[0:1], 0x10
  s_load_dword s10, s[0:1], 0x18
  s_load_dword s11, s[0:1], 0x1c
  s_load_dword s12, s[0:1], 0x20
  s_waitcnt lgkmcnt(0)
  v_lshrrev_b32 v1, 0x6, v0
  v_and_b32 v2, 0x3f, v0
  v_lshrrev_b32 v3, 0x2, v1
  v_and_b32 v4, 0x3, v1
  v_and_b32 v5, 0xf, v2
  v_lshrrev_b32 v6, 0x4, v2
  v_lshlrev_b32 v6, 0x3, v6
  v_lshlrev_b32 v7, 0x3, v5
  s_mul_i32 s13, s3, 0x100
  s_mul_i32 s13, s13, s11
  s_add_u32 s20, s4, s13
  s_addc_u32 s21, s5, 0x0
  s_mov_b32 s22, 0xffffffff
  s_mov_b32 s23, 0x20000
  s_mul_i32 s13, s2, 0x100
  s_mul_i32 s13, s13, s11
  s_add_u32 s24, s6, s13
  s_addc_u32 s25, s7, 0x0
  s_mov_b32 s26, 0xffffffff
  s_mov_b32 s27, 0x20000
  v_lshrrev_b32 v108, 0x1, v0
  v_mul_lo_u32 v16, v108, s11
  v_and_b32 v108, 0x1, v0
  v_lshlrev_b32 v108, 0x6, v108
  v_add_u32_e64 v16, v16, v108
  v_lshrrev_b32 v108, 0x1, v0
  v_lshlrev_b32 v109, 0x7, v108
  v_and_b32 v108, 0xf, v108
  v_lshlrev_b32 v108, 0x3, v108
  v_and_b32 v110, 0x1, v0
  v_lshlrev_b32 v110, 0x6, v110
  v_add_u32 v8, 0x0, v110
  v_xor_b32 v8, v8, v108
  v_add_u32_e64 v8, v109, v8
  v_add_u32 v9, 0x8, v110
  v_xor_b32 v9, v9, v108
  v_add_u32_e64 v9, v109, v9
  v_add_u32 v10, 0x10, v110
  v_xor_b32 v10, v10, v108
  v_add_u32_e64 v10, v109, v10
  v_add_u32 v11, 0x18, v110
  v_xor_b32 v11, v11, v108
  v_add_u32_e64 v11, v109, v11
  v_add_u32 v12, 0x20, v110
  v_xor_b32 v12, v12, v108
  v_add_u32_e64 v12, v109, v12
  v_add_u32 v13, 0x28, v110
  v_xor_b32 v13, v13, v108
  v_add_u32_e64 v13, v109, v13
  v_add_u32 v14, 0x30, v110
  v_xor_b32 v14, v14, v108
  v_add_u32_e64 v14, v109, v14
  v_add_u32 v15, 0x38, v110
  v_xor_b32 v15, v15, v108
  v_add_u32_e64 v15, v109, v15
  s_lshr_b32 s16, s11, 0x7
  v_mov_b32 v108, 0x0
  v_accvgpr_write_b32 acc0, v108
  v_accvgpr_write_b32 acc1, v108
  v_accvgpr_write_b32 acc2, v108
  v_accvgpr_write_b32 acc3, v108
  v_accvgpr_write_b32 acc4, v108
  v_accvgpr_write_b32 acc5, v108
  v_accvgpr_write_b32 acc6, v108
  v_accvgpr_write_b32 acc7, v108
  v_accvgpr_write_b32 acc8, v108
  v_accvgpr_write_b32 acc9, v108
  v_accvgpr_write_b32 acc10, v108
  v_accvgpr_write_b32 acc11, v108
  v_accvgpr_write_b32 acc12, v108
  v_accvgpr_write_b32 acc13, v108
  v_accvgpr_write_b32 acc14, v108
  v_accvgpr_write_b32 acc15, v108
  v_accvgpr_write_b32 acc16, v108
  v_accvgpr_write_b32 acc17, v108
  v_accvgpr_write_b32 acc18, v108
  v_accvgpr_write_b32 acc19, v108
  v_accvgpr_write_b32 acc20, v108
  v_accvgpr_write_b32 acc21, v108
  v_accvgpr_write_b32 acc22, v108
  v_accvgpr_write_b32 acc23, v108
  v_accvgpr_write_b32 acc24, v108
  v_accvgpr_write_b32 acc25, v108
  v_accvgpr_write_b32 acc26, v108
  v_accvgpr_write_b32 acc27, v108
  v_accvgpr_write_b32 acc28, v108
  v_accvgpr_write_b32 acc29, v108
  v_accvgpr_write_b32 acc30, v108
  v_accvgpr_write_b32 acc31, v108
  v_accvgpr_write_b32 acc32, v108
  v_accvgpr_write_b32 acc33, v108
  v_accvgpr_write_b32 acc34, v108
  v_accvgpr_write_b32 acc35, v108
  v_accvgpr_write_b32 acc36, v108
  v_accvgpr_write_b32 acc37, v108
  v_accvgpr_write_b32 acc38, v108
  v_accvgpr_write_b32 acc39, v108
  v_accvgpr_write_b32 acc40, v108
  v_accvgpr_write_b32 acc41, v108
  v_accvgpr_write_b32 acc42, v108
  v_accvgpr_write_b32 acc43, v108
  v_accvgpr_write_b32 acc44, v108
  v_accvgpr_write_b32 acc45, v108
  v_accvgpr_write_b32 acc46, v108
  v_accvgpr_write_b32 acc47, v108
  v_accvgpr_write_b32 acc48, v108
  v_accvgpr_write_b32 acc49, v108
  v_accvgpr_write_b32 acc50, v108
  v_accvgpr_write_b32 acc51, v108
  v_accvgpr_write_b32 acc52, v108
  v_accvgpr_write_b32 acc53, v108
  v_accvgpr_write_b32 acc54, v108
  v_accvgpr_write_b32 acc55, v108
  v_accvgpr_write_b32 acc56, v108
  v_accvgpr_write_b32 acc57, v108
  v_accvgpr_write_b32 acc58, v108
  v_accvgpr_write_b32 acc59, v108
  v_accvgpr_write_b32 acc60, v108
  v_accvgpr_write_b32 acc61, v108
  v_accvgpr_write_b32 acc62, v108
  v_accvgpr_write_b32 acc63, v108
  v_accvgpr_write_b32 acc64, v108
  v_accvgpr_write_b32 acc65, v108
  v_accvgpr_write_b32 acc66, v108
  v_accvgpr_write_b32 acc67, v108
  v_accvgpr_write_b32 acc68, v108
  v_accvgpr_write_b32 acc69, v108
  v_accvgpr_write_b32 acc70, v108
  v_accvgpr_write_b32 acc71, v108
  v_accvgpr_write_b32 acc72, v108
  v_accvgpr_write_b32 acc73, v108
  v_accvgpr_write_b32 acc74, v108
  v_accvgpr_write_b32 acc75, v108
  v_accvgpr_write_b32 acc76, v108
  v_accvgpr_write_b32 acc77, v108
  v_accvgpr_write_b32 acc78, v108
  v_accvgpr_write_b32 acc79, v108
  v_accvgpr_write_b32 acc80, v108
  v_accvgpr_write_b32 acc81, v108
  v_accvgpr_write_b32 acc82, v108
  v_accvgpr_write_b32 acc83, v108
  v_accvgpr_write_b32 acc84, v108
  v_accvgpr_write_b32 acc85, v108
  v_accvgpr_write_b32 acc86, v108
  v_accvgpr_write_b32 acc87, v108
  v_accvgpr_write_b32 acc88, v108
  v_accvgpr_write_b32 acc89, v108
  v_accvgpr_write_b32 acc90, v108
  v_accvgpr_write_b32 acc91, v108
  v_accvgpr_write_b32 acc92, v108
  v_accvgpr_write_b32 acc93, v108
  v_accvgpr_write_b32 acc94, v108
  v_accvgpr_write_b32 acc95, v108
  v_accvgpr_write_b32 acc96, v108
  v_accvgpr_write_b32 acc97, v108
  v_accvgpr_write_b32 acc98, v108
  v_accvgpr_write_b32 acc99, v108
  v_accvgpr_write_b32 acc100, v108
  v_accvgpr_write_b32 acc101, v108
  v_accvgpr_write_b32 acc102, v108
  v_accvgpr_write_b32 acc103, v108
  v_accvgpr_write_b32 acc104, v108
  v_accvgpr_write_b32 acc105, v108
  v_accvgpr_write_b32 acc106, v108
  v_accvgpr_write_b32 acc107, v108
  v_accvgpr_write_b32 acc108, v108
  v_accvgpr_write_b32 acc109, v108
  v_accvgpr_write_b32 acc110, v108
  v_accvgpr_write_b32 acc111, v108
  v_accvgpr_write_b32 acc112, v108
  v_accvgpr_write_b32 acc113, v108
  v_accvgpr_write_b32 acc114, v108
  v_accvgpr_write_b32 acc115, v108
  v_accvgpr_write_b32 acc116, v108
  v_accvgpr_write_b32 acc117, v108
  v_accvgpr_write_b32 acc118, v108
  v_accvgpr_write_b32 acc119, v108
  v_accvgpr_write_b32 acc120, v108
  v_accvgpr_write_b32 acc121, v108
  v_accvgpr_write_b32 acc122, v108
  v_accvgpr_write_b32 acc123, v108
  v_accvgpr_write_b32 acc124, v108
  v_accvgpr_write_b32 acc125, v108
  v_accvgpr_write_b32 acc126, v108
  v_accvgpr_write_b32 acc127, v108
  v_lshlrev_b32 v108, 0x7, v3
  v_add_u32_e64 v108, v108, v5
  v_lshlrev_b32 v108, 0x7, v108
  v_lshlrev_b32 v109, 0x6, v4
  v_add_u32_e64 v109, v109, v5
  v_lshlrev_b32 v109, 0x7, v109
  v_add_u32 v109, 0x8000, v109
  v_xor_b32 v110, v6, v7
  v_add_u32_e64 v98, v108, v110
  v_add_u32_e64 v102, v109, v110
  v_add_u32 v110, 0x20, v6
  v_xor_b32 v110, v110, v7
  v_add_u32_e64 v99, v108, v110
  v_add_u32_e64 v103, v109, v110
  v_add_u32 v110, 0x40, v6
  v_xor_b32 v110, v110, v7
  v_add_u32_e64 v100, v108, v110
  v_add_u32_e64 v104, v109, v110
  v_add_u32 v110, 0x60, v6
  v_xor_b32 v110, v110, v7
  v_add_u32_e64 v101, v108, v110
  v_add_u32_e64 v105, v109, v110
  s_mov_b32 s18, 0x0
  buffer_load_dwordx4 v[18:21], v16, s[20:23], s18 offen offset:0
  buffer_load_dwordx4 v[22:25], v16, s[20:23], s18 offen offset:16
  buffer_load_dwordx4 v[26:29], v16, s[20:23], s18 offen offset:32
  buffer_load_dwordx4 v[30:33], v16, s[20:23], s18 offen offset:48
  buffer_load_dwordx4 v[34:37], v16, s[24:27], s18 offen offset:0
  buffer_load_dwordx4 v[38:41], v16, s[24:27], s18 offen offset:16
  buffer_load_dwordx4 v[42:45], v16, s[24:27], s18 offen offset:32
  buffer_load_dwordx4 v[46:49], v16, s[24:27], s18 offen offset:48
  s_waitcnt vmcnt(0)
  ds_write_b64 v8, v[18:19]
  ds_write_b64 v9, v[20:21]
  ds_write_b64 v10, v[22:23]
  ds_write_b64 v11, v[24:25]
  ds_write_b64 v12, v[26:27]
  ds_write_b64 v13, v[28:29]
  ds_write_b64 v14, v[30:31]
  ds_write_b64 v15, v[32:33]
  ds_write_b64 v8, v[34:35] offset:32768
  ds_write_b64 v9, v[36:37] offset:32768
  ds_write_b64 v10, v[38:39] offset:32768
  ds_write_b64 v11, v[40:41] offset:32768
  ds_write_b64 v12, v[42:43] offset:32768
  ds_write_b64 v13, v[44:45] offset:32768
  ds_write_b64 v14, v[46:47] offset:32768
  ds_write_b64 v15, v[48:49] offset:32768
  s_waitcnt lgkmcnt(0)
  s_barrier
  s_cmp_le_u32 s16, 0x1
  s_cbranch_scc1 epilogue
  s_mov_b32 s15, 0x1
  main_loop:
  s_add_u32 s18, s18, 0x80
  buffer_load_dwordx4 v[18:21], v16, s[20:23], s18 offen offset:0
  buffer_load_dwordx4 v[22:25], v16, s[20:23], s18 offen offset:16
  buffer_load_dwordx4 v[26:29], v16, s[20:23], s18 offen offset:32
  buffer_load_dwordx4 v[30:33], v16, s[20:23], s18 offen offset:48
  buffer_load_dwordx4 v[34:37], v16, s[24:27], s18 offen offset:0
  buffer_load_dwordx4 v[38:41], v16, s[24:27], s18 offen offset:16
  buffer_load_dwordx4 v[42:45], v16, s[24:27], s18 offen offset:32
  buffer_load_dwordx4 v[46:49], v16, s[24:27], s18 offen offset:48
  ds_read2st64_b64 v[50:53], v98 offset0:0 offset1:4
  ds_read2st64_b64 v[54:57], v98 offset0:8 offset1:12
  ds_read2st64_b64 v[58:61], v98 offset0:16 offset1:20
  ds_read2st64_b64 v[62:65], v98 offset0:24 offset1:28
  ds_read2st64_b64 v[66:69], v102 offset0:0 offset1:4
  ds_read2st64_b64 v[70:73], v102 offset0:8 offset1:12
  s_waitcnt lgkmcnt(0)
  v_mfma_f32_16x16x32_fp8_fp8 acc[0:3], v[50:51], v[66:67], acc[0:3]
  v_mfma_f32_16x16x32_fp8_fp8 acc[4:7], v[50:51], v[68:69], acc[4:7]
  v_mfma_f32_16x16x32_fp8_fp8 acc[8:11], v[50:51], v[70:71], acc[8:11]
  v_mfma_f32_16x16x32_fp8_fp8 acc[12:15], v[50:51], v[72:73], acc[12:15]
  ds_read2st64_b64 v[74:77], v99 offset0:0 offset1:4
  v_mfma_f32_16x16x32_fp8_fp8 acc[16:19], v[52:53], v[66:67], acc[16:19]
  v_mfma_f32_16x16x32_fp8_fp8 acc[20:23], v[52:53], v[68:69], acc[20:23]
  v_mfma_f32_16x16x32_fp8_fp8 acc[24:27], v[52:53], v[70:71], acc[24:27]
  v_mfma_f32_16x16x32_fp8_fp8 acc[28:31], v[52:53], v[72:73], acc[28:31]
  ds_read2st64_b64 v[78:81], v99 offset0:8 offset1:12
  v_mfma_f32_16x16x32_fp8_fp8 acc[32:35], v[54:55], v[66:67], acc[32:35]
  v_mfma_f32_16x16x32_fp8_fp8 acc[36:39], v[54:55], v[68:69], acc[36:39]
  v_mfma_f32_16x16x32_fp8_fp8 acc[40:43], v[54:55], v[70:71], acc[40:43]
  v_mfma_f32_16x16x32_fp8_fp8 acc[44:47], v[54:55], v[72:73], acc[44:47]
  ds_read2st64_b64 v[90:93], v103 offset0:0 offset1:4
  v_mfma_f32_16x16x32_fp8_fp8 acc[48:51], v[56:57], v[66:67], acc[48:51]
  v_mfma_f32_16x16x32_fp8_fp8 acc[52:55], v[56:57], v[68:69], acc[52:55]
  v_mfma_f32_16x16x32_fp8_fp8 acc[56:59], v[56:57], v[70:71], acc[56:59]
  v_mfma_f32_16x16x32_fp8_fp8 acc[60:63], v[56:57], v[72:73], acc[60:63]
  ds_read2st64_b64 v[82:85], v99 offset0:16 offset1:20
  v_mfma_f32_16x16x32_fp8_fp8 acc[64:67], v[58:59], v[66:67], acc[64:67]
  v_mfma_f32_16x16x32_fp8_fp8 acc[68:71], v[58:59], v[68:69], acc[68:71]
  v_mfma_f32_16x16x32_fp8_fp8 acc[72:75], v[58:59], v[70:71], acc[72:75]
  v_mfma_f32_16x16x32_fp8_fp8 acc[76:79], v[58:59], v[72:73], acc[76:79]
  ds_read2st64_b64 v[86:89], v99 offset0:24 offset1:28
  v_mfma_f32_16x16x32_fp8_fp8 acc[80:83], v[60:61], v[66:67], acc[80:83]
  v_mfma_f32_16x16x32_fp8_fp8 acc[84:87], v[60:61], v[68:69], acc[84:87]
  v_mfma_f32_16x16x32_fp8_fp8 acc[88:91], v[60:61], v[70:71], acc[88:91]
  v_mfma_f32_16x16x32_fp8_fp8 acc[92:95], v[60:61], v[72:73], acc[92:95]
  ds_read2st64_b64 v[94:97], v103 offset0:8 offset1:12
  v_mfma_f32_16x16x32_fp8_fp8 acc[96:99], v[62:63], v[66:67], acc[96:99]
  v_mfma_f32_16x16x32_fp8_fp8 acc[100:103], v[62:63], v[68:69], acc[100:103]
  v_mfma_f32_16x16x32_fp8_fp8 acc[104:107], v[62:63], v[70:71], acc[104:107]
  v_mfma_f32_16x16x32_fp8_fp8 acc[108:111], v[62:63], v[72:73], acc[108:111]
  v_mfma_f32_16x16x32_fp8_fp8 acc[112:115], v[64:65], v[66:67], acc[112:115]
  v_mfma_f32_16x16x32_fp8_fp8 acc[116:119], v[64:65], v[68:69], acc[116:119]
  v_mfma_f32_16x16x32_fp8_fp8 acc[120:123], v[64:65], v[70:71], acc[120:123]
  v_mfma_f32_16x16x32_fp8_fp8 acc[124:127], v[64:65], v[72:73], acc[124:127]
  s_waitcnt lgkmcnt(0)
  v_mfma_f32_16x16x32_fp8_fp8 acc[0:3], v[74:75], v[90:91], acc[0:3]
  v_mfma_f32_16x16x32_fp8_fp8 acc[4:7], v[74:75], v[92:93], acc[4:7]
  v_mfma_f32_16x16x32_fp8_fp8 acc[8:11], v[74:75], v[94:95], acc[8:11]
  v_mfma_f32_16x16x32_fp8_fp8 acc[12:15], v[74:75], v[96:97], acc[12:15]
  ds_read2st64_b64 v[50:53], v100 offset0:0 offset1:4
  v_mfma_f32_16x16x32_fp8_fp8 acc[16:19], v[76:77], v[90:91], acc[16:19]
  v_mfma_f32_16x16x32_fp8_fp8 acc[20:23], v[76:77], v[92:93], acc[20:23]
  v_mfma_f32_16x16x32_fp8_fp8 acc[24:27], v[76:77], v[94:95], acc[24:27]
  v_mfma_f32_16x16x32_fp8_fp8 acc[28:31], v[76:77], v[96:97], acc[28:31]
  ds_read2st64_b64 v[54:57], v100 offset0:8 offset1:12
  v_mfma_f32_16x16x32_fp8_fp8 acc[32:35], v[78:79], v[90:91], acc[32:35]
  v_mfma_f32_16x16x32_fp8_fp8 acc[36:39], v[78:79], v[92:93], acc[36:39]
  v_mfma_f32_16x16x32_fp8_fp8 acc[40:43], v[78:79], v[94:95], acc[40:43]
  v_mfma_f32_16x16x32_fp8_fp8 acc[44:47], v[78:79], v[96:97], acc[44:47]
  ds_read2st64_b64 v[66:69], v104 offset0:0 offset1:4
  v_mfma_f32_16x16x32_fp8_fp8 acc[48:51], v[80:81], v[90:91], acc[48:51]
  v_mfma_f32_16x16x32_fp8_fp8 acc[52:55], v[80:81], v[92:93], acc[52:55]
  v_mfma_f32_16x16x32_fp8_fp8 acc[56:59], v[80:81], v[94:95], acc[56:59]
  v_mfma_f32_16x16x32_fp8_fp8 acc[60:63], v[80:81], v[96:97], acc[60:63]
  ds_read2st64_b64 v[58:61], v100 offset0:16 offset1:20
  v_mfma_f32_16x16x32_fp8_fp8 acc[64:67], v[82:83], v[90:91], acc[64:67]
  v_mfma_f32_16x16x32_fp8_fp8 acc[68:71], v[82:83], v[92:93], acc[68:71]
  v_mfma_f32_16x16x32_fp8_fp8 acc[72:75], v[82:83], v[94:95], acc[72:75]
  v_mfma_f32_16x16x32_fp8_fp8 acc[76:79], v[82:83], v[96:97], acc[76:79]
  ds_read2st64_b64 v[62:65], v100 offset0:24 offset1:28
  v_mfma_f32_16x16x32_fp8_fp8 acc[80:83], v[84:85], v[90:91], acc[80:83]
  v_mfma_f32_16x16x32_fp8_fp8 acc[84:87], v[84:85], v[92:93], acc[84:87]
  v_mfma_f32_16x16x32_fp8_fp8 acc[88:91], v[84:85], v[94:95], acc[88:91]
  v_mfma_f32_16x16x32_fp8_fp8 acc[92:95], v[84:85], v[96:97], acc[92:95]
  ds_read2st64_b64 v[70:73], v104 offset0:8 offset1:12
  v_mfma_f32_16x16x32_fp8_fp8 acc[96:99], v[86:87], v[90:91], acc[96:99]
  v_mfma_f32_16x16x32_fp8_fp8 acc[100:103], v[86:87], v[92:93], acc[100:103]
  v_mfma_f32_16x16x32_fp8_fp8 acc[104:107], v[86:87], v[94:95], acc[104:107]
  v_mfma_f32_16x16x32_fp8_fp8 acc[108:111], v[86:87], v[96:97], acc[108:111]
  v_mfma_f32_16x16x32_fp8_fp8 acc[112:115], v[88:89], v[90:91], acc[112:115]
  v_mfma_f32_16x16x32_fp8_fp8 acc[116:119], v[88:89], v[92:93], acc[116:119]
  v_mfma_f32_16x16x32_fp8_fp8 acc[120:123], v[88:89], v[94:95], acc[120:123]
  v_mfma_f32_16x16x32_fp8_fp8 acc[124:127], v[88:89], v[96:97], acc[124:127]
  s_waitcnt lgkmcnt(0)
  v_mfma_f32_16x16x32_fp8_fp8 acc[0:3], v[50:51], v[66:67], acc[0:3]
  v_mfma_f32_16x16x32_fp8_fp8 acc[4:7], v[50:51], v[68:69], acc[4:7]
  v_mfma_f32_16x16x32_fp8_fp8 acc[8:11], v[50:51], v[70:71], acc[8:11]
  v_mfma_f32_16x16x32_fp8_fp8 acc[12:15], v[50:51], v[72:73], acc[12:15]
  ds_read2st64_b64 v[74:77], v101 offset0:0 offset1:4
  v_mfma_f32_16x16x32_fp8_fp8 acc[16:19], v[52:53], v[66:67], acc[16:19]
  v_mfma_f32_16x16x32_fp8_fp8 acc[20:23], v[52:53], v[68:69], acc[20:23]
  v_mfma_f32_16x16x32_fp8_fp8 acc[24:27], v[52:53], v[70:71], acc[24:27]
  v_mfma_f32_16x16x32_fp8_fp8 acc[28:31], v[52:53], v[72:73], acc[28:31]
  ds_read2st64_b64 v[78:81], v101 offset0:8 offset1:12
  v_mfma_f32_16x16x32_fp8_fp8 acc[32:35], v[54:55], v[66:67], acc[32:35]
  v_mfma_f32_16x16x32_fp8_fp8 acc[36:39], v[54:55], v[68:69], acc[36:39]
  v_mfma_f32_16x16x32_fp8_fp8 acc[40:43], v[54:55], v[70:71], acc[40:43]
  v_mfma_f32_16x16x32_fp8_fp8 acc[44:47], v[54:55], v[72:73], acc[44:47]
  ds_read2st64_b64 v[90:93], v105 offset0:0 offset1:4
  v_mfma_f32_16x16x32_fp8_fp8 acc[48:51], v[56:57], v[66:67], acc[48:51]
  v_mfma_f32_16x16x32_fp8_fp8 acc[52:55], v[56:57], v[68:69], acc[52:55]
  v_mfma_f32_16x16x32_fp8_fp8 acc[56:59], v[56:57], v[70:71], acc[56:59]
  v_mfma_f32_16x16x32_fp8_fp8 acc[60:63], v[56:57], v[72:73], acc[60:63]
  ds_read2st64_b64 v[82:85], v101 offset0:16 offset1:20
  v_mfma_f32_16x16x32_fp8_fp8 acc[64:67], v[58:59], v[66:67], acc[64:67]
  v_mfma_f32_16x16x32_fp8_fp8 acc[68:71], v[58:59], v[68:69], acc[68:71]
  v_mfma_f32_16x16x32_fp8_fp8 acc[72:75], v[58:59], v[70:71], acc[72:75]
  v_mfma_f32_16x16x32_fp8_fp8 acc[76:79], v[58:59], v[72:73], acc[76:79]
  ds_read2st64_b64 v[86:89], v101 offset0:24 offset1:28
  v_mfma_f32_16x16x32_fp8_fp8 acc[80:83], v[60:61], v[66:67], acc[80:83]
  v_mfma_f32_16x16x32_fp8_fp8 acc[84:87], v[60:61], v[68:69], acc[84:87]
  v_mfma_f32_16x16x32_fp8_fp8 acc[88:91], v[60:61], v[70:71], acc[88:91]
  v_mfma_f32_16x16x32_fp8_fp8 acc[92:95], v[60:61], v[72:73], acc[92:95]
  ds_read2st64_b64 v[94:97], v105 offset0:8 offset1:12
  v_mfma_f32_16x16x32_fp8_fp8 acc[96:99], v[62:63], v[66:67], acc[96:99]
  v_mfma_f32_16x16x32_fp8_fp8 acc[100:103], v[62:63], v[68:69], acc[100:103]
  v_mfma_f32_16x16x32_fp8_fp8 acc[104:107], v[62:63], v[70:71], acc[104:107]
  v_mfma_f32_16x16x32_fp8_fp8 acc[108:111], v[62:63], v[72:73], acc[108:111]
  v_mfma_f32_16x16x32_fp8_fp8 acc[112:115], v[64:65], v[66:67], acc[112:115]
  v_mfma_f32_16x16x32_fp8_fp8 acc[116:119], v[64:65], v[68:69], acc[116:119]
  v_mfma_f32_16x16x32_fp8_fp8 acc[120:123], v[64:65], v[70:71], acc[120:123]
  v_mfma_f32_16x16x32_fp8_fp8 acc[124:127], v[64:65], v[72:73], acc[124:127]
  s_waitcnt lgkmcnt(0)
  v_mfma_f32_16x16x32_fp8_fp8 acc[0:3], v[74:75], v[90:91], acc[0:3]
  v_mfma_f32_16x16x32_fp8_fp8 acc[4:7], v[74:75], v[92:93], acc[4:7]
  v_mfma_f32_16x16x32_fp8_fp8 acc[8:11], v[74:75], v[94:95], acc[8:11]
  v_mfma_f32_16x16x32_fp8_fp8 acc[12:15], v[74:75], v[96:97], acc[12:15]
  v_mfma_f32_16x16x32_fp8_fp8 acc[16:19], v[76:77], v[90:91], acc[16:19]
  v_mfma_f32_16x16x32_fp8_fp8 acc[20:23], v[76:77], v[92:93], acc[20:23]
  v_mfma_f32_16x16x32_fp8_fp8 acc[24:27], v[76:77], v[94:95], acc[24:27]
  v_mfma_f32_16x16x32_fp8_fp8 acc[28:31], v[76:77], v[96:97], acc[28:31]
  v_mfma_f32_16x16x32_fp8_fp8 acc[32:35], v[78:79], v[90:91], acc[32:35]
  v_mfma_f32_16x16x32_fp8_fp8 acc[36:39], v[78:79], v[92:93], acc[36:39]
  v_mfma_f32_16x16x32_fp8_fp8 acc[40:43], v[78:79], v[94:95], acc[40:43]
  v_mfma_f32_16x16x32_fp8_fp8 acc[44:47], v[78:79], v[96:97], acc[44:47]
  v_mfma_f32_16x16x32_fp8_fp8 acc[48:51], v[80:81], v[90:91], acc[48:51]
  v_mfma_f32_16x16x32_fp8_fp8 acc[52:55], v[80:81], v[92:93], acc[52:55]
  v_mfma_f32_16x16x32_fp8_fp8 acc[56:59], v[80:81], v[94:95], acc[56:59]
  v_mfma_f32_16x16x32_fp8_fp8 acc[60:63], v[80:81], v[96:97], acc[60:63]
  v_mfma_f32_16x16x32_fp8_fp8 acc[64:67], v[82:83], v[90:91], acc[64:67]
  v_mfma_f32_16x16x32_fp8_fp8 acc[68:71], v[82:83], v[92:93], acc[68:71]
  v_mfma_f32_16x16x32_fp8_fp8 acc[72:75], v[82:83], v[94:95], acc[72:75]
  v_mfma_f32_16x16x32_fp8_fp8 acc[76:79], v[82:83], v[96:97], acc[76:79]
  v_mfma_f32_16x16x32_fp8_fp8 acc[80:83], v[84:85], v[90:91], acc[80:83]
  v_mfma_f32_16x16x32_fp8_fp8 acc[84:87], v[84:85], v[92:93], acc[84:87]
  v_mfma_f32_16x16x32_fp8_fp8 acc[88:91], v[84:85], v[94:95], acc[88:91]
  v_mfma_f32_16x16x32_fp8_fp8 acc[92:95], v[84:85], v[96:97], acc[92:95]
  v_mfma_f32_16x16x32_fp8_fp8 acc[96:99], v[86:87], v[90:91], acc[96:99]
  v_mfma_f32_16x16x32_fp8_fp8 acc[100:103], v[86:87], v[92:93], acc[100:103]
  v_mfma_f32_16x16x32_fp8_fp8 acc[104:107], v[86:87], v[94:95], acc[104:107]
  v_mfma_f32_16x16x32_fp8_fp8 acc[108:111], v[86:87], v[96:97], acc[108:111]
  v_mfma_f32_16x16x32_fp8_fp8 acc[112:115], v[88:89], v[90:91], acc[112:115]
  v_mfma_f32_16x16x32_fp8_fp8 acc[116:119], v[88:89], v[92:93], acc[116:119]
  v_mfma_f32_16x16x32_fp8_fp8 acc[120:123], v[88:89], v[94:95], acc[120:123]
  v_mfma_f32_16x16x32_fp8_fp8 acc[124:127], v[88:89], v[96:97], acc[124:127]
  s_waitcnt vmcnt(0)
  s_barrier
  ds_write_b64 v8, v[18:19]
  ds_write_b64 v9, v[20:21]
  ds_write_b64 v10, v[22:23]
  ds_write_b64 v11, v[24:25]
  ds_write_b64 v12, v[26:27]
  ds_write_b64 v13, v[28:29]
  ds_write_b64 v14, v[30:31]
  ds_write_b64 v15, v[32:33]
  ds_write_b64 v8, v[34:35] offset:32768
  ds_write_b64 v9, v[36:37] offset:32768
  ds_write_b64 v10, v[38:39] offset:32768
  ds_write_b64 v11, v[40:41] offset:32768
  ds_write_b64 v12, v[42:43] offset:32768
  ds_write_b64 v13, v[44:45] offset:32768
  ds_write_b64 v14, v[46:47] offset:32768
  ds_write_b64 v15, v[48:49] offset:32768
  s_waitcnt lgkmcnt(0)
  s_barrier
  s_add_u32 s15, s15, 0x1
  s_cmp_lt_u32 s15, s16
  s_cbranch_scc1 main_loop
  epilogue:
  ds_read2st64_b64 v[50:53], v98 offset0:0 offset1:4
  ds_read2st64_b64 v[54:57], v98 offset0:8 offset1:12
  ds_read2st64_b64 v[58:61], v98 offset0:16 offset1:20
  ds_read2st64_b64 v[62:65], v98 offset0:24 offset1:28
  ds_read2st64_b64 v[66:69], v102 offset0:0 offset1:4
  ds_read2st64_b64 v[70:73], v102 offset0:8 offset1:12
  s_waitcnt lgkmcnt(0)
  v_mfma_f32_16x16x32_fp8_fp8 acc[0:3], v[50:51], v[66:67], acc[0:3]
  v_mfma_f32_16x16x32_fp8_fp8 acc[4:7], v[50:51], v[68:69], acc[4:7]
  v_mfma_f32_16x16x32_fp8_fp8 acc[8:11], v[50:51], v[70:71], acc[8:11]
  v_mfma_f32_16x16x32_fp8_fp8 acc[12:15], v[50:51], v[72:73], acc[12:15]
  ds_read2st64_b64 v[74:77], v99 offset0:0 offset1:4
  v_mfma_f32_16x16x32_fp8_fp8 acc[16:19], v[52:53], v[66:67], acc[16:19]
  v_mfma_f32_16x16x32_fp8_fp8 acc[20:23], v[52:53], v[68:69], acc[20:23]
  v_mfma_f32_16x16x32_fp8_fp8 acc[24:27], v[52:53], v[70:71], acc[24:27]
  v_mfma_f32_16x16x32_fp8_fp8 acc[28:31], v[52:53], v[72:73], acc[28:31]
  ds_read2st64_b64 v[78:81], v99 offset0:8 offset1:12
  v_mfma_f32_16x16x32_fp8_fp8 acc[32:35], v[54:55], v[66:67], acc[32:35]
  v_mfma_f32_16x16x32_fp8_fp8 acc[36:39], v[54:55], v[68:69], acc[36:39]
  v_mfma_f32_16x16x32_fp8_fp8 acc[40:43], v[54:55], v[70:71], acc[40:43]
  v_mfma_f32_16x16x32_fp8_fp8 acc[44:47], v[54:55], v[72:73], acc[44:47]
  ds_read2st64_b64 v[90:93], v103 offset0:0 offset1:4
  v_mfma_f32_16x16x32_fp8_fp8 acc[48:51], v[56:57], v[66:67], acc[48:51]
  v_mfma_f32_16x16x32_fp8_fp8 acc[52:55], v[56:57], v[68:69], acc[52:55]
  v_mfma_f32_16x16x32_fp8_fp8 acc[56:59], v[56:57], v[70:71], acc[56:59]
  v_mfma_f32_16x16x32_fp8_fp8 acc[60:63], v[56:57], v[72:73], acc[60:63]
  ds_read2st64_b64 v[82:85], v99 offset0:16 offset1:20
  v_mfma_f32_16x16x32_fp8_fp8 acc[64:67], v[58:59], v[66:67], acc[64:67]
  v_mfma_f32_16x16x32_fp8_fp8 acc[68:71], v[58:59], v[68:69], acc[68:71]
  v_mfma_f32_16x16x32_fp8_fp8 acc[72:75], v[58:59], v[70:71], acc[72:75]
  v_mfma_f32_16x16x32_fp8_fp8 acc[76:79], v[58:59], v[72:73], acc[76:79]
  ds_read2st64_b64 v[86:89], v99 offset0:24 offset1:28
  v_mfma_f32_16x16x32_fp8_fp8 acc[80:83], v[60:61], v[66:67], acc[80:83]
  v_mfma_f32_16x16x32_fp8_fp8 acc[84:87], v[60:61], v[68:69], acc[84:87]
  v_mfma_f32_16x16x32_fp8_fp8 acc[88:91], v[60:61], v[70:71], acc[88:91]
  v_mfma_f32_16x16x32_fp8_fp8 acc[92:95], v[60:61], v[72:73], acc[92:95]
  ds_read2st64_b64 v[94:97], v103 offset0:8 offset1:12
  v_mfma_f32_16x16x32_fp8_fp8 acc[96:99], v[62:63], v[66:67], acc[96:99]
  v_mfma_f32_16x16x32_fp8_fp8 acc[100:103], v[62:63], v[68:69], acc[100:103]
  v_mfma_f32_16x16x32_fp8_fp8 acc[104:107], v[62:63], v[70:71], acc[104:107]
  v_mfma_f32_16x16x32_fp8_fp8 acc[108:111], v[62:63], v[72:73], acc[108:111]
  v_mfma_f32_16x16x32_fp8_fp8 acc[112:115], v[64:65], v[66:67], acc[112:115]
  v_mfma_f32_16x16x32_fp8_fp8 acc[116:119], v[64:65], v[68:69], acc[116:119]
  v_mfma_f32_16x16x32_fp8_fp8 acc[120:123], v[64:65], v[70:71], acc[120:123]
  v_mfma_f32_16x16x32_fp8_fp8 acc[124:127], v[64:65], v[72:73], acc[124:127]
  s_waitcnt lgkmcnt(0)
  v_mfma_f32_16x16x32_fp8_fp8 acc[0:3], v[74:75], v[90:91], acc[0:3]
  v_mfma_f32_16x16x32_fp8_fp8 acc[4:7], v[74:75], v[92:93], acc[4:7]
  v_mfma_f32_16x16x32_fp8_fp8 acc[8:11], v[74:75], v[94:95], acc[8:11]
  v_mfma_f32_16x16x32_fp8_fp8 acc[12:15], v[74:75], v[96:97], acc[12:15]
  ds_read2st64_b64 v[50:53], v100 offset0:0 offset1:4
  v_mfma_f32_16x16x32_fp8_fp8 acc[16:19], v[76:77], v[90:91], acc[16:19]
  v_mfma_f32_16x16x32_fp8_fp8 acc[20:23], v[76:77], v[92:93], acc[20:23]
  v_mfma_f32_16x16x32_fp8_fp8 acc[24:27], v[76:77], v[94:95], acc[24:27]
  v_mfma_f32_16x16x32_fp8_fp8 acc[28:31], v[76:77], v[96:97], acc[28:31]
  ds_read2st64_b64 v[54:57], v100 offset0:8 offset1:12
  v_mfma_f32_16x16x32_fp8_fp8 acc[32:35], v[78:79], v[90:91], acc[32:35]
  v_mfma_f32_16x16x32_fp8_fp8 acc[36:39], v[78:79], v[92:93], acc[36:39]
  v_mfma_f32_16x16x32_fp8_fp8 acc[40:43], v[78:79], v[94:95], acc[40:43]
  v_mfma_f32_16x16x32_fp8_fp8 acc[44:47], v[78:79], v[96:97], acc[44:47]
  ds_read2st64_b64 v[66:69], v104 offset0:0 offset1:4
  v_mfma_f32_16x16x32_fp8_fp8 acc[48:51], v[80:81], v[90:91], acc[48:51]
  v_mfma_f32_16x16x32_fp8_fp8 acc[52:55], v[80:81], v[92:93], acc[52:55]
  v_mfma_f32_16x16x32_fp8_fp8 acc[56:59], v[80:81], v[94:95], acc[56:59]
  v_mfma_f32_16x16x32_fp8_fp8 acc[60:63], v[80:81], v[96:97], acc[60:63]
  ds_read2st64_b64 v[58:61], v100 offset0:16 offset1:20
  v_mfma_f32_16x16x32_fp8_fp8 acc[64:67], v[82:83], v[90:91], acc[64:67]
  v_mfma_f32_16x16x32_fp8_fp8 acc[68:71], v[82:83], v[92:93], acc[68:71]
  v_mfma_f32_16x16x32_fp8_fp8 acc[72:75], v[82:83], v[94:95], acc[72:75]
  v_mfma_f32_16x16x32_fp8_fp8 acc[76:79], v[82:83], v[96:97], acc[76:79]
  ds_read2st64_b64 v[62:65], v100 offset0:24 offset1:28
  v_mfma_f32_16x16x32_fp8_fp8 acc[80:83], v[84:85], v[90:91], acc[80:83]
  v_mfma_f32_16x16x32_fp8_fp8 acc[84:87], v[84:85], v[92:93], acc[84:87]
  v_mfma_f32_16x16x32_fp8_fp8 acc[88:91], v[84:85], v[94:95], acc[88:91]
  v_mfma_f32_16x16x32_fp8_fp8 acc[92:95], v[84:85], v[96:97], acc[92:95]
  ds_read2st64_b64 v[70:73], v104 offset0:8 offset1:12
  v_mfma_f32_16x16x32_fp8_fp8 acc[96:99], v[86:87], v[90:91], acc[96:99]
  v_mfma_f32_16x16x32_fp8_fp8 acc[100:103], v[86:87], v[92:93], acc[100:103]
  v_mfma_f32_16x16x32_fp8_fp8 acc[104:107], v[86:87], v[94:95], acc[104:107]
  v_mfma_f32_16x16x32_fp8_fp8 acc[108:111], v[86:87], v[96:97], acc[108:111]
  v_mfma_f32_16x16x32_fp8_fp8 acc[112:115], v[88:89], v[90:91], acc[112:115]
  v_mfma_f32_16x16x32_fp8_fp8 acc[116:119], v[88:89], v[92:93], acc[116:119]
  v_mfma_f32_16x16x32_fp8_fp8 acc[120:123], v[88:89], v[94:95], acc[120:123]
  v_mfma_f32_16x16x32_fp8_fp8 acc[124:127], v[88:89], v[96:97], acc[124:127]
  s_waitcnt lgkmcnt(0)
  v_mfma_f32_16x16x32_fp8_fp8 acc[0:3], v[50:51], v[66:67], acc[0:3]
  v_mfma_f32_16x16x32_fp8_fp8 acc[4:7], v[50:51], v[68:69], acc[4:7]
  v_mfma_f32_16x16x32_fp8_fp8 acc[8:11], v[50:51], v[70:71], acc[8:11]
  v_mfma_f32_16x16x32_fp8_fp8 acc[12:15], v[50:51], v[72:73], acc[12:15]
  ds_read2st64_b64 v[74:77], v101 offset0:0 offset1:4
  v_mfma_f32_16x16x32_fp8_fp8 acc[16:19], v[52:53], v[66:67], acc[16:19]
  v_mfma_f32_16x16x32_fp8_fp8 acc[20:23], v[52:53], v[68:69], acc[20:23]
  v_mfma_f32_16x16x32_fp8_fp8 acc[24:27], v[52:53], v[70:71], acc[24:27]
  v_mfma_f32_16x16x32_fp8_fp8 acc[28:31], v[52:53], v[72:73], acc[28:31]
  ds_read2st64_b64 v[78:81], v101 offset0:8 offset1:12
  v_mfma_f32_16x16x32_fp8_fp8 acc[32:35], v[54:55], v[66:67], acc[32:35]
  v_mfma_f32_16x16x32_fp8_fp8 acc[36:39], v[54:55], v[68:69], acc[36:39]
  v_mfma_f32_16x16x32_fp8_fp8 acc[40:43], v[54:55], v[70:71], acc[40:43]
  v_mfma_f32_16x16x32_fp8_fp8 acc[44:47], v[54:55], v[72:73], acc[44:47]
  ds_read2st64_b64 v[90:93], v105 offset0:0 offset1:4
  v_mfma_f32_16x16x32_fp8_fp8 acc[48:51], v[56:57], v[66:67], acc[48:51]
  v_mfma_f32_16x16x32_fp8_fp8 acc[52:55], v[56:57], v[68:69], acc[52:55]
  v_mfma_f32_16x16x32_fp8_fp8 acc[56:59], v[56:57], v[70:71], acc[56:59]
  v_mfma_f32_16x16x32_fp8_fp8 acc[60:63], v[56:57], v[72:73], acc[60:63]
  ds_read2st64_b64 v[82:85], v101 offset0:16 offset1:20
  v_mfma_f32_16x16x32_fp8_fp8 acc[64:67], v[58:59], v[66:67], acc[64:67]
  v_mfma_f32_16x16x32_fp8_fp8 acc[68:71], v[58:59], v[68:69], acc[68:71]
  v_mfma_f32_16x16x32_fp8_fp8 acc[72:75], v[58:59], v[70:71], acc[72:75]
  v_mfma_f32_16x16x32_fp8_fp8 acc[76:79], v[58:59], v[72:73], acc[76:79]
  ds_read2st64_b64 v[86:89], v101 offset0:24 offset1:28
  v_mfma_f32_16x16x32_fp8_fp8 acc[80:83], v[60:61], v[66:67], acc[80:83]
  v_mfma_f32_16x16x32_fp8_fp8 acc[84:87], v[60:61], v[68:69], acc[84:87]
  v_mfma_f32_16x16x32_fp8_fp8 acc[88:91], v[60:61], v[70:71], acc[88:91]
  v_mfma_f32_16x16x32_fp8_fp8 acc[92:95], v[60:61], v[72:73], acc[92:95]
  ds_read2st64_b64 v[94:97], v105 offset0:8 offset1:12
  v_mfma_f32_16x16x32_fp8_fp8 acc[96:99], v[62:63], v[66:67], acc[96:99]
  v_mfma_f32_16x16x32_fp8_fp8 acc[100:103], v[62:63], v[68:69], acc[100:103]
  v_mfma_f32_16x16x32_fp8_fp8 acc[104:107], v[62:63], v[70:71], acc[104:107]
  v_mfma_f32_16x16x32_fp8_fp8 acc[108:111], v[62:63], v[72:73], acc[108:111]
  v_mfma_f32_16x16x32_fp8_fp8 acc[112:115], v[64:65], v[66:67], acc[112:115]
  v_mfma_f32_16x16x32_fp8_fp8 acc[116:119], v[64:65], v[68:69], acc[116:119]
  v_mfma_f32_16x16x32_fp8_fp8 acc[120:123], v[64:65], v[70:71], acc[120:123]
  v_mfma_f32_16x16x32_fp8_fp8 acc[124:127], v[64:65], v[72:73], acc[124:127]
  s_waitcnt lgkmcnt(0)
  v_mfma_f32_16x16x32_fp8_fp8 acc[0:3], v[74:75], v[90:91], acc[0:3]
  v_mfma_f32_16x16x32_fp8_fp8 acc[4:7], v[74:75], v[92:93], acc[4:7]
  v_mfma_f32_16x16x32_fp8_fp8 acc[8:11], v[74:75], v[94:95], acc[8:11]
  v_mfma_f32_16x16x32_fp8_fp8 acc[12:15], v[74:75], v[96:97], acc[12:15]
  v_mfma_f32_16x16x32_fp8_fp8 acc[16:19], v[76:77], v[90:91], acc[16:19]
  v_mfma_f32_16x16x32_fp8_fp8 acc[20:23], v[76:77], v[92:93], acc[20:23]
  v_mfma_f32_16x16x32_fp8_fp8 acc[24:27], v[76:77], v[94:95], acc[24:27]
  v_mfma_f32_16x16x32_fp8_fp8 acc[28:31], v[76:77], v[96:97], acc[28:31]
  v_mfma_f32_16x16x32_fp8_fp8 acc[32:35], v[78:79], v[90:91], acc[32:35]
  v_mfma_f32_16x16x32_fp8_fp8 acc[36:39], v[78:79], v[92:93], acc[36:39]
  v_mfma_f32_16x16x32_fp8_fp8 acc[40:43], v[78:79], v[94:95], acc[40:43]
  v_mfma_f32_16x16x32_fp8_fp8 acc[44:47], v[78:79], v[96:97], acc[44:47]
  v_mfma_f32_16x16x32_fp8_fp8 acc[48:51], v[80:81], v[90:91], acc[48:51]
  v_mfma_f32_16x16x32_fp8_fp8 acc[52:55], v[80:81], v[92:93], acc[52:55]
  v_mfma_f32_16x16x32_fp8_fp8 acc[56:59], v[80:81], v[94:95], acc[56:59]
  v_mfma_f32_16x16x32_fp8_fp8 acc[60:63], v[80:81], v[96:97], acc[60:63]
  v_mfma_f32_16x16x32_fp8_fp8 acc[64:67], v[82:83], v[90:91], acc[64:67]
  v_mfma_f32_16x16x32_fp8_fp8 acc[68:71], v[82:83], v[92:93], acc[68:71]
  v_mfma_f32_16x16x32_fp8_fp8 acc[72:75], v[82:83], v[94:95], acc[72:75]
  v_mfma_f32_16x16x32_fp8_fp8 acc[76:79], v[82:83], v[96:97], acc[76:79]
  v_mfma_f32_16x16x32_fp8_fp8 acc[80:83], v[84:85], v[90:91], acc[80:83]
  v_mfma_f32_16x16x32_fp8_fp8 acc[84:87], v[84:85], v[92:93], acc[84:87]
  v_mfma_f32_16x16x32_fp8_fp8 acc[88:91], v[84:85], v[94:95], acc[88:91]
  v_mfma_f32_16x16x32_fp8_fp8 acc[92:95], v[84:85], v[96:97], acc[92:95]
  v_mfma_f32_16x16x32_fp8_fp8 acc[96:99], v[86:87], v[90:91], acc[96:99]
  v_mfma_f32_16x16x32_fp8_fp8 acc[100:103], v[86:87], v[92:93], acc[100:103]
  v_mfma_f32_16x16x32_fp8_fp8 acc[104:107], v[86:87], v[94:95], acc[104:107]
  v_mfma_f32_16x16x32_fp8_fp8 acc[108:111], v[86:87], v[96:97], acc[108:111]
  v_mfma_f32_16x16x32_fp8_fp8 acc[112:115], v[88:89], v[90:91], acc[112:115]
  v_mfma_f32_16x16x32_fp8_fp8 acc[116:119], v[88:89], v[92:93], acc[116:119]
  v_mfma_f32_16x16x32_fp8_fp8 acc[120:123], v[88:89], v[94:95], acc[120:123]
  v_mfma_f32_16x16x32_fp8_fp8 acc[124:127], v[88:89], v[96:97], acc[124:127]
  s_lshl_b32 s14, s12, 0x1
  s_mul_i32 s13, s3, 0x100
  v_lshlrev_b32 v108, 0x7, v3
  v_add_u32 v108, s13, v108
  v_lshrrev_b32 v110, 0x4, v2
  v_lshlrev_b32 v110, 0x2, v110
  v_add_u32_e64 v108, v108, v110
  s_mul_i32 s13, s2, 0x100
  v_lshlrev_b32 v109, 0x6, v4
  v_add_u32 v109, s13, v109
  v_add_u32_e64 v109, v109, v5
  v_mul_lo_u32 v111, v108, s12
  v_add_u32_e64 v111, v111, v109
  v_lshlrev_b32 v111, 0x1, v111
  v_mov_b32 v106, s8
  v_mov_b32 v107, s9
  v_add_co_u32 v106, vcc, v106, v111
  v_addc_co_u32 v107, vcc, 0x0, v107, vcc
  s_mul_i32 s13, 0x10, s12
  s_lshl_b32 s13, s13, 0x1
  s_mov_b32 s17, 0x60
  v_accvgpr_read_b32 v111, acc0
  global_store_short_d16_hi v[106:107], v111, off
  v_add_co_u32 v106, vcc, s14, v106
  v_addc_co_u32 v107, vcc, 0x0, v107, vcc
  v_accvgpr_read_b32 v111, acc1
  global_store_short_d16_hi v[106:107], v111, off
  v_add_co_u32 v106, vcc, s14, v106
  v_addc_co_u32 v107, vcc, 0x0, v107, vcc
  v_accvgpr_read_b32 v111, acc2
  global_store_short_d16_hi v[106:107], v111, off
  v_add_co_u32 v106, vcc, s14, v106
  v_addc_co_u32 v107, vcc, 0x0, v107, vcc
  v_accvgpr_read_b32 v111, acc3
  global_store_short_d16_hi v[106:107], v111, off
  v_subrev_co_u32 v106, vcc, s14, v106
  v_subb_co_u32_e64 v107, vcc, v107, 0x0, vcc
  v_subrev_co_u32 v106, vcc, s14, v106
  v_subb_co_u32_e64 v107, vcc, v107, 0x0, vcc
  v_subrev_co_u32 v106, vcc, s14, v106
  v_subb_co_u32_e64 v107, vcc, v107, 0x0, vcc
  v_add_co_u32 v106, vcc, 0x20, v106
  v_addc_co_u32 v107, vcc, 0x0, v107, vcc
  v_accvgpr_read_b32 v111, acc4
  global_store_short_d16_hi v[106:107], v111, off
  v_add_co_u32 v106, vcc, s14, v106
  v_addc_co_u32 v107, vcc, 0x0, v107, vcc
  v_accvgpr_read_b32 v111, acc5
  global_store_short_d16_hi v[106:107], v111, off
  v_add_co_u32 v106, vcc, s14, v106
  v_addc_co_u32 v107, vcc, 0x0, v107, vcc
  v_accvgpr_read_b32 v111, acc6
  global_store_short_d16_hi v[106:107], v111, off
  v_add_co_u32 v106, vcc, s14, v106
  v_addc_co_u32 v107, vcc, 0x0, v107, vcc
  v_accvgpr_read_b32 v111, acc7
  global_store_short_d16_hi v[106:107], v111, off
  v_subrev_co_u32 v106, vcc, s14, v106
  v_subb_co_u32_e64 v107, vcc, v107, 0x0, vcc
  v_subrev_co_u32 v106, vcc, s14, v106
  v_subb_co_u32_e64 v107, vcc, v107, 0x0, vcc
  v_subrev_co_u32 v106, vcc, s14, v106
  v_subb_co_u32_e64 v107, vcc, v107, 0x0, vcc
  v_add_co_u32 v106, vcc, 0x20, v106
  v_addc_co_u32 v107, vcc, 0x0, v107, vcc
  v_accvgpr_read_b32 v111, acc8
  global_store_short_d16_hi v[106:107], v111, off
  v_add_co_u32 v106, vcc, s14, v106
  v_addc_co_u32 v107, vcc, 0x0, v107, vcc
  v_accvgpr_read_b32 v111, acc9
  global_store_short_d16_hi v[106:107], v111, off
  v_add_co_u32 v106, vcc, s14, v106
  v_addc_co_u32 v107, vcc, 0x0, v107, vcc
  v_accvgpr_read_b32 v111, acc10
  global_store_short_d16_hi v[106:107], v111, off
  v_add_co_u32 v106, vcc, s14, v106
  v_addc_co_u32 v107, vcc, 0x0, v107, vcc
  v_accvgpr_read_b32 v111, acc11
  global_store_short_d16_hi v[106:107], v111, off
  v_subrev_co_u32 v106, vcc, s14, v106
  v_subb_co_u32_e64 v107, vcc, v107, 0x0, vcc
  v_subrev_co_u32 v106, vcc, s14, v106
  v_subb_co_u32_e64 v107, vcc, v107, 0x0, vcc
  v_subrev_co_u32 v106, vcc, s14, v106
  v_subb_co_u32_e64 v107, vcc, v107, 0x0, vcc
  v_add_co_u32 v106, vcc, 0x20, v106
  v_addc_co_u32 v107, vcc, 0x0, v107, vcc
  v_accvgpr_read_b32 v111, acc12
  global_store_short_d16_hi v[106:107], v111, off
  v_add_co_u32 v106, vcc, s14, v106
  v_addc_co_u32 v107, vcc, 0x0, v107, vcc
  v_accvgpr_read_b32 v111, acc13
  global_store_short_d16_hi v[106:107], v111, off
  v_add_co_u32 v106, vcc, s14, v106
  v_addc_co_u32 v107, vcc, 0x0, v107, vcc
  v_accvgpr_read_b32 v111, acc14
  global_store_short_d16_hi v[106:107], v111, off
  v_add_co_u32 v106, vcc, s14, v106
  v_addc_co_u32 v107, vcc, 0x0, v107, vcc
  v_accvgpr_read_b32 v111, acc15
  global_store_short_d16_hi v[106:107], v111, off
  v_subrev_co_u32 v106, vcc, s14, v106
  v_subb_co_u32_e64 v107, vcc, v107, 0x0, vcc
  v_subrev_co_u32 v106, vcc, s14, v106
  v_subb_co_u32_e64 v107, vcc, v107, 0x0, vcc
  v_subrev_co_u32 v106, vcc, s14, v106
  v_subb_co_u32_e64 v107, vcc, v107, 0x0, vcc
  v_subrev_co_u32 v106, vcc, s17, v106
  v_subb_co_u32_e64 v107, vcc, v107, 0x0, vcc
  v_add_co_u32 v106, vcc, s13, v106
  v_addc_co_u32 v107, vcc, 0x0, v107, vcc
  v_accvgpr_read_b32 v111, acc16
  global_store_short_d16_hi v[106:107], v111, off
  v_add_co_u32 v106, vcc, s14, v106
  v_addc_co_u32 v107, vcc, 0x0, v107, vcc
  v_accvgpr_read_b32 v111, acc17
  global_store_short_d16_hi v[106:107], v111, off
  v_add_co_u32 v106, vcc, s14, v106
  v_addc_co_u32 v107, vcc, 0x0, v107, vcc
  v_accvgpr_read_b32 v111, acc18
  global_store_short_d16_hi v[106:107], v111, off
  v_add_co_u32 v106, vcc, s14, v106
  v_addc_co_u32 v107, vcc, 0x0, v107, vcc
  v_accvgpr_read_b32 v111, acc19
  global_store_short_d16_hi v[106:107], v111, off
  v_subrev_co_u32 v106, vcc, s14, v106
  v_subb_co_u32_e64 v107, vcc, v107, 0x0, vcc
  v_subrev_co_u32 v106, vcc, s14, v106
  v_subb_co_u32_e64 v107, vcc, v107, 0x0, vcc
  v_subrev_co_u32 v106, vcc, s14, v106
  v_subb_co_u32_e64 v107, vcc, v107, 0x0, vcc
  v_add_co_u32 v106, vcc, 0x20, v106
  v_addc_co_u32 v107, vcc, 0x0, v107, vcc
  v_accvgpr_read_b32 v111, acc20
  global_store_short_d16_hi v[106:107], v111, off
  v_add_co_u32 v106, vcc, s14, v106
  v_addc_co_u32 v107, vcc, 0x0, v107, vcc
  v_accvgpr_read_b32 v111, acc21
  global_store_short_d16_hi v[106:107], v111, off
  v_add_co_u32 v106, vcc, s14, v106
  v_addc_co_u32 v107, vcc, 0x0, v107, vcc
  v_accvgpr_read_b32 v111, acc22
  global_store_short_d16_hi v[106:107], v111, off
  v_add_co_u32 v106, vcc, s14, v106
  v_addc_co_u32 v107, vcc, 0x0, v107, vcc
  v_accvgpr_read_b32 v111, acc23
  global_store_short_d16_hi v[106:107], v111, off
  v_subrev_co_u32 v106, vcc, s14, v106
  v_subb_co_u32_e64 v107, vcc, v107, 0x0, vcc
  v_subrev_co_u32 v106, vcc, s14, v106
  v_subb_co_u32_e64 v107, vcc, v107, 0x0, vcc
  v_subrev_co_u32 v106, vcc, s14, v106
  v_subb_co_u32_e64 v107, vcc, v107, 0x0, vcc
  v_add_co_u32 v106, vcc, 0x20, v106
  v_addc_co_u32 v107, vcc, 0x0, v107, vcc
  v_accvgpr_read_b32 v111, acc24
  global_store_short_d16_hi v[106:107], v111, off
  v_add_co_u32 v106, vcc, s14, v106
  v_addc_co_u32 v107, vcc, 0x0, v107, vcc
  v_accvgpr_read_b32 v111, acc25
  global_store_short_d16_hi v[106:107], v111, off
  v_add_co_u32 v106, vcc, s14, v106
  v_addc_co_u32 v107, vcc, 0x0, v107, vcc
  v_accvgpr_read_b32 v111, acc26
  global_store_short_d16_hi v[106:107], v111, off
  v_add_co_u32 v106, vcc, s14, v106
  v_addc_co_u32 v107, vcc, 0x0, v107, vcc
  v_accvgpr_read_b32 v111, acc27
  global_store_short_d16_hi v[106:107], v111, off
  v_subrev_co_u32 v106, vcc, s14, v106
  v_subb_co_u32_e64 v107, vcc, v107, 0x0, vcc
  v_subrev_co_u32 v106, vcc, s14, v106
  v_subb_co_u32_e64 v107, vcc, v107, 0x0, vcc
  v_subrev_co_u32 v106, vcc, s14, v106
  v_subb_co_u32_e64 v107, vcc, v107, 0x0, vcc
  v_add_co_u32 v106, vcc, 0x20, v106
  v_addc_co_u32 v107, vcc, 0x0, v107, vcc
  v_accvgpr_read_b32 v111, acc28
  global_store_short_d16_hi v[106:107], v111, off
  v_add_co_u32 v106, vcc, s14, v106
  v_addc_co_u32 v107, vcc, 0x0, v107, vcc
  v_accvgpr_read_b32 v111, acc29
  global_store_short_d16_hi v[106:107], v111, off
  v_add_co_u32 v106, vcc, s14, v106
  v_addc_co_u32 v107, vcc, 0x0, v107, vcc
  v_accvgpr_read_b32 v111, acc30
  global_store_short_d16_hi v[106:107], v111, off
  v_add_co_u32 v106, vcc, s14, v106
  v_addc_co_u32 v107, vcc, 0x0, v107, vcc
  v_accvgpr_read_b32 v111, acc31
  global_store_short_d16_hi v[106:107], v111, off
  v_subrev_co_u32 v106, vcc, s14, v106
  v_subb_co_u32_e64 v107, vcc, v107, 0x0, vcc
  v_subrev_co_u32 v106, vcc, s14, v106
  v_subb_co_u32_e64 v107, vcc, v107, 0x0, vcc
  v_subrev_co_u32 v106, vcc, s14, v106
  v_subb_co_u32_e64 v107, vcc, v107, 0x0, vcc
  v_subrev_co_u32 v106, vcc, s17, v106
  v_subb_co_u32_e64 v107, vcc, v107, 0x0, vcc
  v_add_co_u32 v106, vcc, s13, v106
  v_addc_co_u32 v107, vcc, 0x0, v107, vcc
  v_accvgpr_read_b32 v111, acc32
  global_store_short_d16_hi v[106:107], v111, off
  v_add_co_u32 v106, vcc, s14, v106
  v_addc_co_u32 v107, vcc, 0x0, v107, vcc
  v_accvgpr_read_b32 v111, acc33
  global_store_short_d16_hi v[106:107], v111, off
  v_add_co_u32 v106, vcc, s14, v106
  v_addc_co_u32 v107, vcc, 0x0, v107, vcc
  v_accvgpr_read_b32 v111, acc34
  global_store_short_d16_hi v[106:107], v111, off
  v_add_co_u32 v106, vcc, s14, v106
  v_addc_co_u32 v107, vcc, 0x0, v107, vcc
  v_accvgpr_read_b32 v111, acc35
  global_store_short_d16_hi v[106:107], v111, off
  v_subrev_co_u32 v106, vcc, s14, v106
  v_subb_co_u32_e64 v107, vcc, v107, 0x0, vcc
  v_subrev_co_u32 v106, vcc, s14, v106
  v_subb_co_u32_e64 v107, vcc, v107, 0x0, vcc
  v_subrev_co_u32 v106, vcc, s14, v106
  v_subb_co_u32_e64 v107, vcc, v107, 0x0, vcc
  v_add_co_u32 v106, vcc, 0x20, v106
  v_addc_co_u32 v107, vcc, 0x0, v107, vcc
  v_accvgpr_read_b32 v111, acc36
  global_store_short_d16_hi v[106:107], v111, off
  v_add_co_u32 v106, vcc, s14, v106
  v_addc_co_u32 v107, vcc, 0x0, v107, vcc
  v_accvgpr_read_b32 v111, acc37
  global_store_short_d16_hi v[106:107], v111, off
  v_add_co_u32 v106, vcc, s14, v106
  v_addc_co_u32 v107, vcc, 0x0, v107, vcc
  v_accvgpr_read_b32 v111, acc38
  global_store_short_d16_hi v[106:107], v111, off
  v_add_co_u32 v106, vcc, s14, v106
  v_addc_co_u32 v107, vcc, 0x0, v107, vcc
  v_accvgpr_read_b32 v111, acc39
  global_store_short_d16_hi v[106:107], v111, off
  v_subrev_co_u32 v106, vcc, s14, v106
  v_subb_co_u32_e64 v107, vcc, v107, 0x0, vcc
  v_subrev_co_u32 v106, vcc, s14, v106
  v_subb_co_u32_e64 v107, vcc, v107, 0x0, vcc
  v_subrev_co_u32 v106, vcc, s14, v106
  v_subb_co_u32_e64 v107, vcc, v107, 0x0, vcc
  v_add_co_u32 v106, vcc, 0x20, v106
  v_addc_co_u32 v107, vcc, 0x0, v107, vcc
  v_accvgpr_read_b32 v111, acc40
  global_store_short_d16_hi v[106:107], v111, off
  v_add_co_u32 v106, vcc, s14, v106
  v_addc_co_u32 v107, vcc, 0x0, v107, vcc
  v_accvgpr_read_b32 v111, acc41
  global_store_short_d16_hi v[106:107], v111, off
  v_add_co_u32 v106, vcc, s14, v106
  v_addc_co_u32 v107, vcc, 0x0, v107, vcc
  v_accvgpr_read_b32 v111, acc42
  global_store_short_d16_hi v[106:107], v111, off
  v_add_co_u32 v106, vcc, s14, v106
  v_addc_co_u32 v107, vcc, 0x0, v107, vcc
  v_accvgpr_read_b32 v111, acc43
  global_store_short_d16_hi v[106:107], v111, off
  v_subrev_co_u32 v106, vcc, s14, v106
  v_subb_co_u32_e64 v107, vcc, v107, 0x0, vcc
  v_subrev_co_u32 v106, vcc, s14, v106
  v_subb_co_u32_e64 v107, vcc, v107, 0x0, vcc
  v_subrev_co_u32 v106, vcc, s14, v106
  v_subb_co_u32_e64 v107, vcc, v107, 0x0, vcc
  v_add_co_u32 v106, vcc, 0x20, v106
  v_addc_co_u32 v107, vcc, 0x0, v107, vcc
  v_accvgpr_read_b32 v111, acc44
  global_store_short_d16_hi v[106:107], v111, off
  v_add_co_u32 v106, vcc, s14, v106
  v_addc_co_u32 v107, vcc, 0x0, v107, vcc
  v_accvgpr_read_b32 v111, acc45
  global_store_short_d16_hi v[106:107], v111, off
  v_add_co_u32 v106, vcc, s14, v106
  v_addc_co_u32 v107, vcc, 0x0, v107, vcc
  v_accvgpr_read_b32 v111, acc46
  global_store_short_d16_hi v[106:107], v111, off
  v_add_co_u32 v106, vcc, s14, v106
  v_addc_co_u32 v107, vcc, 0x0, v107, vcc
  v_accvgpr_read_b32 v111, acc47
  global_store_short_d16_hi v[106:107], v111, off
  v_subrev_co_u32 v106, vcc, s14, v106
  v_subb_co_u32_e64 v107, vcc, v107, 0x0, vcc
  v_subrev_co_u32 v106, vcc, s14, v106
  v_subb_co_u32_e64 v107, vcc, v107, 0x0, vcc
  v_subrev_co_u32 v106, vcc, s14, v106
  v_subb_co_u32_e64 v107, vcc, v107, 0x0, vcc
  v_subrev_co_u32 v106, vcc, s17, v106
  v_subb_co_u32_e64 v107, vcc, v107, 0x0, vcc
  v_add_co_u32 v106, vcc, s13, v106
  v_addc_co_u32 v107, vcc, 0x0, v107, vcc
  v_accvgpr_read_b32 v111, acc48
  global_store_short_d16_hi v[106:107], v111, off
  v_add_co_u32 v106, vcc, s14, v106
  v_addc_co_u32 v107, vcc, 0x0, v107, vcc
  v_accvgpr_read_b32 v111, acc49
  global_store_short_d16_hi v[106:107], v111, off
  v_add_co_u32 v106, vcc, s14, v106
  v_addc_co_u32 v107, vcc, 0x0, v107, vcc
  v_accvgpr_read_b32 v111, acc50
  global_store_short_d16_hi v[106:107], v111, off
  v_add_co_u32 v106, vcc, s14, v106
  v_addc_co_u32 v107, vcc, 0x0, v107, vcc
  v_accvgpr_read_b32 v111, acc51
  global_store_short_d16_hi v[106:107], v111, off
  v_subrev_co_u32 v106, vcc, s14, v106
  v_subb_co_u32_e64 v107, vcc, v107, 0x0, vcc
  v_subrev_co_u32 v106, vcc, s14, v106
  v_subb_co_u32_e64 v107, vcc, v107, 0x0, vcc
  v_subrev_co_u32 v106, vcc, s14, v106
  v_subb_co_u32_e64 v107, vcc, v107, 0x0, vcc
  v_add_co_u32 v106, vcc, 0x20, v106
  v_addc_co_u32 v107, vcc, 0x0, v107, vcc
  v_accvgpr_read_b32 v111, acc52
  global_store_short_d16_hi v[106:107], v111, off
  v_add_co_u32 v106, vcc, s14, v106
  v_addc_co_u32 v107, vcc, 0x0, v107, vcc
  v_accvgpr_read_b32 v111, acc53
  global_store_short_d16_hi v[106:107], v111, off
  v_add_co_u32 v106, vcc, s14, v106
  v_addc_co_u32 v107, vcc, 0x0, v107, vcc
  v_accvgpr_read_b32 v111, acc54
  global_store_short_d16_hi v[106:107], v111, off
  v_add_co_u32 v106, vcc, s14, v106
  v_addc_co_u32 v107, vcc, 0x0, v107, vcc
  v_accvgpr_read_b32 v111, acc55
  global_store_short_d16_hi v[106:107], v111, off
  v_subrev_co_u32 v106, vcc, s14, v106
  v_subb_co_u32_e64 v107, vcc, v107, 0x0, vcc
  v_subrev_co_u32 v106, vcc, s14, v106
  v_subb_co_u32_e64 v107, vcc, v107, 0x0, vcc
  v_subrev_co_u32 v106, vcc, s14, v106
  v_subb_co_u32_e64 v107, vcc, v107, 0x0, vcc
  v_add_co_u32 v106, vcc, 0x20, v106
  v_addc_co_u32 v107, vcc, 0x0, v107, vcc
  v_accvgpr_read_b32 v111, acc56
  global_store_short_d16_hi v[106:107], v111, off
  v_add_co_u32 v106, vcc, s14, v106
  v_addc_co_u32 v107, vcc, 0x0, v107, vcc
  v_accvgpr_read_b32 v111, acc57
  global_store_short_d16_hi v[106:107], v111, off
  v_add_co_u32 v106, vcc, s14, v106
  v_addc_co_u32 v107, vcc, 0x0, v107, vcc
  v_accvgpr_read_b32 v111, acc58
  global_store_short_d16_hi v[106:107], v111, off
  v_add_co_u32 v106, vcc, s14, v106
  v_addc_co_u32 v107, vcc, 0x0, v107, vcc
  v_accvgpr_read_b32 v111, acc59
  global_store_short_d16_hi v[106:107], v111, off
  v_subrev_co_u32 v106, vcc, s14, v106
  v_subb_co_u32_e64 v107, vcc, v107, 0x0, vcc
  v_subrev_co_u32 v106, vcc, s14, v106
  v_subb_co_u32_e64 v107, vcc, v107, 0x0, vcc
  v_subrev_co_u32 v106, vcc, s14, v106
  v_subb_co_u32_e64 v107, vcc, v107, 0x0, vcc
  v_add_co_u32 v106, vcc, 0x20, v106
  v_addc_co_u32 v107, vcc, 0x0, v107, vcc
  v_accvgpr_read_b32 v111, acc60
  global_store_short_d16_hi v[106:107], v111, off
  v_add_co_u32 v106, vcc, s14, v106
  v_addc_co_u32 v107, vcc, 0x0, v107, vcc
  v_accvgpr_read_b32 v111, acc61
  global_store_short_d16_hi v[106:107], v111, off
  v_add_co_u32 v106, vcc, s14, v106
  v_addc_co_u32 v107, vcc, 0x0, v107, vcc
  v_accvgpr_read_b32 v111, acc62
  global_store_short_d16_hi v[106:107], v111, off
  v_add_co_u32 v106, vcc, s14, v106
  v_addc_co_u32 v107, vcc, 0x0, v107, vcc
  v_accvgpr_read_b32 v111, acc63
  global_store_short_d16_hi v[106:107], v111, off
  v_subrev_co_u32 v106, vcc, s14, v106
  v_subb_co_u32_e64 v107, vcc, v107, 0x0, vcc
  v_subrev_co_u32 v106, vcc, s14, v106
  v_subb_co_u32_e64 v107, vcc, v107, 0x0, vcc
  v_subrev_co_u32 v106, vcc, s14, v106
  v_subb_co_u32_e64 v107, vcc, v107, 0x0, vcc
  v_subrev_co_u32 v106, vcc, s17, v106
  v_subb_co_u32_e64 v107, vcc, v107, 0x0, vcc
  v_add_co_u32 v106, vcc, s13, v106
  v_addc_co_u32 v107, vcc, 0x0, v107, vcc
  v_accvgpr_read_b32 v111, acc64
  global_store_short_d16_hi v[106:107], v111, off
  v_add_co_u32 v106, vcc, s14, v106
  v_addc_co_u32 v107, vcc, 0x0, v107, vcc
  v_accvgpr_read_b32 v111, acc65
  global_store_short_d16_hi v[106:107], v111, off
  v_add_co_u32 v106, vcc, s14, v106
  v_addc_co_u32 v107, vcc, 0x0, v107, vcc
  v_accvgpr_read_b32 v111, acc66
  global_store_short_d16_hi v[106:107], v111, off
  v_add_co_u32 v106, vcc, s14, v106
  v_addc_co_u32 v107, vcc, 0x0, v107, vcc
  v_accvgpr_read_b32 v111, acc67
  global_store_short_d16_hi v[106:107], v111, off
  v_subrev_co_u32 v106, vcc, s14, v106
  v_subb_co_u32_e64 v107, vcc, v107, 0x0, vcc
  v_subrev_co_u32 v106, vcc, s14, v106
  v_subb_co_u32_e64 v107, vcc, v107, 0x0, vcc
  v_subrev_co_u32 v106, vcc, s14, v106
  v_subb_co_u32_e64 v107, vcc, v107, 0x0, vcc
  v_add_co_u32 v106, vcc, 0x20, v106
  v_addc_co_u32 v107, vcc, 0x0, v107, vcc
  v_accvgpr_read_b32 v111, acc68
  global_store_short_d16_hi v[106:107], v111, off
  v_add_co_u32 v106, vcc, s14, v106
  v_addc_co_u32 v107, vcc, 0x0, v107, vcc
  v_accvgpr_read_b32 v111, acc69
  global_store_short_d16_hi v[106:107], v111, off
  v_add_co_u32 v106, vcc, s14, v106
  v_addc_co_u32 v107, vcc, 0x0, v107, vcc
  v_accvgpr_read_b32 v111, acc70
  global_store_short_d16_hi v[106:107], v111, off
  v_add_co_u32 v106, vcc, s14, v106
  v_addc_co_u32 v107, vcc, 0x0, v107, vcc
  v_accvgpr_read_b32 v111, acc71
  global_store_short_d16_hi v[106:107], v111, off
  v_subrev_co_u32 v106, vcc, s14, v106
  v_subb_co_u32_e64 v107, vcc, v107, 0x0, vcc
  v_subrev_co_u32 v106, vcc, s14, v106
  v_subb_co_u32_e64 v107, vcc, v107, 0x0, vcc
  v_subrev_co_u32 v106, vcc, s14, v106
  v_subb_co_u32_e64 v107, vcc, v107, 0x0, vcc
  v_add_co_u32 v106, vcc, 0x20, v106
  v_addc_co_u32 v107, vcc, 0x0, v107, vcc
  v_accvgpr_read_b32 v111, acc72
  global_store_short_d16_hi v[106:107], v111, off
  v_add_co_u32 v106, vcc, s14, v106
  v_addc_co_u32 v107, vcc, 0x0, v107, vcc
  v_accvgpr_read_b32 v111, acc73
  global_store_short_d16_hi v[106:107], v111, off
  v_add_co_u32 v106, vcc, s14, v106
  v_addc_co_u32 v107, vcc, 0x0, v107, vcc
  v_accvgpr_read_b32 v111, acc74
  global_store_short_d16_hi v[106:107], v111, off
  v_add_co_u32 v106, vcc, s14, v106
  v_addc_co_u32 v107, vcc, 0x0, v107, vcc
  v_accvgpr_read_b32 v111, acc75
  global_store_short_d16_hi v[106:107], v111, off
  v_subrev_co_u32 v106, vcc, s14, v106
  v_subb_co_u32_e64 v107, vcc, v107, 0x0, vcc
  v_subrev_co_u32 v106, vcc, s14, v106
  v_subb_co_u32_e64 v107, vcc, v107, 0x0, vcc
  v_subrev_co_u32 v106, vcc, s14, v106
  v_subb_co_u32_e64 v107, vcc, v107, 0x0, vcc
  v_add_co_u32 v106, vcc, 0x20, v106
  v_addc_co_u32 v107, vcc, 0x0, v107, vcc
  v_accvgpr_read_b32 v111, acc76
  global_store_short_d16_hi v[106:107], v111, off
  v_add_co_u32 v106, vcc, s14, v106
  v_addc_co_u32 v107, vcc, 0x0, v107, vcc
  v_accvgpr_read_b32 v111, acc77
  global_store_short_d16_hi v[106:107], v111, off
  v_add_co_u32 v106, vcc, s14, v106
  v_addc_co_u32 v107, vcc, 0x0, v107, vcc
  v_accvgpr_read_b32 v111, acc78
  global_store_short_d16_hi v[106:107], v111, off
  v_add_co_u32 v106, vcc, s14, v106
  v_addc_co_u32 v107, vcc, 0x0, v107, vcc
  v_accvgpr_read_b32 v111, acc79
  global_store_short_d16_hi v[106:107], v111, off
  v_subrev_co_u32 v106, vcc, s14, v106
  v_subb_co_u32_e64 v107, vcc, v107, 0x0, vcc
  v_subrev_co_u32 v106, vcc, s14, v106
  v_subb_co_u32_e64 v107, vcc, v107, 0x0, vcc
  v_subrev_co_u32 v106, vcc, s14, v106
  v_subb_co_u32_e64 v107, vcc, v107, 0x0, vcc
  v_subrev_co_u32 v106, vcc, s17, v106
  v_subb_co_u32_e64 v107, vcc, v107, 0x0, vcc
  v_add_co_u32 v106, vcc, s13, v106
  v_addc_co_u32 v107, vcc, 0x0, v107, vcc
  v_accvgpr_read_b32 v111, acc80
  global_store_short_d16_hi v[106:107], v111, off
  v_add_co_u32 v106, vcc, s14, v106
  v_addc_co_u32 v107, vcc, 0x0, v107, vcc
  v_accvgpr_read_b32 v111, acc81
  global_store_short_d16_hi v[106:107], v111, off
  v_add_co_u32 v106, vcc, s14, v106
  v_addc_co_u32 v107, vcc, 0x0, v107, vcc
  v_accvgpr_read_b32 v111, acc82
  global_store_short_d16_hi v[106:107], v111, off
  v_add_co_u32 v106, vcc, s14, v106
  v_addc_co_u32 v107, vcc, 0x0, v107, vcc
  v_accvgpr_read_b32 v111, acc83
  global_store_short_d16_hi v[106:107], v111, off
  v_subrev_co_u32 v106, vcc, s14, v106
  v_subb_co_u32_e64 v107, vcc, v107, 0x0, vcc
  v_subrev_co_u32 v106, vcc, s14, v106
  v_subb_co_u32_e64 v107, vcc, v107, 0x0, vcc
  v_subrev_co_u32 v106, vcc, s14, v106
  v_subb_co_u32_e64 v107, vcc, v107, 0x0, vcc
  v_add_co_u32 v106, vcc, 0x20, v106
  v_addc_co_u32 v107, vcc, 0x0, v107, vcc
  v_accvgpr_read_b32 v111, acc84
  global_store_short_d16_hi v[106:107], v111, off
  v_add_co_u32 v106, vcc, s14, v106
  v_addc_co_u32 v107, vcc, 0x0, v107, vcc
  v_accvgpr_read_b32 v111, acc85
  global_store_short_d16_hi v[106:107], v111, off
  v_add_co_u32 v106, vcc, s14, v106
  v_addc_co_u32 v107, vcc, 0x0, v107, vcc
  v_accvgpr_read_b32 v111, acc86
  global_store_short_d16_hi v[106:107], v111, off
  v_add_co_u32 v106, vcc, s14, v106
  v_addc_co_u32 v107, vcc, 0x0, v107, vcc
  v_accvgpr_read_b32 v111, acc87
  global_store_short_d16_hi v[106:107], v111, off
  v_subrev_co_u32 v106, vcc, s14, v106
  v_subb_co_u32_e64 v107, vcc, v107, 0x0, vcc
  v_subrev_co_u32 v106, vcc, s14, v106
  v_subb_co_u32_e64 v107, vcc, v107, 0x0, vcc
  v_subrev_co_u32 v106, vcc, s14, v106
  v_subb_co_u32_e64 v107, vcc, v107, 0x0, vcc
  v_add_co_u32 v106, vcc, 0x20, v106
  v_addc_co_u32 v107, vcc, 0x0, v107, vcc
  v_accvgpr_read_b32 v111, acc88
  global_store_short_d16_hi v[106:107], v111, off
  v_add_co_u32 v106, vcc, s14, v106
  v_addc_co_u32 v107, vcc, 0x0, v107, vcc
  v_accvgpr_read_b32 v111, acc89
  global_store_short_d16_hi v[106:107], v111, off
  v_add_co_u32 v106, vcc, s14, v106
  v_addc_co_u32 v107, vcc, 0x0, v107, vcc
  v_accvgpr_read_b32 v111, acc90
  global_store_short_d16_hi v[106:107], v111, off
  v_add_co_u32 v106, vcc, s14, v106
  v_addc_co_u32 v107, vcc, 0x0, v107, vcc
  v_accvgpr_read_b32 v111, acc91
  global_store_short_d16_hi v[106:107], v111, off
  v_subrev_co_u32 v106, vcc, s14, v106
  v_subb_co_u32_e64 v107, vcc, v107, 0x0, vcc
  v_subrev_co_u32 v106, vcc, s14, v106
  v_subb_co_u32_e64 v107, vcc, v107, 0x0, vcc
  v_subrev_co_u32 v106, vcc, s14, v106
  v_subb_co_u32_e64 v107, vcc, v107, 0x0, vcc
  v_add_co_u32 v106, vcc, 0x20, v106
  v_addc_co_u32 v107, vcc, 0x0, v107, vcc
  v_accvgpr_read_b32 v111, acc92
  global_store_short_d16_hi v[106:107], v111, off
  v_add_co_u32 v106, vcc, s14, v106
  v_addc_co_u32 v107, vcc, 0x0, v107, vcc
  v_accvgpr_read_b32 v111, acc93
  global_store_short_d16_hi v[106:107], v111, off
  v_add_co_u32 v106, vcc, s14, v106
  v_addc_co_u32 v107, vcc, 0x0, v107, vcc
  v_accvgpr_read_b32 v111, acc94
  global_store_short_d16_hi v[106:107], v111, off
  v_add_co_u32 v106, vcc, s14, v106
  v_addc_co_u32 v107, vcc, 0x0, v107, vcc
  v_accvgpr_read_b32 v111, acc95
  global_store_short_d16_hi v[106:107], v111, off
  v_subrev_co_u32 v106, vcc, s14, v106
  v_subb_co_u32_e64 v107, vcc, v107, 0x0, vcc
  v_subrev_co_u32 v106, vcc, s14, v106
  v_subb_co_u32_e64 v107, vcc, v107, 0x0, vcc
  v_subrev_co_u32 v106, vcc, s14, v106
  v_subb_co_u32_e64 v107, vcc, v107, 0x0, vcc
  v_subrev_co_u32 v106, vcc, s17, v106
  v_subb_co_u32_e64 v107, vcc, v107, 0x0, vcc
  v_add_co_u32 v106, vcc, s13, v106
  v_addc_co_u32 v107, vcc, 0x0, v107, vcc
  v_accvgpr_read_b32 v111, acc96
  global_store_short_d16_hi v[106:107], v111, off
  v_add_co_u32 v106, vcc, s14, v106
  v_addc_co_u32 v107, vcc, 0x0, v107, vcc
  v_accvgpr_read_b32 v111, acc97
  global_store_short_d16_hi v[106:107], v111, off
  v_add_co_u32 v106, vcc, s14, v106
  v_addc_co_u32 v107, vcc, 0x0, v107, vcc
  v_accvgpr_read_b32 v111, acc98
  global_store_short_d16_hi v[106:107], v111, off
  v_add_co_u32 v106, vcc, s14, v106
  v_addc_co_u32 v107, vcc, 0x0, v107, vcc
  v_accvgpr_read_b32 v111, acc99
  global_store_short_d16_hi v[106:107], v111, off
  v_subrev_co_u32 v106, vcc, s14, v106
  v_subb_co_u32_e64 v107, vcc, v107, 0x0, vcc
  v_subrev_co_u32 v106, vcc, s14, v106
  v_subb_co_u32_e64 v107, vcc, v107, 0x0, vcc
  v_subrev_co_u32 v106, vcc, s14, v106
  v_subb_co_u32_e64 v107, vcc, v107, 0x0, vcc
  v_add_co_u32 v106, vcc, 0x20, v106
  v_addc_co_u32 v107, vcc, 0x0, v107, vcc
  v_accvgpr_read_b32 v111, acc100
  global_store_short_d16_hi v[106:107], v111, off
  v_add_co_u32 v106, vcc, s14, v106
  v_addc_co_u32 v107, vcc, 0x0, v107, vcc
  v_accvgpr_read_b32 v111, acc101
  global_store_short_d16_hi v[106:107], v111, off
  v_add_co_u32 v106, vcc, s14, v106
  v_addc_co_u32 v107, vcc, 0x0, v107, vcc
  v_accvgpr_read_b32 v111, acc102
  global_store_short_d16_hi v[106:107], v111, off
  v_add_co_u32 v106, vcc, s14, v106
  v_addc_co_u32 v107, vcc, 0x0, v107, vcc
  v_accvgpr_read_b32 v111, acc103
  global_store_short_d16_hi v[106:107], v111, off
  v_subrev_co_u32 v106, vcc, s14, v106
  v_subb_co_u32_e64 v107, vcc, v107, 0x0, vcc
  v_subrev_co_u32 v106, vcc, s14, v106
  v_subb_co_u32_e64 v107, vcc, v107, 0x0, vcc
  v_subrev_co_u32 v106, vcc, s14, v106
  v_subb_co_u32_e64 v107, vcc, v107, 0x0, vcc
  v_add_co_u32 v106, vcc, 0x20, v106
  v_addc_co_u32 v107, vcc, 0x0, v107, vcc
  v_accvgpr_read_b32 v111, acc104
  global_store_short_d16_hi v[106:107], v111, off
  v_add_co_u32 v106, vcc, s14, v106
  v_addc_co_u32 v107, vcc, 0x0, v107, vcc
  v_accvgpr_read_b32 v111, acc105
  global_store_short_d16_hi v[106:107], v111, off
  v_add_co_u32 v106, vcc, s14, v106
  v_addc_co_u32 v107, vcc, 0x0, v107, vcc
  v_accvgpr_read_b32 v111, acc106
  global_store_short_d16_hi v[106:107], v111, off
  v_add_co_u32 v106, vcc, s14, v106
  v_addc_co_u32 v107, vcc, 0x0, v107, vcc
  v_accvgpr_read_b32 v111, acc107
  global_store_short_d16_hi v[106:107], v111, off
  v_subrev_co_u32 v106, vcc, s14, v106
  v_subb_co_u32_e64 v107, vcc, v107, 0x0, vcc
  v_subrev_co_u32 v106, vcc, s14, v106
  v_subb_co_u32_e64 v107, vcc, v107, 0x0, vcc
  v_subrev_co_u32 v106, vcc, s14, v106
  v_subb_co_u32_e64 v107, vcc, v107, 0x0, vcc
  v_add_co_u32 v106, vcc, 0x20, v106
  v_addc_co_u32 v107, vcc, 0x0, v107, vcc
  v_accvgpr_read_b32 v111, acc108
  global_store_short_d16_hi v[106:107], v111, off
  v_add_co_u32 v106, vcc, s14, v106
  v_addc_co_u32 v107, vcc, 0x0, v107, vcc
  v_accvgpr_read_b32 v111, acc109
  global_store_short_d16_hi v[106:107], v111, off
  v_add_co_u32 v106, vcc, s14, v106
  v_addc_co_u32 v107, vcc, 0x0, v107, vcc
  v_accvgpr_read_b32 v111, acc110
  global_store_short_d16_hi v[106:107], v111, off
  v_add_co_u32 v106, vcc, s14, v106
  v_addc_co_u32 v107, vcc, 0x0, v107, vcc
  v_accvgpr_read_b32 v111, acc111
  global_store_short_d16_hi v[106:107], v111, off
  v_subrev_co_u32 v106, vcc, s14, v106
  v_subb_co_u32_e64 v107, vcc, v107, 0x0, vcc
  v_subrev_co_u32 v106, vcc, s14, v106
  v_subb_co_u32_e64 v107, vcc, v107, 0x0, vcc
  v_subrev_co_u32 v106, vcc, s14, v106
  v_subb_co_u32_e64 v107, vcc, v107, 0x0, vcc
  v_subrev_co_u32 v106, vcc, s17, v106
  v_subb_co_u32_e64 v107, vcc, v107, 0x0, vcc
  v_add_co_u32 v106, vcc, s13, v106
  v_addc_co_u32 v107, vcc, 0x0, v107, vcc
  v_accvgpr_read_b32 v111, acc112
  global_store_short_d16_hi v[106:107], v111, off
  v_add_co_u32 v106, vcc, s14, v106
  v_addc_co_u32 v107, vcc, 0x0, v107, vcc
  v_accvgpr_read_b32 v111, acc113
  global_store_short_d16_hi v[106:107], v111, off
  v_add_co_u32 v106, vcc, s14, v106
  v_addc_co_u32 v107, vcc, 0x0, v107, vcc
  v_accvgpr_read_b32 v111, acc114
  global_store_short_d16_hi v[106:107], v111, off
  v_add_co_u32 v106, vcc, s14, v106
  v_addc_co_u32 v107, vcc, 0x0, v107, vcc
  v_accvgpr_read_b32 v111, acc115
  global_store_short_d16_hi v[106:107], v111, off
  v_subrev_co_u32 v106, vcc, s14, v106
  v_subb_co_u32_e64 v107, vcc, v107, 0x0, vcc
  v_subrev_co_u32 v106, vcc, s14, v106
  v_subb_co_u32_e64 v107, vcc, v107, 0x0, vcc
  v_subrev_co_u32 v106, vcc, s14, v106
  v_subb_co_u32_e64 v107, vcc, v107, 0x0, vcc
  v_add_co_u32 v106, vcc, 0x20, v106
  v_addc_co_u32 v107, vcc, 0x0, v107, vcc
  v_accvgpr_read_b32 v111, acc116
  global_store_short_d16_hi v[106:107], v111, off
  v_add_co_u32 v106, vcc, s14, v106
  v_addc_co_u32 v107, vcc, 0x0, v107, vcc
  v_accvgpr_read_b32 v111, acc117
  global_store_short_d16_hi v[106:107], v111, off
  v_add_co_u32 v106, vcc, s14, v106
  v_addc_co_u32 v107, vcc, 0x0, v107, vcc
  v_accvgpr_read_b32 v111, acc118
  global_store_short_d16_hi v[106:107], v111, off
  v_add_co_u32 v106, vcc, s14, v106
  v_addc_co_u32 v107, vcc, 0x0, v107, vcc
  v_accvgpr_read_b32 v111, acc119
  global_store_short_d16_hi v[106:107], v111, off
  v_subrev_co_u32 v106, vcc, s14, v106
  v_subb_co_u32_e64 v107, vcc, v107, 0x0, vcc
  v_subrev_co_u32 v106, vcc, s14, v106
  v_subb_co_u32_e64 v107, vcc, v107, 0x0, vcc
  v_subrev_co_u32 v106, vcc, s14, v106
  v_subb_co_u32_e64 v107, vcc, v107, 0x0, vcc
  v_add_co_u32 v106, vcc, 0x20, v106
  v_addc_co_u32 v107, vcc, 0x0, v107, vcc
  v_accvgpr_read_b32 v111, acc120
  global_store_short_d16_hi v[106:107], v111, off
  v_add_co_u32 v106, vcc, s14, v106
  v_addc_co_u32 v107, vcc, 0x0, v107, vcc
  v_accvgpr_read_b32 v111, acc121
  global_store_short_d16_hi v[106:107], v111, off
  v_add_co_u32 v106, vcc, s14, v106
  v_addc_co_u32 v107, vcc, 0x0, v107, vcc
  v_accvgpr_read_b32 v111, acc122
  global_store_short_d16_hi v[106:107], v111, off
  v_add_co_u32 v106, vcc, s14, v106
  v_addc_co_u32 v107, vcc, 0x0, v107, vcc
  v_accvgpr_read_b32 v111, acc123
  global_store_short_d16_hi v[106:107], v111, off
  v_subrev_co_u32 v106, vcc, s14, v106
  v_subb_co_u32_e64 v107, vcc, v107, 0x0, vcc
  v_subrev_co_u32 v106, vcc, s14, v106
  v_subb_co_u32_e64 v107, vcc, v107, 0x0, vcc
  v_subrev_co_u32 v106, vcc, s14, v106
  v_subb_co_u32_e64 v107, vcc, v107, 0x0, vcc
  v_add_co_u32 v106, vcc, 0x20, v106
  v_addc_co_u32 v107, vcc, 0x0, v107, vcc
  v_accvgpr_read_b32 v111, acc124
  global_store_short_d16_hi v[106:107], v111, off
  v_add_co_u32 v106, vcc, s14, v106
  v_addc_co_u32 v107, vcc, 0x0, v107, vcc
  v_accvgpr_read_b32 v111, acc125
  global_store_short_d16_hi v[106:107], v111, off
  v_add_co_u32 v106, vcc, s14, v106
  v_addc_co_u32 v107, vcc, 0x0, v107, vcc
  v_accvgpr_read_b32 v111, acc126
  global_store_short_d16_hi v[106:107], v111, off
  v_add_co_u32 v106, vcc, s14, v106
  v_addc_co_u32 v107, vcc, 0x0, v107, vcc
  v_accvgpr_read_b32 v111, acc127
  global_store_short_d16_hi v[106:107], v111, off
  s_endpgm
.rodata
.p2align 6
.amdhsa_kernel gemm_fp8_8w
  .amdhsa_next_free_sgpr 28
  .amdhsa_next_free_vgpr 240
  .amdhsa_accum_offset 112
  .amdhsa_group_segment_fixed_size 65536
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
- .name: 'gemm_fp8_8w'
  .symbol: gemm_fp8_8w.kd
  .kernarg_segment_size: 36
  .group_segment_fixed_size: 65536
  .private_segment_fixed_size: 0
  .kernarg_segment_align: 4
  .wavefront_size: 64
  .sgpr_count: 30
  .vgpr_count: 112
  .agpr_count: 128
  .max_flat_workgroup_size: 512
  .args:
  - .name: 'A'
    .size: 8
    .value_kind: global_buffer
    .offset: 0
    .address_space: global
    .is_const: true
  - .name: 'B_T'
    .size: 8
    .value_kind: global_buffer
    .offset: 8
    .address_space: global
    .is_const: true
  - .name: 'C'
    .size: 8
    .value_kind: global_buffer
    .offset: 16
    .address_space: global
    .is_const: false
  - .name: 'dim_M'
    .size: 4
    .value_kind: by_value
    .offset: 24
  - .name: 'dim_K'
    .size: 4
    .value_kind: by_value
    .offset: 28
  - .name: 'dim_N'
    .size: 4
    .value_kind: by_value
    .offset: 32
.end_amdgpu_metadata

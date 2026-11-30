
// Copyright Advanced Micro Devices, Inc.
// SPDX-License-Identifier: MIT
// THIS FILE IS GENERATED. DO NOT MODIFY MANUALLY!

.text
.globl gemm_tile_wmma_gfx11
.p2align 8
.type gemm_tile_wmma_gfx11,@function
  gemm_tile_wmma_gfx11:
  s_load_dwordx4 s[8:11], s[0:1], 0x0
  s_load_dwordx4 s[12:15], s[0:1], 0x10
  s_load_dwordx4 s[16:19], s[0:1], 0x20
  s_waitcnt lgkmcnt(0)
  v_and_b32 v11, 0xff, v0
  v_lshrrev_b32 v12, 0x8, v0
  v_mul_u32_u24 v12, 0x80, v12
  v_mul_u32_u24 v1, 0x800, v11
  v_add_u32 v1, v1, v12
  v_add_u32 v11, 0x0, v11
  v_lshlrev_b32 v11, 0x4, v11
  v_lshrrev_b32 v12, 0x4, v12
  v_mul_u32_u24 v3, 0x1800, v12
  v_add_u32 v3, v3, v11
  v_and_b32 v11, 0x7f, v0
  v_lshrrev_b32 v12, 0x7, v0
  v_mul_u32_u24 v12, 0x40, v12
  v_mul_u32_u24 v2, 0x800, v11
  v_add_u32 v2, v2, v12
  v_add_u32 v11, 0x100, v11
  v_lshlrev_b32 v11, 0x4, v11
  v_lshrrev_b32 v12, 0x4, v12
  v_mul_u32_u24 v4, 0x1800, v12
  v_add_u32 v4, v4, v11
  v_readfirstlane_b32 s7, v0
  s_lshr_b32 s7, s7, 0x5
  s_lshr_b32 s0, s7, 0x1
  s_and_b32 s1, s7, 0x1
  s_mul_i32 s0, s0, 0x40
  s_mul_i32 s1, s1, 0x40
  s_mul_i32 s5, s3, 0x100
  s_add_u32 s20, s5, s0
  s_mul_i32 s20, s20, 0x4000
  s_add_u32 s21, s20, 0x8000
  s_add_u32 s22, s21, 0x8000
  s_add_u32 s23, s22, 0x8000
  s_add_u32 s24, s23, 0x8000
  s_add_u32 s25, s24, 0x8000
  s_add_u32 s26, s25, 0x8000
  s_add_u32 s27, s26, 0x8000
  s_mul_i32 s5, s5, 0x800
  s_mul_i32 s6, s4, 0x20
  s_add_u32 s6, s6, s2
  s_mul_i32 s6, s6, 0x80
  v_and_b32 v11, 0xf, v0
  v_lshrrev_b32 v7, 0x4, v0
  v_and_b32 v7, 0x1, v7
  v_mul_u32_u24 v7, 0x1000, v7
  v_add_u32 v7, v7, v11
  v_add_u32 v7, s6, v7
  v_add_u32 v7, s1, v7
  v_lshlrev_b32 v7, 0x2, v7
  s_mov_b32 s28, 0x40000
  v_add_u32 v8, s28, v7
  v_add_u32 v9, s28, v8
  v_add_u32 v10, s28, v9
  s_mul_i32 s6, s6, 0x800
  v_add_u32 v5, s0, v11
  v_lshlrev_b32 v5, 0x4, v5
  s_add_u32 s1, s1, 0x100
  v_add_u32 v6, s1, v11
  v_lshlrev_b32 v6, 0x4, v6
  buffer_load_dwordx4 v[140:143], v1, s[8:11], s5 offen offset:0
  buffer_load_dwordx4 v[144:147], v1, s[8:11], s5 offen offset:16
  buffer_load_dwordx4 v[148:151], v1, s[8:11], s5 offen offset:32
  buffer_load_dwordx4 v[152:155], v1, s[8:11], s5 offen offset:48
  buffer_load_dwordx4 v[156:159], v1, s[8:11], s5 offen offset:64
  buffer_load_dwordx4 v[160:163], v1, s[8:11], s5 offen offset:80
  buffer_load_dwordx4 v[164:167], v1, s[8:11], s5 offen offset:96
  buffer_load_dwordx4 v[168:171], v1, s[8:11], s5 offen offset:112
  buffer_load_dwordx4 v[172:175], v2, s[12:15], s6 offen offset:0
  buffer_load_dwordx4 v[176:179], v2, s[12:15], s6 offen offset:16
  buffer_load_dwordx4 v[180:183], v2, s[12:15], s6 offen offset:32
  buffer_load_dwordx4 v[184:187], v2, s[12:15], s6 offen offset:48
  s_add_u32 s5, s5, 0x80
  s_add_u32 s6, s6, 0x80
  v_mov_b32 v12, 0.0
  v_mov_b32 v13, 0.0
  v_mov_b32 v14, 0.0
  v_mov_b32 v15, 0.0
  v_mov_b32 v16, 0.0
  v_mov_b32 v17, 0.0
  v_mov_b32 v18, 0.0
  v_mov_b32 v19, 0.0
  v_mov_b32 v20, 0.0
  v_mov_b32 v21, 0.0
  v_mov_b32 v22, 0.0
  v_mov_b32 v23, 0.0
  v_mov_b32 v24, 0.0
  v_mov_b32 v25, 0.0
  v_mov_b32 v26, 0.0
  v_mov_b32 v27, 0.0
  v_mov_b32 v28, 0.0
  v_mov_b32 v29, 0.0
  v_mov_b32 v30, 0.0
  v_mov_b32 v31, 0.0
  v_mov_b32 v32, 0.0
  v_mov_b32 v33, 0.0
  v_mov_b32 v34, 0.0
  v_mov_b32 v35, 0.0
  v_mov_b32 v36, 0.0
  v_mov_b32 v37, 0.0
  v_mov_b32 v38, 0.0
  v_mov_b32 v39, 0.0
  v_mov_b32 v40, 0.0
  v_mov_b32 v41, 0.0
  v_mov_b32 v42, 0.0
  v_mov_b32 v43, 0.0
  v_mov_b32 v44, 0.0
  v_mov_b32 v45, 0.0
  v_mov_b32 v46, 0.0
  v_mov_b32 v47, 0.0
  v_mov_b32 v48, 0.0
  v_mov_b32 v49, 0.0
  v_mov_b32 v50, 0.0
  v_mov_b32 v51, 0.0
  v_mov_b32 v52, 0.0
  v_mov_b32 v53, 0.0
  v_mov_b32 v54, 0.0
  v_mov_b32 v55, 0.0
  v_mov_b32 v56, 0.0
  v_mov_b32 v57, 0.0
  v_mov_b32 v58, 0.0
  v_mov_b32 v59, 0.0
  v_mov_b32 v60, 0.0
  v_mov_b32 v61, 0.0
  v_mov_b32 v62, 0.0
  v_mov_b32 v63, 0.0
  v_mov_b32 v64, 0.0
  v_mov_b32 v65, 0.0
  v_mov_b32 v66, 0.0
  v_mov_b32 v67, 0.0
  v_mov_b32 v68, 0.0
  v_mov_b32 v69, 0.0
  v_mov_b32 v70, 0.0
  v_mov_b32 v71, 0.0
  v_mov_b32 v72, 0.0
  v_mov_b32 v73, 0.0
  v_mov_b32 v74, 0.0
  v_mov_b32 v75, 0.0
  v_mov_b32 v76, 0.0
  v_mov_b32 v77, 0.0
  v_mov_b32 v78, 0.0
  v_mov_b32 v79, 0.0
  v_mov_b32 v80, 0.0
  v_mov_b32 v81, 0.0
  v_mov_b32 v82, 0.0
  v_mov_b32 v83, 0.0
  v_mov_b32 v84, 0.0
  v_mov_b32 v85, 0.0
  v_mov_b32 v86, 0.0
  v_mov_b32 v87, 0.0
  v_mov_b32 v88, 0.0
  v_mov_b32 v89, 0.0
  v_mov_b32 v90, 0.0
  v_mov_b32 v91, 0.0
  v_mov_b32 v92, 0.0
  v_mov_b32 v93, 0.0
  v_mov_b32 v94, 0.0
  v_mov_b32 v95, 0.0
  v_mov_b32 v96, 0.0
  v_mov_b32 v97, 0.0
  v_mov_b32 v98, 0.0
  v_mov_b32 v99, 0.0
  v_mov_b32 v100, 0.0
  v_mov_b32 v101, 0.0
  v_mov_b32 v102, 0.0
  v_mov_b32 v103, 0.0
  v_mov_b32 v104, 0.0
  v_mov_b32 v105, 0.0
  v_mov_b32 v106, 0.0
  v_mov_b32 v107, 0.0
  v_mov_b32 v108, 0.0
  v_mov_b32 v109, 0.0
  v_mov_b32 v110, 0.0
  v_mov_b32 v111, 0.0
  v_mov_b32 v112, 0.0
  v_mov_b32 v113, 0.0
  v_mov_b32 v114, 0.0
  v_mov_b32 v115, 0.0
  v_mov_b32 v116, 0.0
  v_mov_b32 v117, 0.0
  v_mov_b32 v118, 0.0
  v_mov_b32 v119, 0.0
  v_mov_b32 v120, 0.0
  v_mov_b32 v121, 0.0
  v_mov_b32 v122, 0.0
  v_mov_b32 v123, 0.0
  v_mov_b32 v124, 0.0
  v_mov_b32 v125, 0.0
  v_mov_b32 v126, 0.0
  v_mov_b32 v127, 0.0
  v_mov_b32 v128, 0.0
  v_mov_b32 v129, 0.0
  v_mov_b32 v130, 0.0
  v_mov_b32 v131, 0.0
  v_mov_b32 v132, 0.0
  v_mov_b32 v133, 0.0
  v_mov_b32 v134, 0.0
  v_mov_b32 v135, 0.0
  v_mov_b32 v136, 0.0
  v_mov_b32 v137, 0.0
  v_mov_b32 v138, 0.0
  v_mov_b32 v139, 0.0
  s_waitcnt vmcnt_sat(11)
  ds_write_b128 v3, v[140:143] offset:0
  s_waitcnt vmcnt_sat(10)
  ds_write_b128 v3, v[144:147] offset:6144
  s_waitcnt vmcnt_sat(9)
  ds_write_b128 v3, v[148:151] offset:12288
  s_waitcnt vmcnt_sat(8)
  ds_write_b128 v3, v[152:155] offset:18432
  s_waitcnt vmcnt_sat(7)
  ds_write_b128 v3, v[156:159] offset:24576
  s_waitcnt vmcnt_sat(6)
  ds_write_b128 v3, v[160:163] offset:30720
  s_waitcnt vmcnt_sat(5)
  ds_write_b128 v3, v[164:167] offset:36864
  s_waitcnt vmcnt_sat(4)
  ds_write_b128 v3, v[168:171] offset:43008
  s_waitcnt vmcnt_sat(3)
  ds_write_b128 v4, v[172:175] offset:0
  s_waitcnt vmcnt_sat(2)
  ds_write_b128 v4, v[176:179] offset:6144
  s_waitcnt vmcnt_sat(1)
  ds_write_b128 v4, v[180:183] offset:12288
  s_waitcnt vmcnt_sat(0)
  ds_write_b128 v4, v[184:187] offset:18432
  s_waitcnt lgkmcnt(0)
  s_barrier
  ds_read_b128 v[188:191], v5 offset:0
  ds_read_b128 v[192:195], v5 offset:6144
  ds_read_b128 v[220:223], v6 offset:0
  ds_read_b128 v[224:227], v6 offset:6144
  ds_read_b128 v[196:199], v5 offset:256
  ds_read_b128 v[200:203], v5 offset:6400
  s_mov_b32 s0, 0xf
  loop:
  s_waitcnt lgkmcnt_sat(2)
  v_wmma_f32_16x16x16_f16 v[12:19], v[188:195], v[220:227], v[12:19]
  ds_read_b128 v[204:207], v5 offset:512
  ds_read_b128 v[208:211], v5 offset:6656
  buffer_load_dwordx4 v[140:143], v1, s[8:11], s5 offen offset:0
  s_waitcnt lgkmcnt_sat(2)
  v_wmma_f32_16x16x16_f16 v[44:51], v[196:203], v[220:227], v[44:51]
  ds_read_b128 v[212:215], v5 offset:768
  ds_read_b128 v[216:219], v5 offset:6912
  buffer_load_dwordx4 v[144:147], v1, s[8:11], s5 offen offset:16
  s_waitcnt lgkmcnt_sat(2)
  v_wmma_f32_16x16x16_f16 v[76:83], v[204:211], v[220:227], v[76:83]
  ds_read_b128 v[228:231], v6 offset:256
  ds_read_b128 v[232:235], v6 offset:6400
  buffer_load_dwordx4 v[148:151], v1, s[8:11], s5 offen offset:32
  s_waitcnt lgkmcnt_sat(2)
  v_wmma_f32_16x16x16_f16 v[108:115], v[212:219], v[220:227], v[108:115]
  ds_read_b128 v[220:223], v6 offset:12288
  ds_read_b128 v[224:227], v6 offset:18432
  buffer_load_dwordx4 v[152:155], v1, s[8:11], s5 offen offset:48
  s_waitcnt lgkmcnt_sat(2)
  v_wmma_f32_16x16x16_f16 v[20:27], v[188:195], v[228:235], v[20:27]
  buffer_load_dwordx4 v[156:159], v1, s[8:11], s5 offen offset:64
  v_wmma_f32_16x16x16_f16 v[52:59], v[196:203], v[228:235], v[52:59]
  buffer_load_dwordx4 v[160:163], v1, s[8:11], s5 offen offset:80
  v_wmma_f32_16x16x16_f16 v[84:91], v[204:211], v[228:235], v[84:91]
  ds_read_b128 v[236:239], v6 offset:512
  ds_read_b128 v[240:243], v6 offset:6656
  buffer_load_dwordx4 v[164:167], v1, s[8:11], s5 offen offset:96
  v_wmma_f32_16x16x16_f16 v[116:123], v[212:219], v[228:235], v[116:123]
  ds_read_b128 v[228:231], v6 offset:12544
  ds_read_b128 v[232:235], v6 offset:18688
  buffer_load_dwordx4 v[168:171], v1, s[8:11], s5 offen offset:112
  s_waitcnt lgkmcnt_sat(2)
  v_wmma_f32_16x16x16_f16 v[28:35], v[188:195], v[236:243], v[28:35]
  buffer_load_dwordx4 v[172:175], v2, s[12:15], s6 offen offset:0
  v_wmma_f32_16x16x16_f16 v[60:67], v[196:203], v[236:243], v[60:67]
  buffer_load_dwordx4 v[176:179], v2, s[12:15], s6 offen offset:16
  v_wmma_f32_16x16x16_f16 v[92:99], v[204:211], v[236:243], v[92:99]
  ds_read_b128 v[244:247], v6 offset:768
  ds_read_b128 v[248:251], v6 offset:6912
  buffer_load_dwordx4 v[180:183], v2, s[12:15], s6 offen offset:32
  v_wmma_f32_16x16x16_f16 v[124:131], v[212:219], v[236:243], v[124:131]
  ds_read_b128 v[236:239], v6 offset:12800
  ds_read_b128 v[240:243], v6 offset:18944
  buffer_load_dwordx4 v[184:187], v2, s[12:15], s6 offen offset:48
  s_add_u32 s5, s5, 0x80
  s_add_u32 s6, s6, 0x80
  s_waitcnt lgkmcnt_sat(2)
  v_wmma_f32_16x16x16_f16 v[36:43], v[188:195], v[244:251], v[36:43]
  ds_read_b128 v[188:191], v5 offset:12288
  ds_read_b128 v[192:195], v5 offset:18432
  v_wmma_f32_16x16x16_f16 v[68:75], v[196:203], v[244:251], v[68:75]
  ds_read_b128 v[196:199], v5 offset:12544
  ds_read_b128 v[200:203], v5 offset:18688
  v_wmma_f32_16x16x16_f16 v[100:107], v[204:211], v[244:251], v[100:107]
  ds_read_b128 v[204:207], v5 offset:12800
  ds_read_b128 v[208:211], v5 offset:18944
  v_wmma_f32_16x16x16_f16 v[132:139], v[212:219], v[244:251], v[132:139]
  ds_read_b128 v[244:247], v6 offset:13056
  ds_read_b128 v[248:251], v6 offset:19200
  ds_read_b128 v[212:215], v5 offset:13056
  ds_read_b128 v[216:219], v5 offset:19200
  s_waitcnt lgkmcnt_sat(8)
  v_wmma_f32_16x16x16_f16 v[12:19], v[188:195], v[220:227], v[12:19]
  s_waitcnt lgkmcnt_sat(6)
  v_wmma_f32_16x16x16_f16 v[44:51], v[196:203], v[220:227], v[44:51]
  s_waitcnt lgkmcnt_sat(4)
  v_wmma_f32_16x16x16_f16 v[76:83], v[204:211], v[220:227], v[76:83]
  s_waitcnt lgkmcnt_sat(0)
  v_wmma_f32_16x16x16_f16 v[108:115], v[212:219], v[220:227], v[108:115]
  ds_read_b128 v[220:223], v6 offset:24576
  ds_read_b128 v[224:227], v6 offset:30720
  v_wmma_f32_16x16x16_f16 v[20:27], v[188:195], v[228:235], v[20:27]
  v_wmma_f32_16x16x16_f16 v[52:59], v[196:203], v[228:235], v[52:59]
  v_wmma_f32_16x16x16_f16 v[84:91], v[204:211], v[228:235], v[84:91]
  v_wmma_f32_16x16x16_f16 v[116:123], v[212:219], v[228:235], v[116:123]
  ds_read_b128 v[228:231], v6 offset:24832
  ds_read_b128 v[232:235], v6 offset:30976
  v_wmma_f32_16x16x16_f16 v[28:35], v[188:195], v[236:243], v[28:35]
  v_wmma_f32_16x16x16_f16 v[60:67], v[196:203], v[236:243], v[60:67]
  v_wmma_f32_16x16x16_f16 v[92:99], v[204:211], v[236:243], v[92:99]
  v_wmma_f32_16x16x16_f16 v[124:131], v[212:219], v[236:243], v[124:131]
  ds_read_b128 v[236:239], v6 offset:25088
  ds_read_b128 v[240:243], v6 offset:31232
  v_wmma_f32_16x16x16_f16 v[36:43], v[188:195], v[244:251], v[36:43]
  ds_read_b128 v[188:191], v5 offset:24576
  ds_read_b128 v[192:195], v5 offset:30720
  v_wmma_f32_16x16x16_f16 v[68:75], v[196:203], v[244:251], v[68:75]
  ds_read_b128 v[196:199], v5 offset:24832
  ds_read_b128 v[200:203], v5 offset:30976
  v_wmma_f32_16x16x16_f16 v[100:107], v[204:211], v[244:251], v[100:107]
  ds_read_b128 v[204:207], v5 offset:25088
  ds_read_b128 v[208:211], v5 offset:31232
  v_wmma_f32_16x16x16_f16 v[132:139], v[212:219], v[244:251], v[132:139]
  ds_read_b128 v[244:247], v6 offset:25344
  ds_read_b128 v[248:251], v6 offset:31488
  ds_read_b128 v[212:215], v5 offset:25344
  ds_read_b128 v[216:219], v5 offset:31488
  s_waitcnt lgkmcnt_sat(8)
  v_wmma_f32_16x16x16_f16 v[12:19], v[188:195], v[220:227], v[12:19]
  s_waitcnt lgkmcnt_sat(6)
  v_wmma_f32_16x16x16_f16 v[44:51], v[196:203], v[220:227], v[44:51]
  s_waitcnt lgkmcnt_sat(4)
  v_wmma_f32_16x16x16_f16 v[76:83], v[204:211], v[220:227], v[76:83]
  s_waitcnt lgkmcnt_sat(0)
  v_wmma_f32_16x16x16_f16 v[108:115], v[212:219], v[220:227], v[108:115]
  ds_read_b128 v[220:223], v6 offset:36864
  ds_read_b128 v[224:227], v6 offset:43008
  v_wmma_f32_16x16x16_f16 v[20:27], v[188:195], v[228:235], v[20:27]
  v_wmma_f32_16x16x16_f16 v[52:59], v[196:203], v[228:235], v[52:59]
  v_wmma_f32_16x16x16_f16 v[84:91], v[204:211], v[228:235], v[84:91]
  v_wmma_f32_16x16x16_f16 v[116:123], v[212:219], v[228:235], v[116:123]
  ds_read_b128 v[228:231], v6 offset:37120
  ds_read_b128 v[232:235], v6 offset:43264
  v_wmma_f32_16x16x16_f16 v[28:35], v[188:195], v[236:243], v[28:35]
  v_wmma_f32_16x16x16_f16 v[60:67], v[196:203], v[236:243], v[60:67]
  v_wmma_f32_16x16x16_f16 v[92:99], v[204:211], v[236:243], v[92:99]
  v_wmma_f32_16x16x16_f16 v[124:131], v[212:219], v[236:243], v[124:131]
  ds_read_b128 v[236:239], v6 offset:37376
  ds_read_b128 v[240:243], v6 offset:43520
  v_wmma_f32_16x16x16_f16 v[36:43], v[188:195], v[244:251], v[36:43]
  ds_read_b128 v[188:191], v5 offset:36864
  ds_read_b128 v[192:195], v5 offset:43008
  v_wmma_f32_16x16x16_f16 v[68:75], v[196:203], v[244:251], v[68:75]
  ds_read_b128 v[196:199], v5 offset:37120
  ds_read_b128 v[200:203], v5 offset:43264
  v_wmma_f32_16x16x16_f16 v[100:107], v[204:211], v[244:251], v[100:107]
  ds_read_b128 v[204:207], v5 offset:37376
  ds_read_b128 v[208:211], v5 offset:43520
  v_wmma_f32_16x16x16_f16 v[132:139], v[212:219], v[244:251], v[132:139]
  ds_read_b128 v[244:247], v6 offset:37632
  ds_read_b128 v[248:251], v6 offset:43776
  ds_read_b128 v[212:215], v5 offset:37632
  ds_read_b128 v[216:219], v5 offset:43776
  s_waitcnt lgkmcnt(0)
  s_barrier
  v_wmma_f32_16x16x16_f16 v[12:19], v[188:195], v[220:227], v[12:19]
  s_waitcnt vmcnt_sat(11)
  ds_write_b128 v3, v[140:143] offset:0
  v_wmma_f32_16x16x16_f16 v[44:51], v[196:203], v[220:227], v[44:51]
  s_waitcnt vmcnt_sat(10)
  ds_write_b128 v3, v[144:147] offset:6144
  v_wmma_f32_16x16x16_f16 v[76:83], v[204:211], v[220:227], v[76:83]
  s_waitcnt vmcnt_sat(9)
  ds_write_b128 v3, v[148:151] offset:12288
  v_wmma_f32_16x16x16_f16 v[108:115], v[212:219], v[220:227], v[108:115]
  s_waitcnt vmcnt_sat(8)
  ds_write_b128 v3, v[152:155] offset:18432
  v_wmma_f32_16x16x16_f16 v[20:27], v[188:195], v[228:235], v[20:27]
  s_waitcnt vmcnt_sat(7)
  ds_write_b128 v3, v[156:159] offset:24576
  v_wmma_f32_16x16x16_f16 v[52:59], v[196:203], v[228:235], v[52:59]
  s_waitcnt vmcnt_sat(6)
  ds_write_b128 v3, v[160:163] offset:30720
  v_wmma_f32_16x16x16_f16 v[84:91], v[204:211], v[228:235], v[84:91]
  s_waitcnt vmcnt_sat(5)
  ds_write_b128 v3, v[164:167] offset:36864
  v_wmma_f32_16x16x16_f16 v[116:123], v[212:219], v[228:235], v[116:123]
  s_waitcnt vmcnt_sat(4)
  ds_write_b128 v3, v[168:171] offset:43008
  v_wmma_f32_16x16x16_f16 v[28:35], v[188:195], v[236:243], v[28:35]
  s_waitcnt vmcnt_sat(3)
  ds_write_b128 v4, v[172:175] offset:0
  v_wmma_f32_16x16x16_f16 v[60:67], v[196:203], v[236:243], v[60:67]
  s_waitcnt vmcnt_sat(2)
  ds_write_b128 v4, v[176:179] offset:6144
  v_wmma_f32_16x16x16_f16 v[92:99], v[204:211], v[236:243], v[92:99]
  s_waitcnt vmcnt_sat(1)
  ds_write_b128 v4, v[180:183] offset:12288
  v_wmma_f32_16x16x16_f16 v[124:131], v[212:219], v[236:243], v[124:131]
  s_waitcnt vmcnt_sat(0)
  ds_write_b128 v4, v[184:187] offset:18432
  v_wmma_f32_16x16x16_f16 v[36:43], v[188:195], v[244:251], v[36:43]
  v_wmma_f32_16x16x16_f16 v[68:75], v[196:203], v[244:251], v[68:75]
  v_wmma_f32_16x16x16_f16 v[100:107], v[204:211], v[244:251], v[100:107]
  v_wmma_f32_16x16x16_f16 v[132:139], v[212:219], v[244:251], v[132:139]
  s_waitcnt lgkmcnt(0)
  s_barrier
  ds_read_b128 v[188:191], v5 offset:0
  ds_read_b128 v[192:195], v5 offset:6144
  ds_read_b128 v[220:223], v6 offset:0
  ds_read_b128 v[224:227], v6 offset:6144
  ds_read_b128 v[196:199], v5 offset:256
  ds_read_b128 v[200:203], v5 offset:6400
  s_sub_u32 s0, s0, 0x1
  s_cmp_eq_u32 s0, 0x0
  s_cbranch_scc0 loop
  s_waitcnt lgkmcnt_sat(2)
  v_wmma_f32_16x16x16_f16 v[12:19], v[188:195], v[220:227], v[12:19]
  ds_read_b128 v[204:207], v5 offset:512
  ds_read_b128 v[208:211], v5 offset:6656
  s_waitcnt lgkmcnt_sat(2)
  v_wmma_f32_16x16x16_f16 v[44:51], v[196:203], v[220:227], v[44:51]
  ds_read_b128 v[212:215], v5 offset:768
  ds_read_b128 v[216:219], v5 offset:6912
  s_waitcnt lgkmcnt_sat(2)
  v_wmma_f32_16x16x16_f16 v[76:83], v[204:211], v[220:227], v[76:83]
  ds_read_b128 v[228:231], v6 offset:256
  ds_read_b128 v[232:235], v6 offset:6400
  s_waitcnt lgkmcnt_sat(2)
  v_wmma_f32_16x16x16_f16 v[108:115], v[212:219], v[220:227], v[108:115]
  ds_read_b128 v[220:223], v6 offset:12288
  ds_read_b128 v[224:227], v6 offset:18432
  s_waitcnt lgkmcnt_sat(2)
  v_wmma_f32_16x16x16_f16 v[20:27], v[188:195], v[228:235], v[20:27]
  v_wmma_f32_16x16x16_f16 v[52:59], v[196:203], v[228:235], v[52:59]
  v_wmma_f32_16x16x16_f16 v[84:91], v[204:211], v[228:235], v[84:91]
  ds_read_b128 v[236:239], v6 offset:512
  ds_read_b128 v[240:243], v6 offset:6656
  v_wmma_f32_16x16x16_f16 v[116:123], v[212:219], v[228:235], v[116:123]
  ds_read_b128 v[228:231], v6 offset:12544
  ds_read_b128 v[232:235], v6 offset:18688
  s_waitcnt lgkmcnt_sat(2)
  v_wmma_f32_16x16x16_f16 v[28:35], v[188:195], v[236:243], v[28:35]
  v_wmma_f32_16x16x16_f16 v[60:67], v[196:203], v[236:243], v[60:67]
  v_wmma_f32_16x16x16_f16 v[92:99], v[204:211], v[236:243], v[92:99]
  ds_read_b128 v[244:247], v6 offset:768
  ds_read_b128 v[248:251], v6 offset:6912
  v_wmma_f32_16x16x16_f16 v[124:131], v[212:219], v[236:243], v[124:131]
  ds_read_b128 v[236:239], v6 offset:12800
  ds_read_b128 v[240:243], v6 offset:18944
  s_waitcnt lgkmcnt_sat(2)
  v_wmma_f32_16x16x16_f16 v[36:43], v[188:195], v[244:251], v[36:43]
  ds_read_b128 v[188:191], v5 offset:12288
  ds_read_b128 v[192:195], v5 offset:18432
  v_wmma_f32_16x16x16_f16 v[68:75], v[196:203], v[244:251], v[68:75]
  ds_read_b128 v[196:199], v5 offset:12544
  ds_read_b128 v[200:203], v5 offset:18688
  v_wmma_f32_16x16x16_f16 v[100:107], v[204:211], v[244:251], v[100:107]
  ds_read_b128 v[204:207], v5 offset:12800
  ds_read_b128 v[208:211], v5 offset:18944
  v_wmma_f32_16x16x16_f16 v[132:139], v[212:219], v[244:251], v[132:139]
  ds_read_b128 v[244:247], v6 offset:13056
  ds_read_b128 v[248:251], v6 offset:19200
  ds_read_b128 v[212:215], v5 offset:13056
  ds_read_b128 v[216:219], v5 offset:19200
  s_waitcnt lgkmcnt_sat(8)
  v_wmma_f32_16x16x16_f16 v[12:19], v[188:195], v[220:227], v[12:19]
  s_waitcnt lgkmcnt_sat(6)
  v_wmma_f32_16x16x16_f16 v[44:51], v[196:203], v[220:227], v[44:51]
  s_waitcnt lgkmcnt_sat(4)
  v_wmma_f32_16x16x16_f16 v[76:83], v[204:211], v[220:227], v[76:83]
  s_waitcnt lgkmcnt_sat(0)
  v_wmma_f32_16x16x16_f16 v[108:115], v[212:219], v[220:227], v[108:115]
  ds_read_b128 v[220:223], v6 offset:24576
  ds_read_b128 v[224:227], v6 offset:30720
  v_wmma_f32_16x16x16_f16 v[20:27], v[188:195], v[228:235], v[20:27]
  v_wmma_f32_16x16x16_f16 v[52:59], v[196:203], v[228:235], v[52:59]
  v_wmma_f32_16x16x16_f16 v[84:91], v[204:211], v[228:235], v[84:91]
  v_wmma_f32_16x16x16_f16 v[116:123], v[212:219], v[228:235], v[116:123]
  ds_read_b128 v[228:231], v6 offset:24832
  ds_read_b128 v[232:235], v6 offset:30976
  v_wmma_f32_16x16x16_f16 v[28:35], v[188:195], v[236:243], v[28:35]
  v_wmma_f32_16x16x16_f16 v[60:67], v[196:203], v[236:243], v[60:67]
  v_wmma_f32_16x16x16_f16 v[92:99], v[204:211], v[236:243], v[92:99]
  v_wmma_f32_16x16x16_f16 v[124:131], v[212:219], v[236:243], v[124:131]
  ds_read_b128 v[236:239], v6 offset:25088
  ds_read_b128 v[240:243], v6 offset:31232
  v_wmma_f32_16x16x16_f16 v[36:43], v[188:195], v[244:251], v[36:43]
  ds_read_b128 v[188:191], v5 offset:24576
  ds_read_b128 v[192:195], v5 offset:30720
  v_wmma_f32_16x16x16_f16 v[68:75], v[196:203], v[244:251], v[68:75]
  ds_read_b128 v[196:199], v5 offset:24832
  ds_read_b128 v[200:203], v5 offset:30976
  v_wmma_f32_16x16x16_f16 v[100:107], v[204:211], v[244:251], v[100:107]
  ds_read_b128 v[204:207], v5 offset:25088
  ds_read_b128 v[208:211], v5 offset:31232
  v_wmma_f32_16x16x16_f16 v[132:139], v[212:219], v[244:251], v[132:139]
  ds_read_b128 v[244:247], v6 offset:25344
  ds_read_b128 v[248:251], v6 offset:31488
  ds_read_b128 v[212:215], v5 offset:25344
  ds_read_b128 v[216:219], v5 offset:31488
  s_waitcnt lgkmcnt_sat(8)
  v_wmma_f32_16x16x16_f16 v[12:19], v[188:195], v[220:227], v[12:19]
  s_waitcnt lgkmcnt_sat(6)
  v_wmma_f32_16x16x16_f16 v[44:51], v[196:203], v[220:227], v[44:51]
  s_waitcnt lgkmcnt_sat(4)
  v_wmma_f32_16x16x16_f16 v[76:83], v[204:211], v[220:227], v[76:83]
  s_waitcnt lgkmcnt_sat(0)
  v_wmma_f32_16x16x16_f16 v[108:115], v[212:219], v[220:227], v[108:115]
  ds_read_b128 v[220:223], v6 offset:36864
  ds_read_b128 v[224:227], v6 offset:43008
  v_wmma_f32_16x16x16_f16 v[20:27], v[188:195], v[228:235], v[20:27]
  v_wmma_f32_16x16x16_f16 v[52:59], v[196:203], v[228:235], v[52:59]
  v_wmma_f32_16x16x16_f16 v[84:91], v[204:211], v[228:235], v[84:91]
  v_wmma_f32_16x16x16_f16 v[116:123], v[212:219], v[228:235], v[116:123]
  ds_read_b128 v[228:231], v6 offset:37120
  ds_read_b128 v[232:235], v6 offset:43264
  v_wmma_f32_16x16x16_f16 v[28:35], v[188:195], v[236:243], v[28:35]
  v_wmma_f32_16x16x16_f16 v[60:67], v[196:203], v[236:243], v[60:67]
  v_wmma_f32_16x16x16_f16 v[92:99], v[204:211], v[236:243], v[92:99]
  v_wmma_f32_16x16x16_f16 v[124:131], v[212:219], v[236:243], v[124:131]
  ds_read_b128 v[236:239], v6 offset:37376
  ds_read_b128 v[240:243], v6 offset:43520
  v_wmma_f32_16x16x16_f16 v[36:43], v[188:195], v[244:251], v[36:43]
  ds_read_b128 v[188:191], v5 offset:36864
  ds_read_b128 v[192:195], v5 offset:43008
  v_wmma_f32_16x16x16_f16 v[68:75], v[196:203], v[244:251], v[68:75]
  ds_read_b128 v[196:199], v5 offset:37120
  ds_read_b128 v[200:203], v5 offset:43264
  v_wmma_f32_16x16x16_f16 v[100:107], v[204:211], v[244:251], v[100:107]
  ds_read_b128 v[204:207], v5 offset:37376
  ds_read_b128 v[208:211], v5 offset:43520
  v_wmma_f32_16x16x16_f16 v[132:139], v[212:219], v[244:251], v[132:139]
  ds_read_b128 v[244:247], v6 offset:37632
  ds_read_b128 v[248:251], v6 offset:43776
  ds_read_b128 v[212:215], v5 offset:37632
  ds_read_b128 v[216:219], v5 offset:43776
  s_waitcnt lgkmcnt_sat(8)
  v_wmma_f32_16x16x16_f16 v[12:19], v[188:195], v[220:227], v[12:19]
  buffer_store_dword v12, v7, s[16:19], s20 offen offset:0 glc slc dlc
  buffer_store_dword v13, v7, s[16:19], s21 offen offset:0 glc slc dlc
  buffer_store_dword v14, v7, s[16:19], s22 offen offset:0 glc slc dlc
  buffer_store_dword v15, v7, s[16:19], s23 offen offset:0 glc slc dlc
  buffer_store_dword v16, v7, s[16:19], s24 offen offset:0 glc slc dlc
  buffer_store_dword v17, v7, s[16:19], s25 offen offset:0 glc slc dlc
  buffer_store_dword v18, v7, s[16:19], s26 offen offset:0 glc slc dlc
  buffer_store_dword v19, v7, s[16:19], s27 offen offset:0 glc slc dlc
  s_waitcnt lgkmcnt_sat(6)
  v_wmma_f32_16x16x16_f16 v[44:51], v[196:203], v[220:227], v[44:51]
  buffer_store_dword v44, v8, s[16:19], s20 offen offset:0 glc slc dlc
  buffer_store_dword v45, v8, s[16:19], s21 offen offset:0 glc slc dlc
  buffer_store_dword v46, v8, s[16:19], s22 offen offset:0 glc slc dlc
  buffer_store_dword v47, v8, s[16:19], s23 offen offset:0 glc slc dlc
  buffer_store_dword v48, v8, s[16:19], s24 offen offset:0 glc slc dlc
  buffer_store_dword v49, v8, s[16:19], s25 offen offset:0 glc slc dlc
  buffer_store_dword v50, v8, s[16:19], s26 offen offset:0 glc slc dlc
  buffer_store_dword v51, v8, s[16:19], s27 offen offset:0 glc slc dlc
  s_waitcnt lgkmcnt_sat(4)
  v_wmma_f32_16x16x16_f16 v[76:83], v[204:211], v[220:227], v[76:83]
  buffer_store_dword v76, v9, s[16:19], s20 offen offset:0 glc slc dlc
  buffer_store_dword v77, v9, s[16:19], s21 offen offset:0 glc slc dlc
  buffer_store_dword v78, v9, s[16:19], s22 offen offset:0 glc slc dlc
  buffer_store_dword v79, v9, s[16:19], s23 offen offset:0 glc slc dlc
  buffer_store_dword v80, v9, s[16:19], s24 offen offset:0 glc slc dlc
  buffer_store_dword v81, v9, s[16:19], s25 offen offset:0 glc slc dlc
  buffer_store_dword v82, v9, s[16:19], s26 offen offset:0 glc slc dlc
  buffer_store_dword v83, v9, s[16:19], s27 offen offset:0 glc slc dlc
  s_waitcnt lgkmcnt_sat(0)
  v_wmma_f32_16x16x16_f16 v[108:115], v[212:219], v[220:227], v[108:115]
  buffer_store_dword v108, v10, s[16:19], s20 offen offset:0 glc slc dlc
  buffer_store_dword v109, v10, s[16:19], s21 offen offset:0 glc slc dlc
  buffer_store_dword v110, v10, s[16:19], s22 offen offset:0 glc slc dlc
  buffer_store_dword v111, v10, s[16:19], s23 offen offset:0 glc slc dlc
  buffer_store_dword v112, v10, s[16:19], s24 offen offset:0 glc slc dlc
  buffer_store_dword v113, v10, s[16:19], s25 offen offset:0 glc slc dlc
  buffer_store_dword v114, v10, s[16:19], s26 offen offset:0 glc slc dlc
  buffer_store_dword v115, v10, s[16:19], s27 offen offset:0 glc slc dlc
  v_wmma_f32_16x16x16_f16 v[20:27], v[188:195], v[228:235], v[20:27]
  buffer_store_dword v20, v7, s[16:19], s20 offen offset:64 glc slc dlc
  buffer_store_dword v21, v7, s[16:19], s21 offen offset:64 glc slc dlc
  buffer_store_dword v22, v7, s[16:19], s22 offen offset:64 glc slc dlc
  buffer_store_dword v23, v7, s[16:19], s23 offen offset:64 glc slc dlc
  buffer_store_dword v24, v7, s[16:19], s24 offen offset:64 glc slc dlc
  buffer_store_dword v25, v7, s[16:19], s25 offen offset:64 glc slc dlc
  buffer_store_dword v26, v7, s[16:19], s26 offen offset:64 glc slc dlc
  buffer_store_dword v27, v7, s[16:19], s27 offen offset:64 glc slc dlc
  v_wmma_f32_16x16x16_f16 v[52:59], v[196:203], v[228:235], v[52:59]
  buffer_store_dword v52, v8, s[16:19], s20 offen offset:64 glc slc dlc
  buffer_store_dword v53, v8, s[16:19], s21 offen offset:64 glc slc dlc
  buffer_store_dword v54, v8, s[16:19], s22 offen offset:64 glc slc dlc
  buffer_store_dword v55, v8, s[16:19], s23 offen offset:64 glc slc dlc
  buffer_store_dword v56, v8, s[16:19], s24 offen offset:64 glc slc dlc
  buffer_store_dword v57, v8, s[16:19], s25 offen offset:64 glc slc dlc
  buffer_store_dword v58, v8, s[16:19], s26 offen offset:64 glc slc dlc
  buffer_store_dword v59, v8, s[16:19], s27 offen offset:64 glc slc dlc
  v_wmma_f32_16x16x16_f16 v[84:91], v[204:211], v[228:235], v[84:91]
  buffer_store_dword v84, v9, s[16:19], s20 offen offset:64 glc slc dlc
  buffer_store_dword v85, v9, s[16:19], s21 offen offset:64 glc slc dlc
  buffer_store_dword v86, v9, s[16:19], s22 offen offset:64 glc slc dlc
  buffer_store_dword v87, v9, s[16:19], s23 offen offset:64 glc slc dlc
  buffer_store_dword v88, v9, s[16:19], s24 offen offset:64 glc slc dlc
  buffer_store_dword v89, v9, s[16:19], s25 offen offset:64 glc slc dlc
  buffer_store_dword v90, v9, s[16:19], s26 offen offset:64 glc slc dlc
  buffer_store_dword v91, v9, s[16:19], s27 offen offset:64 glc slc dlc
  v_wmma_f32_16x16x16_f16 v[116:123], v[212:219], v[228:235], v[116:123]
  buffer_store_dword v116, v10, s[16:19], s20 offen offset:64 glc slc dlc
  buffer_store_dword v117, v10, s[16:19], s21 offen offset:64 glc slc dlc
  buffer_store_dword v118, v10, s[16:19], s22 offen offset:64 glc slc dlc
  buffer_store_dword v119, v10, s[16:19], s23 offen offset:64 glc slc dlc
  buffer_store_dword v120, v10, s[16:19], s24 offen offset:64 glc slc dlc
  buffer_store_dword v121, v10, s[16:19], s25 offen offset:64 glc slc dlc
  buffer_store_dword v122, v10, s[16:19], s26 offen offset:64 glc slc dlc
  buffer_store_dword v123, v10, s[16:19], s27 offen offset:64 glc slc dlc
  v_wmma_f32_16x16x16_f16 v[28:35], v[188:195], v[236:243], v[28:35]
  buffer_store_dword v28, v7, s[16:19], s20 offen offset:128 glc slc dlc
  buffer_store_dword v29, v7, s[16:19], s21 offen offset:128 glc slc dlc
  buffer_store_dword v30, v7, s[16:19], s22 offen offset:128 glc slc dlc
  buffer_store_dword v31, v7, s[16:19], s23 offen offset:128 glc slc dlc
  buffer_store_dword v32, v7, s[16:19], s24 offen offset:128 glc slc dlc
  buffer_store_dword v33, v7, s[16:19], s25 offen offset:128 glc slc dlc
  buffer_store_dword v34, v7, s[16:19], s26 offen offset:128 glc slc dlc
  buffer_store_dword v35, v7, s[16:19], s27 offen offset:128 glc slc dlc
  v_wmma_f32_16x16x16_f16 v[60:67], v[196:203], v[236:243], v[60:67]
  buffer_store_dword v60, v8, s[16:19], s20 offen offset:128 glc slc dlc
  buffer_store_dword v61, v8, s[16:19], s21 offen offset:128 glc slc dlc
  buffer_store_dword v62, v8, s[16:19], s22 offen offset:128 glc slc dlc
  buffer_store_dword v63, v8, s[16:19], s23 offen offset:128 glc slc dlc
  buffer_store_dword v64, v8, s[16:19], s24 offen offset:128 glc slc dlc
  buffer_store_dword v65, v8, s[16:19], s25 offen offset:128 glc slc dlc
  buffer_store_dword v66, v8, s[16:19], s26 offen offset:128 glc slc dlc
  buffer_store_dword v67, v8, s[16:19], s27 offen offset:128 glc slc dlc
  v_wmma_f32_16x16x16_f16 v[92:99], v[204:211], v[236:243], v[92:99]
  buffer_store_dword v92, v9, s[16:19], s20 offen offset:128 glc slc dlc
  buffer_store_dword v93, v9, s[16:19], s21 offen offset:128 glc slc dlc
  buffer_store_dword v94, v9, s[16:19], s22 offen offset:128 glc slc dlc
  buffer_store_dword v95, v9, s[16:19], s23 offen offset:128 glc slc dlc
  buffer_store_dword v96, v9, s[16:19], s24 offen offset:128 glc slc dlc
  buffer_store_dword v97, v9, s[16:19], s25 offen offset:128 glc slc dlc
  buffer_store_dword v98, v9, s[16:19], s26 offen offset:128 glc slc dlc
  buffer_store_dword v99, v9, s[16:19], s27 offen offset:128 glc slc dlc
  v_wmma_f32_16x16x16_f16 v[124:131], v[212:219], v[236:243], v[124:131]
  buffer_store_dword v124, v10, s[16:19], s20 offen offset:128 glc slc dlc
  buffer_store_dword v125, v10, s[16:19], s21 offen offset:128 glc slc dlc
  buffer_store_dword v126, v10, s[16:19], s22 offen offset:128 glc slc dlc
  buffer_store_dword v127, v10, s[16:19], s23 offen offset:128 glc slc dlc
  buffer_store_dword v128, v10, s[16:19], s24 offen offset:128 glc slc dlc
  buffer_store_dword v129, v10, s[16:19], s25 offen offset:128 glc slc dlc
  buffer_store_dword v130, v10, s[16:19], s26 offen offset:128 glc slc dlc
  buffer_store_dword v131, v10, s[16:19], s27 offen offset:128 glc slc dlc
  v_wmma_f32_16x16x16_f16 v[36:43], v[188:195], v[244:251], v[36:43]
  buffer_store_dword v36, v7, s[16:19], s20 offen offset:192 glc slc dlc
  buffer_store_dword v37, v7, s[16:19], s21 offen offset:192 glc slc dlc
  buffer_store_dword v38, v7, s[16:19], s22 offen offset:192 glc slc dlc
  buffer_store_dword v39, v7, s[16:19], s23 offen offset:192 glc slc dlc
  buffer_store_dword v40, v7, s[16:19], s24 offen offset:192 glc slc dlc
  buffer_store_dword v41, v7, s[16:19], s25 offen offset:192 glc slc dlc
  buffer_store_dword v42, v7, s[16:19], s26 offen offset:192 glc slc dlc
  buffer_store_dword v43, v7, s[16:19], s27 offen offset:192 glc slc dlc
  v_wmma_f32_16x16x16_f16 v[68:75], v[196:203], v[244:251], v[68:75]
  buffer_store_dword v68, v8, s[16:19], s20 offen offset:192 glc slc dlc
  buffer_store_dword v69, v8, s[16:19], s21 offen offset:192 glc slc dlc
  buffer_store_dword v70, v8, s[16:19], s22 offen offset:192 glc slc dlc
  buffer_store_dword v71, v8, s[16:19], s23 offen offset:192 glc slc dlc
  buffer_store_dword v72, v8, s[16:19], s24 offen offset:192 glc slc dlc
  buffer_store_dword v73, v8, s[16:19], s25 offen offset:192 glc slc dlc
  buffer_store_dword v74, v8, s[16:19], s26 offen offset:192 glc slc dlc
  buffer_store_dword v75, v8, s[16:19], s27 offen offset:192 glc slc dlc
  v_wmma_f32_16x16x16_f16 v[100:107], v[204:211], v[244:251], v[100:107]
  buffer_store_dword v100, v9, s[16:19], s20 offen offset:192 glc slc dlc
  buffer_store_dword v101, v9, s[16:19], s21 offen offset:192 glc slc dlc
  buffer_store_dword v102, v9, s[16:19], s22 offen offset:192 glc slc dlc
  buffer_store_dword v103, v9, s[16:19], s23 offen offset:192 glc slc dlc
  buffer_store_dword v104, v9, s[16:19], s24 offen offset:192 glc slc dlc
  buffer_store_dword v105, v9, s[16:19], s25 offen offset:192 glc slc dlc
  buffer_store_dword v106, v9, s[16:19], s26 offen offset:192 glc slc dlc
  buffer_store_dword v107, v9, s[16:19], s27 offen offset:192 glc slc dlc
  v_wmma_f32_16x16x16_f16 v[132:139], v[212:219], v[244:251], v[132:139]
  buffer_store_dword v132, v10, s[16:19], s20 offen offset:192 glc slc dlc
  buffer_store_dword v133, v10, s[16:19], s21 offen offset:192 glc slc dlc
  buffer_store_dword v134, v10, s[16:19], s22 offen offset:192 glc slc dlc
  buffer_store_dword v135, v10, s[16:19], s23 offen offset:192 glc slc dlc
  buffer_store_dword v136, v10, s[16:19], s24 offen offset:192 glc slc dlc
  buffer_store_dword v137, v10, s[16:19], s25 offen offset:192 glc slc dlc
  buffer_store_dword v138, v10, s[16:19], s26 offen offset:192 glc slc dlc
  buffer_store_dword v139, v10, s[16:19], s27 offen offset:192 glc slc dlc
  s_endpgm
.rodata
.p2align 6
.amdhsa_kernel gemm_tile_wmma_gfx11
  .amdhsa_next_free_sgpr 29
  .amdhsa_next_free_vgpr 252
  .amdhsa_group_segment_fixed_size 49152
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
- .name: 'gemm_tile_wmma_gfx11'
  .symbol: gemm_tile_wmma_gfx11.kd
  .kernarg_segment_size: 48
  .group_segment_fixed_size: 49152
  .private_segment_fixed_size: 0
  .kernarg_segment_align: 4
  .wavefront_size: 64
  .sgpr_count: 29
  .vgpr_count: 252
  .agpr_count: 0
  .max_flat_workgroup_size: 256
  .args:
  - .name: 'a'
    .size: 16
    .value_kind: by_value
    .offset: 0
  - .name: 'bt'
    .size: 16
    .value_kind: by_value
    .offset: 16
  - .name: 'c'
    .size: 16
    .value_kind: by_value
    .offset: 32
.end_amdgpu_metadata


// Copyright Advanced Micro Devices, Inc.
// SPDX-License-Identifier: MIT
// THIS FILE IS GENERATED. DO NOT MODIFY MANUALLY!

.text
.globl gemm_tile_prefetch
.p2align 8
.type gemm_tile_prefetch,@function
  gemm_tile_prefetch:
  s_load_dwordx4 s[4:7], s[0:1], 0x0
  s_load_dwordx4 s[8:11], s[0:1], 0x10
  s_load_dwordx4 s[12:15], s[0:1], 0x20
  s_mul_i32 s16, s3, 0x20000
  s_mov_b32 s17, 0x0
  s_mul_i32 s18, s3, 0x80000
  v_lshlrev_b32 v1, 0x2, v0
  v_mul_u32_u24 v2, 0x80, v0
  s_mul_i32 s2, s2, 0x1000
  v_mul_u32_u24 v3, 0x10, v0
  v_add_u32 v3, s2, v3
  v_mov_b32 v4, 0.0
  v_mov_b32 v5, 0.0
  v_mov_b32 v6, 0.0
  v_mov_b32 v7, 0.0
  v_mov_b32 v8, 0.0
  v_mov_b32 v9, 0.0
  v_mov_b32 v10, 0.0
  v_mov_b32 v11, 0.0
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
  s_waitcnt lgkmcnt(0)
  buffer_load_dword v132, v1, s[4:7], s16 offen offset:0
  s_add_u32 s16, s16, 0x1000
  buffer_load_dword v133, v1, s[4:7], s16 offen offset:0
  s_add_u32 s16, s16, 0x1000
  buffer_load_dword v134, v1, s[4:7], s16 offen offset:0
  s_add_u32 s16, s16, 0x1000
  buffer_load_dword v135, v1, s[4:7], s16 offen offset:0
  s_add_u32 s16, s16, 0x1000
  buffer_load_dword v136, v1, s[4:7], s16 offen offset:0
  s_add_u32 s16, s16, 0x1000
  buffer_load_dword v137, v1, s[4:7], s16 offen offset:0
  s_add_u32 s16, s16, 0x1000
  buffer_load_dword v138, v1, s[4:7], s16 offen offset:0
  s_add_u32 s16, s16, 0x1000
  buffer_load_dword v139, v1, s[4:7], s16 offen offset:0
  s_add_u32 s16, s16, 0x1000
  buffer_load_dword v140, v1, s[4:7], s16 offen offset:0
  s_add_u32 s16, s16, 0x1000
  buffer_load_dword v141, v1, s[4:7], s16 offen offset:0
  s_add_u32 s16, s16, 0x1000
  buffer_load_dword v142, v1, s[4:7], s16 offen offset:0
  s_add_u32 s16, s16, 0x1000
  buffer_load_dword v143, v1, s[4:7], s16 offen offset:0
  s_add_u32 s16, s16, 0x1000
  buffer_load_dword v144, v1, s[4:7], s16 offen offset:0
  s_add_u32 s16, s16, 0x1000
  buffer_load_dword v145, v1, s[4:7], s16 offen offset:0
  s_add_u32 s16, s16, 0x1000
  buffer_load_dword v146, v1, s[4:7], s16 offen offset:0
  s_add_u32 s16, s16, 0x1000
  buffer_load_dword v147, v1, s[4:7], s16 offen offset:0
  s_add_u32 s16, s16, 0x1000
  buffer_load_dword v148, v1, s[4:7], s16 offen offset:0
  s_add_u32 s16, s16, 0x1000
  buffer_load_dword v149, v1, s[4:7], s16 offen offset:0
  s_add_u32 s16, s16, 0x1000
  buffer_load_dword v150, v1, s[4:7], s16 offen offset:0
  s_add_u32 s16, s16, 0x1000
  buffer_load_dword v151, v1, s[4:7], s16 offen offset:0
  s_add_u32 s16, s16, 0x1000
  buffer_load_dword v152, v1, s[4:7], s16 offen offset:0
  s_add_u32 s16, s16, 0x1000
  buffer_load_dword v153, v1, s[4:7], s16 offen offset:0
  s_add_u32 s16, s16, 0x1000
  buffer_load_dword v154, v1, s[4:7], s16 offen offset:0
  s_add_u32 s16, s16, 0x1000
  buffer_load_dword v155, v1, s[4:7], s16 offen offset:0
  s_add_u32 s16, s16, 0x1000
  buffer_load_dword v156, v1, s[4:7], s16 offen offset:0
  s_add_u32 s16, s16, 0x1000
  buffer_load_dword v157, v1, s[4:7], s16 offen offset:0
  s_add_u32 s16, s16, 0x1000
  buffer_load_dword v158, v1, s[4:7], s16 offen offset:0
  s_add_u32 s16, s16, 0x1000
  buffer_load_dword v159, v1, s[4:7], s16 offen offset:0
  s_add_u32 s16, s16, 0x1000
  buffer_load_dword v160, v1, s[4:7], s16 offen offset:0
  s_add_u32 s16, s16, 0x1000
  buffer_load_dword v161, v1, s[4:7], s16 offen offset:0
  s_add_u32 s16, s16, 0x1000
  buffer_load_dword v162, v1, s[4:7], s16 offen offset:0
  s_add_u32 s16, s16, 0x1000
  buffer_load_dword v163, v1, s[4:7], s16 offen offset:0
  s_add_u32 s16, s16, 0x1000
  s_sub_u32 s16, s16, 0x1fc00
  buffer_load_dwordx4 v[196:199], v3, s[8:11], s17 offen offset:0// vm: 1
  s_add_u32 s17, s17, 0x4000
  s_min_u32 s17, s17, 0xffc000
  buffer_load_dwordx4 v[200:203], v3, s[8:11], s17 offen offset:0// vm: 2
  s_add_u32 s17, s17, 0x4000
  s_min_u32 s17, s17, 0xffc000
  buffer_load_dwordx4 v[204:207], v3, s[8:11], s17 offen offset:0// vm: 3
  s_add_u32 s17, s17, 0x4000
  s_min_u32 s17, s17, 0xffc000
  buffer_load_dwordx4 v[208:211], v3, s[8:11], s17 offen offset:0// vm: 4
  s_add_u32 s17, s17, 0x4000
  s_min_u32 s17, s17, 0xffc000
  s_mov_b32 s0, 0x4
  chunk_loop:
  s_waitcnt vmcnt_sat(4)
  ds_write_b128 v2, v[132:135] offset:0
  ds_write_b128 v2, v[136:139] offset:16
  ds_write_b128 v2, v[140:143] offset:32
  ds_write_b128 v2, v[144:147] offset:48
  ds_write_b128 v2, v[148:151] offset:64
  ds_write_b128 v2, v[152:155] offset:80
  ds_write_b128 v2, v[156:159] offset:96
  ds_write_b128 v2, v[160:163] offset:112
  s_waitcnt lgkmcnt(0)
  s_cmp_eq_u32 s0, 0x1
  s_cbranch_scc1 last_chunk
  buffer_load_dword v132, v1, s[4:7], s16 offen offset:0
  s_add_u32 s16, s16, 0x1000
  buffer_load_dword v133, v1, s[4:7], s16 offen offset:0
  s_add_u32 s16, s16, 0x1000
  buffer_load_dword v134, v1, s[4:7], s16 offen offset:0
  s_add_u32 s16, s16, 0x1000
  buffer_load_dword v135, v1, s[4:7], s16 offen offset:0
  s_add_u32 s16, s16, 0x1000
  buffer_load_dword v136, v1, s[4:7], s16 offen offset:0
  s_add_u32 s16, s16, 0x1000
  buffer_load_dword v137, v1, s[4:7], s16 offen offset:0
  s_add_u32 s16, s16, 0x1000
  buffer_load_dword v138, v1, s[4:7], s16 offen offset:0
  s_add_u32 s16, s16, 0x1000
  buffer_load_dword v139, v1, s[4:7], s16 offen offset:0
  s_add_u32 s16, s16, 0x1000
  buffer_load_dword v140, v1, s[4:7], s16 offen offset:0
  s_add_u32 s16, s16, 0x1000
  buffer_load_dword v141, v1, s[4:7], s16 offen offset:0
  s_add_u32 s16, s16, 0x1000
  buffer_load_dword v142, v1, s[4:7], s16 offen offset:0
  s_add_u32 s16, s16, 0x1000
  buffer_load_dword v143, v1, s[4:7], s16 offen offset:0
  s_add_u32 s16, s16, 0x1000
  buffer_load_dword v144, v1, s[4:7], s16 offen offset:0
  s_add_u32 s16, s16, 0x1000
  buffer_load_dword v145, v1, s[4:7], s16 offen offset:0
  s_add_u32 s16, s16, 0x1000
  buffer_load_dword v146, v1, s[4:7], s16 offen offset:0
  s_add_u32 s16, s16, 0x1000
  buffer_load_dword v147, v1, s[4:7], s16 offen offset:0
  s_add_u32 s16, s16, 0x1000
  buffer_load_dword v148, v1, s[4:7], s16 offen offset:0
  s_add_u32 s16, s16, 0x1000
  buffer_load_dword v149, v1, s[4:7], s16 offen offset:0
  s_add_u32 s16, s16, 0x1000
  buffer_load_dword v150, v1, s[4:7], s16 offen offset:0
  s_add_u32 s16, s16, 0x1000
  buffer_load_dword v151, v1, s[4:7], s16 offen offset:0
  s_add_u32 s16, s16, 0x1000
  buffer_load_dword v152, v1, s[4:7], s16 offen offset:0
  s_add_u32 s16, s16, 0x1000
  buffer_load_dword v153, v1, s[4:7], s16 offen offset:0
  s_add_u32 s16, s16, 0x1000
  buffer_load_dword v154, v1, s[4:7], s16 offen offset:0
  s_add_u32 s16, s16, 0x1000
  buffer_load_dword v155, v1, s[4:7], s16 offen offset:0
  s_add_u32 s16, s16, 0x1000
  buffer_load_dword v156, v1, s[4:7], s16 offen offset:0
  s_add_u32 s16, s16, 0x1000
  buffer_load_dword v157, v1, s[4:7], s16 offen offset:0
  s_add_u32 s16, s16, 0x1000
  buffer_load_dword v158, v1, s[4:7], s16 offen offset:0
  s_add_u32 s16, s16, 0x1000
  buffer_load_dword v159, v1, s[4:7], s16 offen offset:0
  s_add_u32 s16, s16, 0x1000
  buffer_load_dword v160, v1, s[4:7], s16 offen offset:0
  s_add_u32 s16, s16, 0x1000
  buffer_load_dword v161, v1, s[4:7], s16 offen offset:0
  s_add_u32 s16, s16, 0x1000
  buffer_load_dword v162, v1, s[4:7], s16 offen offset:0
  s_add_u32 s16, s16, 0x1000
  buffer_load_dword v163, v1, s[4:7], s16 offen offset:0
  s_add_u32 s16, s16, 0x1000
  s_sub_u32 s16, s16, 0x1fc00
  last_chunk:
  s_barrier
  v_mov_b32 v0, 0x0
  ds_read_b128 v[164:167], v0 offset:0// lgkm: 1
  ds_read_b128 v[168:171], v0 offset:16// lgkm: 2
  ds_read_b128 v[172:175], v0 offset:32// lgkm: 3
  ds_read_b128 v[176:179], v0 offset:48// lgkm: 4
  ds_read_b128 v[180:183], v0 offset:64// lgkm: 5
  ds_read_b128 v[184:187], v0 offset:80// lgkm: 6
  ds_read_b128 v[188:191], v0 offset:96// lgkm: 7
  ds_read_b128 v[192:195], v0 offset:112// lgkm: 8
  s_mov_b32 s1, 0x100
  k_loop:
  s_waitcnt lgkmcnt_sat(7) & vmcnt_sat(3)// v[164:167] ready, v[196:199] ready
  v_fma_f32 v4, v164, v196, v4
  v_fma_f32 v5, v164, v197, v5
  v_fma_f32 v6, v164, v198, v6
  v_fma_f32 v7, v164, v199, v7
  v_fma_f32 v8, v165, v196, v8
  v_fma_f32 v9, v165, v197, v9
  v_fma_f32 v10, v165, v198, v10
  v_fma_f32 v11, v165, v199, v11
  v_fma_f32 v12, v166, v196, v12
  v_fma_f32 v13, v166, v197, v13
  v_fma_f32 v14, v166, v198, v14
  v_fma_f32 v15, v166, v199, v15
  v_fma_f32 v16, v167, v196, v16
  v_fma_f32 v17, v167, v197, v17
  v_fma_f32 v18, v167, v198, v18
  v_fma_f32 v19, v167, v199, v19
  ds_read_b128 v[164:167], v0 offset:128// lgkm: 8
  s_waitcnt lgkmcnt_sat(7)// v[168:171] ready
  v_fma_f32 v20, v168, v196, v20
  v_fma_f32 v21, v168, v197, v21
  v_fma_f32 v22, v168, v198, v22
  v_fma_f32 v23, v168, v199, v23
  v_fma_f32 v24, v169, v196, v24
  v_fma_f32 v25, v169, v197, v25
  v_fma_f32 v26, v169, v198, v26
  v_fma_f32 v27, v169, v199, v27
  v_fma_f32 v28, v170, v196, v28
  v_fma_f32 v29, v170, v197, v29
  v_fma_f32 v30, v170, v198, v30
  v_fma_f32 v31, v170, v199, v31
  v_fma_f32 v32, v171, v196, v32
  v_fma_f32 v33, v171, v197, v33
  v_fma_f32 v34, v171, v198, v34
  v_fma_f32 v35, v171, v199, v35
  ds_read_b128 v[168:171], v0 offset:144// lgkm: 8
  s_waitcnt lgkmcnt_sat(7)// v[172:175] ready
  v_fma_f32 v36, v172, v196, v36
  v_fma_f32 v37, v172, v197, v37
  v_fma_f32 v38, v172, v198, v38
  v_fma_f32 v39, v172, v199, v39
  v_fma_f32 v40, v173, v196, v40
  v_fma_f32 v41, v173, v197, v41
  v_fma_f32 v42, v173, v198, v42
  v_fma_f32 v43, v173, v199, v43
  v_fma_f32 v44, v174, v196, v44
  v_fma_f32 v45, v174, v197, v45
  v_fma_f32 v46, v174, v198, v46
  v_fma_f32 v47, v174, v199, v47
  v_fma_f32 v48, v175, v196, v48
  v_fma_f32 v49, v175, v197, v49
  v_fma_f32 v50, v175, v198, v50
  v_fma_f32 v51, v175, v199, v51
  ds_read_b128 v[172:175], v0 offset:160// lgkm: 8
  s_waitcnt lgkmcnt_sat(7)// v[176:179] ready
  v_fma_f32 v52, v176, v196, v52
  v_fma_f32 v53, v176, v197, v53
  v_fma_f32 v54, v176, v198, v54
  v_fma_f32 v55, v176, v199, v55
  v_fma_f32 v56, v177, v196, v56
  v_fma_f32 v57, v177, v197, v57
  v_fma_f32 v58, v177, v198, v58
  v_fma_f32 v59, v177, v199, v59
  v_fma_f32 v60, v178, v196, v60
  v_fma_f32 v61, v178, v197, v61
  v_fma_f32 v62, v178, v198, v62
  v_fma_f32 v63, v178, v199, v63
  v_fma_f32 v64, v179, v196, v64
  v_fma_f32 v65, v179, v197, v65
  v_fma_f32 v66, v179, v198, v66
  v_fma_f32 v67, v179, v199, v67
  ds_read_b128 v[176:179], v0 offset:176// lgkm: 8
  s_waitcnt lgkmcnt_sat(7)// v[180:183] ready
  v_fma_f32 v68, v180, v196, v68
  v_fma_f32 v69, v180, v197, v69
  v_fma_f32 v70, v180, v198, v70
  v_fma_f32 v71, v180, v199, v71
  v_fma_f32 v72, v181, v196, v72
  v_fma_f32 v73, v181, v197, v73
  v_fma_f32 v74, v181, v198, v74
  v_fma_f32 v75, v181, v199, v75
  v_fma_f32 v76, v182, v196, v76
  v_fma_f32 v77, v182, v197, v77
  v_fma_f32 v78, v182, v198, v78
  v_fma_f32 v79, v182, v199, v79
  v_fma_f32 v80, v183, v196, v80
  v_fma_f32 v81, v183, v197, v81
  v_fma_f32 v82, v183, v198, v82
  v_fma_f32 v83, v183, v199, v83
  ds_read_b128 v[180:183], v0 offset:192// lgkm: 8
  s_waitcnt lgkmcnt_sat(7)// v[184:187] ready
  v_fma_f32 v84, v184, v196, v84
  v_fma_f32 v85, v184, v197, v85
  v_fma_f32 v86, v184, v198, v86
  v_fma_f32 v87, v184, v199, v87
  v_fma_f32 v88, v185, v196, v88
  v_fma_f32 v89, v185, v197, v89
  v_fma_f32 v90, v185, v198, v90
  v_fma_f32 v91, v185, v199, v91
  v_fma_f32 v92, v186, v196, v92
  v_fma_f32 v93, v186, v197, v93
  v_fma_f32 v94, v186, v198, v94
  v_fma_f32 v95, v186, v199, v95
  v_fma_f32 v96, v187, v196, v96
  v_fma_f32 v97, v187, v197, v97
  v_fma_f32 v98, v187, v198, v98
  v_fma_f32 v99, v187, v199, v99
  ds_read_b128 v[184:187], v0 offset:208// lgkm: 8
  s_waitcnt lgkmcnt_sat(7)// v[188:191] ready
  v_fma_f32 v100, v188, v196, v100
  v_fma_f32 v101, v188, v197, v101
  v_fma_f32 v102, v188, v198, v102
  v_fma_f32 v103, v188, v199, v103
  v_fma_f32 v104, v189, v196, v104
  v_fma_f32 v105, v189, v197, v105
  v_fma_f32 v106, v189, v198, v106
  v_fma_f32 v107, v189, v199, v107
  v_fma_f32 v108, v190, v196, v108
  v_fma_f32 v109, v190, v197, v109
  v_fma_f32 v110, v190, v198, v110
  v_fma_f32 v111, v190, v199, v111
  v_fma_f32 v112, v191, v196, v112
  v_fma_f32 v113, v191, v197, v113
  v_fma_f32 v114, v191, v198, v114
  v_fma_f32 v115, v191, v199, v115
  ds_read_b128 v[188:191], v0 offset:224// lgkm: 8
  s_waitcnt lgkmcnt_sat(7)// v[192:195] ready
  v_fma_f32 v116, v192, v196, v116
  v_fma_f32 v117, v192, v197, v117
  v_fma_f32 v118, v192, v198, v118
  v_fma_f32 v119, v192, v199, v119
  v_fma_f32 v120, v193, v196, v120
  v_fma_f32 v121, v193, v197, v121
  v_fma_f32 v122, v193, v198, v122
  v_fma_f32 v123, v193, v199, v123
  v_fma_f32 v124, v194, v196, v124
  v_fma_f32 v125, v194, v197, v125
  v_fma_f32 v126, v194, v198, v126
  v_fma_f32 v127, v194, v199, v127
  v_fma_f32 v128, v195, v196, v128
  v_fma_f32 v129, v195, v197, v129
  v_fma_f32 v130, v195, v198, v130
  v_fma_f32 v131, v195, v199, v131
  ds_read_b128 v[192:195], v0 offset:240// lgkm: 8
  buffer_load_dwordx4 v[196:199], v3, s[8:11], s17 offen offset:0// vm: 4
  s_add_u32 s17, s17, 0x4000
  s_min_u32 s17, s17, 0xffc000
  s_waitcnt lgkmcnt_sat(7) & vmcnt_sat(3)// v[164:167] ready, v[200:203] ready
  v_fma_f32 v4, v164, v200, v4
  v_fma_f32 v5, v164, v201, v5
  v_fma_f32 v6, v164, v202, v6
  v_fma_f32 v7, v164, v203, v7
  v_fma_f32 v8, v165, v200, v8
  v_fma_f32 v9, v165, v201, v9
  v_fma_f32 v10, v165, v202, v10
  v_fma_f32 v11, v165, v203, v11
  v_fma_f32 v12, v166, v200, v12
  v_fma_f32 v13, v166, v201, v13
  v_fma_f32 v14, v166, v202, v14
  v_fma_f32 v15, v166, v203, v15
  v_fma_f32 v16, v167, v200, v16
  v_fma_f32 v17, v167, v201, v17
  v_fma_f32 v18, v167, v202, v18
  v_fma_f32 v19, v167, v203, v19
  ds_read_b128 v[164:167], v0 offset:256// lgkm: 8
  s_waitcnt lgkmcnt_sat(7)// v[168:171] ready
  v_fma_f32 v20, v168, v200, v20
  v_fma_f32 v21, v168, v201, v21
  v_fma_f32 v22, v168, v202, v22
  v_fma_f32 v23, v168, v203, v23
  v_fma_f32 v24, v169, v200, v24
  v_fma_f32 v25, v169, v201, v25
  v_fma_f32 v26, v169, v202, v26
  v_fma_f32 v27, v169, v203, v27
  v_fma_f32 v28, v170, v200, v28
  v_fma_f32 v29, v170, v201, v29
  v_fma_f32 v30, v170, v202, v30
  v_fma_f32 v31, v170, v203, v31
  v_fma_f32 v32, v171, v200, v32
  v_fma_f32 v33, v171, v201, v33
  v_fma_f32 v34, v171, v202, v34
  v_fma_f32 v35, v171, v203, v35
  ds_read_b128 v[168:171], v0 offset:272// lgkm: 8
  s_waitcnt lgkmcnt_sat(7)// v[172:175] ready
  v_fma_f32 v36, v172, v200, v36
  v_fma_f32 v37, v172, v201, v37
  v_fma_f32 v38, v172, v202, v38
  v_fma_f32 v39, v172, v203, v39
  v_fma_f32 v40, v173, v200, v40
  v_fma_f32 v41, v173, v201, v41
  v_fma_f32 v42, v173, v202, v42
  v_fma_f32 v43, v173, v203, v43
  v_fma_f32 v44, v174, v200, v44
  v_fma_f32 v45, v174, v201, v45
  v_fma_f32 v46, v174, v202, v46
  v_fma_f32 v47, v174, v203, v47
  v_fma_f32 v48, v175, v200, v48
  v_fma_f32 v49, v175, v201, v49
  v_fma_f32 v50, v175, v202, v50
  v_fma_f32 v51, v175, v203, v51
  ds_read_b128 v[172:175], v0 offset:288// lgkm: 8
  s_waitcnt lgkmcnt_sat(7)// v[176:179] ready
  v_fma_f32 v52, v176, v200, v52
  v_fma_f32 v53, v176, v201, v53
  v_fma_f32 v54, v176, v202, v54
  v_fma_f32 v55, v176, v203, v55
  v_fma_f32 v56, v177, v200, v56
  v_fma_f32 v57, v177, v201, v57
  v_fma_f32 v58, v177, v202, v58
  v_fma_f32 v59, v177, v203, v59
  v_fma_f32 v60, v178, v200, v60
  v_fma_f32 v61, v178, v201, v61
  v_fma_f32 v62, v178, v202, v62
  v_fma_f32 v63, v178, v203, v63
  v_fma_f32 v64, v179, v200, v64
  v_fma_f32 v65, v179, v201, v65
  v_fma_f32 v66, v179, v202, v66
  v_fma_f32 v67, v179, v203, v67
  ds_read_b128 v[176:179], v0 offset:304// lgkm: 8
  s_waitcnt lgkmcnt_sat(7)// v[180:183] ready
  v_fma_f32 v68, v180, v200, v68
  v_fma_f32 v69, v180, v201, v69
  v_fma_f32 v70, v180, v202, v70
  v_fma_f32 v71, v180, v203, v71
  v_fma_f32 v72, v181, v200, v72
  v_fma_f32 v73, v181, v201, v73
  v_fma_f32 v74, v181, v202, v74
  v_fma_f32 v75, v181, v203, v75
  v_fma_f32 v76, v182, v200, v76
  v_fma_f32 v77, v182, v201, v77
  v_fma_f32 v78, v182, v202, v78
  v_fma_f32 v79, v182, v203, v79
  v_fma_f32 v80, v183, v200, v80
  v_fma_f32 v81, v183, v201, v81
  v_fma_f32 v82, v183, v202, v82
  v_fma_f32 v83, v183, v203, v83
  ds_read_b128 v[180:183], v0 offset:320// lgkm: 8
  s_waitcnt lgkmcnt_sat(7)// v[184:187] ready
  v_fma_f32 v84, v184, v200, v84
  v_fma_f32 v85, v184, v201, v85
  v_fma_f32 v86, v184, v202, v86
  v_fma_f32 v87, v184, v203, v87
  v_fma_f32 v88, v185, v200, v88
  v_fma_f32 v89, v185, v201, v89
  v_fma_f32 v90, v185, v202, v90
  v_fma_f32 v91, v185, v203, v91
  v_fma_f32 v92, v186, v200, v92
  v_fma_f32 v93, v186, v201, v93
  v_fma_f32 v94, v186, v202, v94
  v_fma_f32 v95, v186, v203, v95
  v_fma_f32 v96, v187, v200, v96
  v_fma_f32 v97, v187, v201, v97
  v_fma_f32 v98, v187, v202, v98
  v_fma_f32 v99, v187, v203, v99
  ds_read_b128 v[184:187], v0 offset:336// lgkm: 8
  s_waitcnt lgkmcnt_sat(7)// v[188:191] ready
  v_fma_f32 v100, v188, v200, v100
  v_fma_f32 v101, v188, v201, v101
  v_fma_f32 v102, v188, v202, v102
  v_fma_f32 v103, v188, v203, v103
  v_fma_f32 v104, v189, v200, v104
  v_fma_f32 v105, v189, v201, v105
  v_fma_f32 v106, v189, v202, v106
  v_fma_f32 v107, v189, v203, v107
  v_fma_f32 v108, v190, v200, v108
  v_fma_f32 v109, v190, v201, v109
  v_fma_f32 v110, v190, v202, v110
  v_fma_f32 v111, v190, v203, v111
  v_fma_f32 v112, v191, v200, v112
  v_fma_f32 v113, v191, v201, v113
  v_fma_f32 v114, v191, v202, v114
  v_fma_f32 v115, v191, v203, v115
  ds_read_b128 v[188:191], v0 offset:352// lgkm: 8
  s_waitcnt lgkmcnt_sat(7)// v[192:195] ready
  v_fma_f32 v116, v192, v200, v116
  v_fma_f32 v117, v192, v201, v117
  v_fma_f32 v118, v192, v202, v118
  v_fma_f32 v119, v192, v203, v119
  v_fma_f32 v120, v193, v200, v120
  v_fma_f32 v121, v193, v201, v121
  v_fma_f32 v122, v193, v202, v122
  v_fma_f32 v123, v193, v203, v123
  v_fma_f32 v124, v194, v200, v124
  v_fma_f32 v125, v194, v201, v125
  v_fma_f32 v126, v194, v202, v126
  v_fma_f32 v127, v194, v203, v127
  v_fma_f32 v128, v195, v200, v128
  v_fma_f32 v129, v195, v201, v129
  v_fma_f32 v130, v195, v202, v130
  v_fma_f32 v131, v195, v203, v131
  ds_read_b128 v[192:195], v0 offset:368// lgkm: 8
  buffer_load_dwordx4 v[200:203], v3, s[8:11], s17 offen offset:0// vm: 4
  s_add_u32 s17, s17, 0x4000
  s_min_u32 s17, s17, 0xffc000
  s_waitcnt lgkmcnt_sat(7) & vmcnt_sat(3)// v[164:167] ready, v[204:207] ready
  v_fma_f32 v4, v164, v204, v4
  v_fma_f32 v5, v164, v205, v5
  v_fma_f32 v6, v164, v206, v6
  v_fma_f32 v7, v164, v207, v7
  v_fma_f32 v8, v165, v204, v8
  v_fma_f32 v9, v165, v205, v9
  v_fma_f32 v10, v165, v206, v10
  v_fma_f32 v11, v165, v207, v11
  v_fma_f32 v12, v166, v204, v12
  v_fma_f32 v13, v166, v205, v13
  v_fma_f32 v14, v166, v206, v14
  v_fma_f32 v15, v166, v207, v15
  v_fma_f32 v16, v167, v204, v16
  v_fma_f32 v17, v167, v205, v17
  v_fma_f32 v18, v167, v206, v18
  v_fma_f32 v19, v167, v207, v19
  ds_read_b128 v[164:167], v0 offset:384// lgkm: 8
  s_waitcnt lgkmcnt_sat(7)// v[168:171] ready
  v_fma_f32 v20, v168, v204, v20
  v_fma_f32 v21, v168, v205, v21
  v_fma_f32 v22, v168, v206, v22
  v_fma_f32 v23, v168, v207, v23
  v_fma_f32 v24, v169, v204, v24
  v_fma_f32 v25, v169, v205, v25
  v_fma_f32 v26, v169, v206, v26
  v_fma_f32 v27, v169, v207, v27
  v_fma_f32 v28, v170, v204, v28
  v_fma_f32 v29, v170, v205, v29
  v_fma_f32 v30, v170, v206, v30
  v_fma_f32 v31, v170, v207, v31
  v_fma_f32 v32, v171, v204, v32
  v_fma_f32 v33, v171, v205, v33
  v_fma_f32 v34, v171, v206, v34
  v_fma_f32 v35, v171, v207, v35
  ds_read_b128 v[168:171], v0 offset:400// lgkm: 8
  s_waitcnt lgkmcnt_sat(7)// v[172:175] ready
  v_fma_f32 v36, v172, v204, v36
  v_fma_f32 v37, v172, v205, v37
  v_fma_f32 v38, v172, v206, v38
  v_fma_f32 v39, v172, v207, v39
  v_fma_f32 v40, v173, v204, v40
  v_fma_f32 v41, v173, v205, v41
  v_fma_f32 v42, v173, v206, v42
  v_fma_f32 v43, v173, v207, v43
  v_fma_f32 v44, v174, v204, v44
  v_fma_f32 v45, v174, v205, v45
  v_fma_f32 v46, v174, v206, v46
  v_fma_f32 v47, v174, v207, v47
  v_fma_f32 v48, v175, v204, v48
  v_fma_f32 v49, v175, v205, v49
  v_fma_f32 v50, v175, v206, v50
  v_fma_f32 v51, v175, v207, v51
  ds_read_b128 v[172:175], v0 offset:416// lgkm: 8
  s_waitcnt lgkmcnt_sat(7)// v[176:179] ready
  v_fma_f32 v52, v176, v204, v52
  v_fma_f32 v53, v176, v205, v53
  v_fma_f32 v54, v176, v206, v54
  v_fma_f32 v55, v176, v207, v55
  v_fma_f32 v56, v177, v204, v56
  v_fma_f32 v57, v177, v205, v57
  v_fma_f32 v58, v177, v206, v58
  v_fma_f32 v59, v177, v207, v59
  v_fma_f32 v60, v178, v204, v60
  v_fma_f32 v61, v178, v205, v61
  v_fma_f32 v62, v178, v206, v62
  v_fma_f32 v63, v178, v207, v63
  v_fma_f32 v64, v179, v204, v64
  v_fma_f32 v65, v179, v205, v65
  v_fma_f32 v66, v179, v206, v66
  v_fma_f32 v67, v179, v207, v67
  ds_read_b128 v[176:179], v0 offset:432// lgkm: 8
  s_waitcnt lgkmcnt_sat(7)// v[180:183] ready
  v_fma_f32 v68, v180, v204, v68
  v_fma_f32 v69, v180, v205, v69
  v_fma_f32 v70, v180, v206, v70
  v_fma_f32 v71, v180, v207, v71
  v_fma_f32 v72, v181, v204, v72
  v_fma_f32 v73, v181, v205, v73
  v_fma_f32 v74, v181, v206, v74
  v_fma_f32 v75, v181, v207, v75
  v_fma_f32 v76, v182, v204, v76
  v_fma_f32 v77, v182, v205, v77
  v_fma_f32 v78, v182, v206, v78
  v_fma_f32 v79, v182, v207, v79
  v_fma_f32 v80, v183, v204, v80
  v_fma_f32 v81, v183, v205, v81
  v_fma_f32 v82, v183, v206, v82
  v_fma_f32 v83, v183, v207, v83
  ds_read_b128 v[180:183], v0 offset:448// lgkm: 8
  s_waitcnt lgkmcnt_sat(7)// v[184:187] ready
  v_fma_f32 v84, v184, v204, v84
  v_fma_f32 v85, v184, v205, v85
  v_fma_f32 v86, v184, v206, v86
  v_fma_f32 v87, v184, v207, v87
  v_fma_f32 v88, v185, v204, v88
  v_fma_f32 v89, v185, v205, v89
  v_fma_f32 v90, v185, v206, v90
  v_fma_f32 v91, v185, v207, v91
  v_fma_f32 v92, v186, v204, v92
  v_fma_f32 v93, v186, v205, v93
  v_fma_f32 v94, v186, v206, v94
  v_fma_f32 v95, v186, v207, v95
  v_fma_f32 v96, v187, v204, v96
  v_fma_f32 v97, v187, v205, v97
  v_fma_f32 v98, v187, v206, v98
  v_fma_f32 v99, v187, v207, v99
  ds_read_b128 v[184:187], v0 offset:464// lgkm: 8
  s_waitcnt lgkmcnt_sat(7)// v[188:191] ready
  v_fma_f32 v100, v188, v204, v100
  v_fma_f32 v101, v188, v205, v101
  v_fma_f32 v102, v188, v206, v102
  v_fma_f32 v103, v188, v207, v103
  v_fma_f32 v104, v189, v204, v104
  v_fma_f32 v105, v189, v205, v105
  v_fma_f32 v106, v189, v206, v106
  v_fma_f32 v107, v189, v207, v107
  v_fma_f32 v108, v190, v204, v108
  v_fma_f32 v109, v190, v205, v109
  v_fma_f32 v110, v190, v206, v110
  v_fma_f32 v111, v190, v207, v111
  v_fma_f32 v112, v191, v204, v112
  v_fma_f32 v113, v191, v205, v113
  v_fma_f32 v114, v191, v206, v114
  v_fma_f32 v115, v191, v207, v115
  ds_read_b128 v[188:191], v0 offset:480// lgkm: 8
  s_waitcnt lgkmcnt_sat(7)// v[192:195] ready
  v_fma_f32 v116, v192, v204, v116
  v_fma_f32 v117, v192, v205, v117
  v_fma_f32 v118, v192, v206, v118
  v_fma_f32 v119, v192, v207, v119
  v_fma_f32 v120, v193, v204, v120
  v_fma_f32 v121, v193, v205, v121
  v_fma_f32 v122, v193, v206, v122
  v_fma_f32 v123, v193, v207, v123
  v_fma_f32 v124, v194, v204, v124
  v_fma_f32 v125, v194, v205, v125
  v_fma_f32 v126, v194, v206, v126
  v_fma_f32 v127, v194, v207, v127
  v_fma_f32 v128, v195, v204, v128
  v_fma_f32 v129, v195, v205, v129
  v_fma_f32 v130, v195, v206, v130
  v_fma_f32 v131, v195, v207, v131
  ds_read_b128 v[192:195], v0 offset:496// lgkm: 8
  buffer_load_dwordx4 v[204:207], v3, s[8:11], s17 offen offset:0// vm: 4
  s_add_u32 s17, s17, 0x4000
  s_min_u32 s17, s17, 0xffc000
  s_waitcnt lgkmcnt_sat(7) & vmcnt_sat(3)// v[164:167] ready, v[208:211] ready
  v_fma_f32 v4, v164, v208, v4
  v_fma_f32 v5, v164, v209, v5
  v_fma_f32 v6, v164, v210, v6
  v_fma_f32 v7, v164, v211, v7
  v_fma_f32 v8, v165, v208, v8
  v_fma_f32 v9, v165, v209, v9
  v_fma_f32 v10, v165, v210, v10
  v_fma_f32 v11, v165, v211, v11
  v_fma_f32 v12, v166, v208, v12
  v_fma_f32 v13, v166, v209, v13
  v_fma_f32 v14, v166, v210, v14
  v_fma_f32 v15, v166, v211, v15
  v_fma_f32 v16, v167, v208, v16
  v_fma_f32 v17, v167, v209, v17
  v_fma_f32 v18, v167, v210, v18
  v_fma_f32 v19, v167, v211, v19
  ds_read_b128 v[164:167], v0 offset:512// lgkm: 8
  s_waitcnt lgkmcnt_sat(7)// v[168:171] ready
  v_fma_f32 v20, v168, v208, v20
  v_fma_f32 v21, v168, v209, v21
  v_fma_f32 v22, v168, v210, v22
  v_fma_f32 v23, v168, v211, v23
  v_fma_f32 v24, v169, v208, v24
  v_fma_f32 v25, v169, v209, v25
  v_fma_f32 v26, v169, v210, v26
  v_fma_f32 v27, v169, v211, v27
  v_fma_f32 v28, v170, v208, v28
  v_fma_f32 v29, v170, v209, v29
  v_fma_f32 v30, v170, v210, v30
  v_fma_f32 v31, v170, v211, v31
  v_fma_f32 v32, v171, v208, v32
  v_fma_f32 v33, v171, v209, v33
  v_fma_f32 v34, v171, v210, v34
  v_fma_f32 v35, v171, v211, v35
  ds_read_b128 v[168:171], v0 offset:528// lgkm: 8
  s_waitcnt lgkmcnt_sat(7)// v[172:175] ready
  v_fma_f32 v36, v172, v208, v36
  v_fma_f32 v37, v172, v209, v37
  v_fma_f32 v38, v172, v210, v38
  v_fma_f32 v39, v172, v211, v39
  v_fma_f32 v40, v173, v208, v40
  v_fma_f32 v41, v173, v209, v41
  v_fma_f32 v42, v173, v210, v42
  v_fma_f32 v43, v173, v211, v43
  v_fma_f32 v44, v174, v208, v44
  v_fma_f32 v45, v174, v209, v45
  v_fma_f32 v46, v174, v210, v46
  v_fma_f32 v47, v174, v211, v47
  v_fma_f32 v48, v175, v208, v48
  v_fma_f32 v49, v175, v209, v49
  v_fma_f32 v50, v175, v210, v50
  v_fma_f32 v51, v175, v211, v51
  ds_read_b128 v[172:175], v0 offset:544// lgkm: 8
  s_waitcnt lgkmcnt_sat(7)// v[176:179] ready
  v_fma_f32 v52, v176, v208, v52
  v_fma_f32 v53, v176, v209, v53
  v_fma_f32 v54, v176, v210, v54
  v_fma_f32 v55, v176, v211, v55
  v_fma_f32 v56, v177, v208, v56
  v_fma_f32 v57, v177, v209, v57
  v_fma_f32 v58, v177, v210, v58
  v_fma_f32 v59, v177, v211, v59
  v_fma_f32 v60, v178, v208, v60
  v_fma_f32 v61, v178, v209, v61
  v_fma_f32 v62, v178, v210, v62
  v_fma_f32 v63, v178, v211, v63
  v_fma_f32 v64, v179, v208, v64
  v_fma_f32 v65, v179, v209, v65
  v_fma_f32 v66, v179, v210, v66
  v_fma_f32 v67, v179, v211, v67
  ds_read_b128 v[176:179], v0 offset:560// lgkm: 8
  s_waitcnt lgkmcnt_sat(7)// v[180:183] ready
  v_fma_f32 v68, v180, v208, v68
  v_fma_f32 v69, v180, v209, v69
  v_fma_f32 v70, v180, v210, v70
  v_fma_f32 v71, v180, v211, v71
  v_fma_f32 v72, v181, v208, v72
  v_fma_f32 v73, v181, v209, v73
  v_fma_f32 v74, v181, v210, v74
  v_fma_f32 v75, v181, v211, v75
  v_fma_f32 v76, v182, v208, v76
  v_fma_f32 v77, v182, v209, v77
  v_fma_f32 v78, v182, v210, v78
  v_fma_f32 v79, v182, v211, v79
  v_fma_f32 v80, v183, v208, v80
  v_fma_f32 v81, v183, v209, v81
  v_fma_f32 v82, v183, v210, v82
  v_fma_f32 v83, v183, v211, v83
  ds_read_b128 v[180:183], v0 offset:576// lgkm: 8
  s_waitcnt lgkmcnt_sat(7)// v[184:187] ready
  v_fma_f32 v84, v184, v208, v84
  v_fma_f32 v85, v184, v209, v85
  v_fma_f32 v86, v184, v210, v86
  v_fma_f32 v87, v184, v211, v87
  v_fma_f32 v88, v185, v208, v88
  v_fma_f32 v89, v185, v209, v89
  v_fma_f32 v90, v185, v210, v90
  v_fma_f32 v91, v185, v211, v91
  v_fma_f32 v92, v186, v208, v92
  v_fma_f32 v93, v186, v209, v93
  v_fma_f32 v94, v186, v210, v94
  v_fma_f32 v95, v186, v211, v95
  v_fma_f32 v96, v187, v208, v96
  v_fma_f32 v97, v187, v209, v97
  v_fma_f32 v98, v187, v210, v98
  v_fma_f32 v99, v187, v211, v99
  ds_read_b128 v[184:187], v0 offset:592// lgkm: 8
  s_waitcnt lgkmcnt_sat(7)// v[188:191] ready
  v_fma_f32 v100, v188, v208, v100
  v_fma_f32 v101, v188, v209, v101
  v_fma_f32 v102, v188, v210, v102
  v_fma_f32 v103, v188, v211, v103
  v_fma_f32 v104, v189, v208, v104
  v_fma_f32 v105, v189, v209, v105
  v_fma_f32 v106, v189, v210, v106
  v_fma_f32 v107, v189, v211, v107
  v_fma_f32 v108, v190, v208, v108
  v_fma_f32 v109, v190, v209, v109
  v_fma_f32 v110, v190, v210, v110
  v_fma_f32 v111, v190, v211, v111
  v_fma_f32 v112, v191, v208, v112
  v_fma_f32 v113, v191, v209, v113
  v_fma_f32 v114, v191, v210, v114
  v_fma_f32 v115, v191, v211, v115
  ds_read_b128 v[188:191], v0 offset:608// lgkm: 8
  s_waitcnt lgkmcnt_sat(7)// v[192:195] ready
  v_fma_f32 v116, v192, v208, v116
  v_fma_f32 v117, v192, v209, v117
  v_fma_f32 v118, v192, v210, v118
  v_fma_f32 v119, v192, v211, v119
  v_fma_f32 v120, v193, v208, v120
  v_fma_f32 v121, v193, v209, v121
  v_fma_f32 v122, v193, v210, v122
  v_fma_f32 v123, v193, v211, v123
  v_fma_f32 v124, v194, v208, v124
  v_fma_f32 v125, v194, v209, v125
  v_fma_f32 v126, v194, v210, v126
  v_fma_f32 v127, v194, v211, v127
  v_fma_f32 v128, v195, v208, v128
  v_fma_f32 v129, v195, v209, v129
  v_fma_f32 v130, v195, v210, v130
  v_fma_f32 v131, v195, v211, v131
  ds_read_b128 v[192:195], v0 offset:624// lgkm: 8
  buffer_load_dwordx4 v[208:211], v3, s[8:11], s17 offen offset:0// vm: 4
  s_add_u32 s17, s17, 0x4000
  s_min_u32 s17, s17, 0xffc000
  v_add_u32 v0, 0x200, v0
  s_sub_u32 s1, s1, 0x4
  s_cmp_lg_u32 s1, 0x0
  s_cbranch_scc1 k_loop
  s_waitcnt lgkmcnt(0)
  s_barrier
  s_sub_u32 s0, s0, 0x1
  s_cmp_lg_u32 s0, 0x0
  s_cbranch_scc1 chunk_loop
  s_waitcnt vmcnt(0)
  buffer_store_dwordx4 v[4:7], v3, s[12:15], s18 offen offset:0
  s_add_u32 s18, s18, 0x4000
  buffer_store_dwordx4 v[8:11], v3, s[12:15], s18 offen offset:0
  s_add_u32 s18, s18, 0x4000
  buffer_store_dwordx4 v[12:15], v3, s[12:15], s18 offen offset:0
  s_add_u32 s18, s18, 0x4000
  buffer_store_dwordx4 v[16:19], v3, s[12:15], s18 offen offset:0
  s_add_u32 s18, s18, 0x4000
  buffer_store_dwordx4 v[20:23], v3, s[12:15], s18 offen offset:0
  s_add_u32 s18, s18, 0x4000
  buffer_store_dwordx4 v[24:27], v3, s[12:15], s18 offen offset:0
  s_add_u32 s18, s18, 0x4000
  buffer_store_dwordx4 v[28:31], v3, s[12:15], s18 offen offset:0
  s_add_u32 s18, s18, 0x4000
  buffer_store_dwordx4 v[32:35], v3, s[12:15], s18 offen offset:0
  s_add_u32 s18, s18, 0x4000
  buffer_store_dwordx4 v[36:39], v3, s[12:15], s18 offen offset:0
  s_add_u32 s18, s18, 0x4000
  buffer_store_dwordx4 v[40:43], v3, s[12:15], s18 offen offset:0
  s_add_u32 s18, s18, 0x4000
  buffer_store_dwordx4 v[44:47], v3, s[12:15], s18 offen offset:0
  s_add_u32 s18, s18, 0x4000
  buffer_store_dwordx4 v[48:51], v3, s[12:15], s18 offen offset:0
  s_add_u32 s18, s18, 0x4000
  buffer_store_dwordx4 v[52:55], v3, s[12:15], s18 offen offset:0
  s_add_u32 s18, s18, 0x4000
  buffer_store_dwordx4 v[56:59], v3, s[12:15], s18 offen offset:0
  s_add_u32 s18, s18, 0x4000
  buffer_store_dwordx4 v[60:63], v3, s[12:15], s18 offen offset:0
  s_add_u32 s18, s18, 0x4000
  buffer_store_dwordx4 v[64:67], v3, s[12:15], s18 offen offset:0
  s_add_u32 s18, s18, 0x4000
  buffer_store_dwordx4 v[68:71], v3, s[12:15], s18 offen offset:0
  s_add_u32 s18, s18, 0x4000
  buffer_store_dwordx4 v[72:75], v3, s[12:15], s18 offen offset:0
  s_add_u32 s18, s18, 0x4000
  buffer_store_dwordx4 v[76:79], v3, s[12:15], s18 offen offset:0
  s_add_u32 s18, s18, 0x4000
  buffer_store_dwordx4 v[80:83], v3, s[12:15], s18 offen offset:0
  s_add_u32 s18, s18, 0x4000
  buffer_store_dwordx4 v[84:87], v3, s[12:15], s18 offen offset:0
  s_add_u32 s18, s18, 0x4000
  buffer_store_dwordx4 v[88:91], v3, s[12:15], s18 offen offset:0
  s_add_u32 s18, s18, 0x4000
  buffer_store_dwordx4 v[92:95], v3, s[12:15], s18 offen offset:0
  s_add_u32 s18, s18, 0x4000
  buffer_store_dwordx4 v[96:99], v3, s[12:15], s18 offen offset:0
  s_add_u32 s18, s18, 0x4000
  buffer_store_dwordx4 v[100:103], v3, s[12:15], s18 offen offset:0
  s_add_u32 s18, s18, 0x4000
  buffer_store_dwordx4 v[104:107], v3, s[12:15], s18 offen offset:0
  s_add_u32 s18, s18, 0x4000
  buffer_store_dwordx4 v[108:111], v3, s[12:15], s18 offen offset:0
  s_add_u32 s18, s18, 0x4000
  buffer_store_dwordx4 v[112:115], v3, s[12:15], s18 offen offset:0
  s_add_u32 s18, s18, 0x4000
  buffer_store_dwordx4 v[116:119], v3, s[12:15], s18 offen offset:0
  s_add_u32 s18, s18, 0x4000
  buffer_store_dwordx4 v[120:123], v3, s[12:15], s18 offen offset:0
  s_add_u32 s18, s18, 0x4000
  buffer_store_dwordx4 v[124:127], v3, s[12:15], s18 offen offset:0
  s_add_u32 s18, s18, 0x4000
  buffer_store_dwordx4 v[128:131], v3, s[12:15], s18 offen offset:0
  s_add_u32 s18, s18, 0x4000
  s_endpgm
.rodata
.p2align 6
.amdhsa_kernel gemm_tile_prefetch
  .amdhsa_next_free_sgpr 19
  .amdhsa_next_free_vgpr 212
  .amdhsa_accum_offset 212
  .amdhsa_group_segment_fixed_size 32896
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
- .name: 'gemm_tile_prefetch'
  .symbol: gemm_tile_prefetch.kd
  .kernarg_segment_size: 48
  .group_segment_fixed_size: 32896
  .private_segment_fixed_size: 0
  .kernarg_segment_align: 4
  .wavefront_size: 64
  .sgpr_count: 19
  .vgpr_count: 212
  .agpr_count: 0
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


// Copyright Advanced Micro Devices, Inc.
// SPDX-License-Identifier: MIT
// THIS FILE IS GENERATED. DO NOT MODIFY MANUALLY!

.text
.globl gemm_fp8_4w
.p2align 8
.type gemm_fp8_4w,@function
  gemm_fp8_4w:
  s_load_dwordx4 s[4:7], s[0:1], 0x0
  s_load_dwordx4 s[8:11], s[0:1], 0x10
  s_load_dwordx4 s[12:15], s[0:1], 0x20
  s_waitcnt lgkmcnt(0)
  v_readfirstlane_b32 s20, v0
  s_lshr_b32 s20, s20, 0x6
  s_lshl_b32 s20, s20, 0xa
  s_and_b32 s1, s2, 0x7
  s_mul_i32 s1, s1, 0x20
  s_lshr_b32 s0, s2, 0x3
  s_add_u32 s0, s0, s1
  s_lshr_b32 s1, s0, 0x6
  s_lshl_b32 s1, s1, 0x2
  s_and_b32 s21, s0, 0x3
  s_or_b32 s1, s1, s21
  s_lshr_b32 s21, s0, 0x2
  s_and_b32 s21, s21, 0xf
  s_mul_i32 s16, s1, 0x40000
  s_add_u32 s17, s16, 0x20000
  s_mul_i32 s18, s21, 0x40000
  s_add_u32 s19, s18, 0x20000
  s_mul_i32 s3, s1, 0x100000
  s_lshl_b32 s21, s21, 0x8
  s_add_u32 s3, s3, s21
  s_lshl_b32 s3, s3, 0x1
  v_lshrrev_b32 v10, 0x3, v0
  v_lshrrev_b32 v11, 0x4, v0
  v_xor_b32 v11, v11, v0
  v_and_b32 v11, 0x7, v11
  v_mul_u32_u24 v1, 0x400, v10
  v_mad_u32_u24 v1, v11, 0x10, v1
  v_add_u32 v2, 0x8000, v1
  v_add_u32 v3, 0x10000, v1
  v_add_u32 v4, 0x18000, v1
  v_and_b32 v10, 0xf, v0
  v_lshrrev_b32 v11, 0x1, v10
  v_bfe_u32 v12, v0, 0x4, 0x2
  v_xor_b32 v11, v11, v12
  v_lshlrev_b32 v10, 0x7, v10
  v_mad_u32_u24 v10, v11, 0x10, v10
  v_bfe_u32 v12, v0, 0x7, 0x1
  v_lshlrev_b32 v12, 0xd, v12
  v_add_u32 v5, v10, v12
  v_xor_b32 v6, 0x40, v5
  v_bfe_u32 v12, v0, 0x6, 0x1
  v_lshlrev_b32 v12, 0xd, v12
  v_add_u32 v7, v10, v12
  v_add_u32 v7, 0x10000, v7
  v_xor_b32 v8, 0x40, v7
  v_bfe_u32 v10, v0, 0x7, 0x1
  v_lshlrev_b32 v10, 0x4, v10
  v_bfe_u32 v12, v0, 0x4, 0x2
  v_add_u32 v10, v10, v12
  v_lshlrev_b32 v10, 0x2, v10
  v_mul_u32_u24 v9, 0x1000, v10
  v_and_b32 v12, 0x4f, v0
  v_add_u32 v9, v9, v12
  v_lshlrev_b32 v9, 0x1, v9
  s_add_u32 m0, s20, 0x0
  s_nop 0
  buffer_load_dwordx4 v1, s[4:7], s16 offen lds
  s_add_u32 m0, s20, 0x1000
  s_nop 0
  buffer_load_dwordx4 v2, s[4:7], s16 offen lds
  s_add_u32 m0, s20, 0x2000
  s_nop 0
  buffer_load_dwordx4 v3, s[4:7], s16 offen lds
  s_add_u32 m0, s20, 0x3000
  s_nop 0
  buffer_load_dwordx4 v4, s[4:7], s16 offen lds
  s_add_u32 s16, s16, 0x80
  s_add_u32 m0, s20, 0x10000
  s_nop 0
  buffer_load_dwordx4 v1, s[8:11], s18 offen lds
  s_add_u32 m0, s20, 0x11000
  s_nop 0
  buffer_load_dwordx4 v2, s[8:11], s18 offen lds
  s_add_u32 m0, s20, 0x12000
  s_nop 0
  buffer_load_dwordx4 v3, s[8:11], s18 offen lds
  s_add_u32 m0, s20, 0x13000
  s_nop 0
  buffer_load_dwordx4 v4, s[8:11], s18 offen lds
  s_add_u32 s18, s18, 0x80
  s_add_u32 m0, s20, 0x14000
  s_nop 0
  buffer_load_dwordx4 v1, s[8:11], s19 offen lds
  s_add_u32 m0, s20, 0x15000
  s_nop 0
  buffer_load_dwordx4 v2, s[8:11], s19 offen lds
  s_add_u32 m0, s20, 0x16000
  s_nop 0
  buffer_load_dwordx4 v3, s[8:11], s19 offen lds
  s_add_u32 m0, s20, 0x17000
  s_nop 0
  buffer_load_dwordx4 v4, s[8:11], s19 offen lds
  s_add_u32 s19, s19, 0x80
  s_add_u32 m0, s20, 0x4000
  s_nop 0
  buffer_load_dwordx4 v1, s[4:7], s17 offen lds
  s_add_u32 m0, s20, 0x5000
  s_nop 0
  buffer_load_dwordx4 v2, s[4:7], s17 offen lds
  s_add_u32 m0, s20, 0x6000
  s_nop 0
  buffer_load_dwordx4 v3, s[4:7], s17 offen lds
  s_add_u32 m0, s20, 0x7000
  s_nop 0
  buffer_load_dwordx4 v4, s[4:7], s17 offen lds
  s_add_u32 s17, s17, 0x80
  v_accvgpr_write_b32 acc0, 0x0
  v_accvgpr_write_b32 acc1, 0x0
  v_accvgpr_write_b32 acc2, 0x0
  v_accvgpr_write_b32 acc3, 0x0
  v_accvgpr_write_b32 acc4, 0x0
  v_accvgpr_write_b32 acc5, 0x0
  v_accvgpr_write_b32 acc6, 0x0
  v_accvgpr_write_b32 acc7, 0x0
  v_accvgpr_write_b32 acc8, 0x0
  v_accvgpr_write_b32 acc9, 0x0
  v_accvgpr_write_b32 acc10, 0x0
  v_accvgpr_write_b32 acc11, 0x0
  v_accvgpr_write_b32 acc12, 0x0
  v_accvgpr_write_b32 acc13, 0x0
  v_accvgpr_write_b32 acc14, 0x0
  v_accvgpr_write_b32 acc15, 0x0
  v_accvgpr_write_b32 acc16, 0x0
  v_accvgpr_write_b32 acc17, 0x0
  v_accvgpr_write_b32 acc18, 0x0
  v_accvgpr_write_b32 acc19, 0x0
  v_accvgpr_write_b32 acc20, 0x0
  v_accvgpr_write_b32 acc21, 0x0
  v_accvgpr_write_b32 acc22, 0x0
  v_accvgpr_write_b32 acc23, 0x0
  v_accvgpr_write_b32 acc24, 0x0
  v_accvgpr_write_b32 acc25, 0x0
  v_accvgpr_write_b32 acc26, 0x0
  v_accvgpr_write_b32 acc27, 0x0
  v_accvgpr_write_b32 acc28, 0x0
  v_accvgpr_write_b32 acc29, 0x0
  v_accvgpr_write_b32 acc30, 0x0
  v_accvgpr_write_b32 acc31, 0x0
  v_accvgpr_write_b32 acc32, 0x0
  v_accvgpr_write_b32 acc33, 0x0
  v_accvgpr_write_b32 acc34, 0x0
  v_accvgpr_write_b32 acc35, 0x0
  v_accvgpr_write_b32 acc36, 0x0
  v_accvgpr_write_b32 acc37, 0x0
  v_accvgpr_write_b32 acc38, 0x0
  v_accvgpr_write_b32 acc39, 0x0
  v_accvgpr_write_b32 acc40, 0x0
  v_accvgpr_write_b32 acc41, 0x0
  v_accvgpr_write_b32 acc42, 0x0
  v_accvgpr_write_b32 acc43, 0x0
  v_accvgpr_write_b32 acc44, 0x0
  v_accvgpr_write_b32 acc45, 0x0
  v_accvgpr_write_b32 acc46, 0x0
  v_accvgpr_write_b32 acc47, 0x0
  v_accvgpr_write_b32 acc48, 0x0
  v_accvgpr_write_b32 acc49, 0x0
  v_accvgpr_write_b32 acc50, 0x0
  v_accvgpr_write_b32 acc51, 0x0
  v_accvgpr_write_b32 acc52, 0x0
  v_accvgpr_write_b32 acc53, 0x0
  v_accvgpr_write_b32 acc54, 0x0
  v_accvgpr_write_b32 acc55, 0x0
  v_accvgpr_write_b32 acc56, 0x0
  v_accvgpr_write_b32 acc57, 0x0
  v_accvgpr_write_b32 acc58, 0x0
  v_accvgpr_write_b32 acc59, 0x0
  v_accvgpr_write_b32 acc60, 0x0
  v_accvgpr_write_b32 acc61, 0x0
  v_accvgpr_write_b32 acc62, 0x0
  v_accvgpr_write_b32 acc63, 0x0
  v_accvgpr_write_b32 acc64, 0x0
  v_accvgpr_write_b32 acc65, 0x0
  v_accvgpr_write_b32 acc66, 0x0
  v_accvgpr_write_b32 acc67, 0x0
  v_accvgpr_write_b32 acc68, 0x0
  v_accvgpr_write_b32 acc69, 0x0
  v_accvgpr_write_b32 acc70, 0x0
  v_accvgpr_write_b32 acc71, 0x0
  v_accvgpr_write_b32 acc72, 0x0
  v_accvgpr_write_b32 acc73, 0x0
  v_accvgpr_write_b32 acc74, 0x0
  v_accvgpr_write_b32 acc75, 0x0
  v_accvgpr_write_b32 acc76, 0x0
  v_accvgpr_write_b32 acc77, 0x0
  v_accvgpr_write_b32 acc78, 0x0
  v_accvgpr_write_b32 acc79, 0x0
  v_accvgpr_write_b32 acc80, 0x0
  v_accvgpr_write_b32 acc81, 0x0
  v_accvgpr_write_b32 acc82, 0x0
  v_accvgpr_write_b32 acc83, 0x0
  v_accvgpr_write_b32 acc84, 0x0
  v_accvgpr_write_b32 acc85, 0x0
  v_accvgpr_write_b32 acc86, 0x0
  v_accvgpr_write_b32 acc87, 0x0
  v_accvgpr_write_b32 acc88, 0x0
  v_accvgpr_write_b32 acc89, 0x0
  v_accvgpr_write_b32 acc90, 0x0
  v_accvgpr_write_b32 acc91, 0x0
  v_accvgpr_write_b32 acc92, 0x0
  v_accvgpr_write_b32 acc93, 0x0
  v_accvgpr_write_b32 acc94, 0x0
  v_accvgpr_write_b32 acc95, 0x0
  v_accvgpr_write_b32 acc96, 0x0
  v_accvgpr_write_b32 acc97, 0x0
  v_accvgpr_write_b32 acc98, 0x0
  v_accvgpr_write_b32 acc99, 0x0
  v_accvgpr_write_b32 acc100, 0x0
  v_accvgpr_write_b32 acc101, 0x0
  v_accvgpr_write_b32 acc102, 0x0
  v_accvgpr_write_b32 acc103, 0x0
  v_accvgpr_write_b32 acc104, 0x0
  v_accvgpr_write_b32 acc105, 0x0
  v_accvgpr_write_b32 acc106, 0x0
  v_accvgpr_write_b32 acc107, 0x0
  v_accvgpr_write_b32 acc108, 0x0
  v_accvgpr_write_b32 acc109, 0x0
  v_accvgpr_write_b32 acc110, 0x0
  v_accvgpr_write_b32 acc111, 0x0
  v_accvgpr_write_b32 acc112, 0x0
  v_accvgpr_write_b32 acc113, 0x0
  v_accvgpr_write_b32 acc114, 0x0
  v_accvgpr_write_b32 acc115, 0x0
  v_accvgpr_write_b32 acc116, 0x0
  v_accvgpr_write_b32 acc117, 0x0
  v_accvgpr_write_b32 acc118, 0x0
  v_accvgpr_write_b32 acc119, 0x0
  v_accvgpr_write_b32 acc120, 0x0
  v_accvgpr_write_b32 acc121, 0x0
  v_accvgpr_write_b32 acc122, 0x0
  v_accvgpr_write_b32 acc123, 0x0
  v_accvgpr_write_b32 acc124, 0x0
  v_accvgpr_write_b32 acc125, 0x0
  v_accvgpr_write_b32 acc126, 0x0
  v_accvgpr_write_b32 acc127, 0x0
  v_accvgpr_write_b32 acc128, 0x0
  v_accvgpr_write_b32 acc129, 0x0
  v_accvgpr_write_b32 acc130, 0x0
  v_accvgpr_write_b32 acc131, 0x0
  v_accvgpr_write_b32 acc132, 0x0
  v_accvgpr_write_b32 acc133, 0x0
  v_accvgpr_write_b32 acc134, 0x0
  v_accvgpr_write_b32 acc135, 0x0
  v_accvgpr_write_b32 acc136, 0x0
  v_accvgpr_write_b32 acc137, 0x0
  v_accvgpr_write_b32 acc138, 0x0
  v_accvgpr_write_b32 acc139, 0x0
  v_accvgpr_write_b32 acc140, 0x0
  v_accvgpr_write_b32 acc141, 0x0
  v_accvgpr_write_b32 acc142, 0x0
  v_accvgpr_write_b32 acc143, 0x0
  v_accvgpr_write_b32 acc144, 0x0
  v_accvgpr_write_b32 acc145, 0x0
  v_accvgpr_write_b32 acc146, 0x0
  v_accvgpr_write_b32 acc147, 0x0
  v_accvgpr_write_b32 acc148, 0x0
  v_accvgpr_write_b32 acc149, 0x0
  v_accvgpr_write_b32 acc150, 0x0
  v_accvgpr_write_b32 acc151, 0x0
  v_accvgpr_write_b32 acc152, 0x0
  v_accvgpr_write_b32 acc153, 0x0
  v_accvgpr_write_b32 acc154, 0x0
  v_accvgpr_write_b32 acc155, 0x0
  v_accvgpr_write_b32 acc156, 0x0
  v_accvgpr_write_b32 acc157, 0x0
  v_accvgpr_write_b32 acc158, 0x0
  v_accvgpr_write_b32 acc159, 0x0
  v_accvgpr_write_b32 acc160, 0x0
  v_accvgpr_write_b32 acc161, 0x0
  v_accvgpr_write_b32 acc162, 0x0
  v_accvgpr_write_b32 acc163, 0x0
  v_accvgpr_write_b32 acc164, 0x0
  v_accvgpr_write_b32 acc165, 0x0
  v_accvgpr_write_b32 acc166, 0x0
  v_accvgpr_write_b32 acc167, 0x0
  v_accvgpr_write_b32 acc168, 0x0
  v_accvgpr_write_b32 acc169, 0x0
  v_accvgpr_write_b32 acc170, 0x0
  v_accvgpr_write_b32 acc171, 0x0
  v_accvgpr_write_b32 acc172, 0x0
  v_accvgpr_write_b32 acc173, 0x0
  v_accvgpr_write_b32 acc174, 0x0
  v_accvgpr_write_b32 acc175, 0x0
  v_accvgpr_write_b32 acc176, 0x0
  v_accvgpr_write_b32 acc177, 0x0
  v_accvgpr_write_b32 acc178, 0x0
  v_accvgpr_write_b32 acc179, 0x0
  v_accvgpr_write_b32 acc180, 0x0
  v_accvgpr_write_b32 acc181, 0x0
  v_accvgpr_write_b32 acc182, 0x0
  v_accvgpr_write_b32 acc183, 0x0
  v_accvgpr_write_b32 acc184, 0x0
  v_accvgpr_write_b32 acc185, 0x0
  v_accvgpr_write_b32 acc186, 0x0
  v_accvgpr_write_b32 acc187, 0x0
  v_accvgpr_write_b32 acc188, 0x0
  v_accvgpr_write_b32 acc189, 0x0
  v_accvgpr_write_b32 acc190, 0x0
  v_accvgpr_write_b32 acc191, 0x0
  v_accvgpr_write_b32 acc192, 0x0
  v_accvgpr_write_b32 acc193, 0x0
  v_accvgpr_write_b32 acc194, 0x0
  v_accvgpr_write_b32 acc195, 0x0
  v_accvgpr_write_b32 acc196, 0x0
  v_accvgpr_write_b32 acc197, 0x0
  v_accvgpr_write_b32 acc198, 0x0
  v_accvgpr_write_b32 acc199, 0x0
  v_accvgpr_write_b32 acc200, 0x0
  v_accvgpr_write_b32 acc201, 0x0
  v_accvgpr_write_b32 acc202, 0x0
  v_accvgpr_write_b32 acc203, 0x0
  v_accvgpr_write_b32 acc204, 0x0
  v_accvgpr_write_b32 acc205, 0x0
  v_accvgpr_write_b32 acc206, 0x0
  v_accvgpr_write_b32 acc207, 0x0
  v_accvgpr_write_b32 acc208, 0x0
  v_accvgpr_write_b32 acc209, 0x0
  v_accvgpr_write_b32 acc210, 0x0
  v_accvgpr_write_b32 acc211, 0x0
  v_accvgpr_write_b32 acc212, 0x0
  v_accvgpr_write_b32 acc213, 0x0
  v_accvgpr_write_b32 acc214, 0x0
  v_accvgpr_write_b32 acc215, 0x0
  v_accvgpr_write_b32 acc216, 0x0
  v_accvgpr_write_b32 acc217, 0x0
  v_accvgpr_write_b32 acc218, 0x0
  v_accvgpr_write_b32 acc219, 0x0
  v_accvgpr_write_b32 acc220, 0x0
  v_accvgpr_write_b32 acc221, 0x0
  v_accvgpr_write_b32 acc222, 0x0
  v_accvgpr_write_b32 acc223, 0x0
  v_accvgpr_write_b32 acc224, 0x0
  v_accvgpr_write_b32 acc225, 0x0
  v_accvgpr_write_b32 acc226, 0x0
  v_accvgpr_write_b32 acc227, 0x0
  v_accvgpr_write_b32 acc228, 0x0
  v_accvgpr_write_b32 acc229, 0x0
  v_accvgpr_write_b32 acc230, 0x0
  v_accvgpr_write_b32 acc231, 0x0
  v_accvgpr_write_b32 acc232, 0x0
  v_accvgpr_write_b32 acc233, 0x0
  v_accvgpr_write_b32 acc234, 0x0
  v_accvgpr_write_b32 acc235, 0x0
  v_accvgpr_write_b32 acc236, 0x0
  v_accvgpr_write_b32 acc237, 0x0
  v_accvgpr_write_b32 acc238, 0x0
  v_accvgpr_write_b32 acc239, 0x0
  v_accvgpr_write_b32 acc240, 0x0
  v_accvgpr_write_b32 acc241, 0x0
  v_accvgpr_write_b32 acc242, 0x0
  v_accvgpr_write_b32 acc243, 0x0
  v_accvgpr_write_b32 acc244, 0x0
  v_accvgpr_write_b32 acc245, 0x0
  v_accvgpr_write_b32 acc246, 0x0
  v_accvgpr_write_b32 acc247, 0x0
  v_accvgpr_write_b32 acc248, 0x0
  v_accvgpr_write_b32 acc249, 0x0
  v_accvgpr_write_b32 acc250, 0x0
  v_accvgpr_write_b32 acc251, 0x0
  v_accvgpr_write_b32 acc252, 0x0
  v_accvgpr_write_b32 acc253, 0x0
  v_accvgpr_write_b32 acc254, 0x0
  v_accvgpr_write_b32 acc255, 0x0
  s_add_u32 m0, s20, 0x8000
  s_nop 0
  buffer_load_dwordx4 v1, s[4:7], s16 offen lds
  s_add_u32 m0, s20, 0x9000
  s_nop 0
  buffer_load_dwordx4 v2, s[4:7], s16 offen lds
  s_add_u32 m0, s20, 0xa000
  s_nop 0
  buffer_load_dwordx4 v3, s[4:7], s16 offen lds
  s_add_u32 m0, s20, 0xb000
  s_nop 0
  buffer_load_dwordx4 v4, s[4:7], s16 offen lds
  s_add_u32 s16, s16, 0x80
  s_add_u32 m0, s20, 0x18000
  s_nop 0
  buffer_load_dwordx4 v1, s[8:11], s18 offen lds
  s_add_u32 m0, s20, 0x19000
  s_nop 0
  buffer_load_dwordx4 v2, s[8:11], s18 offen lds
  s_add_u32 m0, s20, 0x1a000
  s_nop 0
  buffer_load_dwordx4 v3, s[8:11], s18 offen lds
  s_add_u32 m0, s20, 0x1b000
  s_nop 0
  buffer_load_dwordx4 v4, s[8:11], s18 offen lds
  s_add_u32 s18, s18, 0x80
  s_add_u32 m0, s20, 0x1c000
  s_nop 0
  buffer_load_dwordx4 v1, s[8:11], s19 offen lds
  s_add_u32 m0, s20, 0x1d000
  s_nop 0
  buffer_load_dwordx4 v2, s[8:11], s19 offen lds
  s_add_u32 m0, s20, 0x1e000
  s_nop 0
  buffer_load_dwordx4 v3, s[8:11], s19 offen lds
  s_add_u32 m0, s20, 0x1f000
  s_nop 0
  buffer_load_dwordx4 v4, s[8:11], s19 offen lds
  s_add_u32 s19, s19, 0x80
  s_add_u32 m0, s20, 0xc000
  s_nop 0
  buffer_load_dwordx4 v1, s[4:7], s17 offen lds
  s_add_u32 m0, s20, 0xd000
  s_nop 0
  buffer_load_dwordx4 v2, s[4:7], s17 offen lds
  s_add_u32 m0, s20, 0xe000
  s_nop 0
  buffer_load_dwordx4 v3, s[4:7], s17 offen lds
  s_add_u32 m0, s20, 0xf000
  s_nop 0
  buffer_load_dwordx4 v4, s[4:7], s17 offen lds
  s_add_u32 s17, s17, 0x80
  s_waitcnt vmcnt(28)
  s_barrier
  ds_read_b128 v[12:15], v5 offset:0
  ds_read_b128 v[16:19], v6 offset:0
  ds_read_b128 v[20:23], v5 offset:2048
  ds_read_b128 v[24:27], v6 offset:2048
  ds_read_b128 v[28:31], v5 offset:4096
  ds_read_b128 v[32:35], v6 offset:4096
  ds_read_b128 v[36:39], v5 offset:6144
  ds_read_b128 v[40:43], v6 offset:6144
  s_waitcnt vmcnt(24)
  s_barrier
  ds_read_b128 v[76:79], v7 offset:0
  ds_read_b128 v[80:83], v8 offset:0
  ds_read_b128 v[84:87], v7 offset:2048
  ds_read_b128 v[88:91], v8 offset:2048
  ds_read_b128 v[92:95], v7 offset:4096
  ds_read_b128 v[96:99], v8 offset:4096
  ds_read_b128 v[100:103], v7 offset:6144
  ds_read_b128 v[104:107], v8 offset:6144
  s_mov_b32 s0, 0x3
  loop:
  s_waitcnt lgkmcnt(0) & vmcnt(16)
  s_barrier
  v_mfma_f32_16x16x128_f8f6f4 acc[0:3], v[12:19], v[76:83], acc[0:3] cbsz:0 blgp:0
  s_add_u32 m0, s20, 0x0
  v_mfma_f32_16x16x128_f8f6f4 acc[4:7], v[12:19], v[84:91], acc[4:7] cbsz:0 blgp:0
  buffer_load_dwordx4 v1, s[4:7], s16 offen lds
  ds_read_b128 v[108:111], v7 offset:16384
  v_mfma_f32_16x16x128_f8f6f4 acc[8:11], v[12:19], v[92:99], acc[8:11] cbsz:0 blgp:0
  ds_read_b128 v[112:115], v8 offset:16384
  s_add_u32 m0, s20, 0x1000
  v_mfma_f32_16x16x128_f8f6f4 acc[12:15], v[12:19], v[100:107], acc[12:15] cbsz:0 blgp:0
  buffer_load_dwordx4 v2, s[4:7], s16 offen lds
  ds_read_b128 v[116:119], v7 offset:18432
  v_mfma_f32_16x16x128_f8f6f4 acc[16:19], v[20:27], v[76:83], acc[16:19] cbsz:0 blgp:0
  v_mfma_f32_16x16x128_f8f6f4 acc[20:23], v[20:27], v[84:91], acc[20:23] cbsz:0 blgp:0
  ds_read_b128 v[120:123], v8 offset:18432
  v_mfma_f32_16x16x128_f8f6f4 acc[24:27], v[20:27], v[92:99], acc[24:27] cbsz:0 blgp:0
  s_add_u32 m0, s20, 0x2000
  v_mfma_f32_16x16x128_f8f6f4 acc[28:31], v[20:27], v[100:107], acc[28:31] cbsz:0 blgp:0
  buffer_load_dwordx4 v3, s[4:7], s16 offen lds
  ds_read_b128 v[124:127], v7 offset:20480
  v_mfma_f32_16x16x128_f8f6f4 acc[32:35], v[28:35], v[76:83], acc[32:35] cbsz:0 blgp:0
  v_mfma_f32_16x16x128_f8f6f4 acc[36:39], v[28:35], v[84:91], acc[36:39] cbsz:0 blgp:0
  ds_read_b128 v[128:131], v8 offset:20480
  v_mfma_f32_16x16x128_f8f6f4 acc[40:43], v[28:35], v[92:99], acc[40:43] cbsz:0 blgp:0
  s_add_u32 m0, s20, 0x3000
  v_mfma_f32_16x16x128_f8f6f4 acc[44:47], v[28:35], v[100:107], acc[44:47] cbsz:0 blgp:0
  buffer_load_dwordx4 v4, s[4:7], s16 offen lds
  s_add_u32 s16, s16, 0x80
  ds_read_b128 v[132:135], v7 offset:22528
  v_mfma_f32_16x16x128_f8f6f4 acc[48:51], v[36:43], v[76:83], acc[48:51] cbsz:0 blgp:0
  v_mfma_f32_16x16x128_f8f6f4 acc[52:55], v[36:43], v[84:91], acc[52:55] cbsz:0 blgp:0
  ds_read_b128 v[136:139], v8 offset:22528
  v_mfma_f32_16x16x128_f8f6f4 acc[56:59], v[36:43], v[92:99], acc[56:59] cbsz:0 blgp:0
  v_mfma_f32_16x16x128_f8f6f4 acc[60:63], v[36:43], v[100:107], acc[60:63] cbsz:0 blgp:0
  s_waitcnt lgkmcnt(0)
  v_mfma_f32_16x16x128_f8f6f4 acc[64:67], v[12:19], v[108:115], acc[64:67] cbsz:0 blgp:0
  s_add_u32 m0, s20, 0x10000
  v_mfma_f32_16x16x128_f8f6f4 acc[68:71], v[12:19], v[116:123], acc[68:71] cbsz:0 blgp:0
  buffer_load_dwordx4 v1, s[8:11], s18 offen lds
  ds_read_b128 v[44:47], v5 offset:16384
  v_mfma_f32_16x16x128_f8f6f4 acc[72:75], v[12:19], v[124:131], acc[72:75] cbsz:0 blgp:0
  ds_read_b128 v[48:51], v6 offset:16384
  s_add_u32 m0, s20, 0x11000
  v_mfma_f32_16x16x128_f8f6f4 acc[76:79], v[12:19], v[132:139], acc[76:79] cbsz:0 blgp:0
  buffer_load_dwordx4 v2, s[8:11], s18 offen lds
  ds_read_b128 v[52:55], v5 offset:18432
  v_mfma_f32_16x16x128_f8f6f4 acc[80:83], v[20:27], v[108:115], acc[80:83] cbsz:0 blgp:0
  v_mfma_f32_16x16x128_f8f6f4 acc[84:87], v[20:27], v[116:123], acc[84:87] cbsz:0 blgp:0
  ds_read_b128 v[56:59], v6 offset:18432
  v_mfma_f32_16x16x128_f8f6f4 acc[88:91], v[20:27], v[124:131], acc[88:91] cbsz:0 blgp:0
  s_add_u32 m0, s20, 0x12000
  v_mfma_f32_16x16x128_f8f6f4 acc[92:95], v[20:27], v[132:139], acc[92:95] cbsz:0 blgp:0
  buffer_load_dwordx4 v3, s[8:11], s18 offen lds
  ds_read_b128 v[60:63], v5 offset:20480
  v_mfma_f32_16x16x128_f8f6f4 acc[96:99], v[28:35], v[108:115], acc[96:99] cbsz:0 blgp:0
  v_mfma_f32_16x16x128_f8f6f4 acc[100:103], v[28:35], v[116:123], acc[100:103] cbsz:0 blgp:0
  ds_read_b128 v[64:67], v6 offset:20480
  v_mfma_f32_16x16x128_f8f6f4 acc[104:107], v[28:35], v[124:131], acc[104:107] cbsz:0 blgp:0
  s_add_u32 m0, s20, 0x13000
  v_mfma_f32_16x16x128_f8f6f4 acc[108:111], v[28:35], v[132:139], acc[108:111] cbsz:0 blgp:0
  buffer_load_dwordx4 v4, s[8:11], s18 offen lds
  s_add_u32 s18, s18, 0x80
  ds_read_b128 v[68:71], v5 offset:22528
  v_mfma_f32_16x16x128_f8f6f4 acc[112:115], v[36:43], v[108:115], acc[112:115] cbsz:0 blgp:0
  v_mfma_f32_16x16x128_f8f6f4 acc[116:119], v[36:43], v[116:123], acc[116:119] cbsz:0 blgp:0
  ds_read_b128 v[72:75], v6 offset:22528
  v_mfma_f32_16x16x128_f8f6f4 acc[120:123], v[36:43], v[124:131], acc[120:123] cbsz:0 blgp:0
  v_mfma_f32_16x16x128_f8f6f4 acc[124:127], v[36:43], v[132:139], acc[124:127] cbsz:0 blgp:0
  s_waitcnt lgkmcnt(0) & vmcnt(16)
  s_barrier
  v_mfma_f32_16x16x128_f8f6f4 acc[128:131], v[44:51], v[76:83], acc[128:131] cbsz:0 blgp:0
  s_add_u32 m0, s20, 0x14000
  v_mfma_f32_16x16x128_f8f6f4 acc[132:135], v[44:51], v[84:91], acc[132:135] cbsz:0 blgp:0
  buffer_load_dwordx4 v1, s[8:11], s19 offen lds
  ds_read_b128 v[12:15], v5 offset:32768
  v_mfma_f32_16x16x128_f8f6f4 acc[136:139], v[44:51], v[92:99], acc[136:139] cbsz:0 blgp:0
  ds_read_b128 v[16:19], v6 offset:32768
  s_add_u32 m0, s20, 0x15000
  v_mfma_f32_16x16x128_f8f6f4 acc[140:143], v[44:51], v[100:107], acc[140:143] cbsz:0 blgp:0
  buffer_load_dwordx4 v2, s[8:11], s19 offen lds
  ds_read_b128 v[20:23], v5 offset:34816
  v_mfma_f32_16x16x128_f8f6f4 acc[144:147], v[52:59], v[76:83], acc[144:147] cbsz:0 blgp:0
  v_mfma_f32_16x16x128_f8f6f4 acc[148:151], v[52:59], v[84:91], acc[148:151] cbsz:0 blgp:0
  ds_read_b128 v[24:27], v6 offset:34816
  v_mfma_f32_16x16x128_f8f6f4 acc[152:155], v[52:59], v[92:99], acc[152:155] cbsz:0 blgp:0
  s_add_u32 m0, s20, 0x16000
  v_mfma_f32_16x16x128_f8f6f4 acc[156:159], v[52:59], v[100:107], acc[156:159] cbsz:0 blgp:0
  buffer_load_dwordx4 v3, s[8:11], s19 offen lds
  ds_read_b128 v[28:31], v5 offset:36864
  v_mfma_f32_16x16x128_f8f6f4 acc[160:163], v[60:67], v[76:83], acc[160:163] cbsz:0 blgp:0
  v_mfma_f32_16x16x128_f8f6f4 acc[164:167], v[60:67], v[84:91], acc[164:167] cbsz:0 blgp:0
  ds_read_b128 v[32:35], v6 offset:36864
  v_mfma_f32_16x16x128_f8f6f4 acc[168:171], v[60:67], v[92:99], acc[168:171] cbsz:0 blgp:0
  s_add_u32 m0, s20, 0x17000
  v_mfma_f32_16x16x128_f8f6f4 acc[172:175], v[60:67], v[100:107], acc[172:175] cbsz:0 blgp:0
  buffer_load_dwordx4 v4, s[8:11], s19 offen lds
  s_add_u32 s19, s19, 0x80
  ds_read_b128 v[36:39], v5 offset:38912
  v_mfma_f32_16x16x128_f8f6f4 acc[176:179], v[68:75], v[76:83], acc[176:179] cbsz:0 blgp:0
  v_mfma_f32_16x16x128_f8f6f4 acc[180:183], v[68:75], v[84:91], acc[180:183] cbsz:0 blgp:0
  ds_read_b128 v[40:43], v6 offset:38912
  v_mfma_f32_16x16x128_f8f6f4 acc[184:187], v[68:75], v[92:99], acc[184:187] cbsz:0 blgp:0
  v_mfma_f32_16x16x128_f8f6f4 acc[188:191], v[68:75], v[100:107], acc[188:191] cbsz:0 blgp:0
  v_mfma_f32_16x16x128_f8f6f4 acc[192:195], v[44:51], v[108:115], acc[192:195] cbsz:0 blgp:0
  s_add_u32 m0, s20, 0x4000
  v_mfma_f32_16x16x128_f8f6f4 acc[196:199], v[44:51], v[116:123], acc[196:199] cbsz:0 blgp:0
  buffer_load_dwordx4 v1, s[4:7], s17 offen lds
  ds_read_b128 v[76:79], v7 offset:32768
  v_mfma_f32_16x16x128_f8f6f4 acc[200:203], v[44:51], v[124:131], acc[200:203] cbsz:0 blgp:0
  ds_read_b128 v[80:83], v8 offset:32768
  s_add_u32 m0, s20, 0x5000
  v_mfma_f32_16x16x128_f8f6f4 acc[204:207], v[44:51], v[132:139], acc[204:207] cbsz:0 blgp:0
  buffer_load_dwordx4 v2, s[4:7], s17 offen lds
  ds_read_b128 v[84:87], v7 offset:34816
  v_mfma_f32_16x16x128_f8f6f4 acc[208:211], v[52:59], v[108:115], acc[208:211] cbsz:0 blgp:0
  v_mfma_f32_16x16x128_f8f6f4 acc[212:215], v[52:59], v[116:123], acc[212:215] cbsz:0 blgp:0
  ds_read_b128 v[88:91], v8 offset:34816
  v_mfma_f32_16x16x128_f8f6f4 acc[216:219], v[52:59], v[124:131], acc[216:219] cbsz:0 blgp:0
  s_add_u32 m0, s20, 0x6000
  v_mfma_f32_16x16x128_f8f6f4 acc[220:223], v[52:59], v[132:139], acc[220:223] cbsz:0 blgp:0
  buffer_load_dwordx4 v3, s[4:7], s17 offen lds
  ds_read_b128 v[92:95], v7 offset:36864
  v_mfma_f32_16x16x128_f8f6f4 acc[224:227], v[60:67], v[108:115], acc[224:227] cbsz:0 blgp:0
  v_mfma_f32_16x16x128_f8f6f4 acc[228:231], v[60:67], v[116:123], acc[228:231] cbsz:0 blgp:0
  ds_read_b128 v[96:99], v8 offset:36864
  v_mfma_f32_16x16x128_f8f6f4 acc[232:235], v[60:67], v[124:131], acc[232:235] cbsz:0 blgp:0
  s_add_u32 m0, s20, 0x7000
  v_mfma_f32_16x16x128_f8f6f4 acc[236:239], v[60:67], v[132:139], acc[236:239] cbsz:0 blgp:0
  buffer_load_dwordx4 v4, s[4:7], s17 offen lds
  s_add_u32 s17, s17, 0x80
  ds_read_b128 v[100:103], v7 offset:38912
  v_mfma_f32_16x16x128_f8f6f4 acc[240:243], v[68:75], v[108:115], acc[240:243] cbsz:0 blgp:0
  v_mfma_f32_16x16x128_f8f6f4 acc[244:247], v[68:75], v[116:123], acc[244:247] cbsz:0 blgp:0
  ds_read_b128 v[104:107], v8 offset:38912
  v_mfma_f32_16x16x128_f8f6f4 acc[248:251], v[68:75], v[124:131], acc[248:251] cbsz:0 blgp:0
  v_mfma_f32_16x16x128_f8f6f4 acc[252:255], v[68:75], v[132:139], acc[252:255] cbsz:0 blgp:0
  s_waitcnt lgkmcnt(0) & vmcnt(16)
  s_barrier
  v_mfma_f32_16x16x128_f8f6f4 acc[0:3], v[12:19], v[76:83], acc[0:3] cbsz:0 blgp:0
  s_add_u32 m0, s20, 0x8000
  v_mfma_f32_16x16x128_f8f6f4 acc[4:7], v[12:19], v[84:91], acc[4:7] cbsz:0 blgp:0
  buffer_load_dwordx4 v1, s[4:7], s16 offen lds
  ds_read_b128 v[108:111], v7 offset:49152
  v_mfma_f32_16x16x128_f8f6f4 acc[8:11], v[12:19], v[92:99], acc[8:11] cbsz:0 blgp:0
  ds_read_b128 v[112:115], v8 offset:49152
  s_add_u32 m0, s20, 0x9000
  v_mfma_f32_16x16x128_f8f6f4 acc[12:15], v[12:19], v[100:107], acc[12:15] cbsz:0 blgp:0
  buffer_load_dwordx4 v2, s[4:7], s16 offen lds
  ds_read_b128 v[116:119], v7 offset:51200
  v_mfma_f32_16x16x128_f8f6f4 acc[16:19], v[20:27], v[76:83], acc[16:19] cbsz:0 blgp:0
  v_mfma_f32_16x16x128_f8f6f4 acc[20:23], v[20:27], v[84:91], acc[20:23] cbsz:0 blgp:0
  ds_read_b128 v[120:123], v8 offset:51200
  v_mfma_f32_16x16x128_f8f6f4 acc[24:27], v[20:27], v[92:99], acc[24:27] cbsz:0 blgp:0
  s_add_u32 m0, s20, 0xa000
  v_mfma_f32_16x16x128_f8f6f4 acc[28:31], v[20:27], v[100:107], acc[28:31] cbsz:0 blgp:0
  buffer_load_dwordx4 v3, s[4:7], s16 offen lds
  ds_read_b128 v[124:127], v7 offset:53248
  v_mfma_f32_16x16x128_f8f6f4 acc[32:35], v[28:35], v[76:83], acc[32:35] cbsz:0 blgp:0
  v_mfma_f32_16x16x128_f8f6f4 acc[36:39], v[28:35], v[84:91], acc[36:39] cbsz:0 blgp:0
  ds_read_b128 v[128:131], v8 offset:53248
  v_mfma_f32_16x16x128_f8f6f4 acc[40:43], v[28:35], v[92:99], acc[40:43] cbsz:0 blgp:0
  s_add_u32 m0, s20, 0xb000
  v_mfma_f32_16x16x128_f8f6f4 acc[44:47], v[28:35], v[100:107], acc[44:47] cbsz:0 blgp:0
  buffer_load_dwordx4 v4, s[4:7], s16 offen lds
  s_add_u32 s16, s16, 0x80
  ds_read_b128 v[132:135], v7 offset:55296
  v_mfma_f32_16x16x128_f8f6f4 acc[48:51], v[36:43], v[76:83], acc[48:51] cbsz:0 blgp:0
  v_mfma_f32_16x16x128_f8f6f4 acc[52:55], v[36:43], v[84:91], acc[52:55] cbsz:0 blgp:0
  ds_read_b128 v[136:139], v8 offset:55296
  v_mfma_f32_16x16x128_f8f6f4 acc[56:59], v[36:43], v[92:99], acc[56:59] cbsz:0 blgp:0
  v_mfma_f32_16x16x128_f8f6f4 acc[60:63], v[36:43], v[100:107], acc[60:63] cbsz:0 blgp:0
  s_waitcnt lgkmcnt(0)
  v_mfma_f32_16x16x128_f8f6f4 acc[64:67], v[12:19], v[108:115], acc[64:67] cbsz:0 blgp:0
  s_add_u32 m0, s20, 0x18000
  v_mfma_f32_16x16x128_f8f6f4 acc[68:71], v[12:19], v[116:123], acc[68:71] cbsz:0 blgp:0
  buffer_load_dwordx4 v1, s[8:11], s18 offen lds
  ds_read_b128 v[44:47], v5 offset:49152
  v_mfma_f32_16x16x128_f8f6f4 acc[72:75], v[12:19], v[124:131], acc[72:75] cbsz:0 blgp:0
  ds_read_b128 v[48:51], v6 offset:49152
  s_add_u32 m0, s20, 0x19000
  v_mfma_f32_16x16x128_f8f6f4 acc[76:79], v[12:19], v[132:139], acc[76:79] cbsz:0 blgp:0
  buffer_load_dwordx4 v2, s[8:11], s18 offen lds
  ds_read_b128 v[52:55], v5 offset:51200
  v_mfma_f32_16x16x128_f8f6f4 acc[80:83], v[20:27], v[108:115], acc[80:83] cbsz:0 blgp:0
  v_mfma_f32_16x16x128_f8f6f4 acc[84:87], v[20:27], v[116:123], acc[84:87] cbsz:0 blgp:0
  ds_read_b128 v[56:59], v6 offset:51200
  v_mfma_f32_16x16x128_f8f6f4 acc[88:91], v[20:27], v[124:131], acc[88:91] cbsz:0 blgp:0
  s_add_u32 m0, s20, 0x1a000
  v_mfma_f32_16x16x128_f8f6f4 acc[92:95], v[20:27], v[132:139], acc[92:95] cbsz:0 blgp:0
  buffer_load_dwordx4 v3, s[8:11], s18 offen lds
  ds_read_b128 v[60:63], v5 offset:53248
  v_mfma_f32_16x16x128_f8f6f4 acc[96:99], v[28:35], v[108:115], acc[96:99] cbsz:0 blgp:0
  v_mfma_f32_16x16x128_f8f6f4 acc[100:103], v[28:35], v[116:123], acc[100:103] cbsz:0 blgp:0
  ds_read_b128 v[64:67], v6 offset:53248
  v_mfma_f32_16x16x128_f8f6f4 acc[104:107], v[28:35], v[124:131], acc[104:107] cbsz:0 blgp:0
  s_add_u32 m0, s20, 0x1b000
  v_mfma_f32_16x16x128_f8f6f4 acc[108:111], v[28:35], v[132:139], acc[108:111] cbsz:0 blgp:0
  buffer_load_dwordx4 v4, s[8:11], s18 offen lds
  s_add_u32 s18, s18, 0x80
  ds_read_b128 v[68:71], v5 offset:55296
  v_mfma_f32_16x16x128_f8f6f4 acc[112:115], v[36:43], v[108:115], acc[112:115] cbsz:0 blgp:0
  v_mfma_f32_16x16x128_f8f6f4 acc[116:119], v[36:43], v[116:123], acc[116:119] cbsz:0 blgp:0
  ds_read_b128 v[72:75], v6 offset:55296
  v_mfma_f32_16x16x128_f8f6f4 acc[120:123], v[36:43], v[124:131], acc[120:123] cbsz:0 blgp:0
  v_mfma_f32_16x16x128_f8f6f4 acc[124:127], v[36:43], v[132:139], acc[124:127] cbsz:0 blgp:0
  s_waitcnt lgkmcnt(0) & vmcnt(16)
  s_barrier
  v_mfma_f32_16x16x128_f8f6f4 acc[128:131], v[44:51], v[76:83], acc[128:131] cbsz:0 blgp:0
  s_add_u32 m0, s20, 0x1c000
  v_mfma_f32_16x16x128_f8f6f4 acc[132:135], v[44:51], v[84:91], acc[132:135] cbsz:0 blgp:0
  buffer_load_dwordx4 v1, s[8:11], s19 offen lds
  ds_read_b128 v[12:15], v5 offset:0
  v_mfma_f32_16x16x128_f8f6f4 acc[136:139], v[44:51], v[92:99], acc[136:139] cbsz:0 blgp:0
  ds_read_b128 v[16:19], v6 offset:0
  s_add_u32 m0, s20, 0x1d000
  v_mfma_f32_16x16x128_f8f6f4 acc[140:143], v[44:51], v[100:107], acc[140:143] cbsz:0 blgp:0
  buffer_load_dwordx4 v2, s[8:11], s19 offen lds
  ds_read_b128 v[20:23], v5 offset:2048
  v_mfma_f32_16x16x128_f8f6f4 acc[144:147], v[52:59], v[76:83], acc[144:147] cbsz:0 blgp:0
  v_mfma_f32_16x16x128_f8f6f4 acc[148:151], v[52:59], v[84:91], acc[148:151] cbsz:0 blgp:0
  ds_read_b128 v[24:27], v6 offset:2048
  v_mfma_f32_16x16x128_f8f6f4 acc[152:155], v[52:59], v[92:99], acc[152:155] cbsz:0 blgp:0
  s_add_u32 m0, s20, 0x1e000
  v_mfma_f32_16x16x128_f8f6f4 acc[156:159], v[52:59], v[100:107], acc[156:159] cbsz:0 blgp:0
  buffer_load_dwordx4 v3, s[8:11], s19 offen lds
  ds_read_b128 v[28:31], v5 offset:4096
  v_mfma_f32_16x16x128_f8f6f4 acc[160:163], v[60:67], v[76:83], acc[160:163] cbsz:0 blgp:0
  v_mfma_f32_16x16x128_f8f6f4 acc[164:167], v[60:67], v[84:91], acc[164:167] cbsz:0 blgp:0
  ds_read_b128 v[32:35], v6 offset:4096
  v_mfma_f32_16x16x128_f8f6f4 acc[168:171], v[60:67], v[92:99], acc[168:171] cbsz:0 blgp:0
  s_add_u32 m0, s20, 0x1f000
  v_mfma_f32_16x16x128_f8f6f4 acc[172:175], v[60:67], v[100:107], acc[172:175] cbsz:0 blgp:0
  buffer_load_dwordx4 v4, s[8:11], s19 offen lds
  s_add_u32 s19, s19, 0x80
  ds_read_b128 v[36:39], v5 offset:6144
  v_mfma_f32_16x16x128_f8f6f4 acc[176:179], v[68:75], v[76:83], acc[176:179] cbsz:0 blgp:0
  v_mfma_f32_16x16x128_f8f6f4 acc[180:183], v[68:75], v[84:91], acc[180:183] cbsz:0 blgp:0
  ds_read_b128 v[40:43], v6 offset:6144
  v_mfma_f32_16x16x128_f8f6f4 acc[184:187], v[68:75], v[92:99], acc[184:187] cbsz:0 blgp:0
  v_mfma_f32_16x16x128_f8f6f4 acc[188:191], v[68:75], v[100:107], acc[188:191] cbsz:0 blgp:0
  v_mfma_f32_16x16x128_f8f6f4 acc[192:195], v[44:51], v[108:115], acc[192:195] cbsz:0 blgp:0
  s_add_u32 m0, s20, 0xc000
  v_mfma_f32_16x16x128_f8f6f4 acc[196:199], v[44:51], v[116:123], acc[196:199] cbsz:0 blgp:0
  buffer_load_dwordx4 v1, s[4:7], s17 offen lds
  ds_read_b128 v[76:79], v7 offset:0
  v_mfma_f32_16x16x128_f8f6f4 acc[200:203], v[44:51], v[124:131], acc[200:203] cbsz:0 blgp:0
  ds_read_b128 v[80:83], v8 offset:0
  s_add_u32 m0, s20, 0xd000
  v_mfma_f32_16x16x128_f8f6f4 acc[204:207], v[44:51], v[132:139], acc[204:207] cbsz:0 blgp:0
  buffer_load_dwordx4 v2, s[4:7], s17 offen lds
  ds_read_b128 v[84:87], v7 offset:2048
  v_mfma_f32_16x16x128_f8f6f4 acc[208:211], v[52:59], v[108:115], acc[208:211] cbsz:0 blgp:0
  v_mfma_f32_16x16x128_f8f6f4 acc[212:215], v[52:59], v[116:123], acc[212:215] cbsz:0 blgp:0
  ds_read_b128 v[88:91], v8 offset:2048
  v_mfma_f32_16x16x128_f8f6f4 acc[216:219], v[52:59], v[124:131], acc[216:219] cbsz:0 blgp:0
  s_add_u32 m0, s20, 0xe000
  v_mfma_f32_16x16x128_f8f6f4 acc[220:223], v[52:59], v[132:139], acc[220:223] cbsz:0 blgp:0
  buffer_load_dwordx4 v3, s[4:7], s17 offen lds
  ds_read_b128 v[92:95], v7 offset:4096
  v_mfma_f32_16x16x128_f8f6f4 acc[224:227], v[60:67], v[108:115], acc[224:227] cbsz:0 blgp:0
  v_mfma_f32_16x16x128_f8f6f4 acc[228:231], v[60:67], v[116:123], acc[228:231] cbsz:0 blgp:0
  ds_read_b128 v[96:99], v8 offset:4096
  v_mfma_f32_16x16x128_f8f6f4 acc[232:235], v[60:67], v[124:131], acc[232:235] cbsz:0 blgp:0
  s_add_u32 m0, s20, 0xf000
  v_mfma_f32_16x16x128_f8f6f4 acc[236:239], v[60:67], v[132:139], acc[236:239] cbsz:0 blgp:0
  buffer_load_dwordx4 v4, s[4:7], s17 offen lds
  s_add_u32 s17, s17, 0x80
  ds_read_b128 v[100:103], v7 offset:6144
  v_mfma_f32_16x16x128_f8f6f4 acc[240:243], v[68:75], v[108:115], acc[240:243] cbsz:0 blgp:0
  v_mfma_f32_16x16x128_f8f6f4 acc[244:247], v[68:75], v[116:123], acc[244:247] cbsz:0 blgp:0
  ds_read_b128 v[104:107], v8 offset:6144
  v_mfma_f32_16x16x128_f8f6f4 acc[248:251], v[68:75], v[124:131], acc[248:251] cbsz:0 blgp:0
  v_mfma_f32_16x16x128_f8f6f4 acc[252:255], v[68:75], v[132:139], acc[252:255] cbsz:0 blgp:0
  s_sub_u32 s0, s0, 0x1
  s_cmp_lg_u32 s0, 0x0
  s_cbranch_scc1 loop
  s_waitcnt lgkmcnt(0) & vmcnt(16)
  s_barrier
  ds_read_b128 v[108:111], v7 offset:16384
  ds_read_b128 v[112:115], v8 offset:16384
  ds_read_b128 v[116:119], v7 offset:18432
  ds_read_b128 v[120:123], v8 offset:18432
  ds_read_b128 v[124:127], v7 offset:20480
  ds_read_b128 v[128:131], v8 offset:20480
  ds_read_b128 v[132:135], v7 offset:22528
  ds_read_b128 v[136:139], v8 offset:22528
  v_mfma_f32_16x16x128_f8f6f4 acc[0:3], v[12:19], v[76:83], acc[0:3] cbsz:0 blgp:0
  v_mfma_f32_16x16x128_f8f6f4 acc[4:7], v[12:19], v[84:91], acc[4:7] cbsz:0 blgp:0
  v_mfma_f32_16x16x128_f8f6f4 acc[8:11], v[12:19], v[92:99], acc[8:11] cbsz:0 blgp:0
  v_mfma_f32_16x16x128_f8f6f4 acc[12:15], v[12:19], v[100:107], acc[12:15] cbsz:0 blgp:0
  v_mfma_f32_16x16x128_f8f6f4 acc[16:19], v[20:27], v[76:83], acc[16:19] cbsz:0 blgp:0
  v_mfma_f32_16x16x128_f8f6f4 acc[20:23], v[20:27], v[84:91], acc[20:23] cbsz:0 blgp:0
  v_mfma_f32_16x16x128_f8f6f4 acc[24:27], v[20:27], v[92:99], acc[24:27] cbsz:0 blgp:0
  v_mfma_f32_16x16x128_f8f6f4 acc[28:31], v[20:27], v[100:107], acc[28:31] cbsz:0 blgp:0
  v_mfma_f32_16x16x128_f8f6f4 acc[32:35], v[28:35], v[76:83], acc[32:35] cbsz:0 blgp:0
  v_mfma_f32_16x16x128_f8f6f4 acc[36:39], v[28:35], v[84:91], acc[36:39] cbsz:0 blgp:0
  v_mfma_f32_16x16x128_f8f6f4 acc[40:43], v[28:35], v[92:99], acc[40:43] cbsz:0 blgp:0
  v_mfma_f32_16x16x128_f8f6f4 acc[44:47], v[28:35], v[100:107], acc[44:47] cbsz:0 blgp:0
  v_mfma_f32_16x16x128_f8f6f4 acc[48:51], v[36:43], v[76:83], acc[48:51] cbsz:0 blgp:0
  v_mfma_f32_16x16x128_f8f6f4 acc[52:55], v[36:43], v[84:91], acc[52:55] cbsz:0 blgp:0
  v_mfma_f32_16x16x128_f8f6f4 acc[56:59], v[36:43], v[92:99], acc[56:59] cbsz:0 blgp:0
  v_mfma_f32_16x16x128_f8f6f4 acc[60:63], v[36:43], v[100:107], acc[60:63] cbsz:0 blgp:0
  s_waitcnt lgkmcnt(0)
  ds_read_b128 v[44:47], v5 offset:16384
  ds_read_b128 v[48:51], v6 offset:16384
  ds_read_b128 v[52:55], v5 offset:18432
  ds_read_b128 v[56:59], v6 offset:18432
  ds_read_b128 v[60:63], v5 offset:20480
  ds_read_b128 v[64:67], v6 offset:20480
  ds_read_b128 v[68:71], v5 offset:22528
  ds_read_b128 v[72:75], v6 offset:22528
  v_mfma_f32_16x16x128_f8f6f4 acc[64:67], v[12:19], v[108:115], acc[64:67] cbsz:0 blgp:0
  v_mfma_f32_16x16x128_f8f6f4 acc[68:71], v[12:19], v[116:123], acc[68:71] cbsz:0 blgp:0
  v_mfma_f32_16x16x128_f8f6f4 acc[72:75], v[12:19], v[124:131], acc[72:75] cbsz:0 blgp:0
  v_mfma_f32_16x16x128_f8f6f4 acc[76:79], v[12:19], v[132:139], acc[76:79] cbsz:0 blgp:0
  v_mfma_f32_16x16x128_f8f6f4 acc[80:83], v[20:27], v[108:115], acc[80:83] cbsz:0 blgp:0
  v_mfma_f32_16x16x128_f8f6f4 acc[84:87], v[20:27], v[116:123], acc[84:87] cbsz:0 blgp:0
  v_mfma_f32_16x16x128_f8f6f4 acc[88:91], v[20:27], v[124:131], acc[88:91] cbsz:0 blgp:0
  v_mfma_f32_16x16x128_f8f6f4 acc[92:95], v[20:27], v[132:139], acc[92:95] cbsz:0 blgp:0
  v_mfma_f32_16x16x128_f8f6f4 acc[96:99], v[28:35], v[108:115], acc[96:99] cbsz:0 blgp:0
  v_mfma_f32_16x16x128_f8f6f4 acc[100:103], v[28:35], v[116:123], acc[100:103] cbsz:0 blgp:0
  v_mfma_f32_16x16x128_f8f6f4 acc[104:107], v[28:35], v[124:131], acc[104:107] cbsz:0 blgp:0
  v_mfma_f32_16x16x128_f8f6f4 acc[108:111], v[28:35], v[132:139], acc[108:111] cbsz:0 blgp:0
  v_mfma_f32_16x16x128_f8f6f4 acc[112:115], v[36:43], v[108:115], acc[112:115] cbsz:0 blgp:0
  v_mfma_f32_16x16x128_f8f6f4 acc[116:119], v[36:43], v[116:123], acc[116:119] cbsz:0 blgp:0
  v_mfma_f32_16x16x128_f8f6f4 acc[120:123], v[36:43], v[124:131], acc[120:123] cbsz:0 blgp:0
  v_mfma_f32_16x16x128_f8f6f4 acc[124:127], v[36:43], v[132:139], acc[124:127] cbsz:0 blgp:0
  s_waitcnt lgkmcnt(0) & vmcnt(8)
  s_barrier
  ds_read_b128 v[12:15], v5 offset:32768
  ds_read_b128 v[16:19], v6 offset:32768
  ds_read_b128 v[20:23], v5 offset:34816
  ds_read_b128 v[24:27], v6 offset:34816
  ds_read_b128 v[28:31], v5 offset:36864
  ds_read_b128 v[32:35], v6 offset:36864
  ds_read_b128 v[36:39], v5 offset:38912
  ds_read_b128 v[40:43], v6 offset:38912
  v_mfma_f32_16x16x128_f8f6f4 acc[128:131], v[44:51], v[76:83], acc[128:131] cbsz:0 blgp:0
  v_mfma_f32_16x16x128_f8f6f4 acc[132:135], v[44:51], v[84:91], acc[132:135] cbsz:0 blgp:0
  v_mfma_f32_16x16x128_f8f6f4 acc[136:139], v[44:51], v[92:99], acc[136:139] cbsz:0 blgp:0
  v_mfma_f32_16x16x128_f8f6f4 acc[140:143], v[44:51], v[100:107], acc[140:143] cbsz:0 blgp:0
  v_mfma_f32_16x16x128_f8f6f4 acc[144:147], v[52:59], v[76:83], acc[144:147] cbsz:0 blgp:0
  v_mfma_f32_16x16x128_f8f6f4 acc[148:151], v[52:59], v[84:91], acc[148:151] cbsz:0 blgp:0
  v_mfma_f32_16x16x128_f8f6f4 acc[152:155], v[52:59], v[92:99], acc[152:155] cbsz:0 blgp:0
  v_mfma_f32_16x16x128_f8f6f4 acc[156:159], v[52:59], v[100:107], acc[156:159] cbsz:0 blgp:0
  v_mfma_f32_16x16x128_f8f6f4 acc[160:163], v[60:67], v[76:83], acc[160:163] cbsz:0 blgp:0
  v_mfma_f32_16x16x128_f8f6f4 acc[164:167], v[60:67], v[84:91], acc[164:167] cbsz:0 blgp:0
  v_mfma_f32_16x16x128_f8f6f4 acc[168:171], v[60:67], v[92:99], acc[168:171] cbsz:0 blgp:0
  v_mfma_f32_16x16x128_f8f6f4 acc[172:175], v[60:67], v[100:107], acc[172:175] cbsz:0 blgp:0
  v_mfma_f32_16x16x128_f8f6f4 acc[176:179], v[68:75], v[76:83], acc[176:179] cbsz:0 blgp:0
  v_mfma_f32_16x16x128_f8f6f4 acc[180:183], v[68:75], v[84:91], acc[180:183] cbsz:0 blgp:0
  v_mfma_f32_16x16x128_f8f6f4 acc[184:187], v[68:75], v[92:99], acc[184:187] cbsz:0 blgp:0
  v_mfma_f32_16x16x128_f8f6f4 acc[188:191], v[68:75], v[100:107], acc[188:191] cbsz:0 blgp:0
  ds_read_b128 v[76:79], v7 offset:32768
  ds_read_b128 v[80:83], v8 offset:32768
  ds_read_b128 v[84:87], v7 offset:34816
  ds_read_b128 v[88:91], v8 offset:34816
  ds_read_b128 v[92:95], v7 offset:36864
  ds_read_b128 v[96:99], v8 offset:36864
  ds_read_b128 v[100:103], v7 offset:38912
  ds_read_b128 v[104:107], v8 offset:38912
  v_mfma_f32_16x16x128_f8f6f4 acc[192:195], v[44:51], v[108:115], acc[192:195] cbsz:0 blgp:0
  v_mfma_f32_16x16x128_f8f6f4 acc[196:199], v[44:51], v[116:123], acc[196:199] cbsz:0 blgp:0
  v_mfma_f32_16x16x128_f8f6f4 acc[200:203], v[44:51], v[124:131], acc[200:203] cbsz:0 blgp:0
  v_mfma_f32_16x16x128_f8f6f4 acc[204:207], v[44:51], v[132:139], acc[204:207] cbsz:0 blgp:0
  v_mfma_f32_16x16x128_f8f6f4 acc[208:211], v[52:59], v[108:115], acc[208:211] cbsz:0 blgp:0
  v_mfma_f32_16x16x128_f8f6f4 acc[212:215], v[52:59], v[116:123], acc[212:215] cbsz:0 blgp:0
  v_mfma_f32_16x16x128_f8f6f4 acc[216:219], v[52:59], v[124:131], acc[216:219] cbsz:0 blgp:0
  v_mfma_f32_16x16x128_f8f6f4 acc[220:223], v[52:59], v[132:139], acc[220:223] cbsz:0 blgp:0
  v_mfma_f32_16x16x128_f8f6f4 acc[224:227], v[60:67], v[108:115], acc[224:227] cbsz:0 blgp:0
  v_mfma_f32_16x16x128_f8f6f4 acc[228:231], v[60:67], v[116:123], acc[228:231] cbsz:0 blgp:0
  v_mfma_f32_16x16x128_f8f6f4 acc[232:235], v[60:67], v[124:131], acc[232:235] cbsz:0 blgp:0
  v_mfma_f32_16x16x128_f8f6f4 acc[236:239], v[60:67], v[132:139], acc[236:239] cbsz:0 blgp:0
  v_mfma_f32_16x16x128_f8f6f4 acc[240:243], v[68:75], v[108:115], acc[240:243] cbsz:0 blgp:0
  v_mfma_f32_16x16x128_f8f6f4 acc[244:247], v[68:75], v[116:123], acc[244:247] cbsz:0 blgp:0
  v_mfma_f32_16x16x128_f8f6f4 acc[248:251], v[68:75], v[124:131], acc[248:251] cbsz:0 blgp:0
  v_mfma_f32_16x16x128_f8f6f4 acc[252:255], v[68:75], v[132:139], acc[252:255] cbsz:0 blgp:0
  s_waitcnt lgkmcnt(0) & vmcnt(0)
  s_barrier
  ds_read_b128 v[108:111], v7 offset:49152
  ds_read_b128 v[112:115], v8 offset:49152
  ds_read_b128 v[116:119], v7 offset:51200
  ds_read_b128 v[120:123], v8 offset:51200
  ds_read_b128 v[124:127], v7 offset:53248
  ds_read_b128 v[128:131], v8 offset:53248
  ds_read_b128 v[132:135], v7 offset:55296
  ds_read_b128 v[136:139], v8 offset:55296
  v_mfma_f32_16x16x128_f8f6f4 acc[0:3], v[12:19], v[76:83], acc[0:3] cbsz:0 blgp:0
  v_mfma_f32_16x16x128_f8f6f4 acc[4:7], v[12:19], v[84:91], acc[4:7] cbsz:0 blgp:0
  v_mfma_f32_16x16x128_f8f6f4 acc[8:11], v[12:19], v[92:99], acc[8:11] cbsz:0 blgp:0
  v_mfma_f32_16x16x128_f8f6f4 acc[12:15], v[12:19], v[100:107], acc[12:15] cbsz:0 blgp:0
  v_mfma_f32_16x16x128_f8f6f4 acc[16:19], v[20:27], v[76:83], acc[16:19] cbsz:0 blgp:0
  v_mfma_f32_16x16x128_f8f6f4 acc[20:23], v[20:27], v[84:91], acc[20:23] cbsz:0 blgp:0
  v_mfma_f32_16x16x128_f8f6f4 acc[24:27], v[20:27], v[92:99], acc[24:27] cbsz:0 blgp:0
  v_mfma_f32_16x16x128_f8f6f4 acc[28:31], v[20:27], v[100:107], acc[28:31] cbsz:0 blgp:0
  v_mfma_f32_16x16x128_f8f6f4 acc[32:35], v[28:35], v[76:83], acc[32:35] cbsz:0 blgp:0
  v_mfma_f32_16x16x128_f8f6f4 acc[36:39], v[28:35], v[84:91], acc[36:39] cbsz:0 blgp:0
  v_mfma_f32_16x16x128_f8f6f4 acc[40:43], v[28:35], v[92:99], acc[40:43] cbsz:0 blgp:0
  v_mfma_f32_16x16x128_f8f6f4 acc[44:47], v[28:35], v[100:107], acc[44:47] cbsz:0 blgp:0
  v_mfma_f32_16x16x128_f8f6f4 acc[48:51], v[36:43], v[76:83], acc[48:51] cbsz:0 blgp:0
  v_mfma_f32_16x16x128_f8f6f4 acc[52:55], v[36:43], v[84:91], acc[52:55] cbsz:0 blgp:0
  v_mfma_f32_16x16x128_f8f6f4 acc[56:59], v[36:43], v[92:99], acc[56:59] cbsz:0 blgp:0
  v_mfma_f32_16x16x128_f8f6f4 acc[60:63], v[36:43], v[100:107], acc[60:63] cbsz:0 blgp:0
  s_waitcnt lgkmcnt(0)
  ds_read_b128 v[44:47], v5 offset:49152
  ds_read_b128 v[48:51], v6 offset:49152
  ds_read_b128 v[52:55], v5 offset:51200
  ds_read_b128 v[56:59], v6 offset:51200
  ds_read_b128 v[60:63], v5 offset:53248
  ds_read_b128 v[64:67], v6 offset:53248
  ds_read_b128 v[68:71], v5 offset:55296
  ds_read_b128 v[72:75], v6 offset:55296
  v_mfma_f32_16x16x128_f8f6f4 acc[64:67], v[12:19], v[108:115], acc[64:67] cbsz:0 blgp:0
  v_mfma_f32_16x16x128_f8f6f4 acc[68:71], v[12:19], v[116:123], acc[68:71] cbsz:0 blgp:0
  v_mfma_f32_16x16x128_f8f6f4 acc[72:75], v[12:19], v[124:131], acc[72:75] cbsz:0 blgp:0
  v_mfma_f32_16x16x128_f8f6f4 acc[76:79], v[12:19], v[132:139], acc[76:79] cbsz:0 blgp:0
  v_mfma_f32_16x16x128_f8f6f4 acc[80:83], v[20:27], v[108:115], acc[80:83] cbsz:0 blgp:0
  v_mfma_f32_16x16x128_f8f6f4 acc[84:87], v[20:27], v[116:123], acc[84:87] cbsz:0 blgp:0
  v_mfma_f32_16x16x128_f8f6f4 acc[88:91], v[20:27], v[124:131], acc[88:91] cbsz:0 blgp:0
  v_mfma_f32_16x16x128_f8f6f4 acc[92:95], v[20:27], v[132:139], acc[92:95] cbsz:0 blgp:0
  v_mfma_f32_16x16x128_f8f6f4 acc[96:99], v[28:35], v[108:115], acc[96:99] cbsz:0 blgp:0
  v_mfma_f32_16x16x128_f8f6f4 acc[100:103], v[28:35], v[116:123], acc[100:103] cbsz:0 blgp:0
  v_mfma_f32_16x16x128_f8f6f4 acc[104:107], v[28:35], v[124:131], acc[104:107] cbsz:0 blgp:0
  v_mfma_f32_16x16x128_f8f6f4 acc[108:111], v[28:35], v[132:139], acc[108:111] cbsz:0 blgp:0
  v_mfma_f32_16x16x128_f8f6f4 acc[112:115], v[36:43], v[108:115], acc[112:115] cbsz:0 blgp:0
  v_mfma_f32_16x16x128_f8f6f4 acc[116:119], v[36:43], v[116:123], acc[116:119] cbsz:0 blgp:0
  v_mfma_f32_16x16x128_f8f6f4 acc[120:123], v[36:43], v[124:131], acc[120:123] cbsz:0 blgp:0
  v_mfma_f32_16x16x128_f8f6f4 acc[124:127], v[36:43], v[132:139], acc[124:127] cbsz:0 blgp:0
  s_waitcnt lgkmcnt(0)
  v_mfma_f32_16x16x128_f8f6f4 acc[128:131], v[44:51], v[76:83], acc[128:131] cbsz:0 blgp:0
  v_mfma_f32_16x16x128_f8f6f4 acc[132:135], v[44:51], v[84:91], acc[132:135] cbsz:0 blgp:0
  v_mfma_f32_16x16x128_f8f6f4 acc[136:139], v[44:51], v[92:99], acc[136:139] cbsz:0 blgp:0
  v_mfma_f32_16x16x128_f8f6f4 acc[140:143], v[44:51], v[100:107], acc[140:143] cbsz:0 blgp:0
  v_mfma_f32_16x16x128_f8f6f4 acc[144:147], v[52:59], v[76:83], acc[144:147] cbsz:0 blgp:0
  v_mfma_f32_16x16x128_f8f6f4 acc[148:151], v[52:59], v[84:91], acc[148:151] cbsz:0 blgp:0
  v_mfma_f32_16x16x128_f8f6f4 acc[152:155], v[52:59], v[92:99], acc[152:155] cbsz:0 blgp:0
  v_mfma_f32_16x16x128_f8f6f4 acc[156:159], v[52:59], v[100:107], acc[156:159] cbsz:0 blgp:0
  v_mfma_f32_16x16x128_f8f6f4 acc[160:163], v[60:67], v[76:83], acc[160:163] cbsz:0 blgp:0
  v_mfma_f32_16x16x128_f8f6f4 acc[164:167], v[60:67], v[84:91], acc[164:167] cbsz:0 blgp:0
  v_mfma_f32_16x16x128_f8f6f4 acc[168:171], v[60:67], v[92:99], acc[168:171] cbsz:0 blgp:0
  v_mfma_f32_16x16x128_f8f6f4 acc[172:175], v[60:67], v[100:107], acc[172:175] cbsz:0 blgp:0
  v_mfma_f32_16x16x128_f8f6f4 acc[176:179], v[68:75], v[76:83], acc[176:179] cbsz:0 blgp:0
  v_mfma_f32_16x16x128_f8f6f4 acc[180:183], v[68:75], v[84:91], acc[180:183] cbsz:0 blgp:0
  v_mfma_f32_16x16x128_f8f6f4 acc[184:187], v[68:75], v[92:99], acc[184:187] cbsz:0 blgp:0
  v_mfma_f32_16x16x128_f8f6f4 acc[188:191], v[68:75], v[100:107], acc[188:191] cbsz:0 blgp:0
  v_mfma_f32_16x16x128_f8f6f4 acc[192:195], v[44:51], v[108:115], acc[192:195] cbsz:0 blgp:0
  v_mfma_f32_16x16x128_f8f6f4 acc[196:199], v[44:51], v[116:123], acc[196:199] cbsz:0 blgp:0
  v_mfma_f32_16x16x128_f8f6f4 acc[200:203], v[44:51], v[124:131], acc[200:203] cbsz:0 blgp:0
  v_mfma_f32_16x16x128_f8f6f4 acc[204:207], v[44:51], v[132:139], acc[204:207] cbsz:0 blgp:0
  v_mfma_f32_16x16x128_f8f6f4 acc[208:211], v[52:59], v[108:115], acc[208:211] cbsz:0 blgp:0
  v_mfma_f32_16x16x128_f8f6f4 acc[212:215], v[52:59], v[116:123], acc[212:215] cbsz:0 blgp:0
  v_mfma_f32_16x16x128_f8f6f4 acc[216:219], v[52:59], v[124:131], acc[216:219] cbsz:0 blgp:0
  v_mfma_f32_16x16x128_f8f6f4 acc[220:223], v[52:59], v[132:139], acc[220:223] cbsz:0 blgp:0
  v_mfma_f32_16x16x128_f8f6f4 acc[224:227], v[60:67], v[108:115], acc[224:227] cbsz:0 blgp:0
  v_mfma_f32_16x16x128_f8f6f4 acc[228:231], v[60:67], v[116:123], acc[228:231] cbsz:0 blgp:0
  v_mfma_f32_16x16x128_f8f6f4 acc[232:235], v[60:67], v[124:131], acc[232:235] cbsz:0 blgp:0
  v_mfma_f32_16x16x128_f8f6f4 acc[236:239], v[60:67], v[132:139], acc[236:239] cbsz:0 blgp:0
  v_mfma_f32_16x16x128_f8f6f4 acc[240:243], v[68:75], v[108:115], acc[240:243] cbsz:0 blgp:0
  v_mfma_f32_16x16x128_f8f6f4 acc[244:247], v[68:75], v[116:123], acc[244:247] cbsz:0 blgp:0
  v_mfma_f32_16x16x128_f8f6f4 acc[248:251], v[68:75], v[124:131], acc[248:251] cbsz:0 blgp:0
  v_mfma_f32_16x16x128_f8f6f4 acc[252:255], v[68:75], v[132:139], acc[252:255] cbsz:0 blgp:0
  buffer_store_short_d16_hi acc0, v9, s[12:15], s3 offen offset:0
  buffer_store_short_d16_hi acc4, v9, s[12:15], s3 offen offset:32
  buffer_store_short_d16_hi acc8, v9, s[12:15], s3 offen offset:64
  buffer_store_short_d16_hi acc12, v9, s[12:15], s3 offen offset:96
  buffer_store_short_d16_hi acc64, v9, s[12:15], s3 offen offset:256
  buffer_store_short_d16_hi acc68, v9, s[12:15], s3 offen offset:288
  buffer_store_short_d16_hi acc72, v9, s[12:15], s3 offen offset:320
  buffer_store_short_d16_hi acc76, v9, s[12:15], s3 offen offset:352
  s_add_u32 s3, s3, 0x2000
  buffer_store_short_d16_hi acc1, v9, s[12:15], s3 offen offset:0
  buffer_store_short_d16_hi acc5, v9, s[12:15], s3 offen offset:32
  buffer_store_short_d16_hi acc9, v9, s[12:15], s3 offen offset:64
  buffer_store_short_d16_hi acc13, v9, s[12:15], s3 offen offset:96
  buffer_store_short_d16_hi acc65, v9, s[12:15], s3 offen offset:256
  buffer_store_short_d16_hi acc69, v9, s[12:15], s3 offen offset:288
  buffer_store_short_d16_hi acc73, v9, s[12:15], s3 offen offset:320
  buffer_store_short_d16_hi acc77, v9, s[12:15], s3 offen offset:352
  s_add_u32 s3, s3, 0x2000
  buffer_store_short_d16_hi acc2, v9, s[12:15], s3 offen offset:0
  buffer_store_short_d16_hi acc6, v9, s[12:15], s3 offen offset:32
  buffer_store_short_d16_hi acc10, v9, s[12:15], s3 offen offset:64
  buffer_store_short_d16_hi acc14, v9, s[12:15], s3 offen offset:96
  buffer_store_short_d16_hi acc66, v9, s[12:15], s3 offen offset:256
  buffer_store_short_d16_hi acc70, v9, s[12:15], s3 offen offset:288
  buffer_store_short_d16_hi acc74, v9, s[12:15], s3 offen offset:320
  buffer_store_short_d16_hi acc78, v9, s[12:15], s3 offen offset:352
  s_add_u32 s3, s3, 0x2000
  buffer_store_short_d16_hi acc3, v9, s[12:15], s3 offen offset:0
  buffer_store_short_d16_hi acc7, v9, s[12:15], s3 offen offset:32
  buffer_store_short_d16_hi acc11, v9, s[12:15], s3 offen offset:64
  buffer_store_short_d16_hi acc15, v9, s[12:15], s3 offen offset:96
  buffer_store_short_d16_hi acc67, v9, s[12:15], s3 offen offset:256
  buffer_store_short_d16_hi acc71, v9, s[12:15], s3 offen offset:288
  buffer_store_short_d16_hi acc75, v9, s[12:15], s3 offen offset:320
  buffer_store_short_d16_hi acc79, v9, s[12:15], s3 offen offset:352
  s_add_u32 s3, s3, 0x1a000
  buffer_store_short_d16_hi acc16, v9, s[12:15], s3 offen offset:0
  buffer_store_short_d16_hi acc20, v9, s[12:15], s3 offen offset:32
  buffer_store_short_d16_hi acc24, v9, s[12:15], s3 offen offset:64
  buffer_store_short_d16_hi acc28, v9, s[12:15], s3 offen offset:96
  buffer_store_short_d16_hi acc80, v9, s[12:15], s3 offen offset:256
  buffer_store_short_d16_hi acc84, v9, s[12:15], s3 offen offset:288
  buffer_store_short_d16_hi acc88, v9, s[12:15], s3 offen offset:320
  buffer_store_short_d16_hi acc92, v9, s[12:15], s3 offen offset:352
  s_add_u32 s3, s3, 0x2000
  buffer_store_short_d16_hi acc17, v9, s[12:15], s3 offen offset:0
  buffer_store_short_d16_hi acc21, v9, s[12:15], s3 offen offset:32
  buffer_store_short_d16_hi acc25, v9, s[12:15], s3 offen offset:64
  buffer_store_short_d16_hi acc29, v9, s[12:15], s3 offen offset:96
  buffer_store_short_d16_hi acc81, v9, s[12:15], s3 offen offset:256
  buffer_store_short_d16_hi acc85, v9, s[12:15], s3 offen offset:288
  buffer_store_short_d16_hi acc89, v9, s[12:15], s3 offen offset:320
  buffer_store_short_d16_hi acc93, v9, s[12:15], s3 offen offset:352
  s_add_u32 s3, s3, 0x2000
  buffer_store_short_d16_hi acc18, v9, s[12:15], s3 offen offset:0
  buffer_store_short_d16_hi acc22, v9, s[12:15], s3 offen offset:32
  buffer_store_short_d16_hi acc26, v9, s[12:15], s3 offen offset:64
  buffer_store_short_d16_hi acc30, v9, s[12:15], s3 offen offset:96
  buffer_store_short_d16_hi acc82, v9, s[12:15], s3 offen offset:256
  buffer_store_short_d16_hi acc86, v9, s[12:15], s3 offen offset:288
  buffer_store_short_d16_hi acc90, v9, s[12:15], s3 offen offset:320
  buffer_store_short_d16_hi acc94, v9, s[12:15], s3 offen offset:352
  s_add_u32 s3, s3, 0x2000
  buffer_store_short_d16_hi acc19, v9, s[12:15], s3 offen offset:0
  buffer_store_short_d16_hi acc23, v9, s[12:15], s3 offen offset:32
  buffer_store_short_d16_hi acc27, v9, s[12:15], s3 offen offset:64
  buffer_store_short_d16_hi acc31, v9, s[12:15], s3 offen offset:96
  buffer_store_short_d16_hi acc83, v9, s[12:15], s3 offen offset:256
  buffer_store_short_d16_hi acc87, v9, s[12:15], s3 offen offset:288
  buffer_store_short_d16_hi acc91, v9, s[12:15], s3 offen offset:320
  buffer_store_short_d16_hi acc95, v9, s[12:15], s3 offen offset:352
  s_add_u32 s3, s3, 0x1a000
  buffer_store_short_d16_hi acc32, v9, s[12:15], s3 offen offset:0
  buffer_store_short_d16_hi acc36, v9, s[12:15], s3 offen offset:32
  buffer_store_short_d16_hi acc40, v9, s[12:15], s3 offen offset:64
  buffer_store_short_d16_hi acc44, v9, s[12:15], s3 offen offset:96
  buffer_store_short_d16_hi acc96, v9, s[12:15], s3 offen offset:256
  buffer_store_short_d16_hi acc100, v9, s[12:15], s3 offen offset:288
  buffer_store_short_d16_hi acc104, v9, s[12:15], s3 offen offset:320
  buffer_store_short_d16_hi acc108, v9, s[12:15], s3 offen offset:352
  s_add_u32 s3, s3, 0x2000
  buffer_store_short_d16_hi acc33, v9, s[12:15], s3 offen offset:0
  buffer_store_short_d16_hi acc37, v9, s[12:15], s3 offen offset:32
  buffer_store_short_d16_hi acc41, v9, s[12:15], s3 offen offset:64
  buffer_store_short_d16_hi acc45, v9, s[12:15], s3 offen offset:96
  buffer_store_short_d16_hi acc97, v9, s[12:15], s3 offen offset:256
  buffer_store_short_d16_hi acc101, v9, s[12:15], s3 offen offset:288
  buffer_store_short_d16_hi acc105, v9, s[12:15], s3 offen offset:320
  buffer_store_short_d16_hi acc109, v9, s[12:15], s3 offen offset:352
  s_add_u32 s3, s3, 0x2000
  buffer_store_short_d16_hi acc34, v9, s[12:15], s3 offen offset:0
  buffer_store_short_d16_hi acc38, v9, s[12:15], s3 offen offset:32
  buffer_store_short_d16_hi acc42, v9, s[12:15], s3 offen offset:64
  buffer_store_short_d16_hi acc46, v9, s[12:15], s3 offen offset:96
  buffer_store_short_d16_hi acc98, v9, s[12:15], s3 offen offset:256
  buffer_store_short_d16_hi acc102, v9, s[12:15], s3 offen offset:288
  buffer_store_short_d16_hi acc106, v9, s[12:15], s3 offen offset:320
  buffer_store_short_d16_hi acc110, v9, s[12:15], s3 offen offset:352
  s_add_u32 s3, s3, 0x2000
  buffer_store_short_d16_hi acc35, v9, s[12:15], s3 offen offset:0
  buffer_store_short_d16_hi acc39, v9, s[12:15], s3 offen offset:32
  buffer_store_short_d16_hi acc43, v9, s[12:15], s3 offen offset:64
  buffer_store_short_d16_hi acc47, v9, s[12:15], s3 offen offset:96
  buffer_store_short_d16_hi acc99, v9, s[12:15], s3 offen offset:256
  buffer_store_short_d16_hi acc103, v9, s[12:15], s3 offen offset:288
  buffer_store_short_d16_hi acc107, v9, s[12:15], s3 offen offset:320
  buffer_store_short_d16_hi acc111, v9, s[12:15], s3 offen offset:352
  s_add_u32 s3, s3, 0x1a000
  buffer_store_short_d16_hi acc48, v9, s[12:15], s3 offen offset:0
  buffer_store_short_d16_hi acc52, v9, s[12:15], s3 offen offset:32
  buffer_store_short_d16_hi acc56, v9, s[12:15], s3 offen offset:64
  buffer_store_short_d16_hi acc60, v9, s[12:15], s3 offen offset:96
  buffer_store_short_d16_hi acc112, v9, s[12:15], s3 offen offset:256
  buffer_store_short_d16_hi acc116, v9, s[12:15], s3 offen offset:288
  buffer_store_short_d16_hi acc120, v9, s[12:15], s3 offen offset:320
  buffer_store_short_d16_hi acc124, v9, s[12:15], s3 offen offset:352
  s_add_u32 s3, s3, 0x2000
  buffer_store_short_d16_hi acc49, v9, s[12:15], s3 offen offset:0
  buffer_store_short_d16_hi acc53, v9, s[12:15], s3 offen offset:32
  buffer_store_short_d16_hi acc57, v9, s[12:15], s3 offen offset:64
  buffer_store_short_d16_hi acc61, v9, s[12:15], s3 offen offset:96
  buffer_store_short_d16_hi acc113, v9, s[12:15], s3 offen offset:256
  buffer_store_short_d16_hi acc117, v9, s[12:15], s3 offen offset:288
  buffer_store_short_d16_hi acc121, v9, s[12:15], s3 offen offset:320
  buffer_store_short_d16_hi acc125, v9, s[12:15], s3 offen offset:352
  s_add_u32 s3, s3, 0x2000
  buffer_store_short_d16_hi acc50, v9, s[12:15], s3 offen offset:0
  buffer_store_short_d16_hi acc54, v9, s[12:15], s3 offen offset:32
  buffer_store_short_d16_hi acc58, v9, s[12:15], s3 offen offset:64
  buffer_store_short_d16_hi acc62, v9, s[12:15], s3 offen offset:96
  buffer_store_short_d16_hi acc114, v9, s[12:15], s3 offen offset:256
  buffer_store_short_d16_hi acc118, v9, s[12:15], s3 offen offset:288
  buffer_store_short_d16_hi acc122, v9, s[12:15], s3 offen offset:320
  buffer_store_short_d16_hi acc126, v9, s[12:15], s3 offen offset:352
  s_add_u32 s3, s3, 0x2000
  buffer_store_short_d16_hi acc51, v9, s[12:15], s3 offen offset:0
  buffer_store_short_d16_hi acc55, v9, s[12:15], s3 offen offset:32
  buffer_store_short_d16_hi acc59, v9, s[12:15], s3 offen offset:64
  buffer_store_short_d16_hi acc63, v9, s[12:15], s3 offen offset:96
  buffer_store_short_d16_hi acc115, v9, s[12:15], s3 offen offset:256
  buffer_store_short_d16_hi acc119, v9, s[12:15], s3 offen offset:288
  buffer_store_short_d16_hi acc123, v9, s[12:15], s3 offen offset:320
  buffer_store_short_d16_hi acc127, v9, s[12:15], s3 offen offset:352
  s_add_u32 s3, s3, 0x9a000
  buffer_store_short_d16_hi acc128, v9, s[12:15], s3 offen offset:0
  buffer_store_short_d16_hi acc132, v9, s[12:15], s3 offen offset:32
  buffer_store_short_d16_hi acc136, v9, s[12:15], s3 offen offset:64
  buffer_store_short_d16_hi acc140, v9, s[12:15], s3 offen offset:96
  buffer_store_short_d16_hi acc192, v9, s[12:15], s3 offen offset:256
  buffer_store_short_d16_hi acc196, v9, s[12:15], s3 offen offset:288
  buffer_store_short_d16_hi acc200, v9, s[12:15], s3 offen offset:320
  buffer_store_short_d16_hi acc204, v9, s[12:15], s3 offen offset:352
  s_add_u32 s3, s3, 0x2000
  buffer_store_short_d16_hi acc129, v9, s[12:15], s3 offen offset:0
  buffer_store_short_d16_hi acc133, v9, s[12:15], s3 offen offset:32
  buffer_store_short_d16_hi acc137, v9, s[12:15], s3 offen offset:64
  buffer_store_short_d16_hi acc141, v9, s[12:15], s3 offen offset:96
  buffer_store_short_d16_hi acc193, v9, s[12:15], s3 offen offset:256
  buffer_store_short_d16_hi acc197, v9, s[12:15], s3 offen offset:288
  buffer_store_short_d16_hi acc201, v9, s[12:15], s3 offen offset:320
  buffer_store_short_d16_hi acc205, v9, s[12:15], s3 offen offset:352
  s_add_u32 s3, s3, 0x2000
  buffer_store_short_d16_hi acc130, v9, s[12:15], s3 offen offset:0
  buffer_store_short_d16_hi acc134, v9, s[12:15], s3 offen offset:32
  buffer_store_short_d16_hi acc138, v9, s[12:15], s3 offen offset:64
  buffer_store_short_d16_hi acc142, v9, s[12:15], s3 offen offset:96
  buffer_store_short_d16_hi acc194, v9, s[12:15], s3 offen offset:256
  buffer_store_short_d16_hi acc198, v9, s[12:15], s3 offen offset:288
  buffer_store_short_d16_hi acc202, v9, s[12:15], s3 offen offset:320
  buffer_store_short_d16_hi acc206, v9, s[12:15], s3 offen offset:352
  s_add_u32 s3, s3, 0x2000
  buffer_store_short_d16_hi acc131, v9, s[12:15], s3 offen offset:0
  buffer_store_short_d16_hi acc135, v9, s[12:15], s3 offen offset:32
  buffer_store_short_d16_hi acc139, v9, s[12:15], s3 offen offset:64
  buffer_store_short_d16_hi acc143, v9, s[12:15], s3 offen offset:96
  buffer_store_short_d16_hi acc195, v9, s[12:15], s3 offen offset:256
  buffer_store_short_d16_hi acc199, v9, s[12:15], s3 offen offset:288
  buffer_store_short_d16_hi acc203, v9, s[12:15], s3 offen offset:320
  buffer_store_short_d16_hi acc207, v9, s[12:15], s3 offen offset:352
  s_add_u32 s3, s3, 0x1a000
  buffer_store_short_d16_hi acc144, v9, s[12:15], s3 offen offset:0
  buffer_store_short_d16_hi acc148, v9, s[12:15], s3 offen offset:32
  buffer_store_short_d16_hi acc152, v9, s[12:15], s3 offen offset:64
  buffer_store_short_d16_hi acc156, v9, s[12:15], s3 offen offset:96
  buffer_store_short_d16_hi acc208, v9, s[12:15], s3 offen offset:256
  buffer_store_short_d16_hi acc212, v9, s[12:15], s3 offen offset:288
  buffer_store_short_d16_hi acc216, v9, s[12:15], s3 offen offset:320
  buffer_store_short_d16_hi acc220, v9, s[12:15], s3 offen offset:352
  s_add_u32 s3, s3, 0x2000
  buffer_store_short_d16_hi acc145, v9, s[12:15], s3 offen offset:0
  buffer_store_short_d16_hi acc149, v9, s[12:15], s3 offen offset:32
  buffer_store_short_d16_hi acc153, v9, s[12:15], s3 offen offset:64
  buffer_store_short_d16_hi acc157, v9, s[12:15], s3 offen offset:96
  buffer_store_short_d16_hi acc209, v9, s[12:15], s3 offen offset:256
  buffer_store_short_d16_hi acc213, v9, s[12:15], s3 offen offset:288
  buffer_store_short_d16_hi acc217, v9, s[12:15], s3 offen offset:320
  buffer_store_short_d16_hi acc221, v9, s[12:15], s3 offen offset:352
  s_add_u32 s3, s3, 0x2000
  buffer_store_short_d16_hi acc146, v9, s[12:15], s3 offen offset:0
  buffer_store_short_d16_hi acc150, v9, s[12:15], s3 offen offset:32
  buffer_store_short_d16_hi acc154, v9, s[12:15], s3 offen offset:64
  buffer_store_short_d16_hi acc158, v9, s[12:15], s3 offen offset:96
  buffer_store_short_d16_hi acc210, v9, s[12:15], s3 offen offset:256
  buffer_store_short_d16_hi acc214, v9, s[12:15], s3 offen offset:288
  buffer_store_short_d16_hi acc218, v9, s[12:15], s3 offen offset:320
  buffer_store_short_d16_hi acc222, v9, s[12:15], s3 offen offset:352
  s_add_u32 s3, s3, 0x2000
  buffer_store_short_d16_hi acc147, v9, s[12:15], s3 offen offset:0
  buffer_store_short_d16_hi acc151, v9, s[12:15], s3 offen offset:32
  buffer_store_short_d16_hi acc155, v9, s[12:15], s3 offen offset:64
  buffer_store_short_d16_hi acc159, v9, s[12:15], s3 offen offset:96
  buffer_store_short_d16_hi acc211, v9, s[12:15], s3 offen offset:256
  buffer_store_short_d16_hi acc215, v9, s[12:15], s3 offen offset:288
  buffer_store_short_d16_hi acc219, v9, s[12:15], s3 offen offset:320
  buffer_store_short_d16_hi acc223, v9, s[12:15], s3 offen offset:352
  s_add_u32 s3, s3, 0x1a000
  buffer_store_short_d16_hi acc160, v9, s[12:15], s3 offen offset:0
  buffer_store_short_d16_hi acc164, v9, s[12:15], s3 offen offset:32
  buffer_store_short_d16_hi acc168, v9, s[12:15], s3 offen offset:64
  buffer_store_short_d16_hi acc172, v9, s[12:15], s3 offen offset:96
  buffer_store_short_d16_hi acc224, v9, s[12:15], s3 offen offset:256
  buffer_store_short_d16_hi acc228, v9, s[12:15], s3 offen offset:288
  buffer_store_short_d16_hi acc232, v9, s[12:15], s3 offen offset:320
  buffer_store_short_d16_hi acc236, v9, s[12:15], s3 offen offset:352
  s_add_u32 s3, s3, 0x2000
  buffer_store_short_d16_hi acc161, v9, s[12:15], s3 offen offset:0
  buffer_store_short_d16_hi acc165, v9, s[12:15], s3 offen offset:32
  buffer_store_short_d16_hi acc169, v9, s[12:15], s3 offen offset:64
  buffer_store_short_d16_hi acc173, v9, s[12:15], s3 offen offset:96
  buffer_store_short_d16_hi acc225, v9, s[12:15], s3 offen offset:256
  buffer_store_short_d16_hi acc229, v9, s[12:15], s3 offen offset:288
  buffer_store_short_d16_hi acc233, v9, s[12:15], s3 offen offset:320
  buffer_store_short_d16_hi acc237, v9, s[12:15], s3 offen offset:352
  s_add_u32 s3, s3, 0x2000
  buffer_store_short_d16_hi acc162, v9, s[12:15], s3 offen offset:0
  buffer_store_short_d16_hi acc166, v9, s[12:15], s3 offen offset:32
  buffer_store_short_d16_hi acc170, v9, s[12:15], s3 offen offset:64
  buffer_store_short_d16_hi acc174, v9, s[12:15], s3 offen offset:96
  buffer_store_short_d16_hi acc226, v9, s[12:15], s3 offen offset:256
  buffer_store_short_d16_hi acc230, v9, s[12:15], s3 offen offset:288
  buffer_store_short_d16_hi acc234, v9, s[12:15], s3 offen offset:320
  buffer_store_short_d16_hi acc238, v9, s[12:15], s3 offen offset:352
  s_add_u32 s3, s3, 0x2000
  buffer_store_short_d16_hi acc163, v9, s[12:15], s3 offen offset:0
  buffer_store_short_d16_hi acc167, v9, s[12:15], s3 offen offset:32
  buffer_store_short_d16_hi acc171, v9, s[12:15], s3 offen offset:64
  buffer_store_short_d16_hi acc175, v9, s[12:15], s3 offen offset:96
  buffer_store_short_d16_hi acc227, v9, s[12:15], s3 offen offset:256
  buffer_store_short_d16_hi acc231, v9, s[12:15], s3 offen offset:288
  buffer_store_short_d16_hi acc235, v9, s[12:15], s3 offen offset:320
  buffer_store_short_d16_hi acc239, v9, s[12:15], s3 offen offset:352
  s_add_u32 s3, s3, 0x1a000
  buffer_store_short_d16_hi acc176, v9, s[12:15], s3 offen offset:0
  buffer_store_short_d16_hi acc180, v9, s[12:15], s3 offen offset:32
  buffer_store_short_d16_hi acc184, v9, s[12:15], s3 offen offset:64
  buffer_store_short_d16_hi acc188, v9, s[12:15], s3 offen offset:96
  buffer_store_short_d16_hi acc240, v9, s[12:15], s3 offen offset:256
  buffer_store_short_d16_hi acc244, v9, s[12:15], s3 offen offset:288
  buffer_store_short_d16_hi acc248, v9, s[12:15], s3 offen offset:320
  buffer_store_short_d16_hi acc252, v9, s[12:15], s3 offen offset:352
  s_add_u32 s3, s3, 0x2000
  buffer_store_short_d16_hi acc177, v9, s[12:15], s3 offen offset:0
  buffer_store_short_d16_hi acc181, v9, s[12:15], s3 offen offset:32
  buffer_store_short_d16_hi acc185, v9, s[12:15], s3 offen offset:64
  buffer_store_short_d16_hi acc189, v9, s[12:15], s3 offen offset:96
  buffer_store_short_d16_hi acc241, v9, s[12:15], s3 offen offset:256
  buffer_store_short_d16_hi acc245, v9, s[12:15], s3 offen offset:288
  buffer_store_short_d16_hi acc249, v9, s[12:15], s3 offen offset:320
  buffer_store_short_d16_hi acc253, v9, s[12:15], s3 offen offset:352
  s_add_u32 s3, s3, 0x2000
  buffer_store_short_d16_hi acc178, v9, s[12:15], s3 offen offset:0
  buffer_store_short_d16_hi acc182, v9, s[12:15], s3 offen offset:32
  buffer_store_short_d16_hi acc186, v9, s[12:15], s3 offen offset:64
  buffer_store_short_d16_hi acc190, v9, s[12:15], s3 offen offset:96
  buffer_store_short_d16_hi acc242, v9, s[12:15], s3 offen offset:256
  buffer_store_short_d16_hi acc246, v9, s[12:15], s3 offen offset:288
  buffer_store_short_d16_hi acc250, v9, s[12:15], s3 offen offset:320
  buffer_store_short_d16_hi acc254, v9, s[12:15], s3 offen offset:352
  s_add_u32 s3, s3, 0x2000
  buffer_store_short_d16_hi acc179, v9, s[12:15], s3 offen offset:0
  buffer_store_short_d16_hi acc183, v9, s[12:15], s3 offen offset:32
  buffer_store_short_d16_hi acc187, v9, s[12:15], s3 offen offset:64
  buffer_store_short_d16_hi acc191, v9, s[12:15], s3 offen offset:96
  buffer_store_short_d16_hi acc243, v9, s[12:15], s3 offen offset:256
  buffer_store_short_d16_hi acc247, v9, s[12:15], s3 offen offset:288
  buffer_store_short_d16_hi acc251, v9, s[12:15], s3 offen offset:320
  buffer_store_short_d16_hi acc255, v9, s[12:15], s3 offen offset:352
  s_endpgm
.rodata
.p2align 6
.amdhsa_kernel gemm_fp8_4w
  .amdhsa_next_free_sgpr 22
  .amdhsa_next_free_vgpr 396
  .amdhsa_accum_offset 140
  .amdhsa_group_segment_fixed_size 131072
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
- .name: 'gemm_fp8_4w'
  .symbol: gemm_fp8_4w.kd
  .kernarg_segment_size: 48
  .group_segment_fixed_size: 131072
  .private_segment_fixed_size: 0
  .kernarg_segment_align: 4
  .wavefront_size: 64
  .sgpr_count: 22
  .vgpr_count: 140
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

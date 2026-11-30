
// Copyright Advanced Micro Devices, Inc.
// SPDX-License-Identifier: MIT
// THIS FILE IS GENERATED. DO NOT MODIFY MANUALLY!

.text
.globl read_lds
.p2align 8
.type read_lds,@function
  read_lds:
  v_lshlrev_b32 v0, 0x4, v0
  v_mov_b32 v1, v0
  s_load_dwordx2 s[4:5], s[0:1], 0x0
  s_waitcnt lgkmcnt(0)
  s_mul_hi_u32 s1, 0x28000, s2
  s_mul_i32 s0, 0x28000, s2
  s_add_u32 s4, s4, s0
  s_addc_u32 s5, s5, s1
  ds_read_b128 v[2:5], v0 offset:0// lgkm: 1 ready: 13
  ds_read_b128 v[6:9], v0 offset:1024// lgkm: 2 ready: 12
  ds_read_b128 v[10:13], v0 offset:2048// lgkm: 3 ready: 11
  ds_read_b128 v[14:17], v0 offset:3072// lgkm: 4 ready: 10
  ds_read_b128 v[18:21], v0 offset:4096// lgkm: 5 ready: 9
  ds_read_b128 v[22:25], v0 offset:5120// lgkm: 6 ready: 8
  ds_read_b128 v[26:29], v0 offset:6144// lgkm: 7 ready: 7
  ds_read_b128 v[30:33], v0 offset:7168// lgkm: 8 ready: 6
  ds_read_b128 v[34:37], v0 offset:8192// lgkm: 9 ready: 5
  ds_read_b128 v[38:41], v0 offset:9216// lgkm: 10 ready: 4
  ds_read_b128 v[42:45], v0 offset:10240// lgkm: 11 ready: 3
  ds_read_b128 v[46:49], v0 offset:11264// lgkm: 12 ready: 2
  ds_read_b128 v[50:53], v0 offset:12288// lgkm: 13 ready: 1
  ds_read_b128 v[54:57], v0 offset:13312// lgkm: 14 ready: 0
  s_waitcnt lgkmcnt(13)// v[2:5] ready
  global_store_dwordx4 v1, v[2:5], s[4:5] offset:0// vm: 1 ready: 47
  ds_read_b128 v[58:61], v0 offset:14336// lgkm: 14 ready: 0
  s_waitcnt lgkmcnt(13)// v[6:9] ready
  global_store_dwordx4 v1, v[6:9], s[4:5] offset:1024// vm: 2 ready: 46
  ds_read_b128 v[62:65], v0 offset:15360// lgkm: 14 ready: 0
  s_waitcnt lgkmcnt(13)// v[10:13] ready
  global_store_dwordx4 v1, v[10:13], s[4:5] offset:2048// vm: 3 ready: 45
  ds_read_b128 v[66:69], v0 offset:16384// lgkm: 14 ready: 0
  s_waitcnt lgkmcnt(13)// v[14:17] ready
  global_store_dwordx4 v1, v[14:17], s[4:5] offset:3072// vm: 4 ready: 44
  v_add_u32 v1, 0x1000, v1
  ds_read_b128 v[70:73], v0 offset:17408// lgkm: 14 ready: 0
  s_waitcnt lgkmcnt(13)// v[18:21] ready
  global_store_dwordx4 v1, v[18:21], s[4:5] offset:0// vm: 5 ready: 43
  ds_read_b128 v[74:77], v0 offset:18432// lgkm: 14 ready: 0
  s_waitcnt lgkmcnt(13)// v[22:25] ready
  global_store_dwordx4 v1, v[22:25], s[4:5] offset:1024// vm: 6 ready: 42
  ds_read_b128 v[78:81], v0 offset:19456// lgkm: 14 ready: 0
  s_waitcnt lgkmcnt(13)// v[26:29] ready
  global_store_dwordx4 v1, v[26:29], s[4:5] offset:2048// vm: 7 ready: 41
  ds_read_b128 v[82:85], v0 offset:20480// lgkm: 14 ready: 0
  s_waitcnt lgkmcnt(13)// v[30:33] ready
  global_store_dwordx4 v1, v[30:33], s[4:5] offset:3072// vm: 8 ready: 40
  v_add_u32 v1, 0x1000, v1
  ds_read_b128 v[86:89], v0 offset:21504// lgkm: 14 ready: 0
  s_waitcnt lgkmcnt(13)// v[34:37] ready
  global_store_dwordx4 v1, v[34:37], s[4:5] offset:0// vm: 9 ready: 39
  ds_read_b128 v[90:93], v0 offset:22528// lgkm: 14 ready: 0
  s_waitcnt lgkmcnt(13)// v[38:41] ready
  global_store_dwordx4 v1, v[38:41], s[4:5] offset:1024// vm: 10 ready: 38
  ds_read_b128 v[94:97], v0 offset:23552// lgkm: 14 ready: 0
  s_waitcnt lgkmcnt(13)// v[42:45] ready
  global_store_dwordx4 v1, v[42:45], s[4:5] offset:2048// vm: 11 ready: 37
  ds_read_b128 v[98:101], v0 offset:24576// lgkm: 14 ready: 0
  s_waitcnt lgkmcnt(13)// v[46:49] ready
  global_store_dwordx4 v1, v[46:49], s[4:5] offset:3072// vm: 12 ready: 36
  v_add_u32 v1, 0x1000, v1
  ds_read_b128 v[102:105], v0 offset:25600// lgkm: 14 ready: 0
  s_waitcnt lgkmcnt(13)// v[50:53] ready
  global_store_dwordx4 v1, v[50:53], s[4:5] offset:0// vm: 13 ready: 35
  ds_read_b128 v[106:109], v0 offset:26624// lgkm: 14 ready: 0
  s_waitcnt lgkmcnt(13)// v[54:57] ready
  global_store_dwordx4 v1, v[54:57], s[4:5] offset:1024// vm: 14 ready: 34
  ds_read_b128 v[110:113], v0 offset:27648// lgkm: 14 ready: 0
  s_waitcnt lgkmcnt(13)// v[58:61] ready
  global_store_dwordx4 v1, v[58:61], s[4:5] offset:2048// vm: 15 ready: 33
  ds_read_b128 v[114:117], v0 offset:28672// lgkm: 14 ready: 0
  s_waitcnt lgkmcnt(13)// v[62:65] ready
  global_store_dwordx4 v1, v[62:65], s[4:5] offset:3072// vm: 16 ready: 32
  v_add_u32 v1, 0x1000, v1
  ds_read_b128 v[118:121], v0 offset:29696// lgkm: 14 ready: 0
  s_waitcnt lgkmcnt(13)// v[66:69] ready
  global_store_dwordx4 v1, v[66:69], s[4:5] offset:0// vm: 17 ready: 31
  ds_read_b128 v[122:125], v0 offset:30720// lgkm: 14 ready: 0
  s_waitcnt lgkmcnt(13)// v[70:73] ready
  global_store_dwordx4 v1, v[70:73], s[4:5] offset:1024// vm: 18 ready: 30
  ds_read_b128 v[126:129], v0 offset:31744// lgkm: 14 ready: 0
  s_waitcnt lgkmcnt(13)// v[74:77] ready
  global_store_dwordx4 v1, v[74:77], s[4:5] offset:2048// vm: 19 ready: 29
  ds_read_b128 v[130:133], v0 offset:32768// lgkm: 14 ready: 0
  s_waitcnt lgkmcnt(13)// v[78:81] ready
  global_store_dwordx4 v1, v[78:81], s[4:5] offset:3072// vm: 20 ready: 28
  v_add_u32 v1, 0x1000, v1
  ds_read_b128 v[134:137], v0 offset:33792// lgkm: 14 ready: 0
  s_waitcnt lgkmcnt(13)// v[82:85] ready
  global_store_dwordx4 v1, v[82:85], s[4:5] offset:0// vm: 21 ready: 27
  ds_read_b128 v[138:141], v0 offset:34816// lgkm: 14 ready: 0
  s_waitcnt lgkmcnt(13)// v[86:89] ready
  global_store_dwordx4 v1, v[86:89], s[4:5] offset:1024// vm: 22 ready: 26
  ds_read_b128 v[142:145], v0 offset:35840// lgkm: 14 ready: 0
  s_waitcnt lgkmcnt(13)// v[90:93] ready
  global_store_dwordx4 v1, v[90:93], s[4:5] offset:2048// vm: 23 ready: 25
  ds_read_b128 v[146:149], v0 offset:36864// lgkm: 14 ready: 0
  s_waitcnt lgkmcnt(13)// v[94:97] ready
  global_store_dwordx4 v1, v[94:97], s[4:5] offset:3072// vm: 24 ready: 24
  v_add_u32 v1, 0x1000, v1
  ds_read_b128 v[150:153], v0 offset:37888// lgkm: 14 ready: 0
  s_waitcnt lgkmcnt(13)// v[98:101] ready
  global_store_dwordx4 v1, v[98:101], s[4:5] offset:0// vm: 25 ready: 23
  ds_read_b128 v[154:157], v0 offset:38912// lgkm: 14 ready: 0
  s_waitcnt lgkmcnt(13)// v[102:105] ready
  global_store_dwordx4 v1, v[102:105], s[4:5] offset:1024// vm: 26 ready: 22
  ds_read_b128 v[158:161], v0 offset:39936// lgkm: 14 ready: 0
  s_waitcnt lgkmcnt(13)// v[106:109] ready
  global_store_dwordx4 v1, v[106:109], s[4:5] offset:2048// vm: 27 ready: 21
  ds_read_b128 v[162:165], v0 offset:40960// lgkm: 14 ready: 0
  s_waitcnt lgkmcnt(13)// v[110:113] ready
  global_store_dwordx4 v1, v[110:113], s[4:5] offset:3072// vm: 28 ready: 20
  v_add_u32 v1, 0x1000, v1
  ds_read_b128 v[166:169], v0 offset:41984// lgkm: 14 ready: 0
  s_waitcnt lgkmcnt(13)// v[114:117] ready
  global_store_dwordx4 v1, v[114:117], s[4:5] offset:0// vm: 29 ready: 19
  ds_read_b128 v[170:173], v0 offset:43008// lgkm: 14 ready: 0
  s_waitcnt lgkmcnt(13)// v[118:121] ready
  global_store_dwordx4 v1, v[118:121], s[4:5] offset:1024// vm: 30 ready: 18
  ds_read_b128 v[174:177], v0 offset:44032// lgkm: 14 ready: 0
  s_waitcnt lgkmcnt(13)// v[122:125] ready
  global_store_dwordx4 v1, v[122:125], s[4:5] offset:2048// vm: 31 ready: 17
  ds_read_b128 v[178:181], v0 offset:45056// lgkm: 14 ready: 0
  s_waitcnt lgkmcnt(13)// v[126:129] ready
  global_store_dwordx4 v1, v[126:129], s[4:5] offset:3072// vm: 32 ready: 16
  v_add_u32 v1, 0x1000, v1
  ds_read_b128 v[182:185], v0 offset:46080// lgkm: 14 ready: 0
  s_waitcnt lgkmcnt(13)// v[130:133] ready
  global_store_dwordx4 v1, v[130:133], s[4:5] offset:0// vm: 33 ready: 15
  ds_read_b128 v[186:189], v0 offset:47104// lgkm: 14 ready: 0
  s_waitcnt lgkmcnt(13)// v[134:137] ready
  global_store_dwordx4 v1, v[134:137], s[4:5] offset:1024// vm: 34 ready: 14
  ds_read_b128 v[190:193], v0 offset:48128// lgkm: 14 ready: 0
  s_waitcnt lgkmcnt(13)// v[138:141] ready
  global_store_dwordx4 v1, v[138:141], s[4:5] offset:2048// vm: 35 ready: 13
  ds_read_b128 v[194:197], v0 offset:49152// lgkm: 14 ready: 0
  s_waitcnt lgkmcnt(13)// v[142:145] ready
  global_store_dwordx4 v1, v[142:145], s[4:5] offset:3072// vm: 36 ready: 12
  v_add_u32 v1, 0x1000, v1
  ds_read_b128 v[198:201], v0 offset:50176// lgkm: 14 ready: 0
  s_waitcnt lgkmcnt(13)// v[146:149] ready
  global_store_dwordx4 v1, v[146:149], s[4:5] offset:0// vm: 37 ready: 11
  ds_read_b128 v[202:205], v0 offset:51200// lgkm: 14 ready: 0
  s_waitcnt lgkmcnt(13)// v[150:153] ready
  global_store_dwordx4 v1, v[150:153], s[4:5] offset:1024// vm: 38 ready: 10
  ds_read_b128 v[206:209], v0 offset:52224// lgkm: 14 ready: 0
  s_waitcnt lgkmcnt(13)// v[154:157] ready
  global_store_dwordx4 v1, v[154:157], s[4:5] offset:2048// vm: 39 ready: 9
  ds_read_b128 v[210:213], v0 offset:53248// lgkm: 14 ready: 0
  s_waitcnt lgkmcnt(13)// v[158:161] ready
  global_store_dwordx4 v1, v[158:161], s[4:5] offset:3072// vm: 40 ready: 8
  v_add_u32 v1, 0x1000, v1
  ds_read_b128 v[214:217], v0 offset:54272// lgkm: 14 ready: 0
  s_waitcnt lgkmcnt(13)// v[162:165] ready
  global_store_dwordx4 v1, v[162:165], s[4:5] offset:0// vm: 41 ready: 7
  ds_read_b128 v[218:221], v0 offset:55296// lgkm: 14 ready: 0
  s_waitcnt lgkmcnt(13)// v[166:169] ready
  global_store_dwordx4 v1, v[166:169], s[4:5] offset:1024// vm: 42 ready: 6
  ds_read_b128 v[222:225], v0 offset:56320// lgkm: 14 ready: 0
  s_waitcnt lgkmcnt(13)// v[170:173] ready
  global_store_dwordx4 v1, v[170:173], s[4:5] offset:2048// vm: 43 ready: 5
  ds_read_b128 v[226:229], v0 offset:57344// lgkm: 14 ready: 0
  s_waitcnt lgkmcnt(13)// v[174:177] ready
  global_store_dwordx4 v1, v[174:177], s[4:5] offset:3072// vm: 44 ready: 4
  v_add_u32 v1, 0x1000, v1
  ds_read_b128 v[230:233], v0 offset:58368// lgkm: 14 ready: 0
  s_waitcnt lgkmcnt(13)// v[178:181] ready
  global_store_dwordx4 v1, v[178:181], s[4:5] offset:0// vm: 45 ready: 3
  ds_read_b128 v[234:237], v0 offset:59392// lgkm: 14 ready: 0
  s_waitcnt lgkmcnt(13)// v[182:185] ready
  global_store_dwordx4 v1, v[182:185], s[4:5] offset:1024// vm: 46 ready: 2
  ds_read_b128 v[238:241], v0 offset:60416// lgkm: 14 ready: 0
  s_waitcnt lgkmcnt(13)// v[186:189] ready
  global_store_dwordx4 v1, v[186:189], s[4:5] offset:2048// vm: 47 ready: 1
  ds_read_b128 v[242:245], v0 offset:61440// lgkm: 14 ready: 0
  s_waitcnt lgkmcnt(13)// v[190:193] ready
  global_store_dwordx4 v1, v[190:193], s[4:5] offset:3072// vm: 48 ready: 0
  v_add_u32 v1, 0x1000, v1
  ds_read_b128 v[246:249], v0 offset:62464// lgkm: 14 ready: 0
  s_waitcnt lgkmcnt(13) & vmcnt(47)// v[194:197] ready, v[2:5] stored
  global_store_dwordx4 v1, v[194:197], s[4:5] offset:0// vm: 48 ready: 0
  ds_read_b128 v[250:253], v0 offset:63488// lgkm: 14 ready: 0
  s_waitcnt lgkmcnt(13) & vmcnt(47)// v[198:201] ready, v[6:9] stored
  global_store_dwordx4 v1, v[198:201], s[4:5] offset:1024// vm: 48 ready: 0
  ds_read_b128 v[2:5], v0 offset:64512// lgkm: 14 ready: 0
  v_add_u32 v0, 0x10000, v0
  s_waitcnt lgkmcnt(13) & vmcnt(47)// v[202:205] ready, v[10:13] stored
  global_store_dwordx4 v1, v[202:205], s[4:5] offset:2048// vm: 48 ready: 0
  ds_read_b128 v[6:9], v0 offset:0// lgkm: 14 ready: 0
  s_waitcnt lgkmcnt(13) & vmcnt(47)// v[206:209] ready, v[14:17] stored
  global_store_dwordx4 v1, v[206:209], s[4:5] offset:3072// vm: 48 ready: 0
  v_add_u32 v1, 0x1000, v1
  ds_read_b128 v[10:13], v0 offset:1024// lgkm: 14 ready: 0
  s_waitcnt lgkmcnt(13) & vmcnt(47)// v[210:213] ready, v[18:21] stored
  global_store_dwordx4 v1, v[210:213], s[4:5] offset:0// vm: 48 ready: 0
  ds_read_b128 v[14:17], v0 offset:2048// lgkm: 14 ready: 0
  s_waitcnt lgkmcnt(13) & vmcnt(47)// v[214:217] ready, v[22:25] stored
  global_store_dwordx4 v1, v[214:217], s[4:5] offset:1024// vm: 48 ready: 0
  ds_read_b128 v[18:21], v0 offset:3072// lgkm: 14 ready: 0
  s_waitcnt lgkmcnt(13) & vmcnt(47)// v[218:221] ready, v[26:29] stored
  global_store_dwordx4 v1, v[218:221], s[4:5] offset:2048// vm: 48 ready: 0
  ds_read_b128 v[22:25], v0 offset:4096// lgkm: 14 ready: 0
  s_waitcnt lgkmcnt(13) & vmcnt(47)// v[222:225] ready, v[30:33] stored
  global_store_dwordx4 v1, v[222:225], s[4:5] offset:3072// vm: 48 ready: 0
  v_add_u32 v1, 0x1000, v1
  ds_read_b128 v[26:29], v0 offset:5120// lgkm: 14 ready: 0
  s_waitcnt lgkmcnt(13) & vmcnt(47)// v[226:229] ready, v[34:37] stored
  global_store_dwordx4 v1, v[226:229], s[4:5] offset:0// vm: 48 ready: 0
  ds_read_b128 v[30:33], v0 offset:6144// lgkm: 14 ready: 0
  s_waitcnt lgkmcnt(13) & vmcnt(47)// v[230:233] ready, v[38:41] stored
  global_store_dwordx4 v1, v[230:233], s[4:5] offset:1024// vm: 48 ready: 0
  ds_read_b128 v[34:37], v0 offset:7168// lgkm: 14 ready: 0
  s_waitcnt lgkmcnt(13) & vmcnt(47)// v[234:237] ready, v[42:45] stored
  global_store_dwordx4 v1, v[234:237], s[4:5] offset:2048// vm: 48 ready: 0
  ds_read_b128 v[38:41], v0 offset:8192// lgkm: 14 ready: 0
  s_waitcnt lgkmcnt(13) & vmcnt(47)// v[238:241] ready, v[46:49] stored
  global_store_dwordx4 v1, v[238:241], s[4:5] offset:3072// vm: 48 ready: 0
  v_add_u32 v1, 0x1000, v1
  ds_read_b128 v[42:45], v0 offset:9216// lgkm: 14 ready: 0
  s_waitcnt lgkmcnt(13) & vmcnt(47)// v[242:245] ready, v[50:53] stored
  global_store_dwordx4 v1, v[242:245], s[4:5] offset:0// vm: 48 ready: 0
  ds_read_b128 v[46:49], v0 offset:10240// lgkm: 14 ready: 0
  s_waitcnt lgkmcnt(13) & vmcnt(47)// v[246:249] ready, v[54:57] stored
  global_store_dwordx4 v1, v[246:249], s[4:5] offset:1024// vm: 48 ready: 0
  ds_read_b128 v[50:53], v0 offset:11264// lgkm: 14 ready: 0
  s_waitcnt lgkmcnt(13) & vmcnt(47)// v[250:253] ready, v[58:61] stored
  global_store_dwordx4 v1, v[250:253], s[4:5] offset:2048// vm: 48 ready: 0
  ds_read_b128 v[54:57], v0 offset:12288// lgkm: 14 ready: 0
  s_waitcnt lgkmcnt(13) & vmcnt(47)// v[2:5] ready, v[62:65] stored
  global_store_dwordx4 v1, v[2:5], s[4:5] offset:3072// vm: 48 ready: 0
  v_add_u32 v1, 0x1000, v1
  ds_read_b128 v[58:61], v0 offset:13312// lgkm: 14 ready: 0
  s_waitcnt lgkmcnt(13) & vmcnt(47)// v[6:9] ready, v[66:69] stored
  global_store_dwordx4 v1, v[6:9], s[4:5] offset:0// vm: 48 ready: 0
  ds_read_b128 v[62:65], v0 offset:14336// lgkm: 14 ready: 0
  s_waitcnt lgkmcnt(13) & vmcnt(47)// v[10:13] ready, v[70:73] stored
  global_store_dwordx4 v1, v[10:13], s[4:5] offset:1024// vm: 48 ready: 0
  ds_read_b128 v[66:69], v0 offset:15360// lgkm: 14 ready: 0
  s_waitcnt lgkmcnt(13) & vmcnt(47)// v[14:17] ready, v[74:77] stored
  global_store_dwordx4 v1, v[14:17], s[4:5] offset:2048// vm: 48 ready: 0
  ds_read_b128 v[70:73], v0 offset:16384// lgkm: 14 ready: 0
  s_waitcnt lgkmcnt(13) & vmcnt(47)// v[18:21] ready, v[78:81] stored
  global_store_dwordx4 v1, v[18:21], s[4:5] offset:3072// vm: 48 ready: 0
  v_add_u32 v1, 0x1000, v1
  ds_read_b128 v[74:77], v0 offset:17408// lgkm: 14 ready: 0
  s_waitcnt lgkmcnt(13) & vmcnt(47)// v[22:25] ready, v[82:85] stored
  global_store_dwordx4 v1, v[22:25], s[4:5] offset:0// vm: 48 ready: 0
  ds_read_b128 v[78:81], v0 offset:18432// lgkm: 14 ready: 0
  s_waitcnt lgkmcnt(13) & vmcnt(47)// v[26:29] ready, v[86:89] stored
  global_store_dwordx4 v1, v[26:29], s[4:5] offset:1024// vm: 48 ready: 0
  ds_read_b128 v[82:85], v0 offset:19456// lgkm: 14 ready: 0
  s_waitcnt lgkmcnt(13) & vmcnt(47)// v[30:33] ready, v[90:93] stored
  global_store_dwordx4 v1, v[30:33], s[4:5] offset:2048// vm: 48 ready: 0
  ds_read_b128 v[86:89], v0 offset:20480// lgkm: 14 ready: 0
  s_waitcnt lgkmcnt(13) & vmcnt(47)// v[34:37] ready, v[94:97] stored
  global_store_dwordx4 v1, v[34:37], s[4:5] offset:3072// vm: 48 ready: 0
  v_add_u32 v1, 0x1000, v1
  ds_read_b128 v[90:93], v0 offset:21504// lgkm: 14 ready: 0
  s_waitcnt lgkmcnt(13) & vmcnt(47)// v[38:41] ready, v[98:101] stored
  global_store_dwordx4 v1, v[38:41], s[4:5] offset:0// vm: 48 ready: 0
  ds_read_b128 v[94:97], v0 offset:22528// lgkm: 14 ready: 0
  s_waitcnt lgkmcnt(13) & vmcnt(47)// v[42:45] ready, v[102:105] stored
  global_store_dwordx4 v1, v[42:45], s[4:5] offset:1024// vm: 48 ready: 0
  ds_read_b128 v[98:101], v0 offset:23552// lgkm: 14 ready: 0
  s_waitcnt lgkmcnt(13) & vmcnt(47)// v[46:49] ready, v[106:109] stored
  global_store_dwordx4 v1, v[46:49], s[4:5] offset:2048// vm: 48 ready: 0
  ds_read_b128 v[102:105], v0 offset:24576// lgkm: 14 ready: 0
  s_waitcnt lgkmcnt(13) & vmcnt(47)// v[50:53] ready, v[110:113] stored
  global_store_dwordx4 v1, v[50:53], s[4:5] offset:3072// vm: 48 ready: 0
  v_add_u32 v1, 0x1000, v1
  ds_read_b128 v[106:109], v0 offset:25600// lgkm: 14 ready: 0
  s_waitcnt lgkmcnt(13) & vmcnt(47)// v[54:57] ready, v[114:117] stored
  global_store_dwordx4 v1, v[54:57], s[4:5] offset:0// vm: 48 ready: 0
  ds_read_b128 v[110:113], v0 offset:26624// lgkm: 14 ready: 0
  s_waitcnt lgkmcnt(13) & vmcnt(47)// v[58:61] ready, v[118:121] stored
  global_store_dwordx4 v1, v[58:61], s[4:5] offset:1024// vm: 48 ready: 0
  ds_read_b128 v[114:117], v0 offset:27648// lgkm: 14 ready: 0
  s_waitcnt lgkmcnt(13) & vmcnt(47)// v[62:65] ready, v[122:125] stored
  global_store_dwordx4 v1, v[62:65], s[4:5] offset:2048// vm: 48 ready: 0
  ds_read_b128 v[118:121], v0 offset:28672// lgkm: 14 ready: 0
  s_waitcnt lgkmcnt(13) & vmcnt(47)// v[66:69] ready, v[126:129] stored
  global_store_dwordx4 v1, v[66:69], s[4:5] offset:3072// vm: 48 ready: 0
  v_add_u32 v1, 0x1000, v1
  ds_read_b128 v[122:125], v0 offset:29696// lgkm: 14 ready: 0
  s_waitcnt lgkmcnt(13) & vmcnt(47)// v[70:73] ready, v[130:133] stored
  global_store_dwordx4 v1, v[70:73], s[4:5] offset:0// vm: 48 ready: 0
  ds_read_b128 v[126:129], v0 offset:30720// lgkm: 14 ready: 0
  s_waitcnt lgkmcnt(13) & vmcnt(47)// v[74:77] ready, v[134:137] stored
  global_store_dwordx4 v1, v[74:77], s[4:5] offset:1024// vm: 48 ready: 0
  ds_read_b128 v[130:133], v0 offset:31744// lgkm: 14 ready: 0
  s_waitcnt lgkmcnt(13) & vmcnt(47)// v[78:81] ready, v[138:141] stored
  global_store_dwordx4 v1, v[78:81], s[4:5] offset:2048// vm: 48 ready: 0
  ds_read_b128 v[134:137], v0 offset:32768// lgkm: 14 ready: 0
  s_waitcnt lgkmcnt(13) & vmcnt(47)// v[82:85] ready, v[142:145] stored
  global_store_dwordx4 v1, v[82:85], s[4:5] offset:3072// vm: 48 ready: 0
  v_add_u32 v1, 0x1000, v1
  ds_read_b128 v[138:141], v0 offset:33792// lgkm: 14 ready: 0
  s_waitcnt lgkmcnt(13) & vmcnt(47)// v[86:89] ready, v[146:149] stored
  global_store_dwordx4 v1, v[86:89], s[4:5] offset:0// vm: 48 ready: 0
  ds_read_b128 v[142:145], v0 offset:34816// lgkm: 14 ready: 0
  s_waitcnt lgkmcnt(13) & vmcnt(47)// v[90:93] ready, v[150:153] stored
  global_store_dwordx4 v1, v[90:93], s[4:5] offset:1024// vm: 48 ready: 0
  ds_read_b128 v[146:149], v0 offset:35840// lgkm: 14 ready: 0
  s_waitcnt lgkmcnt(13) & vmcnt(47)// v[94:97] ready, v[154:157] stored
  global_store_dwordx4 v1, v[94:97], s[4:5] offset:2048// vm: 48 ready: 0
  ds_read_b128 v[150:153], v0 offset:36864// lgkm: 14 ready: 0
  s_waitcnt lgkmcnt(13) & vmcnt(47)// v[98:101] ready, v[158:161] stored
  global_store_dwordx4 v1, v[98:101], s[4:5] offset:3072// vm: 48 ready: 0
  v_add_u32 v1, 0x1000, v1
  ds_read_b128 v[154:157], v0 offset:37888// lgkm: 14 ready: 0
  s_waitcnt lgkmcnt(13) & vmcnt(47)// v[102:105] ready, v[162:165] stored
  global_store_dwordx4 v1, v[102:105], s[4:5] offset:0// vm: 48 ready: 0
  ds_read_b128 v[158:161], v0 offset:38912// lgkm: 14 ready: 0
  s_waitcnt lgkmcnt(13) & vmcnt(47)// v[106:109] ready, v[166:169] stored
  global_store_dwordx4 v1, v[106:109], s[4:5] offset:1024// vm: 48 ready: 0
  ds_read_b128 v[162:165], v0 offset:39936// lgkm: 14 ready: 0
  s_waitcnt lgkmcnt(13) & vmcnt(47)// v[110:113] ready, v[170:173] stored
  global_store_dwordx4 v1, v[110:113], s[4:5] offset:2048// vm: 48 ready: 0
  ds_read_b128 v[166:169], v0 offset:40960// lgkm: 14 ready: 0
  s_waitcnt lgkmcnt(13) & vmcnt(47)// v[114:117] ready, v[174:177] stored
  global_store_dwordx4 v1, v[114:117], s[4:5] offset:3072// vm: 48 ready: 0
  v_add_u32 v1, 0x1000, v1
  ds_read_b128 v[170:173], v0 offset:41984// lgkm: 14 ready: 0
  s_waitcnt lgkmcnt(13) & vmcnt(47)// v[118:121] ready, v[178:181] stored
  global_store_dwordx4 v1, v[118:121], s[4:5] offset:0// vm: 48 ready: 0
  ds_read_b128 v[174:177], v0 offset:43008// lgkm: 14 ready: 0
  s_waitcnt lgkmcnt(13) & vmcnt(47)// v[122:125] ready, v[182:185] stored
  global_store_dwordx4 v1, v[122:125], s[4:5] offset:1024// vm: 48 ready: 0
  ds_read_b128 v[178:181], v0 offset:44032// lgkm: 14 ready: 0
  s_waitcnt lgkmcnt(13) & vmcnt(47)// v[126:129] ready, v[186:189] stored
  global_store_dwordx4 v1, v[126:129], s[4:5] offset:2048// vm: 48 ready: 0
  ds_read_b128 v[182:185], v0 offset:45056// lgkm: 14 ready: 0
  s_waitcnt lgkmcnt(13) & vmcnt(47)// v[130:133] ready, v[190:193] stored
  global_store_dwordx4 v1, v[130:133], s[4:5] offset:3072// vm: 48 ready: 0
  v_add_u32 v1, 0x1000, v1
  ds_read_b128 v[186:189], v0 offset:46080// lgkm: 14 ready: 0
  s_waitcnt lgkmcnt(13) & vmcnt(47)// v[134:137] ready, v[194:197] stored
  global_store_dwordx4 v1, v[134:137], s[4:5] offset:0// vm: 48 ready: 0
  ds_read_b128 v[190:193], v0 offset:47104// lgkm: 14 ready: 0
  s_waitcnt lgkmcnt(13) & vmcnt(47)// v[138:141] ready, v[198:201] stored
  global_store_dwordx4 v1, v[138:141], s[4:5] offset:1024// vm: 48 ready: 0
  ds_read_b128 v[194:197], v0 offset:48128// lgkm: 14 ready: 0
  s_waitcnt lgkmcnt(13) & vmcnt(47)// v[142:145] ready, v[202:205] stored
  global_store_dwordx4 v1, v[142:145], s[4:5] offset:2048// vm: 48 ready: 0
  ds_read_b128 v[198:201], v0 offset:49152// lgkm: 14 ready: 0
  s_waitcnt lgkmcnt(13) & vmcnt(47)// v[146:149] ready, v[206:209] stored
  global_store_dwordx4 v1, v[146:149], s[4:5] offset:3072// vm: 48 ready: 0
  v_add_u32 v1, 0x1000, v1
  ds_read_b128 v[202:205], v0 offset:50176// lgkm: 14 ready: 0
  s_waitcnt lgkmcnt(13) & vmcnt(47)// v[150:153] ready, v[210:213] stored
  global_store_dwordx4 v1, v[150:153], s[4:5] offset:0// vm: 48 ready: 0
  ds_read_b128 v[206:209], v0 offset:51200// lgkm: 14 ready: 0
  s_waitcnt lgkmcnt(13) & vmcnt(47)// v[154:157] ready, v[214:217] stored
  global_store_dwordx4 v1, v[154:157], s[4:5] offset:1024// vm: 48 ready: 0
  ds_read_b128 v[210:213], v0 offset:52224// lgkm: 14 ready: 0
  s_waitcnt lgkmcnt(13) & vmcnt(47)// v[158:161] ready, v[218:221] stored
  global_store_dwordx4 v1, v[158:161], s[4:5] offset:2048// vm: 48 ready: 0
  ds_read_b128 v[214:217], v0 offset:53248// lgkm: 14 ready: 0
  s_waitcnt lgkmcnt(13) & vmcnt(47)// v[162:165] ready, v[222:225] stored
  global_store_dwordx4 v1, v[162:165], s[4:5] offset:3072// vm: 48 ready: 0
  v_add_u32 v1, 0x1000, v1
  ds_read_b128 v[218:221], v0 offset:54272// lgkm: 14 ready: 0
  s_waitcnt lgkmcnt(13) & vmcnt(47)// v[166:169] ready, v[226:229] stored
  global_store_dwordx4 v1, v[166:169], s[4:5] offset:0// vm: 48 ready: 0
  ds_read_b128 v[222:225], v0 offset:55296// lgkm: 14 ready: 0
  s_waitcnt lgkmcnt(13) & vmcnt(47)// v[170:173] ready, v[230:233] stored
  global_store_dwordx4 v1, v[170:173], s[4:5] offset:1024// vm: 48 ready: 0
  ds_read_b128 v[226:229], v0 offset:56320// lgkm: 14 ready: 0
  s_waitcnt lgkmcnt(13) & vmcnt(47)// v[174:177] ready, v[234:237] stored
  global_store_dwordx4 v1, v[174:177], s[4:5] offset:2048// vm: 48 ready: 0
  ds_read_b128 v[230:233], v0 offset:57344// lgkm: 14 ready: 0
  s_waitcnt lgkmcnt(13) & vmcnt(47)// v[178:181] ready, v[238:241] stored
  global_store_dwordx4 v1, v[178:181], s[4:5] offset:3072// vm: 48 ready: 0
  v_add_u32 v1, 0x1000, v1
  ds_read_b128 v[234:237], v0 offset:58368// lgkm: 14 ready: 0
  s_waitcnt lgkmcnt(13) & vmcnt(47)// v[182:185] ready, v[242:245] stored
  global_store_dwordx4 v1, v[182:185], s[4:5] offset:0// vm: 48 ready: 0
  ds_read_b128 v[238:241], v0 offset:59392// lgkm: 14 ready: 0
  s_waitcnt lgkmcnt(13) & vmcnt(47)// v[186:189] ready, v[246:249] stored
  global_store_dwordx4 v1, v[186:189], s[4:5] offset:1024// vm: 48 ready: 0
  ds_read_b128 v[242:245], v0 offset:60416// lgkm: 14 ready: 0
  s_waitcnt lgkmcnt(13) & vmcnt(47)// v[190:193] ready, v[250:253] stored
  global_store_dwordx4 v1, v[190:193], s[4:5] offset:2048// vm: 48 ready: 0
  ds_read_b128 v[246:249], v0 offset:61440// lgkm: 14 ready: 0
  s_waitcnt lgkmcnt(13) & vmcnt(47)// v[194:197] ready, v[2:5] stored
  global_store_dwordx4 v1, v[194:197], s[4:5] offset:3072// vm: 48 ready: 0
  v_add_u32 v1, 0x1000, v1
  ds_read_b128 v[250:253], v0 offset:62464// lgkm: 14 ready: 0
  s_waitcnt lgkmcnt(13) & vmcnt(47)// v[198:201] ready, v[6:9] stored
  global_store_dwordx4 v1, v[198:201], s[4:5] offset:0// vm: 48 ready: 0
  ds_read_b128 v[2:5], v0 offset:63488// lgkm: 14 ready: 0
  s_waitcnt lgkmcnt(13) & vmcnt(47)// v[202:205] ready, v[10:13] stored
  global_store_dwordx4 v1, v[202:205], s[4:5] offset:1024// vm: 48 ready: 0
  ds_read_b128 v[6:9], v0 offset:64512// lgkm: 14 ready: 0
  v_add_u32 v0, 0x10000, v0
  s_waitcnt lgkmcnt(13) & vmcnt(47)// v[206:209] ready, v[14:17] stored
  global_store_dwordx4 v1, v[206:209], s[4:5] offset:2048// vm: 48 ready: 0
  ds_read_b128 v[10:13], v0 offset:0// lgkm: 14 ready: 0
  s_waitcnt lgkmcnt(13) & vmcnt(47)// v[210:213] ready, v[18:21] stored
  global_store_dwordx4 v1, v[210:213], s[4:5] offset:3072// vm: 48 ready: 0
  v_add_u32 v1, 0x1000, v1
  ds_read_b128 v[14:17], v0 offset:1024// lgkm: 14 ready: 0
  s_waitcnt lgkmcnt(13) & vmcnt(47)// v[214:217] ready, v[22:25] stored
  global_store_dwordx4 v1, v[214:217], s[4:5] offset:0// vm: 48 ready: 0
  ds_read_b128 v[18:21], v0 offset:2048// lgkm: 14 ready: 0
  s_waitcnt lgkmcnt(13) & vmcnt(47)// v[218:221] ready, v[26:29] stored
  global_store_dwordx4 v1, v[218:221], s[4:5] offset:1024// vm: 48 ready: 0
  ds_read_b128 v[22:25], v0 offset:3072// lgkm: 14 ready: 0
  s_waitcnt lgkmcnt(13) & vmcnt(47)// v[222:225] ready, v[30:33] stored
  global_store_dwordx4 v1, v[222:225], s[4:5] offset:2048// vm: 48 ready: 0
  ds_read_b128 v[26:29], v0 offset:4096// lgkm: 14 ready: 0
  s_waitcnt lgkmcnt(13) & vmcnt(47)// v[226:229] ready, v[34:37] stored
  global_store_dwordx4 v1, v[226:229], s[4:5] offset:3072// vm: 48 ready: 0
  v_add_u32 v1, 0x1000, v1
  ds_read_b128 v[30:33], v0 offset:5120// lgkm: 14 ready: 0
  s_waitcnt lgkmcnt(13) & vmcnt(47)// v[230:233] ready, v[38:41] stored
  global_store_dwordx4 v1, v[230:233], s[4:5] offset:0// vm: 48 ready: 0
  ds_read_b128 v[34:37], v0 offset:6144// lgkm: 14 ready: 0
  s_waitcnt lgkmcnt(13) & vmcnt(47)// v[234:237] ready, v[42:45] stored
  global_store_dwordx4 v1, v[234:237], s[4:5] offset:1024// vm: 48 ready: 0
  ds_read_b128 v[38:41], v0 offset:7168// lgkm: 14 ready: 0
  s_waitcnt lgkmcnt(13) & vmcnt(47)// v[238:241] ready, v[46:49] stored
  global_store_dwordx4 v1, v[238:241], s[4:5] offset:2048// vm: 48 ready: 0
  ds_read_b128 v[42:45], v0 offset:8192// lgkm: 14 ready: 0
  s_waitcnt lgkmcnt(13) & vmcnt(47)// v[242:245] ready, v[50:53] stored
  global_store_dwordx4 v1, v[242:245], s[4:5] offset:3072// vm: 48 ready: 0
  v_add_u32 v1, 0x1000, v1
  ds_read_b128 v[46:49], v0 offset:9216// lgkm: 14 ready: 0
  s_waitcnt lgkmcnt(13) & vmcnt(47)// v[246:249] ready, v[54:57] stored
  global_store_dwordx4 v1, v[246:249], s[4:5] offset:0// vm: 48 ready: 0
  ds_read_b128 v[50:53], v0 offset:10240// lgkm: 14 ready: 0
  s_waitcnt lgkmcnt(13) & vmcnt(47)// v[250:253] ready, v[58:61] stored
  global_store_dwordx4 v1, v[250:253], s[4:5] offset:1024// vm: 48 ready: 0
  ds_read_b128 v[54:57], v0 offset:11264// lgkm: 14 ready: 0
  s_waitcnt lgkmcnt(13) & vmcnt(47)// v[2:5] ready, v[62:65] stored
  global_store_dwordx4 v1, v[2:5], s[4:5] offset:2048// vm: 48 ready: 0
  ds_read_b128 v[58:61], v0 offset:12288// lgkm: 14 ready: 0
  s_waitcnt lgkmcnt(13) & vmcnt(47)// v[6:9] ready, v[66:69] stored
  global_store_dwordx4 v1, v[6:9], s[4:5] offset:3072// vm: 48 ready: 0
  v_add_u32 v1, 0x1000, v1
  ds_read_b128 v[62:65], v0 offset:13312// lgkm: 14 ready: 0
  s_waitcnt lgkmcnt(13) & vmcnt(47)// v[10:13] ready, v[70:73] stored
  global_store_dwordx4 v1, v[10:13], s[4:5] offset:0// vm: 48 ready: 0
  ds_read_b128 v[66:69], v0 offset:14336// lgkm: 14 ready: 0
  s_waitcnt lgkmcnt(13) & vmcnt(47)// v[14:17] ready, v[74:77] stored
  global_store_dwordx4 v1, v[14:17], s[4:5] offset:1024// vm: 48 ready: 0
  ds_read_b128 v[70:73], v0 offset:15360// lgkm: 14 ready: 0
  s_waitcnt lgkmcnt(13) & vmcnt(47)// v[18:21] ready, v[78:81] stored
  global_store_dwordx4 v1, v[18:21], s[4:5] offset:2048// vm: 48 ready: 0
  ds_read_b128 v[74:77], v0 offset:16384// lgkm: 14 ready: 0
  s_waitcnt lgkmcnt(13) & vmcnt(47)// v[22:25] ready, v[82:85] stored
  global_store_dwordx4 v1, v[22:25], s[4:5] offset:3072// vm: 48 ready: 0
  v_add_u32 v1, 0x1000, v1
  ds_read_b128 v[78:81], v0 offset:17408// lgkm: 14 ready: 0
  s_waitcnt lgkmcnt(13) & vmcnt(47)// v[26:29] ready, v[86:89] stored
  global_store_dwordx4 v1, v[26:29], s[4:5] offset:0// vm: 48 ready: 0
  ds_read_b128 v[82:85], v0 offset:18432// lgkm: 14 ready: 0
  s_waitcnt lgkmcnt(13) & vmcnt(47)// v[30:33] ready, v[90:93] stored
  global_store_dwordx4 v1, v[30:33], s[4:5] offset:1024// vm: 48 ready: 0
  ds_read_b128 v[86:89], v0 offset:19456// lgkm: 14 ready: 0
  s_waitcnt lgkmcnt(13) & vmcnt(47)// v[34:37] ready, v[94:97] stored
  global_store_dwordx4 v1, v[34:37], s[4:5] offset:2048// vm: 48 ready: 0
  ds_read_b128 v[90:93], v0 offset:20480// lgkm: 14 ready: 0
  s_waitcnt lgkmcnt(13) & vmcnt(47)// v[38:41] ready, v[98:101] stored
  global_store_dwordx4 v1, v[38:41], s[4:5] offset:3072// vm: 48 ready: 0
  v_add_u32 v1, 0x1000, v1
  ds_read_b128 v[94:97], v0 offset:21504// lgkm: 14 ready: 0
  s_waitcnt lgkmcnt(13) & vmcnt(47)// v[42:45] ready, v[102:105] stored
  global_store_dwordx4 v1, v[42:45], s[4:5] offset:0// vm: 48 ready: 0
  ds_read_b128 v[98:101], v0 offset:22528// lgkm: 14 ready: 0
  s_waitcnt lgkmcnt(13) & vmcnt(47)// v[46:49] ready, v[106:109] stored
  global_store_dwordx4 v1, v[46:49], s[4:5] offset:1024// vm: 48 ready: 0
  ds_read_b128 v[102:105], v0 offset:23552// lgkm: 14 ready: 0
  s_waitcnt lgkmcnt(13) & vmcnt(47)// v[50:53] ready, v[110:113] stored
  global_store_dwordx4 v1, v[50:53], s[4:5] offset:2048// vm: 48 ready: 0
  ds_read_b128 v[106:109], v0 offset:24576// lgkm: 14 ready: 0
  s_waitcnt lgkmcnt(13) & vmcnt(47)// v[54:57] ready, v[114:117] stored
  global_store_dwordx4 v1, v[54:57], s[4:5] offset:3072// vm: 48 ready: 0
  v_add_u32 v1, 0x1000, v1
  ds_read_b128 v[110:113], v0 offset:25600// lgkm: 14 ready: 0
  s_waitcnt lgkmcnt(13) & vmcnt(47)// v[58:61] ready, v[118:121] stored
  global_store_dwordx4 v1, v[58:61], s[4:5] offset:0// vm: 48 ready: 0
  ds_read_b128 v[114:117], v0 offset:26624// lgkm: 14 ready: 0
  s_waitcnt lgkmcnt(13) & vmcnt(47)// v[62:65] ready, v[122:125] stored
  global_store_dwordx4 v1, v[62:65], s[4:5] offset:1024// vm: 48 ready: 0
  ds_read_b128 v[118:121], v0 offset:27648// lgkm: 14 ready: 0
  s_waitcnt lgkmcnt(13) & vmcnt(47)// v[66:69] ready, v[126:129] stored
  global_store_dwordx4 v1, v[66:69], s[4:5] offset:2048// vm: 48 ready: 0
  ds_read_b128 v[122:125], v0 offset:28672// lgkm: 14 ready: 0
  s_waitcnt lgkmcnt(13) & vmcnt(47)// v[70:73] ready, v[130:133] stored
  global_store_dwordx4 v1, v[70:73], s[4:5] offset:3072// vm: 48 ready: 0
  v_add_u32 v1, 0x1000, v1
  ds_read_b128 v[126:129], v0 offset:29696// lgkm: 14 ready: 0
  s_waitcnt lgkmcnt(13) & vmcnt(47)// v[74:77] ready, v[134:137] stored
  global_store_dwordx4 v1, v[74:77], s[4:5] offset:0// vm: 48 ready: 0
  ds_read_b128 v[130:133], v0 offset:30720// lgkm: 14 ready: 0
  s_waitcnt lgkmcnt(13) & vmcnt(47)// v[78:81] ready, v[138:141] stored
  global_store_dwordx4 v1, v[78:81], s[4:5] offset:1024// vm: 48 ready: 0
  ds_read_b128 v[134:137], v0 offset:31744// lgkm: 14 ready: 0
  s_waitcnt lgkmcnt(13) & vmcnt(47)// v[82:85] ready, v[142:145] stored
  global_store_dwordx4 v1, v[82:85], s[4:5] offset:2048// vm: 48 ready: 0
  s_waitcnt lgkmcnt(12) & vmcnt(47)// v[86:89] ready, v[146:149] stored
  global_store_dwordx4 v1, v[86:89], s[4:5] offset:3072// vm: 48 ready: 0
  v_add_u32 v1, 0x1000, v1
  s_waitcnt lgkmcnt(11) & vmcnt(47)// v[90:93] ready, v[150:153] stored
  global_store_dwordx4 v1, v[90:93], s[4:5] offset:0// vm: 48 ready: 0
  s_waitcnt lgkmcnt(10) & vmcnt(47)// v[94:97] ready, v[154:157] stored
  global_store_dwordx4 v1, v[94:97], s[4:5] offset:1024// vm: 48 ready: 0
  s_waitcnt lgkmcnt(9) & vmcnt(47)// v[98:101] ready, v[158:161] stored
  global_store_dwordx4 v1, v[98:101], s[4:5] offset:2048// vm: 48 ready: 0
  s_waitcnt lgkmcnt(8) & vmcnt(47)// v[102:105] ready, v[162:165] stored
  global_store_dwordx4 v1, v[102:105], s[4:5] offset:3072// vm: 48 ready: 0
  v_add_u32 v1, 0x1000, v1
  s_waitcnt lgkmcnt(7) & vmcnt(47)// v[106:109] ready, v[166:169] stored
  global_store_dwordx4 v1, v[106:109], s[4:5] offset:0// vm: 48 ready: 0
  s_waitcnt lgkmcnt(6) & vmcnt(47)// v[110:113] ready, v[170:173] stored
  global_store_dwordx4 v1, v[110:113], s[4:5] offset:1024// vm: 48 ready: 0
  s_waitcnt lgkmcnt(5) & vmcnt(47)// v[114:117] ready, v[174:177] stored
  global_store_dwordx4 v1, v[114:117], s[4:5] offset:2048// vm: 48 ready: 0
  s_waitcnt lgkmcnt(4) & vmcnt(47)// v[118:121] ready, v[178:181] stored
  global_store_dwordx4 v1, v[118:121], s[4:5] offset:3072// vm: 48 ready: 0
  v_add_u32 v1, 0x1000, v1
  s_waitcnt lgkmcnt(3) & vmcnt(47)// v[122:125] ready, v[182:185] stored
  global_store_dwordx4 v1, v[122:125], s[4:5] offset:0// vm: 48 ready: 0
  s_waitcnt lgkmcnt(2) & vmcnt(47)// v[126:129] ready, v[186:189] stored
  global_store_dwordx4 v1, v[126:129], s[4:5] offset:1024// vm: 48 ready: 0
  s_waitcnt lgkmcnt(1) & vmcnt(47)// v[130:133] ready, v[190:193] stored
  global_store_dwordx4 v1, v[130:133], s[4:5] offset:2048// vm: 48 ready: 0
  s_waitcnt lgkmcnt(0) & vmcnt(47)// v[134:137] ready, v[194:197] stored
  global_store_dwordx4 v1, v[134:137], s[4:5] offset:3072// vm: 48 ready: 0
  s_waitcnt vmcnt(0)
  s_endpgm
.rodata
.p2align 6
.amdhsa_kernel read_lds
  .amdhsa_next_free_sgpr 6
  .amdhsa_next_free_vgpr 256
  .amdhsa_accum_offset 256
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
- .name: 'read_lds'
  .symbol: read_lds.kd
  .kernarg_segment_size: 8
  .group_segment_fixed_size: 163840
  .private_segment_fixed_size: 0
  .kernarg_segment_align: 4
  .wavefront_size: 64
  .sgpr_count: 6
  .vgpr_count: 254
  .agpr_count: 0
  .max_flat_workgroup_size: 64
  .args:
  - .name: 'out_ptr'
    .size: 8
    .value_kind: global_buffer
    .offset: 0
    .address_space: global
    .is_const: false
.end_amdgpu_metadata

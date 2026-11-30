
// Copyright Advanced Micro Devices, Inc.
// SPDX-License-Identifier: MIT
// THIS FILE IS GENERATED. DO NOT MODIFY MANUALLY!

.text
.globl hwreg_test
.p2align 8
.type hwreg_test,@function
// superasm.kernel.function_begin:
  hwreg_test:
// samples.cdna3.hwreg.hwreg_test:
  v_lshlrev_b32 v1, 0x2, v0
  s_load_dwordx2 s[2:3], s[0:1], 0x0
  s_load_dwordx4 s[4:7], s[0:1], 0x8
  s_load_dwordx2 s[8:9], s[0:1], 0x18
  s_load_dwordx2 s[12:13], s[0:1], 0x20
  s_waitcnt lgkmcnt(0)
// superasm.std.cdna3.lib.get_memrealtime:
  s_memrealtime s[14:15]
  s_waitcnt lgkmcnt(0)
// samples.cdna3.hwreg.hwreg_test:
  buffer_load_dwordx4 v[2:5], v1, s[4:7], 0x0 offen
  buffer_load_dwordx4 v[6:9], v1, s[4:7], 0x0 offen offset:1024
// superasm.std.cdna3.lib.get_vmcnt:
  s_getreg_b32 s20, hwreg(HW_REG_IB_STS, 0, 4)
  s_getreg_b32 s10, hwreg(HW_REG_IB_STS, 22, 2)
  s_lshl_b32 s10, s10, 0x4
  s_or_b32 s20, s20, s10
// samples.cdna3.hwreg.hwreg_test:
  s_waitcnt vmcnt(1)
// superasm.std.cdna3.lib.get_vmcnt:
  s_getreg_b32 s21, hwreg(HW_REG_IB_STS, 0, 4)
  s_getreg_b32 s10, hwreg(HW_REG_IB_STS, 22, 2)
  s_lshl_b32 s10, s10, 0x4
  s_or_b32 s21, s21, s10
// samples.cdna3.hwreg.hwreg_test:
  s_waitcnt vmcnt(0)
  buffer_store_dword v2, v1, s[4:7], 0x0 offen offset:1024
// superasm.std.cdna3.lib.get_vmcnt:
  s_getreg_b32 s22, hwreg(HW_REG_IB_STS, 0, 4)
  s_getreg_b32 s10, hwreg(HW_REG_IB_STS, 22, 2)
  s_lshl_b32 s10, s10, 0x4
  s_or_b32 s22, s22, s10
// samples.cdna3.hwreg.hwreg_test:
  s_waitcnt lgkmcnt(0) & vmcnt(0)
  s_load_dword s26, s[8:9], 0x0
  s_load_dword s27, s[8:9], 0x4
  s_load_dword s28, s[8:9], 0x8
// samples.cdna3.hwreg.LGKM:
  s_getreg_b32 s23, hwreg(HW_REG_IB_STS, 8, 4)
// samples.cdna3.hwreg.hwreg_test:
  s_waitcnt lgkmcnt(0)
  s_load_dwordx2 s[26:27], s[8:9], 0x0
// samples.cdna3.hwreg.LGKM:
  s_getreg_b32 s24, hwreg(HW_REG_IB_STS, 8, 4)
// samples.cdna3.hwreg.hwreg_test:
  s_waitcnt lgkmcnt(0)
  s_load_dwordx4 s[28:31], s[8:9], 0x10
// samples.cdna3.hwreg.LGKM:
  s_getreg_b32 s25, hwreg(HW_REG_IB_STS, 8, 4)
// samples.cdna3.hwreg.hwreg_test:
  s_store_dword s20, s[2:3], 0x0
  s_store_dword s21, s[2:3], 0x4
  s_store_dword s22, s[2:3], 0x8
  s_store_dword s23, s[2:3], 0xc
  s_store_dword s24, s[2:3], 0x10
  s_store_dword s25, s[2:3], 0x14
  s_waitcnt lgkmcnt(0) & vmcnt(0)
// superasm.std.cdna3.lib.get_memrealtime:
  s_memrealtime s[16:17]
  s_waitcnt lgkmcnt(0)
// superasm.std.cdna3.lib.s_sub_u64:
  s_sub_u32 s18, s16, s14
  s_subb_u32 s19, s17, s15
// samples.cdna3.hwreg.hwreg_test:
  s_store_dwordx2 s[18:19], s[12:13], 0x0
  s_waitcnt lgkmcnt(0)
// superasm.std.cdna3.lib.scalar_writeback:
  s_dcache_wb
  s_waitcnt lgkmcnt(0)
// samples.cdna3.hwreg.hwreg_test:
  s_endpgm
.rodata
.p2align 6
.amdhsa_kernel hwreg_test
  .amdhsa_next_free_sgpr 32
  .amdhsa_next_free_vgpr 12
  .amdhsa_accum_offset 12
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
- .name: 'hwreg_test'
  .symbol: hwreg_test.kd
  .kernarg_segment_size: 40
  .group_segment_fixed_size: 0
  .private_segment_fixed_size: 0
  .kernarg_segment_align: 4
  .wavefront_size: 64
  .sgpr_count: 32
  .vgpr_count: 10
  .agpr_count: 0
  .max_flat_workgroup_size: 64
  .args:
  - .name: 'TestResults'
    .size: 8
    .value_kind: global_buffer
    .offset: 0
    .address_space: global
    .is_const: false
  - .name: 'InOutMubuf'
    .size: 16
    .value_kind: by_value
    .offset: 8
  - .name: 'InOutMubuf_base'
    .size: 8
    .value_kind: global_buffer
    .offset: 24
    .address_space: global
    .is_const: false
  - .name: 'Ticks'
    .size: 8
    .value_kind: global_buffer
    .offset: 32
    .address_space: global
    .is_const: false
.end_amdgpu_metadata

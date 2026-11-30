<!-- Copyright Advanced Micro Devices, Inc. -->
<!-- SPDX-License-Identifier: MIT -->

# NONE
ds_nop

ds_gws_sema_p                                                                 offset gds
ds_gws_sema_release_all                                                       offset gds
ds_gws_sema_v                                                                 offset gds

# VDST
ds_append                      vdst                                           offset gds
ds_consume                     vdst                                           offset gds
ds_read_addtid_b32             vdst                                           offset gds

# VDATA
ds_gws_barrier                             vdata                              offset gds
ds_gws_init                                vdata                              offset gds
ds_gws_sema_br                             vdata                              offset gds
ds_write_addtid_b32                        vdata                              offset gds

# VDST VADDR
ds_read_b128                   vdst,       vaddr                              offset gds
ds_read_b32                    vdst,       vaddr                              offset gds
ds_read_b64                    vdst,       vaddr                              offset gds
ds_read_b96                    vdst,       vaddr                              offset gds
ds_read_i16                    vdst,       vaddr                              offset gds
ds_read_i8                     vdst,       vaddr                              offset gds
ds_read_i8_d16                 vdst,       vaddr                              offset gds
ds_read_i8_d16_hi              vdst,       vaddr                              offset gds
ds_read_u16                    vdst,       vaddr                              offset gds
ds_read_u16_d16                vdst,       vaddr                              offset gds
ds_read_u16_d16_hi             vdst,       vaddr                              offset gds
ds_read_u8                     vdst,       vaddr                              offset gds
ds_read_u8_d16                 vdst,       vaddr                              offset gds
ds_read_u8_d16_hi              vdst,       vaddr                              offset gds

ds_swizzle_b32                 vdst,       vaddr                              pattern gds

ds_read2_b32                   vdst:b32x2, vaddr                              offset0 offset1 gds
ds_read2st64_b32               vdst:b32x2, vaddr                              offset0 offset1 gds

ds_read2_b64                   vdst:b64x2, vaddr                              offset0 offset1 gds
ds_read2st64_b64               vdst:b64x2, vaddr                              offset0 offset1 gds

# VADDR VDATA
ds_add_f32                                 vaddr,    vdata                    offset gds
ds_add_f64                                 vaddr,    vdata                    offset gds
ds_add_u32                                 vaddr,    vdata                    offset gds
ds_add_u64                                 vaddr,    vdata                    offset gds
ds_and_b32                                 vaddr,    vdata                    offset gds
ds_and_b64                                 vaddr,    vdata                    offset gds
ds_dec_u32                                 vaddr,    vdata                    offset gds
ds_dec_u64                                 vaddr,    vdata                    offset gds
ds_inc_u32                                 vaddr,    vdata                    offset gds
ds_inc_u64                                 vaddr,    vdata                    offset gds
ds_max_f32                                 vaddr,    vdata                    offset gds
ds_max_f64                                 vaddr,    vdata                    offset gds
ds_max_i32                                 vaddr,    vdata                    offset gds
ds_max_i64                                 vaddr,    vdata                    offset gds
ds_max_u32                                 vaddr,    vdata                    offset gds
ds_max_u64                                 vaddr,    vdata                    offset gds
ds_min_f32                                 vaddr,    vdata                    offset gds
ds_min_f64                                 vaddr,    vdata                    offset gds
ds_min_i32                                 vaddr,    vdata                    offset gds
ds_min_i64                                 vaddr,    vdata                    offset gds
ds_min_u32                                 vaddr,    vdata                    offset gds
ds_min_u64                                 vaddr,    vdata                    offset gds
ds_or_b32                                  vaddr,    vdata                    offset gds
ds_or_b64                                  vaddr,    vdata                    offset gds
ds_pk_add_bf16                             vaddr,    vdata                    offset gds
ds_pk_add_f16                              vaddr,    vdata                    offset gds
ds_rsub_u32                                vaddr,    vdata                    offset gds
ds_rsub_u64                                vaddr,    vdata                    offset gds
ds_sub_u32                                 vaddr,    vdata                    offset gds
ds_sub_u64                                 vaddr,    vdata                    offset gds
ds_write_b128                              vaddr,    vdata                    offset gds
ds_write_b16                               vaddr,    vdata                    offset gds
ds_write_b16_d16_hi                        vaddr,    vdata                    offset gds
ds_write_b32                               vaddr,    vdata                    offset gds
ds_write_b64                               vaddr,    vdata                    offset gds
ds_write_b8                                vaddr,    vdata                    offset gds
ds_write_b8_d16_hi                         vaddr,    vdata                    offset gds
ds_write_b96                               vaddr,    vdata                    offset gds
ds_xor_b32                                 vaddr,    vdata                    offset gds
ds_xor_b64                                 vaddr,    vdata                    offset gds

# VDST VADDR VDATA
ds_bpermute_b32                vdst,       vaddr,    vdata                    offset
ds_permute_b32                 vdst,       vaddr,    vdata                    offset

ds_add_rtn_f32                 vdst,       vaddr,    vdata                    offset gds
ds_add_rtn_f64                 vdst,       vaddr,    vdata                    offset gds
ds_add_rtn_u32                 vdst,       vaddr,    vdata                    offset gds
ds_add_rtn_u64                 vdst,       vaddr,    vdata                    offset gds
ds_and_rtn_b32                 vdst,       vaddr,    vdata                    offset gds
ds_and_rtn_b64                 vdst,       vaddr,    vdata                    offset gds
ds_condxchg32_rtn_b64          vdst,       vaddr,    vdata                    offset gds
ds_dec_rtn_u32                 vdst,       vaddr,    vdata                    offset gds
ds_dec_rtn_u64                 vdst,       vaddr,    vdata                    offset gds
ds_inc_rtn_u32                 vdst,       vaddr,    vdata                    offset gds
ds_inc_rtn_u64                 vdst,       vaddr,    vdata                    offset gds
ds_max_rtn_f32                 vdst,       vaddr,    vdata                    offset gds
ds_max_rtn_f64                 vdst,       vaddr,    vdata                    offset gds
ds_max_rtn_i32                 vdst,       vaddr,    vdata                    offset gds
ds_max_rtn_i64                 vdst,       vaddr,    vdata                    offset gds
ds_max_rtn_u32                 vdst,       vaddr,    vdata                    offset gds
ds_max_rtn_u64                 vdst,       vaddr,    vdata                    offset gds
ds_min_rtn_f32                 vdst,       vaddr,    vdata                    offset gds
ds_min_rtn_f64                 vdst,       vaddr,    vdata                    offset gds
ds_min_rtn_i32                 vdst,       vaddr,    vdata                    offset gds
ds_min_rtn_i64                 vdst,       vaddr,    vdata                    offset gds
ds_min_rtn_u32                 vdst,       vaddr,    vdata                    offset gds
ds_min_rtn_u64                 vdst,       vaddr,    vdata                    offset gds
ds_or_rtn_b32                  vdst,       vaddr,    vdata                    offset gds
ds_or_rtn_b64                  vdst,       vaddr,    vdata                    offset gds
ds_pk_add_rtn_bf16             vdst,       vaddr,    vdata                    offset gds
ds_pk_add_rtn_f16              vdst,       vaddr,    vdata                    offset gds
ds_rsub_rtn_u32                vdst,       vaddr,    vdata                    offset gds
ds_rsub_rtn_u64                vdst,       vaddr,    vdata                    offset gds
ds_sub_rtn_u32                 vdst,       vaddr,    vdata                    offset gds
ds_sub_rtn_u64                 vdst,       vaddr,    vdata                    offset gds
ds_wrxchg_rtn_b32              vdst,       vaddr,    vdata                    offset gds
ds_wrxchg_rtn_b64              vdst,       vaddr,    vdata                    offset gds
ds_xor_rtn_b32                 vdst,       vaddr,    vdata                    offset gds
ds_xor_rtn_b64                 vdst,       vaddr,    vdata                    offset gds

# ADDR VDATA0 VDATA1
ds_cmpst_b32                               vaddr,    vdata0,   vdata1         offset gds
ds_cmpst_b64                               vaddr,    vdata0,   vdata1         offset gds
ds_cmpst_f32                               vaddr,    vdata0,   vdata1         offset gds
ds_cmpst_f64                               vaddr,    vdata0,   vdata1         offset gds
ds_mskor_b32                               vaddr,    vdata0,   vdata1         offset gds
ds_mskor_b64                               vaddr,    vdata0,   vdata1         offset gds

ds_write2_b32                              vaddr,    vdata0,   vdata1         offset0 offset1 gds
ds_write2_b64                              vaddr,    vdata0,   vdata1         offset0 offset1 gds
ds_write2st64_b32                          vaddr,    vdata0,   vdata1         offset0 offset1 gds
ds_write2st64_b64                          vaddr,    vdata0,   vdata1         offset0 offset1 gds

# VDST VADDR VDATA0 VDATA1
ds_cmpst_rtn_b32               vdst,       vaddr,    vdata0,   vdata1         offset gds
ds_cmpst_rtn_b64               vdst,       vaddr,    vdata0,   vdata1         offset gds
ds_cmpst_rtn_f32               vdst,       vaddr,    vdata0,   vdata1         offset gds
ds_cmpst_rtn_f64               vdst,       vaddr,    vdata0,   vdata1         offset gds
ds_mskor_rtn_b32               vdst,       vaddr,    vdata0,   vdata1         offset gds
ds_mskor_rtn_b64               vdst,       vaddr,    vdata0,   vdata1         offset gds
ds_wrap_rtn_b32                vdst,       vaddr,    vdata0,   vdata1         offset gds

ds_wrxchg2_rtn_b32             vdst:b32x2, vaddr,    vdata0,   vdata1         offset0 offset1 gds
ds_wrxchg2st64_rtn_b32         vdst:b32x2, vaddr,    vdata0,   vdata1         offset0 offset1 gds

ds_wrxchg2_rtn_b64             vdst:b64x2, vaddr,    vdata0,   vdata1         offset0 offset1 gds
ds_wrxchg2st64_rtn_b64         vdst:b64x2, vaddr,    vdata0,   vdata1         offset0 offset1 gds
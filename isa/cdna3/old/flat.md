<!-- Copyright Advanced Micro Devices, Inc. -->
<!-- SPDX-License-Identifier: MIT -->

# VDST VADDR
flat_load_dword                vdst,         vaddr                              offset12 sc0 nt sc1
flat_load_dwordx2              vdst,         vaddr                              offset12 sc0 nt sc1
flat_load_dwordx3              vdst,         vaddr                              offset12 sc0 nt sc1
flat_load_dwordx4              vdst,         vaddr                              offset12 sc0 nt sc1
flat_load_sbyte                vdst,         vaddr                              offset12 sc0 nt sc1
flat_load_sbyte_d16            vdst,         vaddr                              offset12 sc0 nt sc1
flat_load_sbyte_d16_hi         vdst,         vaddr                              offset12 sc0 nt sc1
flat_load_short_d16            vdst,         vaddr                              offset12 sc0 nt sc1
flat_load_short_d16_hi         vdst,         vaddr                              offset12 sc0 nt sc1
flat_load_sshort               vdst,         vaddr                              offset12 sc0 nt sc1
flat_load_ubyte                vdst,         vaddr                              offset12 sc0 nt sc1
flat_load_ubyte_d16            vdst,         vaddr                              offset12 sc0 nt sc1
flat_load_ubyte_d16_hi         vdst,         vaddr                              offset12 sc0 nt sc1
flat_load_ushort               vdst,         vaddr                              offset12 sc0 nt sc1

# VADDR VDATA
flat_store_byte                              vaddr,    vdata                    offset12 sc0 nt sc1
flat_store_byte_d16_hi                       vaddr,    vdata                    offset12 sc0 nt sc1
flat_store_dword                             vaddr,    vdata                    offset12 sc0 nt sc1
flat_store_dwordx2                           vaddr,    vdata                    offset12 sc0 nt sc1
flat_store_dwordx3                           vaddr,    vdata                    offset12 sc0 nt sc1
flat_store_dwordx4                           vaddr,    vdata                    offset12 sc0 nt sc1
flat_store_short                             vaddr,    vdata                    offset12 sc0 nt sc1
flat_store_short_d16_hi                      vaddr,    vdata                    offset12 sc0 nt sc1

# VADDR SADDR
global_load_lds_dword                        vaddr,    saddr                    offset13s sc0 nt sc1
global_load_lds_sbyte                        vaddr,    saddr                    offset13s sc0 nt sc1
global_load_lds_sshort                       vaddr,    saddr                    offset13s sc0 nt sc1
global_load_lds_ubyte                        vaddr,    saddr                    offset13s sc0 nt sc1
global_load_lds_ushort                       vaddr,    saddr                    offset13s sc0 nt sc1

scratch_load_lds_dword                       vaddr,    saddr                    offset13s sc0 nt sc1
scratch_load_lds_sbyte                       vaddr,    saddr                    offset13s sc0 nt sc1
scratch_load_lds_sshort                      vaddr,    saddr                    offset13s sc0 nt sc1
scratch_load_lds_ubyte                       vaddr,    saddr                    offset13s sc0 nt sc1
scratch_load_lds_ushort                      vaddr,    saddr                    offset13s sc0 nt sc1

# VDST VADDR SADDR
global_load_dword              vdst,         vaddr,    saddr                    offset13s sc0 nt sc1
global_load_dwordx2            vdst,         vaddr,    saddr                    offset13s sc0 nt sc1
global_load_dwordx3            vdst,         vaddr,    saddr                    offset13s sc0 nt sc1
global_load_dwordx4            vdst,         vaddr,    saddr                    offset13s sc0 nt sc1
global_load_sbyte              vdst,         vaddr,    saddr                    offset13s sc0 nt sc1
global_load_sbyte_d16          vdst,         vaddr,    saddr                    offset13s sc0 nt sc1
global_load_sbyte_d16_hi       vdst,         vaddr,    saddr                    offset13s sc0 nt sc1
global_load_short_d16          vdst,         vaddr,    saddr                    offset13s sc0 nt sc1
global_load_short_d16_hi       vdst,         vaddr,    saddr                    offset13s sc0 nt sc1
global_load_sshort             vdst,         vaddr,    saddr                    offset13s sc0 nt sc1
global_load_ubyte              vdst,         vaddr,    saddr                    offset13s sc0 nt sc1
global_load_ubyte_d16          vdst,         vaddr,    saddr                    offset13s sc0 nt sc1
global_load_ubyte_d16_hi       vdst,         vaddr,    saddr                    offset13s sc0 nt sc1
global_load_ushort             vdst,         vaddr,    saddr                    offset13s sc0 nt sc1

scratch_load_dword             vdst,         vaddr,    saddr                    offset13s sc0 nt sc1
scratch_load_dwordx2           vdst,         vaddr,    saddr                    offset13s sc0 nt sc1
scratch_load_dwordx3           vdst,         vaddr,    saddr                    offset13s sc0 nt sc1
scratch_load_dwordx4           vdst,         vaddr,    saddr                    offset13s sc0 nt sc1
scratch_load_sbyte             vdst,         vaddr,    saddr                    offset13s sc0 nt sc1
scratch_load_sbyte_d16         vdst,         vaddr,    saddr                    offset13s sc0 nt sc1
scratch_load_sbyte_d16_hi      vdst,         vaddr,    saddr                    offset13s sc0 nt sc1
scratch_load_short_d16         vdst,         vaddr,    saddr                    offset13s sc0 nt sc1
scratch_load_short_d16_hi      vdst,         vaddr,    saddr                    offset13s sc0 nt sc1
scratch_load_sshort            vdst,         vaddr,    saddr                    offset13s sc0 nt sc1
scratch_load_ubyte             vdst,         vaddr,    saddr                    offset13s sc0 nt sc1
scratch_load_ubyte_d16         vdst,         vaddr,    saddr                    offset13s sc0 nt sc1
scratch_load_ubyte_d16_hi      vdst,         vaddr,    saddr                    offset13s sc0 nt sc1
scratch_load_ushort            vdst,         vaddr,    saddr                    offset13s sc0 nt sc1

# VADDR VDATA SADDR
global_store_byte                            vaddr,    vdata,       saddr       offset13s sc0 nt sc1
global_store_byte_d16_hi                     vaddr,    vdata,       saddr       offset13s sc0 nt sc1
global_store_dword                           vaddr,    vdata,       saddr       offset13s sc0 nt sc1
global_store_dwordx2                         vaddr,    vdata,       saddr       offset13s sc0 nt sc1
global_store_dwordx3                         vaddr,    vdata,       saddr       offset13s sc0 nt sc1
global_store_dwordx4                         vaddr,    vdata,       saddr       offset13s sc0 nt sc1
global_store_short                           vaddr,    vdata,       saddr       offset13s sc0 nt sc1
global_store_short_d16_hi                    vaddr,    vdata,       saddr       offset13s sc0 nt sc1

scratch_store_byte                           vaddr,    vdata,       saddr       offset13s sc0 nt sc1
scratch_store_byte_d16_hi                    vaddr,    vdata,       saddr       offset13s sc0 nt sc1
scratch_store_dword                          vaddr,    vdata,       saddr       offset13s sc0 nt sc1
scratch_store_dwordx2                        vaddr,    vdata,       saddr       offset13s sc0 nt sc1
scratch_store_dwordx3                        vaddr,    vdata,       saddr       offset13s sc0 nt sc1
scratch_store_dwordx4                        vaddr,    vdata,       saddr       offset13s sc0 nt sc1
scratch_store_short                          vaddr,    vdata,       saddr       offset13s sc0 nt sc1
scratch_store_short_d16_hi                   vaddr,    vdata,       saddr       offset13s sc0 nt sc1

# VDST VADDR VDATA
flat_atomic_add                vdst:opt,     vaddr,    vdata                    offset12 sc0 nt sc1
flat_atomic_add_f32            vdst:opt,     vaddr,    vdata                    offset12 sc0 nt sc1
flat_atomic_add_f64            vdst:opt,     vaddr,    vdata                    offset12 sc0 nt sc1
flat_atomic_add_x2             vdst:opt,     vaddr,    vdata                    offset12 sc0 nt sc1
flat_atomic_and                vdst:opt,     vaddr,    vdata                    offset12 sc0 nt sc1
flat_atomic_and_x2             vdst:opt,     vaddr,    vdata                    offset12 sc0 nt sc1
flat_atomic_max_f64            vdst:opt,     vaddr,    vdata                    offset12 sc0 nt sc1
flat_atomic_min_f64            vdst:opt,     vaddr,    vdata                    offset12 sc0 nt sc1
flat_atomic_or                 vdst:opt,     vaddr,    vdata                    offset12 sc0 nt sc1
flat_atomic_or_x2              vdst:opt,     vaddr,    vdata                    offset12 sc0 nt sc1
flat_atomic_pk_add_bf16        vdst:opt,     vaddr,    vdata                    offset12 sc0 nt sc1
flat_atomic_pk_add_f16         vdst:opt,     vaddr,    vdata                    offset12 sc0 nt sc1
flat_atomic_sub                vdst:opt,     vaddr,    vdata                    offset12 sc0 nt sc1
flat_atomic_sub_x2             vdst:opt,     vaddr,    vdata                    offset12 sc0 nt sc1
flat_atomic_swap               vdst:opt,     vaddr,    vdata                    offset12 sc0 nt sc1
flat_atomic_swap_x2            vdst:opt,     vaddr,    vdata                    offset12 sc0 nt sc1
flat_atomic_xor                vdst:opt,     vaddr,    vdata                    offset12 sc0 nt sc1
flat_atomic_xor_x2             vdst:opt,     vaddr,    vdata                    offset12 sc0 nt sc1

flat_atomic_cmpswap            vdst:opt,     vaddr,    vdata:b32x2              offset12 sc0 nt sc1

flat_atomic_cmpswap_x2         vdst:opt,     vaddr,    vdata:b64x2              offset12 sc0 nt sc1

flat_atomic_smax               vdst:opt:i32, vaddr,    vdata:i32                offset12 sc0 nt sc1
flat_atomic_smin               vdst:opt:i32, vaddr,    vdata:i32                offset12 sc0 nt sc1

flat_atomic_smax_x2            vdst:opt:i64, vaddr,    vdata:i64                offset12 sc0 nt sc1
flat_atomic_smin_x2            vdst:opt:i64, vaddr,    vdata:i64                offset12 sc0 nt sc1

flat_atomic_dec                vdst:opt:u32, vaddr,    vdata:u32                offset12 sc0 nt sc1
flat_atomic_inc                vdst:opt:u32, vaddr,    vdata:u32                offset12 sc0 nt sc1
flat_atomic_umax               vdst:opt:u32, vaddr,    vdata:u32                offset12 sc0 nt sc1
flat_atomic_umin               vdst:opt:u32, vaddr,    vdata:u32                offset12 sc0 nt sc1

flat_atomic_dec_x2             vdst:opt:u64, vaddr,    vdata:u64                offset12 sc0 nt sc1
flat_atomic_inc_x2             vdst:opt:u64, vaddr,    vdata:u64                offset12 sc0 nt sc1
flat_atomic_umax_x2            vdst:opt:u64, vaddr,    vdata:u64                offset12 sc0 nt sc1
flat_atomic_umin_x2            vdst:opt:u64, vaddr,    vdata:u64                offset12 sc0 nt sc1

# VDST VADDR VDATA SADDR
global_atomic_add              vdst:opt,     vaddr,    vdata,       saddr       offset13s sc0 nt sc1
global_atomic_add_f32          vdst:opt,     vaddr,    vdata,       saddr       offset13s sc0 nt sc1
global_atomic_add_f64          vdst:opt,     vaddr,    vdata,       saddr       offset13s sc0 nt sc1
global_atomic_add_x2           vdst:opt,     vaddr,    vdata,       saddr       offset13s sc0 nt sc1
global_atomic_and              vdst:opt,     vaddr,    vdata,       saddr       offset13s sc0 nt sc1
global_atomic_and_x2           vdst:opt,     vaddr,    vdata,       saddr       offset13s sc0 nt sc1
global_atomic_max_f64          vdst:opt,     vaddr,    vdata,       saddr       offset13s sc0 nt sc1
global_atomic_min_f64          vdst:opt,     vaddr,    vdata,       saddr       offset13s sc0 nt sc1
global_atomic_or               vdst:opt,     vaddr,    vdata,       saddr       offset13s sc0 nt sc1
global_atomic_or_x2            vdst:opt,     vaddr,    vdata,       saddr       offset13s sc0 nt sc1
global_atomic_pk_add_bf16      vdst:opt,     vaddr,    vdata,       saddr       offset13s sc0 nt sc1
global_atomic_pk_add_f16       vdst:opt,     vaddr,    vdata,       saddr       offset13s sc0 nt sc1
global_atomic_sub              vdst:opt,     vaddr,    vdata,       saddr       offset13s sc0 nt sc1
global_atomic_sub_x2           vdst:opt,     vaddr,    vdata,       saddr       offset13s sc0 nt sc1
global_atomic_swap             vdst:opt,     vaddr,    vdata,       saddr       offset13s sc0 nt sc1
global_atomic_swap_x2          vdst:opt,     vaddr,    vdata,       saddr       offset13s sc0 nt sc1
global_atomic_xor              vdst:opt,     vaddr,    vdata,       saddr       offset13s sc0 nt sc1
global_atomic_xor_x2           vdst:opt,     vaddr,    vdata,       saddr       offset13s sc0 nt sc1

global_atomic_cmpswap          vdst:opt,     vaddr,    vdata:b32x2, saddr       offset13s sc0 nt sc1

global_atomic_cmpswap_x2       vdst:opt,     vaddr,    vdata:b64x2, saddr       offset13s sc0 nt sc1

global_atomic_smax             vdst:opt:i32, vaddr,    vdata:i32,   saddr       offset13s sc0 nt sc1
global_atomic_smin             vdst:opt:i32, vaddr,    vdata:i32,   saddr       offset13s sc0 nt sc1

global_atomic_smax_x2          vdst:opt:i64, vaddr,    vdata:i64,   saddr       offset13s sc0 nt sc1
global_atomic_smin_x2          vdst:opt:i64, vaddr,    vdata:i64,   saddr       offset13s sc0 nt sc1

global_atomic_dec              vdst:opt:u32, vaddr,    vdata:u32,   saddr       offset13s sc0 nt sc1
global_atomic_inc              vdst:opt:u32, vaddr,    vdata:u32,   saddr       offset13s sc0 nt sc1
global_atomic_umax             vdst:opt:u32, vaddr,    vdata:u32,   saddr       offset13s sc0 nt sc1
global_atomic_umin             vdst:opt:u32, vaddr,    vdata:u32,   saddr       offset13s sc0 nt sc1

global_atomic_dec_x2           vdst:opt:u64, vaddr,    vdata:u64,   saddr       offset13s sc0 nt sc1
global_atomic_inc_x2           vdst:opt:u64, vaddr,    vdata:u64,   saddr       offset13s sc0 nt sc1
global_atomic_umax_x2          vdst:opt:u64, vaddr,    vdata:u64,   saddr       offset13s sc0 nt sc1
global_atomic_umin_x2          vdst:opt:u64, vaddr,    vdata:u64,   saddr       offset13s sc0 nt sc1
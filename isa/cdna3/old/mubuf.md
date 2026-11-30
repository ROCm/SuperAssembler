<!-- Copyright Advanced Micro Devices, Inc. -->
<!-- SPDX-License-Identifier: MIT -->

# NONE
buffer_inv
buffer_wbl2

# VDST VADDR SRSRC SOFFSET
buffer_load_dwordx2           vdst,     vaddr,           srsrc, soffset          idxen offen offset12 sc0 nt sc1
buffer_load_dwordx3           vdst,     vaddr,           srsrc, soffset          idxen offen offset12 sc0 nt sc1
buffer_load_dwordx4           vdst,     vaddr,           srsrc, soffset          idxen offen offset12 sc0 nt sc1
buffer_load_format_d16_hi_x   vdst,     vaddr,           srsrc, soffset          idxen offen offset12 sc0 nt sc1
buffer_load_format_d16_x      vdst,     vaddr,           srsrc, soffset          idxen offen offset12 sc0 nt sc1
buffer_load_format_d16_xy     vdst,     vaddr,           srsrc, soffset          idxen offen offset12 sc0 nt sc1
buffer_load_format_d16_xyz    vdst,     vaddr,           srsrc, soffset          idxen offen offset12 sc0 nt sc1
buffer_load_format_d16_xyzw   vdst,     vaddr,           srsrc, soffset          idxen offen offset12 sc0 nt sc1
buffer_load_format_xy         vdst,     vaddr,           srsrc, soffset          idxen offen offset12 sc0 nt sc1
buffer_load_format_xyz        vdst,     vaddr,           srsrc, soffset          idxen offen offset12 sc0 nt sc1
buffer_load_format_xyzw       vdst,     vaddr,           srsrc, soffset          idxen offen offset12 sc0 nt sc1
buffer_load_sbyte_d16         vdst,     vaddr,           srsrc, soffset          idxen offen offset12 sc0 nt sc1
buffer_load_sbyte_d16_hi      vdst,     vaddr,           srsrc, soffset          idxen offen offset12 sc0 nt sc1
buffer_load_short_d16         vdst,     vaddr,           srsrc, soffset          idxen offen offset12 sc0 nt sc1
buffer_load_short_d16_hi      vdst,     vaddr,           srsrc, soffset          idxen offen offset12 sc0 nt sc1
buffer_load_ubyte_d16         vdst,     vaddr,           srsrc, soffset          idxen offen offset12 sc0 nt sc1
buffer_load_ubyte_d16_hi      vdst,     vaddr,           srsrc, soffset          idxen offen offset12 sc0 nt sc1

buffer_load_dword             vdst:opt, vaddr,           srsrc, soffset          idxen offen offset12 sc0 nt sc1 lds
buffer_load_format_x          vdst:opt, vaddr,           srsrc, soffset          idxen offen offset12 sc0 nt sc1 lds
buffer_load_sbyte             vdst:opt, vaddr,           srsrc, soffset          idxen offen offset12 sc0 nt sc1 lds
buffer_load_sshort            vdst:opt, vaddr,           srsrc, soffset          idxen offen offset12 sc0 nt sc1 lds
buffer_load_ubyte             vdst:opt, vaddr,           srsrc, soffset          idxen offen offset12 sc0 nt sc1 lds
buffer_load_ushort            vdst:opt, vaddr,           srsrc, soffset          idxen offen offset12 sc0 nt sc1 lds

# VDATA VADDR SRSRC SOFFSET
buffer_store_byte                       vdata,           vaddr, srsrc,  soffset  idxen offen offset12 sc0 nt sc1
buffer_store_byte_d16_hi                vdata,           vaddr, srsrc,  soffset  idxen offen offset12 sc0 nt sc1
buffer_store_dword                      vdata,           vaddr, srsrc,  soffset  idxen offen offset12 sc0 nt sc1
buffer_store_dwordx2                    vdata,           vaddr, srsrc,  soffset  idxen offen offset12 sc0 nt sc1
buffer_store_dwordx3                    vdata,           vaddr, srsrc,  soffset  idxen offen offset12 sc0 nt sc1
buffer_store_dwordx4                    vdata,           vaddr, srsrc,  soffset  idxen offen offset12 sc0 nt sc1
buffer_store_format_d16_hi_x            vdata,           vaddr, srsrc,  soffset  idxen offen offset12 sc0 nt sc1
buffer_store_format_d16_x               vdata,           vaddr, srsrc,  soffset  idxen offen offset12 sc0 nt sc1
buffer_store_format_d16_xy              vdata,           vaddr, srsrc,  soffset  idxen offen offset12 sc0 nt sc1
buffer_store_format_d16_xyz             vdata,           vaddr, srsrc,  soffset  idxen offen offset12 sc0 nt sc1
buffer_store_format_d16_xyzw            vdata,           vaddr, srsrc,  soffset  idxen offen offset12 sc0 nt sc1
buffer_store_format_x                   vdata,           vaddr, srsrc,  soffset  idxen offen offset12 sc0 nt sc1
buffer_store_format_xy                  vdata,           vaddr, srsrc,  soffset  idxen offen offset12 sc0 nt sc1
buffer_store_format_xyz                 vdata,           vaddr, srsrc,  soffset  idxen offen offset12 sc0 nt sc1
buffer_store_format_xyzw                vdata,           vaddr, srsrc,  soffset  idxen offen offset12 sc0 nt sc1
buffer_store_short                      vdata,           vaddr, srsrc,  soffset  idxen offen offset12 sc0 nt sc1
buffer_store_short_d16_hi               vdata,           vaddr, srsrc,  soffset  idxen offen offset12 sc0 nt sc1

buffer_atomic_add                       vdata:dst,       vaddr, srsrc,  soffset  idxen offen offset12 sc0 nt sc1
buffer_atomic_add_f32                   vdata:dst,       vaddr, srsrc,  soffset  idxen offen offset12 sc0 nt sc1
buffer_atomic_add_f64                   vdata:dst,       vaddr, srsrc,  soffset  idxen offen offset12 sc0 nt sc1
buffer_atomic_add_x2                    vdata:dst,       vaddr, srsrc,  soffset  idxen offen offset12 sc0 nt sc1
buffer_atomic_and                       vdata:dst,       vaddr, srsrc,  soffset  idxen offen offset12 sc0 nt sc1
buffer_atomic_and_x2                    vdata:dst,       vaddr, srsrc,  soffset  idxen offen offset12 sc0 nt sc1
buffer_atomic_max_f64                   vdata:dst,       vaddr, srsrc,  soffset  idxen offen offset12 sc0 nt sc1
buffer_atomic_min_f64                   vdata:dst,       vaddr, srsrc,  soffset  idxen offen offset12 sc0 nt sc1
buffer_atomic_or                        vdata:dst,       vaddr, srsrc,  soffset  idxen offen offset12 sc0 nt sc1
buffer_atomic_or_x2                     vdata:dst,       vaddr, srsrc,  soffset  idxen offen offset12 sc0 nt sc1
buffer_atomic_pk_add_f16                vdata:dst,       vaddr, srsrc,  soffset  idxen offen offset12 sc0 nt sc1
buffer_atomic_sub                       vdata:dst,       vaddr, srsrc,  soffset  idxen offen offset12 sc0 nt sc1
buffer_atomic_sub_x2                    vdata:dst,       vaddr, srsrc,  soffset  idxen offen offset12 sc0 nt sc1
buffer_atomic_swap                      vdata:dst,       vaddr, srsrc,  soffset  idxen offen offset12 sc0 nt sc1
buffer_atomic_swap_x2                   vdata:dst,       vaddr, srsrc,  soffset  idxen offen offset12 sc0 nt sc1
buffer_atomic_xor                       vdata:dst,       vaddr, srsrc,  soffset  idxen offen offset12 sc0 nt sc1
buffer_atomic_xor_x2                    vdata:dst,       vaddr, srsrc,  soffset  idxen offen offset12 sc0 nt sc1

buffer_atomic_dec                       vdata:dst:u32,   vaddr, srsrc,  soffset  idxen offen offset12 sc0 nt sc1
buffer_atomic_inc                       vdata:dst:u32,   vaddr, srsrc,  soffset  idxen offen offset12 sc0 nt sc1
buffer_atomic_umax                      vdata:dst:u32,   vaddr, srsrc,  soffset  idxen offen offset12 sc0 nt sc1
buffer_atomic_umin                      vdata:dst:u32,   vaddr, srsrc,  soffset  idxen offen offset12 sc0 nt sc1

buffer_atomic_dec_x2                    vdata:dst:u64,   vaddr, srsrc,  soffset  idxen offen offset12 sc0 nt sc1
buffer_atomic_inc_x2                    vdata:dst:u64,   vaddr, srsrc,  soffset  idxen offen offset12 sc0 nt sc1
buffer_atomic_umax_x2                   vdata:dst:u64,   vaddr, srsrc,  soffset  idxen offen offset12 sc0 nt sc1
buffer_atomic_umin_x2                   vdata:dst:u64,   vaddr, srsrc,  soffset  idxen offen offset12 sc0 nt sc1

buffer_atomic_smax                      vdata:dst:i32,   vaddr, srsrc,  soffset  idxen offen offset12 sc0 nt sc1
buffer_atomic_smin                      vdata:dst:i32,   vaddr, srsrc,  soffset  idxen offen offset12 sc0 nt sc1

buffer_atomic_smax_x2                   vdata:dst:i64,   vaddr, srsrc,  soffset  idxen offen offset12 sc0 nt sc1
buffer_atomic_smin_x2                   vdata:dst:i64,   vaddr, srsrc,  soffset  idxen offen offset12 sc0 nt sc1

buffer_atomic_cmpswap                   vdata:dst:b32x2, vaddr, srsrc,  soffset  idxen offen offset12 sc0 nt sc1

buffer_atomic_cmpswap_x2                vdata:dst:b64x2, vaddr, srsrc,  soffset  idxen offen offset12 sc0 nt sc1
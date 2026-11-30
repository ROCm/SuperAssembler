<!-- Copyright Advanced Micro Devices, Inc. -->
<!-- SPDX-License-Identifier: MIT -->

# NONE
s_dcache_inv
s_dcache_inv_vol
s_dcache_wb
s_dcache_wb_vol

# SDST
s_memrealtime                  sdst:b64
s_memtime                      sdst:b64

# SBASE SOFFSET
s_dcache_discard                         sbase,           soffset                  offset21s
s_dcache_discard_x2                      sbase,           soffset                  offset21s

# PROBE SBASE SOFFSET
s_atc_probe_buffer                       probe,           sbase,    soffset        offset20u

s_atc_probe                              probe,           sbase,    soffset        offset21s

# SDST SBASE SOFFSET
s_buffer_load_dword            sdst,     sbase,           soffset                  offset20u glc
s_buffer_load_dwordx16         sdst,     sbase,           soffset                  offset20u glc
s_buffer_load_dwordx2          sdst,     sbase,           soffset                  offset20u glc
s_buffer_load_dwordx4          sdst,     sbase,           soffset                  offset20u glc
s_buffer_load_dwordx8          sdst,     sbase,           soffset                  offset20u glc

s_load_dword                   sdst,     sbase,           soffset                  offset21s glc
s_load_dwordx16                sdst,     sbase,           soffset                  offset21s glc
s_load_dwordx2                 sdst,     sbase,           soffset                  offset21s glc
s_load_dwordx4                 sdst,     sbase,           soffset                  offset21s glc
s_load_dwordx8                 sdst,     sbase,           soffset                  offset21s glc
s_scratch_load_dword           sdst,     sbase,           soffset                  offset21s glc
s_scratch_load_dwordx2         sdst,     sbase,           soffset                  offset21s glc
s_scratch_load_dwordx4         sdst,     sbase,           soffset                  offset21s glc

# SDATA SBASE SOFFSET
s_buffer_store_dword                     sdata,           sbase,    soffset        offset20u glc
s_buffer_store_dwordx2                   sdata,           sbase,    soffset        offset20u glc
s_buffer_store_dwordx4                   sdata,           sbase,    soffset        offset20u glc

s_buffer_atomic_add                      sdata:dst,       sbase,    soffset        offset20u glc
s_buffer_atomic_add_x2                   sdata:dst,       sbase,    soffset        offset20u glc
s_buffer_atomic_and                      sdata:dst,       sbase,    soffset        offset20u glc
s_buffer_atomic_and_x2                   sdata:dst,       sbase,    soffset        offset20u glc
s_buffer_atomic_or                       sdata:dst,       sbase,    soffset        offset20u glc
s_buffer_atomic_or_x2                    sdata:dst,       sbase,    soffset        offset20u glc
s_buffer_atomic_sub                      sdata:dst,       sbase,    soffset        offset20u glc
s_buffer_atomic_sub_x2                   sdata:dst,       sbase,    soffset        offset20u glc
s_buffer_atomic_swap                     sdata:dst,       sbase,    soffset        offset20u glc
s_buffer_atomic_swap_x2                  sdata:dst,       sbase,    soffset        offset20u glc
s_buffer_atomic_xor                      sdata:dst,       sbase,    soffset        offset20u glc
s_buffer_atomic_xor_x2                   sdata:dst,       sbase,    soffset        offset20u glc

s_buffer_atomic_dec                      sdata:dst:u32,   sbase,    soffset        offset20u glc
s_buffer_atomic_inc                      sdata:dst:u32,   sbase,    soffset        offset20u glc
s_buffer_atomic_umax                     sdata:dst:u32,   sbase,    soffset        offset20u glc
s_buffer_atomic_umin                     sdata:dst:u32,   sbase,    soffset        offset20u glc

s_buffer_atomic_dec_x2                   sdata:dst:u64,   sbase,    soffset        offset20u glc
s_buffer_atomic_inc_x2                   sdata:dst:u64,   sbase,    soffset        offset20u glc
s_buffer_atomic_umax_x2                  sdata:dst:u64,   sbase,    soffset        offset20u glc
s_buffer_atomic_umin_x2                  sdata:dst:u64,   sbase,    soffset        offset20u glc

s_buffer_atomic_smax                     sdata:dst:i32,   sbase,    soffset        offset20u glc
s_buffer_atomic_smin                     sdata:dst:i32,   sbase,    soffset        offset20u glc

s_buffer_atomic_smax_x2                  sdata:dst:i64,   sbase,    soffset        offset20u glc
s_buffer_atomic_smin_x2                  sdata:dst:i64,   sbase,    soffset        offset20u glc

s_buffer_atomic_cmpswap                  sdata:dst:b32x2, sbase,    soffset        offset20u glc

s_buffer_atomic_cmpswap_x2               sdata:dst:b64x2, sbase,    soffset        offset20u glc

s_scratch_store_dword                    sdata,           sbase,    soffset        offset21s glc
s_scratch_store_dwordx2                  sdata,           sbase,    soffset        offset21s glc
s_scratch_store_dwordx4                  sdata,           sbase,    soffset        offset21s glc
s_store_dword                            sdata,           sbase,    soffset        offset21s glc
s_store_dwordx2                          sdata,           sbase,    soffset        offset21s glc
s_store_dwordx4                          sdata,           sbase,    soffset        offset21s glc

s_atomic_add                             sdata:dst,       sbase,    soffset        offset21s glc
s_atomic_add_x2                          sdata:dst,       sbase,    soffset        offset21s glc
s_atomic_and                             sdata:dst,       sbase,    soffset        offset21s glc
s_atomic_and_x2                          sdata:dst,       sbase,    soffset        offset21s glc
s_atomic_or                              sdata:dst,       sbase,    soffset        offset21s glc
s_atomic_or_x2                           sdata:dst,       sbase,    soffset        offset21s glc
s_atomic_sub                             sdata:dst,       sbase,    soffset        offset21s glc
s_atomic_sub_x2                          sdata:dst,       sbase,    soffset        offset21s glc
s_atomic_swap                            sdata:dst,       sbase,    soffset        offset21s glc
s_atomic_swap_x2                         sdata:dst,       sbase,    soffset        offset21s glc
s_atomic_xor                             sdata:dst,       sbase,    soffset        offset21s glc
s_atomic_xor_x2                          sdata:dst,       sbase,    soffset        offset21s glc

s_atomic_dec                             sdata:dst:u32,   sbase,    soffset        offset21s glc
s_atomic_inc                             sdata:dst:u32,   sbase,    soffset        offset21s glc
s_atomic_umax                            sdata:dst:u32,   sbase,    soffset        offset21s glc
s_atomic_umin                            sdata:dst:u32,   sbase,    soffset        offset21s glc

s_atomic_dec_x2                          sdata:dst:u64,   sbase,    soffset        offset21s glc
s_atomic_inc_x2                          sdata:dst:u64,   sbase,    soffset        offset21s glc
s_atomic_umax_x2                         sdata:dst:u64,   sbase,    soffset        offset21s glc
s_atomic_umin_x2                         sdata:dst:u64,   sbase,    soffset        offset21s glc

s_atomic_smax                            sdata:dst:i32,   sbase,    soffset        offset21s glc
s_atomic_smin                            sdata:dst:i32,   sbase,    soffset        offset21s glc

s_atomic_smax_x2                         sdata:dst:i64,   sbase,    soffset        offset21s glc
s_atomic_smin_x2                         sdata:dst:i64,   sbase,    soffset        offset21s glc

s_atomic_cmpswap                         sdata:dst:b32x2, sbase,    soffset        offset21s glc

s_atomic_cmpswap_x2                      sdata:dst:b64x2, sbase,    soffset        offset21s glc
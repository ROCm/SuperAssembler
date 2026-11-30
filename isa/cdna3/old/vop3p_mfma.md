<!-- Copyright Advanced Micro Devices, Inc. -->
<!-- SPDX-License-Identifier: MIT -->

# VDST VSRC0 VSRC1 SRC2

## vdst2 vsrc2 vsrc2 src2
v_mfma_f64_4x4x4_4b_f64        vdst,        vsrc0,        vsrc1,        src2         cbsz abid neg
v_mfma_f64_4x4x4f64            vdst,        vsrc0,        vsrc1,        src2         cbsz abid neg

## vdst4 vsrc1 vsrc1 src4
v_mfma_f32_16x16x4_f32         vdst:f32x4,  vsrc0,        vsrc1,        src2:f32x4   cbsz abid blgp
v_mfma_f32_16x16x4f32          vdst:f32x4,  vsrc0,        vsrc1,        src2:f32x4   cbsz abid blgp
v_mfma_f32_4x4x1_16b_f32       vdst:f32x4,  vsrc0,        vsrc1,        src2:f32x4   cbsz abid blgp
v_mfma_f32_4x4x1f32            vdst:f32x4,  vsrc0,        vsrc1,        src2:f32x4   cbsz abid blgp

## vdst4 vrsc1 vsrc1 src4 (int)
v_mfma_i32_4x4x4_16b_i8        vdst:i32x4,  vsrc0:i8x4,   vsrc1:i8x4,   src2:i32x4   cbsz abid blgp
v_mfma_i32_4x4x4i8             vdst:i32x4,  vsrc0:i8x4,   vsrc1:i8x4,   src2:i32x4   cbsz abid blgp

## vdst4 vrsc2 vsrc2 src4 (int)
v_mfma_i32_16x16x32_i8         vdst:i32x4,  vsrc0:i8x8,   vsrc1:i8x8,   src2:i32x4   cbsz abid blgp
v_mfma_i32_16x16x32i8          vdst:i32x4,  vsrc0:i8x8,   vsrc1:i8x8,   src2:i32x4   cbsz abid blgp

## vdst4 vsrc2 vsrc2 src4
v_mfma_f32_16x16x16_bf16       vdst:f32x4,  vsrc0:bf16x4, vsrc1:bf16x4, src2:f32x4   cbsz abid blgp
v_mfma_f32_16x16x16bf16        vdst:f32x4,  vsrc0:bf16x4, vsrc1:bf16x4, src2:f32x4   cbsz abid blgp
v_mfma_f32_16x16x16bf16_1k     vdst:f32x4,  vsrc0:bf16x4, vsrc1:bf16x4, src2:f32x4   cbsz abid blgp
v_mfma_f32_4x4x4_16b_bf16      vdst:f32x4,  vsrc0:bf16x4, vsrc1:bf16x4, src2:f32x4   cbsz abid blgp
v_mfma_f32_4x4x4bf16           vdst:f32x4,  vsrc0:bf16x4, vsrc1:bf16x4, src2:f32x4   cbsz abid blgp
v_mfma_f32_4x4x4bf16_1k        vdst:f32x4,  vsrc0:bf16x4, vsrc1:bf16x4, src2:f32x4   cbsz abid blgp

v_mfma_f32_16x16x32_bf8_bf8    vdst:f32x4,  vsrc0:bf8x8,  vsrc1:bf8x8,  src2:f32x4   cbsz abid blgp

v_mfma_f32_16x16x32_bf8_fp8    vdst:f32x4,  vsrc0:bf8x8,  vsrc1:f8x8,   src2:f32x4   cbsz abid blgp

v_mfma_f32_16x16x16_f16        vdst:f32x4,  vsrc0:f16x4,  vsrc1:f16x4,  src2:f32x4   cbsz abid blgp
v_mfma_f32_16x16x16f16         vdst:f32x4,  vsrc0:f16x4,  vsrc1:f16x4,  src2:f32x4   cbsz abid blgp
v_mfma_f32_4x4x4_16b_f16       vdst:f32x4,  vsrc0:f16x4,  vsrc1:f16x4,  src2:f32x4   cbsz abid blgp
v_mfma_f32_4x4x4f16            vdst:f32x4,  vsrc0:f16x4,  vsrc1:f16x4,  src2:f32x4   cbsz abid blgp

v_mfma_f32_16x16x8_xf32        vdst:f32x4,  vsrc0:f32x2,  vsrc1:f32x2,  src2:f32x4   cbsz abid blgp
v_mfma_f32_16x16x8xf32         vdst:f32x4,  vsrc0:f32x2,  vsrc1:f32x2,  src2:f32x4   cbsz abid blgp

v_mfma_f32_16x16x32_fp8_bf8    vdst:f32x4,  vsrc0:f8x8,   vsrc1:bf8x8,  src2:f32x4   cbsz abid blgp

v_mfma_f32_16x16x32_fp8_fp8    vdst:f32x4,  vsrc0:f8x8,   vsrc1:f8x8,   src2:f32x4   cbsz abid blgp

## vdst8 vsrc2 vsrc2 src8
v_mfma_f64_16x16x4_f64         vdst:f64x4,  vsrc0,        vsrc1,        src2:f64x4   cbsz abid neg
v_mfma_f64_16x16x4f64          vdst:f64x4,  vsrc0,        vsrc1,        src2:f64x4   cbsz abid neg

## vdst16 vsrc1 vsrc1 src16 (int)
v_mfma_i32_16x16x4_4b_i8       vdst:i32x16, vsrc0:i8x4,   vsrc1:i8x4,   src2:i32x16  cbsz abid blgp
v_mfma_i32_16x16x4i8           vdst:i32x16, vsrc0:i8x4,   vsrc1:i8x4,   src2:i32x16  cbsz abid blgp

## vdst16 vsrc1 vsrc1 src16
v_mfma_f32_16x16x1_4b_f32      vdst:f32x16, vsrc0,        vsrc1,        src2:f32x16  cbsz abid blgp
v_mfma_f32_16x16x1f32          vdst:f32x16, vsrc0,        vsrc1,        src2:f32x16  cbsz abid blgp
v_mfma_f32_32x32x2_f32         vdst:f32x16, vsrc0,        vsrc1,        src2:f32x16  cbsz abid blgp
v_mfma_f32_32x32x2f32          vdst:f32x16, vsrc0,        vsrc1,        src2:f32x16  cbsz abid blgp

## vdst16 vsrc2 vsrc2 src16 (int)
v_mfma_i32_32x32x16_i8         vdst:i32x16, vsrc0:i8x8,   vsrc1:i8x8,   src2:i32x16  cbsz abid blgp
v_mfma_i32_32x32x16i8          vdst:i32x16, vsrc0:i8x8,   vsrc1:i8x8,   src2:i32x16  cbsz abid blgp

## vdst16 vsrc2 vsrc2 src16
v_mfma_f32_16x16x4_4b_bf16     vdst:f32x16, vsrc0:bf16x4, vsrc1:bf16x4, src2:f32x16  cbsz abid blgp
v_mfma_f32_16x16x4bf16         vdst:f32x16, vsrc0:bf16x4, vsrc1:bf16x4, src2:f32x16  cbsz abid blgp
v_mfma_f32_16x16x4bf16_1k      vdst:f32x16, vsrc0:bf16x4, vsrc1:bf16x4, src2:f32x16  cbsz abid blgp
v_mfma_f32_32x32x8_bf16        vdst:f32x16, vsrc0:bf16x4, vsrc1:bf16x4, src2:f32x16  cbsz abid blgp
v_mfma_f32_32x32x8bf16         vdst:f32x16, vsrc0:bf16x4, vsrc1:bf16x4, src2:f32x16  cbsz abid blgp
v_mfma_f32_32x32x8bf16_1k      vdst:f32x16, vsrc0:bf16x4, vsrc1:bf16x4, src2:f32x16  cbsz abid blgp

v_mfma_f32_32x32x16_bf8_bf8    vdst:f32x16, vsrc0:bf8x8,  vsrc1:bf8x8,  src2:f32x16  cbsz abid blgp

v_mfma_f32_32x32x16_bf8_fp8    vdst:f32x16, vsrc0:bf8x8,  vsrc1:f8x8,   src2:f32x16  cbsz abid blgp

v_mfma_f32_16x16x4_4b_f16      vdst:f32x16, vsrc0:f16x4,  vsrc1:f16x4,  src2:f32x16  cbsz abid blgp
v_mfma_f32_16x16x4f16          vdst:f32x16, vsrc0:f16x4,  vsrc1:f16x4,  src2:f32x16  cbsz abid blgp
v_mfma_f32_32x32x8_f16         vdst:f32x16, vsrc0:f16x4,  vsrc1:f16x4,  src2:f32x16  cbsz abid blgp
v_mfma_f32_32x32x8f16          vdst:f32x16, vsrc0:f16x4,  vsrc1:f16x4,  src2:f32x16  cbsz abid blgp

v_mfma_f32_32x32x4_xf32        vdst:f32x16, vsrc0:f32x2,  vsrc1:f32x2,  src2:f32x16  cbsz abid blgp
v_mfma_f32_32x32x4xf32         vdst:f32x16, vsrc0:f32x2,  vsrc1:f32x2,  src2:f32x16  cbsz abid blgp

v_mfma_f32_32x32x16_fp8_bf8    vdst:f32x16, vsrc0:f8x8,   vsrc1:bf8x8,  src2:f32x16  cbsz abid blgp

v_mfma_f32_32x32x16_fp8_fp8    vdst:f32x16, vsrc0:f8x8,   vsrc1:f8x8,   src2:f32x16  cbsz abid blgp

## vdst32 vsrc1 vsrc1 src32
v_mfma_f32_32x32x1_2b_f32      vdst:f32x32, vsrc0,        vsrc1,        src2:f32x32  cbsz abid blgp
v_mfma_f32_32x32x1f32          vdst:f32x32, vsrc0,        vsrc1,        src2:f32x32  cbsz abid blgp

## vdst32 vsrc1 vsrc1 src32 int
v_mfma_i32_32x32x4_2b_i8       vdst:i32x32, vsrc0:i8x4,   vsrc1:i8x4,   src2:i32x32  cbsz abid blgp
v_mfma_i32_32x32x4i8           vdst:i32x32, vsrc0:i8x4,   vsrc1:i8x4,   src2:i32x32  cbsz abid blgp

## vdst32 vsrc2 vsrc2 src32
v_mfma_f32_32x32x4_2b_bf16     vdst:f32x32, vsrc0:bf16x4, vsrc1:bf16x4, src2:f32x32  cbsz abid blgp
v_mfma_f32_32x32x4bf16         vdst:f32x32, vsrc0:bf16x4, vsrc1:bf16x4, src2:f32x32  cbsz abid blgp
v_mfma_f32_32x32x4bf16_1k      vdst:f32x32, vsrc0:bf16x4, vsrc1:bf16x4, src2:f32x32  cbsz abid blgp

v_mfma_f32_32x32x4_2b_f16      vdst:f32x32, vsrc0:f16x4,  vsrc1:f16x4,  src2:f32x32  cbsz abid blgp
v_mfma_f32_32x32x4f16          vdst:f32x32, vsrc0:f16x4,  vsrc1:f16x4,  src2:f32x32  cbsz abid blgp

# VDST VSRC0 VSRC1 VSRC2

## vdst4 vsrc2 vrsc4 vsrc1
v_smfmac_f32_16x16x32_bf16     vdst:f32x4,  vsrc0:bf16x4, vsrc1:bf16x8, vsrc2:b32    cbsz abid
v_smfmac_f32_16x16x32bf16      vdst:f32x4,  vsrc0:bf16x4, vsrc1:bf16x8, vsrc2:b32    cbsz abid

v_smfmac_f32_16x16x64_bf8_bf8  vdst:f32x4,  vsrc0:bf8x8,  vsrc1:bf8x16, vsrc2:b32    cbsz abid
v_smfmac_f32_16x16x64bf8bf8    vdst:f32x4,  vsrc0:bf8x8,  vsrc1:bf8x16, vsrc2:b32    cbsz abid

v_smfmac_f32_16x16x64_bf8_fp8  vdst:f32x4,  vsrc0:bf8x8,  vsrc1:f8x16,  vsrc2:b32    cbsz abid
v_smfmac_f32_16x16x64bf8fp8    vdst:f32x4,  vsrc0:bf8x8,  vsrc1:f8x16,  vsrc2:b32    cbsz abid

v_smfmac_f32_16x16x32_f16      vdst:f32x4,  vsrc0:f16x4,  vsrc1:f16x8,  vsrc2:b32    cbsz abid
v_smfmac_f32_16x16x32f16       vdst:f32x4,  vsrc0:f16x4,  vsrc1:f16x8,  vsrc2:b32    cbsz abid

v_smfmac_f32_16x16x64_fp8_bf8  vdst:f32x4,  vsrc0:f8x8,   vsrc1:bf8x16, vsrc2:b32    cbsz abid
v_smfmac_f32_16x16x64fp8bf8    vdst:f32x4,  vsrc0:f8x8,   vsrc1:bf8x16, vsrc2:b32    cbsz abid

v_smfmac_f32_16x16x64_fp8_fp8  vdst:f32x4,  vsrc0:f8x8,   vsrc1:f8x16,  vsrc2:b32    cbsz abid
v_smfmac_f32_16x16x64fp8fp8    vdst:f32x4,  vsrc0:f8x8,   vsrc1:f8x16,  vsrc2:b32    cbsz abid

v_smfmac_i32_16x16x64_i8       vdst:i32x4,  vsrc0:i8x8,   vsrc1:i32x4,  vsrc2:b32    cbsz abid
v_smfmac_i32_16x16x64i8        vdst:i32x4,  vsrc0:i8x8,   vsrc1:i32x4,  vsrc2:b32    cbsz abid

## vdst16 vsrc2 vrsc4 vsrc1
v_smfmac_f32_32x32x16_bf16     vdst:f32x16, vsrc0:bf16x4, vsrc1:bf16x8, vsrc2:b32    cbsz abid
v_smfmac_f32_32x32x16bf16      vdst:f32x16, vsrc0:bf16x4, vsrc1:bf16x8, vsrc2:b32    cbsz abid

v_smfmac_f32_32x32x32_bf8_bf8  vdst:f32x16, vsrc0:bf8x8,  vsrc1:bf8x16, vsrc2:b32    cbsz abid
v_smfmac_f32_32x32x32bf8bf8    vdst:f32x16, vsrc0:bf8x8,  vsrc1:bf8x16, vsrc2:b32    cbsz abid

v_smfmac_f32_32x32x32_bf8_fp8  vdst:f32x16, vsrc0:bf8x8,  vsrc1:f8x16,  vsrc2:b32    cbsz abid
v_smfmac_f32_32x32x32bf8fp8    vdst:f32x16, vsrc0:bf8x8,  vsrc1:f8x16,  vsrc2:b32    cbsz abid

v_smfmac_f32_32x32x16_f16      vdst:f32x16, vsrc0:f16x4,  vsrc1:f16x8,  vsrc2:b32    cbsz abid
v_smfmac_f32_32x32x16f16       vdst:f32x16, vsrc0:f16x4,  vsrc1:f16x8,  vsrc2:b32    cbsz abid

v_smfmac_f32_32x32x32_fp8_bf8  vdst:f32x16, vsrc0:f8x8,   vsrc1:bf8x16, vsrc2:b32    cbsz abid
v_smfmac_f32_32x32x32fp8bf8    vdst:f32x16, vsrc0:f8x8,   vsrc1:bf8x16, vsrc2:b32    cbsz abid

v_smfmac_f32_32x32x32_fp8_fp8  vdst:f32x16, vsrc0:f8x8,   vsrc1:f8x16,  vsrc2:b32    cbsz abid
v_smfmac_f32_32x32x32fp8fp8    vdst:f32x16, vsrc0:f8x8,   vsrc1:f8x16,  vsrc2:b32    cbsz abid

v_smfmac_i32_32x32x32_i8       vdst:i32x16, vsrc0:i8x8,   vsrc1:i32x4,  vsrc2:b32    cbsz abid
v_smfmac_i32_32x32x32i8        vdst:i32x16, vsrc0:i8x8,   vsrc1:i32x4,  vsrc2:b32    cbsz abid


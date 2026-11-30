# test 3 selectors
v_cvt_scalef32_f32_bf8      v0, v1, v2 op_sel:[0,1,1]
v_cvt_scalef32_f32_fp8      v0, v1, v2 op_sel:[0,1,1]
v_cvt_scalef32_f16_bf8      v0, v1, v2 op_sel:[0,1,1]
v_cvt_scalef32_f16_fp8      v0, v1, v2 op_sel:[0,1,1]

v_cvt_scalef32_pk_bf16_fp4  v0, v1, v2 op_sel:[0,1,1]
v_cvt_scalef32_pk_f16_fp4   v0, v1, v2 op_sel:[0,1,1]
v_cvt_scalef32_pk_bf8_bf16  v0, v1, v2 op_sel:[0,1,1]
v_cvt_scalef32_pk_bf8_f16   v0, v1, v2 op_sel:[0,1,1]
v_cvt_scalef32_pk_fp8_bf16  v0, v1, v2 op_sel:[0,1,1]
v_cvt_scalef32_pk_fp8_f16   v0, v1, v2 op_sel:[0,1,1]
v_cvt_scalef32_pk_fp4_bf16  v0, v1, v2 op_sel:[0,1,1]
v_cvt_scalef32_pk_fp4_f16   v0, v1, v2 op_sel:[0,1,1]

# test 4 selectors 0
v_cvt_scalef32_f32_bf8      v0, v1, v2 op_sel:[0,1,1,0]
v_cvt_scalef32_f32_fp8      v0, v1, v2 op_sel:[0,1,1,0]
v_cvt_scalef32_f16_bf8      v0, v1, v2 op_sel:[0,1,1,0]
v_cvt_scalef32_f16_fp8      v0, v1, v2 op_sel:[0,1,1,0]

v_cvt_scalef32_pk_bf16_fp4  v0, v1, v2 op_sel:[0,1,1,0]
v_cvt_scalef32_pk_f16_fp4   v0, v1, v2 op_sel:[0,1,1,0]
v_cvt_scalef32_pk_bf8_bf16  v0, v1, v2 op_sel:[0,1,1,0]
v_cvt_scalef32_pk_bf8_f16   v0, v1, v2 op_sel:[0,1,1,0]
v_cvt_scalef32_pk_fp8_bf16  v0, v1, v2 op_sel:[0,1,1,0]
v_cvt_scalef32_pk_fp8_f16   v0, v1, v2 op_sel:[0,1,1,0]
v_cvt_scalef32_pk_fp4_bf16  v0, v1, v2 op_sel:[0,1,1,0]
v_cvt_scalef32_pk_fp4_f16   v0, v1, v2 op_sel:[0,1,1,0]

# test 4 selectors 1
v_cvt_scalef32_f32_bf8      v0, v1, v2 op_sel:[0,1,1,1]
v_cvt_scalef32_f32_fp8      v0, v1, v2 op_sel:[0,1,1,1]
v_cvt_scalef32_f16_bf8      v0, v1, v2 op_sel:[0,1,1,1]
v_cvt_scalef32_f16_fp8      v0, v1, v2 op_sel:[0,1,1,1]

v_cvt_scalef32_pk_bf16_fp4  v0, v1, v2 op_sel:[0,1,1,1]
v_cvt_scalef32_pk_f16_fp4   v0, v1, v2 op_sel:[0,1,1,1]
v_cvt_scalef32_pk_bf8_bf16  v0, v1, v2 op_sel:[0,1,1,1]
v_cvt_scalef32_pk_bf8_f16   v0, v1, v2 op_sel:[0,1,1,1]
v_cvt_scalef32_pk_fp8_bf16  v0, v1, v2 op_sel:[0,1,1,1]
v_cvt_scalef32_pk_fp8_f16   v0, v1, v2 op_sel:[0,1,1,1]
v_cvt_scalef32_pk_fp4_bf16  v0, v1, v2 op_sel:[0,1,1,1]
v_cvt_scalef32_pk_fp4_f16   v0, v1, v2 op_sel:[0,1,1,1]

# test omod
v_cvt_pk_bf16_f32 v[0] v[1] v[2] clamp
v_cvt_pk_f16_f32  v[0] v[1] v[2] clamp

v_cvt_pk_bf16_f32 v[0] v[1] v[2] mul:2
v_cvt_pk_bf16_f32 v[0] v[1] v[2] mul:4
v_cvt_pk_f16_f32  v[0] v[1] v[2] mul:2
v_cvt_pk_f16_f32  v[0] v[1] v[2] mul:4

v_cvt_pk_bf16_f32 v[0] v[1] v[2] div:2
v_cvt_pk_f16_f32  v[0] v[1] v[2] div:2

# error: invalid operand for instruction
# v_cvt_pk_bf16_f32 v[0] v[1] v[2] mul:2 div:2
# v_cvt_pk_f16_f32  v[0] v[1] v[2] mul:4 div:2
# v_cvt_pk_bf16_f32 v[0] v[1] v[2] mul:2 div:2
# v_cvt_pk_f16_f32  v[0] v[1] v[2] mul:4 div:2

# no modifiers
v_cvt_scalef32_pk_bf16_bf8 v[0] v[1] v[2]
v_cvt_scalef32_pk_bf16_fp8 v[0] v[1] v[2]
v_cvt_scalef32_pk_f16_bf8 v[0] v[1] v[2]
v_cvt_scalef32_pk_f16_fp8 v[0] v[1] v[2]
v_cvt_sr_bf16_f32 v[0] v[1] v[2]
v_cvt_sr_f16_f32 v[0] v[1] v[2]

# v_cvt_scalef32_pk_bf16_bf8 v[0] v[1] v[2] clamp mul:2 div:2
# v_cvt_scalef32_pk_bf16_fp8 v[0] v[1] v[2] clamp mul:2 div:2
# v_cvt_scalef32_pk_f16_bf8 v[0] v[1] v[2] clamp mul:2 div:2
# v_cvt_scalef32_pk_f16_fp8 v[0] v[1] v[2] clamp mul:2 div:2
# v_cvt_sr_bf16_f32 v[0] v[1] v[2] clamp mul:2 div:2
# v_cvt_sr_f16_f32 v[0] v[1] v[2] clamp mul:2 div:2

v_cvt_scalef32_pk_bf16_bf8 v[0] v[1] v[2] op_sel:[0,1,1]
v_cvt_scalef32_pk_bf16_bf8 v[0] v[1] v[2] op_sel:[0,1,1,1]
v_cvt_scalef32_pk_bf16_fp8 v[0] v[1] v[2] op_sel:[0,1,1]
v_cvt_scalef32_pk_bf16_fp8 v[0] v[1] v[2] op_sel:[0,1,1,1]
v_cvt_scalef32_pk_f16_bf8 v[0] v[1] v[2] op_sel:[0,1,1]
v_cvt_scalef32_pk_f16_bf8 v[0] v[1] v[2] op_sel:[0,1,1,1]
v_cvt_scalef32_pk_f16_fp8 v[0] v[1] v[2] op_sel:[0,1,1]
v_cvt_scalef32_pk_f16_fp8 v[0] v[1] v[2] op_sel:[0,1,1,1]
v_cvt_sr_bf16_f32 v[0] v[1] v[2] op_sel:[0,1,1]
v_cvt_sr_bf16_f32 v[0] v[1] v[2] op_sel:[0,1,1,1]
v_cvt_sr_f16_f32 v[0] v[1] v[2] op_sel:[0,1,1]
v_cvt_sr_f16_f32 v[0] v[1] v[2] op_sel:[0,1,1,1]

# v_cvt_scalef32_pk32_bf6_bf16 v[0] v[1] v[2] op_sel:[0,1,1]
# v_cvt_scalef32_pk32_bf6_f16 v[0] v[1] v[2] op_sel:[0,1,1]
# v_cvt_scalef32_pk32_fp6_bf16 v[0] v[1] v[2] op_sel:[0,1,1]
# v_cvt_scalef32_pk32_fp6_f16 v[0] v[1] v[2] op_sel:[0,1,1]

# vdst:bdb32f, src0:1d4114, src1:14b47a 
v_cvt_scalef32_pk_f32_bf8 v[0:1] v[3] v[3] op_sel:[0,1,1]
v_cvt_scalef32_pk_f32_fp4 v[0:1] v[3] v[3] op_sel:[0,1,1]
v_cvt_scalef32_pk_f32_fp8 v[0:1] v[3] v[3] op_sel:[0,1,1]

v_cvt_scalef32_pk_f32_bf8 v[0:1] v[3] v[3] op_sel:[0,1,1,0]
v_cvt_scalef32_pk_f32_fp4 v[0:1] v[3] v[3] op_sel:[0,1,1,0]
v_cvt_scalef32_pk_f32_fp8 v[0:1] v[3] v[3] op_sel:[0,1,1,0]

v_cvt_scalef32_pk_f32_bf8 v[0:1] v[3] v[3] op_sel:[0,1,1,1]
v_cvt_scalef32_pk_f32_fp4 v[0:1] v[3] v[3] op_sel:[0,1,1,1]
v_cvt_scalef32_pk_f32_fp8 v[0:1] v[3] v[3] op_sel:[0,1,1,1]

# vdst:5f7812, src0:1d4114, src1:14b47a
v_cvt_scalef32_pk32_bf16_bf6 v[0:15] v[16:21] s[0]
v_cvt_scalef32_pk32_bf16_fp6 v[0:15] v[16:21] s[0]
v_cvt_scalef32_pk32_f16_bf6 v[0:15] v[16:21] s[0]
v_cvt_scalef32_pk32_f16_fp6 v[0:15] v[16:21] s[0]
# no op_sel allowed
# v_cvt_scalef32_pk32_bf16_bf6 v[0:15] v[16:21] s[0] op_sel:[0,1,1]
# v_cvt_scalef32_pk32_bf16_fp6 v[0:15] v[16:21] s[0] op_sel:[0,1,1]
# v_cvt_scalef32_pk32_f16_bf6 v[0:15] v[16:21] s[0] op_sel:[0,1,1]
# v_cvt_scalef32_pk32_f16_fp6 v[0:15] v[16:21] s[0] op_sel:[0,1,1]

# vdst:363335, src0:1d4114, src1:d52854, src2:14b47a
v_cvt_scalef32_2xpk16_bf6_f32 v[0:5] v[0:15] v[0:15] s[0]
v_cvt_scalef32_2xpk16_fp6_f32 v[0:5] v[0:15] v[0:15] s[0]
# no op_se allowed
# v_cvt_scalef32_2xpk16_bf6_f32 v[0:5] v[0:15] v[0:15] s[0] op_sel:[0,1,1]
# v_cvt_scalef32_2xpk16_bf6_f32 v[0:5] v[0:15] v[0:15] s[0] op_sel:[0,1,0]
# v_cvt_scalef32_2xpk16_bf6_f32 v[0:5] v[0:15] v[0:15] s[0] op_sel:[0,1,1,1]
# v_cvt_scalef32_2xpk16_bf6_f32 v[0:5] v[0:15] v[0:15] s[0] op_sel:[0,1,0,0]
# v_cvt_scalef32_2xpk16_fp6_f32 v[0:5] v[0:15] v[0:15] s[0] op_sel:[0,1,1]
# v_cvt_scalef32_2xpk16_fp6_f32 v[0:5] v[0:15] v[0:15] s[0] op_sel:[0,1,0]
# v_cvt_scalef32_2xpk16_fp6_f32 v[0:5] v[0:15] v[0:15] s[0] op_sel:[0,1,1,1]
# v_cvt_scalef32_2xpk16_fp6_f32 v[0:5] v[0:15] v[0:15] s[0] op_sel:[0,1,0,0]

# vdst:2eda77, src0:1d4114, src1:14b47a (no op_sel, no clamp, no omod)
v_cvt_scalef32_pk32_f32_bf6 v[0:31] v[0:5] s[0]
# v_cvt_scalef32_pk32_f32_bf6 v[0:31] v[0:5] s[0] op_sel:[0,1,1]
v_cvt_scalef32_pk32_f32_fp6 v[0:31] v[0:5] s[0]
# v_cvt_scalef32_pk32_f32_fp6 v[0:31] v[0:5] s[0] op_sel:[0,1,1]

# vdst:363335, src0:1d4114, src1:14b47a, src2:14b47a
v_cvt_scalef32_sr_pk32_bf6_bf16 v[0:5] v[0:15] s[0] v[1]
# v_cvt_scalef32_sr_pk32_bf6_bf16 v[0:5] v[0:15] s[0] v[1] op_sel:[0,1,1]

v_cvt_scalef32_sr_pk32_bf6_f32 v[0:5] v[0:31] s[0] v[1]
# v_cvt_scalef32_sr_pk32_bf6_f32 v[0:5] v[0:31] s[0] v[1] op_sel:[0,1,1]

# vdst:89680f, src0:1d4114, src1:14b47a, src2:14b47a
v_cvt_scalef32_sr_pk_fp4_f32 v[0] v[2:3] v[4] s[0]
v_cvt_scalef32_sr_pk_fp4_f32 v[0] v[2:3] v[4] s[0] op_sel:[0,1,1,1]
v_cvt_scalef32_sr_pk_fp4_f32 v[0] v[2:3] v[4] s[0] op_sel:[0,1,1]

v_cvt_scalef32_sr_pk_fp4_f16 v[0] v[2] v[3] s[0]
v_cvt_scalef32_sr_pk_fp4_f16 v[0] v[2] v[3] s[0] op_sel:[0,1,1,1]
v_cvt_scalef32_sr_pk_fp4_f16 v[0] v[2] v[3] s[0] op_sel:[0,1,1]

v_cvt_scalef32_sr_pk_fp4_bf16 v[0] v[2] v[3] s[0]
v_cvt_scalef32_sr_pk_fp4_bf16 v[0] v[2] v[3] s[0] op_sel:[0,1,1,1]
v_cvt_scalef32_sr_pk_fp4_bf16 v[0] v[2] v[3] s[0] op_sel:[0,1,1]

# vdst:89680f, src0:1d4114, src1:14b47a, src2:14b47a
v_ashr_pk_i8_i32 v[0] v[1] s[0] v[2]
v_ashr_pk_i8_i32 v[0] v[1] s[0] v[2] op_sel:[0,1,1]
v_ashr_pk_i8_i32 v[0] v[1] s[0] v[2] op_sel:[0,1,1,1]

v_ashr_pk_u8_i32 v[0] v[1] s[0] v[2]
v_ashr_pk_u8_i32 v[0] v[1] s[0] v[2] op_sel:[0,1,1]
v_ashr_pk_u8_i32 v[0] v[1] s[0] v[2] op_sel:[0,1,1,1]

v_bitop3_b16 v[0] v[1] s[0] v[2]
v_bitop3_b16 v[0] v[1] s[0] v[2] op_sel:[0,1,1]
v_bitop3_b16 v[0] v[1] s[0] v[2] op_sel:[0,1,1,1]

v_bitop3_b32 v[0] v[1] s[0] v[2]
# v_bitop3_b32 v[0] v[1] s[0] v[2] clamp
# v_bitop3_b32 v[0] v[1] s[0] v[2] mul:4
# v_bitop3_b32 v[0] v[1] s[0] v[2] mul:2
# v_bitop3_b32 v[0] v[1] s[0] v[2] op_sel:[0,1,1]
# v_bitop3_b32 v[0] v[1] s[0] v[2] op_sel:[0,1,1,1]

v_cvt_scalef32_pk_bf8_f32 v[0] v[1] s[0] v[2]
v_cvt_scalef32_pk_bf8_f32 v[0] v[1] s[0] v[2] op_sel:[0,1,1]
v_cvt_scalef32_pk_bf8_f32 v[0] v[1] s[0] v[2] op_sel:[0,1,1,1]

v_cvt_scalef32_pk_fp4_f32 v[0] v[1] s[0] v[2]
v_cvt_scalef32_pk_fp4_f32 v[0] v[1] s[0] v[2] op_sel:[0,1,1]
v_cvt_scalef32_pk_fp4_f32 v[0] v[1] s[0] v[2] op_sel:[0,1,1,1]

v_cvt_scalef32_pk_fp8_f32 v[0] v[1] s[0] v[2]
v_cvt_scalef32_pk_fp8_f32 v[0] v[1] s[0] v[2] op_sel:[0,1,1]
v_cvt_scalef32_pk_fp8_f32 v[0] v[1] s[0] v[2] op_sel:[0,1,1,1]

v_cvt_scalef32_sr_bf8_bf16 v[0] v[1] s[0] v[2]
v_cvt_scalef32_sr_bf8_bf16 v[0] v[1] s[0] v[2] op_sel:[0,1,1]
v_cvt_scalef32_sr_bf8_bf16 v[0] v[1] s[0] v[2] op_sel:[0,1,1,1]

v_cvt_scalef32_sr_bf8_f16 v[0] v[1] s[0] v[2]
v_cvt_scalef32_sr_bf8_f16 v[0] v[1] s[0] v[2] op_sel:[0,1,1]
v_cvt_scalef32_sr_bf8_f16 v[0] v[1] s[0] v[2] op_sel:[0,1,1,1]

v_cvt_scalef32_sr_bf8_f32 v[0] v[1] s[0] v[2]
v_cvt_scalef32_sr_bf8_f32 v[0] v[1] s[0] v[2] op_sel:[0,1,1]
v_cvt_scalef32_sr_bf8_f32 v[0] v[1] s[0] v[2] op_sel:[0,1,1,1]

v_cvt_scalef32_sr_fp8_bf16 v[0] v[1] s[0] v[2]
v_cvt_scalef32_sr_fp8_bf16 v[0] v[1] s[0] v[2] op_sel:[0,1,1]
v_cvt_scalef32_sr_fp8_bf16 v[0] v[1] s[0] v[2] op_sel:[0,1,1,1]

v_cvt_scalef32_sr_fp8_f16 v[0] v[1] s[0] v[2]
v_cvt_scalef32_sr_fp8_f16 v[0] v[1] s[0] v[2] op_sel:[0,1,1]
v_cvt_scalef32_sr_fp8_f16 v[0] v[1] s[0] v[2] op_sel:[0,1,1,1]

v_cvt_scalef32_sr_fp8_f32 v[0] v[1] s[0] v[2]
v_cvt_scalef32_sr_fp8_f32 v[0] v[1] s[0] v[2] op_sel:[0,1,1]
v_cvt_scalef32_sr_fp8_f32 v[0] v[1] s[0] v[2] op_sel:[0,1,1,1]

v_cvt_scalef32_sr_pk_fp4_bf16 v[0] v[1] s[0] v[2]
v_cvt_scalef32_sr_pk_fp4_bf16 v[0] v[1] s[0] v[2] op_sel:[0,1,1]
v_cvt_scalef32_sr_pk_fp4_bf16 v[0] v[1] s[0] v[2] op_sel:[0,1,1,1]

v_cvt_scalef32_sr_pk_fp4_f16 v[0] v[1] s[0] v[2]
v_cvt_scalef32_sr_pk_fp4_f16 v[0] v[1] s[0] v[2] op_sel:[0,1,1]
v_cvt_scalef32_sr_pk_fp4_f16 v[0] v[1] s[0] v[2] op_sel:[0,1,1,1]

v_cvt_scalef32_sr_pk_fp4_f32 v[0] v[2:3] s[0] v[1]
v_cvt_scalef32_sr_pk_fp4_f32 v[0] v[2:3] s[0] v[1] op_sel:[0,1,1]
v_cvt_scalef32_sr_pk_fp4_f32 v[0] v[2:3] s[0] v[1] op_sel:[0,1,1,1]

v_maximum3_f32 v[0] v[1] s[0] v[2]
v_maximum3_f32 v[0] v[1] s[0] v[2] clamp
v_maximum3_f32 v[0] v[1] s[0] v[2] mul:4
v_maximum3_f32 v[0] v[1] s[0] v[2] div:2
# v_maximum3_f32 v[0] v[1] s[0] v[2] op_sel:[0,1,1]
# v_maximum3_f32 v[0] v[1] s[0] v[2] op_sel:[0,1,1,1]

v_minimum3_f32 v[0] v[1] s[0] v[2]
v_minimum3_f32 v[0] v[1] s[0] v[2] clamp
v_minimum3_f32 v[0] v[1] s[0] v[2] mul:4
v_minimum3_f32 v[0] v[1] s[0] v[2] div:2
# v_minimum3_f32 v[0] v[1] s[0] v[2] op_sel:[0,1,1]
# v_minimum3_f32 v[0] v[1] s[0] v[2] op_sel:[0,1,1,1]
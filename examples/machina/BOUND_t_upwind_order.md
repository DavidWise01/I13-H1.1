# BOUND_t_upwind_order: the upwind_order thread's bound rows (2026-12-10). Evidence: I-13 runner outputs under ../upwind_order/.
<!-- ROWS -->
UO1 | upwind_order U2 central TRUNC ratio 64 to 128 (called 3.61 to 4.44) | ../upwind_order/combine.out | RC | dg | 3.97641 | LIT | upwind_order v0
UO2 | upwind_order U1 upwind TRUNC ratio 64 to 128 (called 1.80 to 2.22) | ../upwind_order/combine.out | RU | dg | 1.97611 | LIT | upwind_order v0
UO3 | upwind_order U4 known-bad TRUNC ratio 64 to 128 (called 1.80 to 2.22) | ../upwind_order/combine.out | RK | dg | 1.95828 | LIT | upwind_order v0
UO4 | upwind_order U2 central evolved EMAX ratio 16 to 32 (called 3.61 to 4.44) | ../upwind_order/combine.out | REC | dg | 4.73991 | DEAD | upwind_order v0
UO5 | upwind_order U1 upwind evolved EMAX ratio 16 to 32 (called 1.80 to 2.22) | ../upwind_order/combine.out | REU | dg | 1.62115 | DEAD | upwind_order v0
UO6 | upwind_order U3 upwind over central EMAX at N 32 (called at least 5) | ../upwind_order/combine.out | R32 | dg | 7.47945 | LIT | upwind_order v0
UO7 | upwind_order central evolved EMAX at N 32 | ../upwind_order/uo_0_32.out | EMAX | dg | 0.0169059 | LIT | upwind_order v0
UO8 | upwind_order upwind evolved EMAX at N 32 | ../upwind_order/uo_1_32.out | EMAX | dg | 0.126447 | LIT | upwind_order v0
UO9 | upwind_order control: rotation-table central N 16 EMAX | ../upwind_order/uo_0_16c.out | EMAX | dg | 0.0801324 | LIT | upwind_order v0+3
UO10 | upwind_order control: original-trig central N 16 EMAX | ../upwind_order/uo_0_16.out | EMAX | dg | 0.0801324 | LIT | upwind_order v0
UO11 | upwind_order central TRUNC at N 32 | ../upwind_order/uo_t0_32.out | TRUNC | dg | 0.111131 | LIT | upwind_order v0+4
UO12 | upwind_order central TRUNC at N 64 | ../upwind_order/uo_t0_64.out | TRUNC | dg | 0.027955 | LIT | upwind_order v0+4
UO13 | upwind_order upwind TRUNC at N 32 | ../upwind_order/uo_t1_32.out | TRUNC | dg | 1.03353 | LIT | upwind_order v0+4
UO14 | upwind_order upwind TRUNC at N 64 | ../upwind_order/uo_t1_64.out | TRUNC | dg | 0.529454 | LIT | upwind_order v0+4
UO15 | upwind_order M1 minmod max TRUNC ratio 64 to 128 (called 1.74 to 2.46) | ../upwind_order/combine2.out | RM | dg | 2.32344 | LIT | upwind_order v0+5
UO16 | upwind_order M2 minmod mean-square TRUNC ratio 64 to 128 (called 9.19 to 18.38) | ../upwind_order/combine2.out | RQ | dg | 8.77452 | DEAD | upwind_order v0+5
UO17 | upwind_order Fromm max TRUNC ratio 64 to 128 (second order) | ../upwind_order/combine2.out | RF | dg | 4.00292 | LIT | upwind_order v0+5
UO18 | upwind_order M3 minmod positivity run running min G at N 16 | ../upwind_order/uo2_m3_16_2.out | GMIN | dg | 7.86896e-08 | LIT | upwind_order v0+5
UO19 | upwind_order M4 known-bad Fromm positivity run running min G at N 16 | ../upwind_order/uo2_m4_16_2.out | GMIN | dg | -0.00880738 | LIT | upwind_order v0+5
UO20 | upwind_order M5 control central TRUNC N 32 through the new code | ../upwind_order/uo2_m0_32_0.out | TRUNC | dg | 0.111131 | LIT | upwind_order v0+5
UO21 | upwind_order M5 control upwind TRUNC N 32 through the new code | ../upwind_order/uo2_m1_32_0.out | TRUNC | dg | 1.03353 | LIT | upwind_order v0+5
<!-- /ROWS -->

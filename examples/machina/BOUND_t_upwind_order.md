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
<!-- /ROWS -->

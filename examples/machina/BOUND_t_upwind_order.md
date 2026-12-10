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
UO22 | upwind_order G1 compile failure charged (was 7M cap) | ../upwind_order/gate2_summary.out | G1_CHARGED | dg | 0 | LIT | upwind_order v0+6
UO23 | upwind_order G1 recorded as compile-error | ../upwind_order/gate2_summary.out | G1_COMPILE | dg | 1 | LIT | upwind_order v0+6
UO24 | upwind_order G2 runtime failure charged its projection | ../upwind_order/gate2_summary.out | G2_CHARGED | dg | 175000 | LIT | upwind_order v0+6
UO25 | upwind_order G2 ledger amber after the runtime failure | ../upwind_order/gate2_summary.out | G2_AMBER | dg | 1 | LIT | upwind_order v0+6
UO26 | upwind_order G3 good run charged its measured count | ../upwind_order/gate2_summary.out | G3_CHARGED | dg | 2 | LIT | upwind_order v0+6
UO27 | upwind_order G4 known-bad division by zero halfway: charged its projection | ../upwind_order/gate2_summary.out | G4_CHARGED | dg | 3000 | LIT | upwind_order v0+6
UO28 | upwind_order G4 known-bad came back green (must be 0) | ../upwind_order/gate2_summary.out | G4_GREEN | dg | 0 | LIT | upwind_order v0+6
UO29 | upwind_order G5 control: v0+1 gate tests give the same results under v0+2 | ../upwind_order/gate2_summary.out | G5_SAME | dg | 1 | LIT | upwind_order v0+6
UO30 | upwind_order D1 control central negatives after the 2-D stage | ../upwind_order/mm2d.out | NC | dg | 7 | LIT | upwind_order v0+7
UO31 | upwind_order D1 control central min G | ../upwind_order/mm2d.out | MINC | dg | -0.00129667 | LIT | upwind_order v0+7
UO32 | upwind_order D2 minmod negatives after the 2-D stage | ../upwind_order/mm2d.out | NM | dg | 0 | LIT | upwind_order v0+7
UO33 | upwind_order D2 minmod min G | ../upwind_order/mm2d.out | MINM | dg | 0 | LIT | upwind_order v0+7
UO34 | upwind_order D3 minmod sufficient margin min over nodes (called 0.03 to 0.07) | ../upwind_order/mm2d.out | MARGM | dg | 0.0479256 | LIT | upwind_order v0+7
UO35 | upwind_order D4 known-bad Fromm negatives | ../upwind_order/mm2d.out | NF | dg | 8 | LIT | upwind_order v0+7
UO36 | upwind_order D4 known-bad Fromm min G | ../upwind_order/mm2d.out | MINF | dg | -0.00141478 | LIT | upwind_order v0+7
UO37 | upwind_order control upwind margin (v0+5 value) | ../upwind_order/mm2d.out | MARGU | dg | 0.325462 | LIT | upwind_order v0+7
UO38 | upwind_order largest Courant sum over nodes | ../upwind_order/mm2d.out | CMAX | dg | 0.555072 | LIT | upwind_order v0+7
UO39 | upwind_order D5 mean abs stage difference minmod vs upwind | ../upwind_order/mm2d.out | MEAN_MU | dg | 0.000382969 | LIT | upwind_order v0+7
UO40 | upwind_order D5 mean abs stage difference minmod vs central | ../upwind_order/mm2d.out | MEAN_MC | dg | 0.000496874 | LIT | upwind_order v0+7
UO41 | upwind_order F1 control central full step vs stored snapshot 1 max abs difference | ../upwind_order/swC_cmp.out | DMAX | dg | 0 | LIT | upwind_order v0+8
UO42 | upwind_order known-bad central stage A negatives (watcher must see 7) | ../upwind_order/swC_stA.out | NNEG | dg | 7 | LIT | upwind_order v0+8
UO43 | upwind_order central negatives after the full step | ../upwind_order/swC_stB.out | NNEG | dg | 11 | LIT | upwind_order v0+8
UO44 | upwind_order central min G after the full step | ../upwind_order/swC_stB.out | NMIN | dg | -0.00106481 | LIT | upwind_order v0+8
UO45 | upwind_order F2 minmod negatives after stage A | ../upwind_order/swM_stA.out | NNEG | dg | 0 | LIT | upwind_order v0+8
UO46 | upwind_order F2 minmod negatives after stage B | ../upwind_order/swM_stB.out | NNEG | dg | 0 | LIT | upwind_order v0+8
UO47 | upwind_order F3 minmod min G after stage A | ../upwind_order/swM_stA.out | NMIN | dg | 0 | LIT | upwind_order v0+8
UO48 | upwind_order F3 minmod min G after stage B | ../upwind_order/swM_stB.out | NMIN | dg | 0 | LIT | upwind_order v0+8
UO49 | upwind_order F4 minmod margin at stage A input | ../upwind_order/swM_stA.out | MARG | dg | 0.0479256 | LIT | upwind_order v0+8
UO50 | upwind_order F4 minmod margin at stage B input | ../upwind_order/swM_stB.out | MARG | dg | 0.0511534 | LIT | upwind_order v0+8
UO51 | upwind_order F5 E after the minmod step | ../upwind_order/swE_e.out | EM | dg | 0.502521 | LIT | upwind_order v0+8
UO52 | upwind_order F5 relative E change minmod vs central step (called within 1 percent) | ../upwind_order/swE_e.out | REL | dg | -0.00414746 | LIT | upwind_order v0+8
UO53 | upwind_order H1 minmod negatives stage 2A | ../upwind_order/sw3_st2A.out | NNEG | dg | 0 | LIT | upwind_order v0+9
UO54 | upwind_order H1 minmod negatives stage 2B | ../upwind_order/sw3_st2B.out | NNEG | dg | 0 | LIT | upwind_order v0+9
UO55 | upwind_order H1 minmod negatives stage 3A | ../upwind_order/sw3_st3A.out | NNEG | dg | 0 | LIT | upwind_order v0+9
UO56 | upwind_order H1 minmod negatives stage 3B | ../upwind_order/sw3_st3B.out | NNEG | dg | 0 | LIT | upwind_order v0+9
UO57 | upwind_order H2 minmod margin stage 2A input | ../upwind_order/sw3_st2A.out | MARG | dg | 0.0522043 | LIT | upwind_order v0+9
UO58 | upwind_order H2 minmod margin stage 3B input | ../upwind_order/sw3_st3B.out | MARG | dg | 0.0666565 | LIT | upwind_order v0+9
UO59 | upwind_order H3 energy gap after step 3 (called negative and smaller than 1.2 percent) | ../upwind_order/sw3_egap.out | G3 | dg | -0.0111739 | LIT | upwind_order v0+9
UO60 | upwind_order energy gap after step 2 | ../upwind_order/sw3_egap.out | G2 | dg | -0.00785088 | LIT | upwind_order v0+9
UO61 | upwind_order gap growth step 1 to 2 | ../upwind_order/sw3_egap.out | D12 | dg | 0.00370342 | LIT | upwind_order v0+9
UO62 | upwind_order gap growth step 2 to 3 (smaller: sublinear) | ../upwind_order/sw3_egap.out | D23 | dg | 0.00332298 | LIT | upwind_order v0+9
UO63 | upwind_order H5 control central negatives at stored step 1 | ../upwind_order/sw3_scan.out | C1 | dg | 11 | LIT | upwind_order v0+9
UO64 | upwind_order H4 central negatives at stored step 6 (first-10 high) | ../upwind_order/sw3_scan.out | C6 | dg | 41 | LIT | upwind_order v0+9
UO65 | upwind_order H4 central negatives at stored step 20 (the true peak; called within first 10) | ../upwind_order/sw3_scan.out | C20 | dg | 53 | DEAD | upwind_order v0+9
UO66 | upwind_order central deepest min G over the 20 steps (step 5) | ../upwind_order/sw3_scan.out | M5 | dg | -0.00248379 | LIT | upwind_order v0+9
UO67 | upwind_order R1 ring centre difference minmod vs central after step 3 (called under 0.01) | ../upwind_order/ring3.out | DC3 | dg | 0.000315574 | LIT | upwind_order v0+10
UO68 | upwind_order R2 relative ring radius difference after step 3 (called under 1 percent) | ../upwind_order/ring3.out | DR3 | dg | 2.4758e-05 | LIT | upwind_order v0+10
UO69 | upwind_order R3 known-bad: central ring travel over 3 steps | ../upwind_order/ring3.out | TRAV | dg | 0.063141 | LIT | upwind_order v0+10
UO70 | upwind_order R3 travel over the minmod difference (called over 10) | ../upwind_order/ring3.out | SEP | dg | 200.083 | LIT | upwind_order v0+10
UO71 | upwind_order R4 control central tracked radius at snapshot 0 | ../upwind_order/ring3.out | R0 | dg | 0.409182 | LIT | upwind_order v0+10
UO72 | upwind_order ring centre difference after step 1 | ../upwind_order/ring3.out | DC1 | dg | 3.59445e-05 | LIT | upwind_order v0+10
UO73 | upwind_order central ring centre after step 3 | ../upwind_order/ring3.out | CC3 | dg | 1.06314 | LIT | upwind_order v0+10
UO74 | upwind_order minmod ring centre after step 3 | ../upwind_order/ring3.out | CM3 | dg | 1.06346 | LIT | upwind_order v0+10
UO75 | upwind_order closing: cited numbers in SUMMARY.md checked against their rows | ../upwind_order/summary_check.out | CITES_CHECKED | dg | 21 | LIT | upwind_order close
UO76 | upwind_order closing: mismatches | ../upwind_order/summary_check.out | MISMATCHES | dg | 0 | LIT | upwind_order close
UO77 | upwind_order closing: planted errors caught (of 3) | ../upwind_order/summary_check.out | KB_CAUGHT | dg | 3 | LIT | upwind_order close
<!-- /ROWS -->

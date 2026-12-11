# BOUND bkm
<!-- ROWS -->
BK1 | bkm v0 peak vorticity at the first saved driven state (step 2 start) | ../bkm/bk_run.out | W0 | dg | 7.616462763509568 | LIT | bkm v0
BK2 | bkm v0 peak vorticity at the last saved driven state (step 8 end) | ../bkm/bk_run.out | W7 | dg | 7.65166434771216 | LIT | bkm v0
BK3 | bkm v0 running integral of peak vorticity over the 7 steps (trapezoid) | ../bkm/bk_run.out | I7 | dg | 0.8843033758233474 | LIT | bkm v0
BK4 | bkm v0 last over first peak (call: within 0.9 to 1.15) | ../bkm/bk_run.out | RATIO | dg | 1.00462177592087 | LIT | bkm v0
BK5 | bkm v0 integral over first peak times elapsed time (call: at most 1.15) | ../bkm/bk_run.out | LIN | dg | 0.9991756269894754 | LIT | bkm v0
BK7 | bkm v0 known-bad: same integrator at 1024 samples | ../bkm/bk_run.out | KS1024 | dg | 7.008687391028133 | LIT | bkm v0
BK8 | bkm v0 known-bad rise from 8 to 1024 samples (call: at least 4; ln 128 predicted) | ../bkm/bk_run.out | KRISE | dg | 4.85333024817099 | LIT | bkm v0
BK9 | bkm v0+2 analytic ring on the coarse grid (H 0.125): peak vorticity | ../bkm/bk2_coarse2.out | W | dg | 7.492196173617309 | LIT | bkm v0+2
BK10 | bkm v0+2 coarse grid peak with the s-derivative of G dropped (known-bad) | ../bkm/bk2_coarse2.out | WNOZ | dg | 7.412668120883648 | LIT | bkm v0+2
BK11 | bkm v0+2 analytic ring on the fine grid (H 0.0625): peak vorticity | ../bkm/bk2_fine.out | W | dg | 7.667100615386269 | LIT | bkm v0+2
BK12 | bkm v0+2 relative gap between the grids (call: at most 0.05) | ../bkm/bk2_cmp.out | GAP | dg | 0.02281233161567792 | LIT | bkm v0+2
BK13 | bkm v0+2 known-bad relative gap (call: above 0.05; it is not, so the known-bad is DEAD) | ../bkm/bk2_cmp.out | KBGAP | dg | 0.03318496877320584 | LIT | bkm v0+2
BK14 | bkm v0+2 two grids within 5 percent (1 = yes) | ../bkm/bk2_cmp.out | T2 | dg | 1 | LIT | bkm v0+2
BK15 | bkm v0+2 fine peak at least the coarse peak (1 = yes) | ../bkm/bk2_cmp.out | T3 | dg | 1 | LIT | bkm v0+2
BK16 | bkm v0+2 known-bad made noise (0 = no: the 5 percent test cannot see the dropped term here) | ../bkm/bk2_cmp.out | KB | dg | 0 | LIT | bkm v0+2
BK17 | bkm v0+4 coarse grid max abs w_phi | ../bkm/bk3_coarse.out | MP | dg | 7.412668120883648 | LIT | bkm v0+4
BK18 | bkm v0+4 coarse grid max abs w_z | ../bkm/bk3_coarse.out | MZ | dg | 5.806127019760168 | LIT | bkm v0+4
BK19 | bkm v0+4 coarse grid max abs w_z with w_z dropped (known-bad) | ../bkm/bk3_coarse.out | KMZ | dg | 0 | LIT | bkm v0+4
BK20 | bkm v0+4 fine grid max abs w_s | ../bkm/bk3_fine.out | MS | dg | 2.345685591990789 | LIT | bkm v0+4
BK21 | bkm v0+4 fine grid max abs w_phi | ../bkm/bk3_fine.out | MP | dg | 7.476901120365043 | LIT | bkm v0+4
BK22 | bkm v0+4 fine grid max abs w_z | ../bkm/bk3_fine.out | MZ | dg | 7.058457780066215 | LIT | bkm v0+4
BK24 | bkm v0+4 known-bad relative gap in w_z (must exceed 0.05) | ../bkm/bk3_cmp.out | KGAP | dg | 1 | LIT | bkm v0+4
BK25 | bkm v0+4 w_s within 5 percent (1 = yes) | ../bkm/bk3_cmp.out | OKMS | dg | 0 | LIT | bkm v0+4
BK26 | bkm v0+4 w_phi within 5 percent (1 = yes) | ../bkm/bk3_cmp.out | OKMP | dg | 1 | LIT | bkm v0+4
BK27 | bkm v0+4 w_z within 5 percent (1 = yes) | ../bkm/bk3_cmp.out | OKMZ | dg | 0 | LIT | bkm v0+4
BK28 | bkm v0+4 known-bad made noise (1 = yes) | ../bkm/bk3_cmp.out | KBNOISE | dg | 1 | LIT | bkm v0+4
BK29 | bkm v0+4 one-sided slope of the ring's swirl profile g at its edge r = 1 | ../bkm/bk3_kink.out | SLOPE | dg | -1.026916460016244 | LIT | bkm v0+4
BK30 | bkm v0+4 swirl profile at the edge g(1) | ../bkm/bk3_kink.out | G1 | dg | 0 | LIT | bkm v0+4
BK31 | bkm v0+4 kink present (1 = yes) | ../bkm/bk3_kink.out | KINK | dg | 1 | LIT | bkm v0+4
BK32 | bkm v0+6 original ring, coarse: r at the w_s peak | ../bkm/bk4_coarse.out | ORS | dg | 0.8838834764831844 | LIT | bkm v0+6
BK33 | bkm v0+6 original ring, fine: r at the w_s peak | ../bkm/bk4_fine.out | ORS | dg | 0.8838834764831844 | LIT | bkm v0+6
BK34 | bkm v0+6 original ring, fine: r at the w_z peak | ../bkm/bk4_fine.out | ORZ | dg | 0.10416666666666667 | LIT | bkm v0+6
BK35 | bkm v0+6 smoothed ring, coarse: r at the w_s peak | ../bkm/bk4_coarse.out | SRS | dg | 0.5892556509887896 | LIT | bkm v0+6
BK36 | bkm v0+6 smoothed ring, fine: r at the w_s peak | ../bkm/bk4_fine.out | SRS | dg | 0.6669921080659218 | LIT | bkm v0+6
BK37 | bkm v0+6 smoothed ring, coarse: max abs w_s | ../bkm/bk4_coarse.out | SMS | dg | 1.543254708068886 | LIT | bkm v0+6
BK38 | bkm v0+6 smoothed ring, coarse: max abs w_z | ../bkm/bk4_coarse.out | SMZ | dg | 4.798118856607361 | LIT | bkm v0+6
BK39 | bkm v0+6 smoothed ring, fine: max abs w_z | ../bkm/bk4_fine.out | SMZ | dg | 6.752101105584174 | LIT | bkm v0+6
BK40 | bkm v0+6 smoothed ring: relative gap in w_s (call at most 0.05) | ../bkm/bk4_cmp.out | GSMS | dg | 0.06642146511902598 | LIT | bkm v0+6
BK41 | bkm v0+6 smoothed ring: relative gap in w_z (call at most 0.05) | ../bkm/bk4_cmp.out | GSMZ | dg | 0.2893887722387356 | LIT | bkm v0+6
BK42 | bkm v0+6 S1 both peaks on the edge on both grids (1 = yes) | ../bkm/bk4_cmp.out | S1 | dg | 0 | LIT | bkm v0+6
BK43 | bkm v0+6 S2 original ring still misses in w_s and w_z (1 = yes) | ../bkm/bk4_cmp.out | S2 | dg | 1 | LIT | bkm v0+6
BK44 | bkm v0+6 S3 to S5 smoothed ring all three within 5 percent (1 = yes) | ../bkm/bk4_cmp.out | S345 | dg | 0 | LIT | bkm v0+6
BK45 | bkm v0+6 w_s peak on the edge, coarse (1 = yes) | ../bkm/bk4_cmp.out | EDGECRS | dg | 1 | LIT | bkm v0+6
BK46 | bkm v0+6 w_s peak on the edge, fine (1 = yes) | ../bkm/bk4_cmp.out | EDGEFRS | dg | 1 | LIT | bkm v0+6
BK47 | bkm v0+6 w_z peak on the edge, coarse (1 = yes) | ../bkm/bk4_cmp.out | EDGECRZ | dg | 0 | LIT | bkm v0+6
BK48 | bkm v0+6 w_z peak on the edge, fine (1 = yes) | ../bkm/bk4_cmp.out | EDGEFRZ | dg | 0 | LIT | bkm v0+6
BK49 | bkm v0+8 evaluator at s 0.125 with the coarse step: reproduces the coarse grid's innermost w_z | ../bkm/bk5_axis.out | WCOARSE | dg | 5.806127019760168 | LIT | bkm v0+8
BK50 | bkm v0+8 evaluator at s 0.125 with the fine step (matched point) | ../bkm/bk5_axis.out | WFINEM | dg | 6.415594196168254 | LIT | bkm v0+8
BK51 | bkm v0+8 evaluator at s 0.125 with step 1e-4 (reference) | ../bkm/bk5_axis.out | WREF | dg | 6.6230716786006 | LIT | bkm v0+8
BK52 | bkm v0+8 evaluator at s 0.0625 with the fine step: reproduces the fine grid's innermost w_z | ../bkm/bk5_axis.out | WFINEIN | dg | 7.058457780066215 | LIT | bkm v0+8
BK53 | bkm v0+8 X0 evaluator reproduces both grids (1 = yes) | ../bkm/bk5_axis.out | X0 | dg | 1 | LIT | bkm v0+8
BK54 | bkm v0+8 matched-point gap, coarse vs fine step (call at most 0.05) | ../bkm/bk5_axis.out | GAPM | dg | 0.09499777538487289 | LIT | bkm v0+8
BK55 | bkm v0+8 X1 matched point within 5 percent (1 = yes) | ../bkm/bk5_axis.out | X1 | dg | 0 | LIT | bkm v0+8
BK56 | bkm v0+8 coarse step error against the reference | ../bkm/bk5_axis.out | ERRC | dg | 0.12334830400220671 | LIT | bkm v0+8
BK57 | bkm v0+8 fine step error against the reference | ../bkm/bk5_axis.out | ERRF | dg | 0.03132647395357568 | LIT | bkm v0+8
BK58 | bkm v0+8 w_z on the axis from the formula 2 K g(0) / RA | ../bkm/bk5_axis.out | AXF | dg | 7.499999999989684 | LIT | bkm v0+8
BK59 | bkm v0+8 w_z near the axis by small-step difference at s 0.001 | ../bkm/bk5_axis.out | AXD | dg | 7.499942115779171 | LIT | bkm v0+8
BK60 | bkm v0+8 X2 axis value above both innermost readings (1 = yes) | ../bkm/bk5_axis.out | X2 | dg | 1 | LIT | bkm v0+8
BK61 | bkm v0+8 known-bad made noise (1 = yes) | ../bkm/bk5_axis.out | KB | dg | 1 | LIT | bkm v0+8
BK62 | bkm v0+8 error ratio coarse over fine step, per mille, floored (4000 for second order) | ../bkm/bk5_permille.out | RATIO_PM | dg | 3937 | LIT | bkm v0+8
BK63 | bkm v0+8 coarse grid w_z peak short of the axis value, per mille, floored | ../bkm/bk5_permille.out | UNDERC_PM | dg | 225 | LIT | bkm v0+8
BK64 | bkm v0+8 fine grid w_z peak short of the axis value, per mille, floored | ../bkm/bk5_permille.out | UNDERF_PM | dg | 58 | LIT | bkm v0+8
BK65 | bkm v0+8 known-bad mismatched gap, per mille, floored | ../bkm/bk5_permille.out | GAPKB_PM | dg | 177 | LIT | bkm v0+8
BK66 | bkm v0+10 one-node axis estimate, coarse grid | ../bkm/bk6_axis.out | ONEC | dg | 7.058457780066215 | LIT | bkm v0+10
BK67 | bkm v0+10 one-node axis estimate, fine grid | ../bkm/bk6_axis.out | ONEF | dg | 7.388453781660883 | LIT | bkm v0+10
BK68 | bkm v0+10 two-node axis estimate, coarse grid | ../bkm/bk6_axis.out | TWOC | dg | 7.475901366834897 | LIT | bkm v0+10
BK69 | bkm v0+10 two-node axis estimate, fine grid | ../bkm/bk6_axis.out | TWOF | dg | 7.498452448859105 | LIT | bkm v0+10
BK70 | bkm v0+10 one-node error vs the axis value, coarse, ppm floored | ../bkm/bk6_axis.out | EONEC_PPM | dg | 58872 | LIT | bkm v0+10
BK71 | bkm v0+10 one-node error, fine, ppm floored | ../bkm/bk6_axis.out | EONEF_PPM | dg | 14872 | LIT | bkm v0+10
BK72 | bkm v0+10 two-node error, coarse, ppm floored (call: at most 10000) | ../bkm/bk6_axis.out | ETWOC_PPM | dg | 3213 | LIT | bkm v0+10
BK73 | bkm v0+10 two-node error, fine, ppm floored (call: at most 10000) | ../bkm/bk6_axis.out | ETWOF_PPM | dg | 206 | LIT | bkm v0+10
BK74 | bkm v0+10 A1 two-node within 1 percent on both grids (1 = yes) | ../bkm/bk6_axis.out | A1 | dg | 1 | LIT | bkm v0+10
BK75 | bkm v0+10 A2a w_z component with the axis added within 1 percent, both grids (1 = yes) | ../bkm/bk6_axis.out | A2A | dg | 1 | LIT | bkm v0+10
BK76 | bkm v0+10 A2b coarse total peak with the axis added (unchanged) | ../bkm/bk6_axis.out | TOTC | dg | 7.492196173617309 | LIT | bkm v0+10
BK77 | bkm v0+10 A2b fine total peak with the axis added (unchanged) | ../bkm/bk6_axis.out | TOTF | dg | 7.667100615386269 | LIT | bkm v0+10
BK78 | bkm v0+10 known-bad coarse innermost shortfall, per mille | ../bkm/bk6_axis.out | KBC_PM | dg | 225 | LIT | bkm v0+10
BK79 | bkm v0+10 known-bad fine innermost shortfall, per mille | ../bkm/bk6_axis.out | KBF_PM | dg | 58 | LIT | bkm v0+10
BK80 | bkm v0+10 known-bad made noise (1 = yes) | ../bkm/bk6_axis.out | KB | dg | 1 | LIT | bkm v0+10
BK81 | bkm v0+10 one-node error ratio per halving, per mille (4000 for H squared) | ../bkm/bk6_ratio.out | R1 | dg | 3958 | LIT | bkm v0+10
BK82 | bkm v0+10 two-node error ratio per halving, per mille (16000 for H to the 4th) | ../bkm/bk6_ratio.out | R2 | dg | 15597 | LIT | bkm v0+10
BK83 | bkm v0+10 coarse one-node estimate equals the fine innermost reading exactly (1 = yes) | ../bkm/bk6_ratio.out | SAMEONE | dg | 1 | LIT | bkm v0+10
BK84 | bkm v0+12 half-ball scan at 0.03: peak abs w | ../bkm/bk7_scan.out | PEAK1 | dg | 7.794851284107748 | LIT | bkm v0+12
BK85 | bkm v0+12 half-ball scan: s at the peak | ../bkm/bk7_scan.out | PS1 | dg | 0.5700000000000001 | LIT | bkm v0+12
BK86 | bkm v0+12 half-ball scan: z at the peak | ../bkm/bk7_scan.out | PZ1 | dg | 1 | LIT | bkm v0+12
BK87 | bkm v0+12 known-bad scan with w_phi dropped: peak | ../bkm/bk7_scan.out | PEAKKB | dg | 7.448481497610767 | LIT | bkm v0+12
BK88 | bkm v0+12 mirror pair 1 difference | ../bkm/bk7_scan.out | SYM1 | dg | 0 | LIT | bkm v0+12
BK89 | bkm v0+12 mirror pair 3 difference | ../bkm/bk7_scan.out | SYM3 | dg | 0 | LIT | bkm v0+12
BK90 | bkm v0+12 refined scan: s at the peak | ../bkm/bk7_refine.out | PS | dg | 0.5940000000000001 | LIT | bkm v0+12
BK91 | bkm v0+12 refined scan: r at the peak (last point inside the ball) | ../bkm/bk7_refine.out | PR | dg | 0.9900000000000002 | LIT | bkm v0+12
BK92 | bkm v0+12 C1 refined peak at least the fine grid's 7.6671 (1 = yes) | ../bkm/bk7_refine.out | C1 | dg | 1 | LIT | bkm v0+12
BK93 | bkm v0+12 C2 within 5 percent (1 = yes) | ../bkm/bk7_refine.out | C2 | dg | 1 | LIT | bkm v0+12
BK94 | bkm v0+12 C3 off the axis (1 = yes) | ../bkm/bk7_refine.out | C3 | dg | 1 | LIT | bkm v0+12
BK95 | bkm v0+12 known-bad peak below the true peak (1 = yes) | ../bkm/bk7_refine.out | KB | dg | 1 | LIT | bkm v0+12
BK96 | bkm v0+12 edge probe: abs w at r 0.999, z = z0 | ../bkm/bk7_edge.out | E1 | dg | 7.852991322987473 | LIT | bkm v0+12
BK97 | bkm v0+12 edge probe: abs w at r 0.99975, z = z0 | ../bkm/bk7_edge.out | E2 | dg | 7.853847907620777 | LIT | bkm v0+12
BK98 | bkm v0+14 axis estimate of w_z (two-node), driven state 0 | ../bkm/bk8_corr.out | AX0 | dg | 7.427900727428433 | LIT | bkm v0+14
BK99 | bkm v0+14 axis estimate of w_z (two-node), driven state 1 | ../bkm/bk8_corr.out | AX1 | dg | 7.365089326564626 | LIT | bkm v0+14
BK100 | bkm v0+14 axis estimate of w_z (two-node), driven state 2 | ../bkm/bk8_corr.out | AX2 | dg | 7.306054256585998 | LIT | bkm v0+14
BK101 | bkm v0+14 axis estimate of w_z (two-node), driven state 3 | ../bkm/bk8_corr.out | AX3 | dg | 7.247481111743397 | LIT | bkm v0+14
BK102 | bkm v0+14 axis estimate of w_z (two-node), driven state 4 | ../bkm/bk8_corr.out | AX4 | dg | 7.186809911895452 | LIT | bkm v0+14
BK103 | bkm v0+14 axis estimate of w_z (two-node), driven state 5 | ../bkm/bk8_corr.out | AX5 | dg | 7.128631243140764 | LIT | bkm v0+14
BK104 | bkm v0+14 axis estimate of w_z (two-node), driven state 6 | ../bkm/bk8_corr.out | AX6 | dg | 7.084420475790325 | LIT | bkm v0+14
BK105 | bkm v0+14 axis estimate of w_z (two-node), driven state 7 | ../bkm/bk8_corr.out | AX7 | dg | 7.042375822429463 | LIT | bkm v0+14
BK106 | bkm v0+14 known-bad noise at state 0 (1 = one-node further from the three-node reference than two-node) | ../bkm/bk8_corr.out | KB0 | dg | 1 | LIT | bkm v0+14
BK107 | bkm v0+14 known-bad noise at state 1 (1 = one-node further from the three-node reference than two-node) | ../bkm/bk8_corr.out | KB1 | dg | 1 | LIT | bkm v0+14
BK108 | bkm v0+14 known-bad noise at state 2 (1 = one-node further from the three-node reference than two-node) | ../bkm/bk8_corr.out | KB2 | dg | 1 | LIT | bkm v0+14
BK109 | bkm v0+14 known-bad noise at state 3 (1 = one-node further from the three-node reference than two-node) | ../bkm/bk8_corr.out | KB3 | dg | 1 | LIT | bkm v0+14
BK110 | bkm v0+14 known-bad noise at state 4 (1 = one-node further from the three-node reference than two-node) | ../bkm/bk8_corr.out | KB4 | dg | 1 | LIT | bkm v0+14
BK111 | bkm v0+14 known-bad noise at state 5 (1 = one-node further from the three-node reference than two-node) | ../bkm/bk8_corr.out | KB5 | dg | 1 | LIT | bkm v0+14
BK112 | bkm v0+14 known-bad noise at state 6 (1 = one-node further from the three-node reference than two-node) | ../bkm/bk8_corr.out | KB6 | dg | 1 | LIT | bkm v0+14
BK113 | bkm v0+14 known-bad noise at state 7 (1 = one-node further from the three-node reference than two-node) | ../bkm/bk8_corr.out | KB7 | dg | 1 | LIT | bkm v0+14
BK114 | bkm v0+14 M1 corrected peak at least the uncorrected at every state (1 = yes) | ../bkm/bk8_corr.out | M1 | dg | 1 | LIT | bkm v0+14
BK115 | bkm v0+14 M2 corrected integral at most linear (1 = yes) | ../bkm/bk8_corr.out | M2 | dg | 1 | LIT | bkm v0+14
BK116 | bkm v0+14 M3 states where the axis sets the peak | ../bkm/bk8_corr.out | M3 | dg | 0 | LIT | bkm v0+14
BK117 | bkm v0+14 corrected running integral over 7 steps | ../bkm/bk8_corr.out | IC7 | dg | 0.8843033758233474 | LIT | bkm v0+14
BK118 | bkm v0+14 corrected integral over first peak times elapsed time | ../bkm/bk8_corr.out | LIN | dg | 0.9991756269894754 | LIT | bkm v0+14
BK119 | bkm v0+14 three-node formula exact on a polynomial (1 = yes) | ../bkm/bk8_corr.out | T | dg | 1 | LIT | bkm v0+14
BK120 | bkm v0+14 three-node test error | ../bkm/bk8_corr.out | TESTERR | dg | 0 | LIT | bkm v0+14
BK121 | bkm v0+14 known-bad noise at all 8 states (1 = yes) | ../bkm/bk8_corr.out | KBALL | dg | 1 | LIT | bkm v0+14
BK122 | bkm v0+16 close-out page: figures traced to bound rows | ../bkm/pc_trace.out | TRACED | dg | 28 | LIT | bkm v0+16
BK123 | bkm v0+16 close-out page: untraced-number faults | ../bkm/pc_trace.out | FAULTS | dg | 0 | LIT | bkm v0+16
BK124 | bkm v0+16 known-bad planted page: faults caught (must be at least 1) | ../bkm/pc_trace_kb.out | FAULTS | dg | 1 | LIT | bkm v0+16
BK125 | bkm v0+16 map v0+5 table: rows (C1 to C14) | ../bkm/pc_map.out | ROWS | dg | 14 | LIT | bkm v0+16
BK126 | bkm v0+16 map: settled rows | ../bkm/pc_map.out | SETTLED | dg | 11 | LIT | bkm v0+16
BK127 | bkm v0+16 map: faults | ../bkm/pc_map.out | FAULTS | dg | 0 | LIT | bkm v0+16
<!-- /ROWS -->

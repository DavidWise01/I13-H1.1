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
<!-- /ROWS -->

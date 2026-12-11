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
<!-- /ROWS -->

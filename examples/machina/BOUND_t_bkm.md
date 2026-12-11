# BOUND bkm
<!-- ROWS -->
BK1 | bkm v0 peak vorticity at the first saved driven state (step 2 start) | ../bkm/bk_run.out | W0 | dg | 7.616462763509568 | LIT | bkm v0
BK2 | bkm v0 peak vorticity at the last saved driven state (step 8 end) | ../bkm/bk_run.out | W7 | dg | 7.65166434771216 | LIT | bkm v0
BK3 | bkm v0 running integral of peak vorticity over the 7 steps (trapezoid) | ../bkm/bk_run.out | I7 | dg | 0.8843033758233474 | LIT | bkm v0
BK4 | bkm v0 last over first peak (call: within 0.9 to 1.15) | ../bkm/bk_run.out | RATIO | dg | 1.00462177592087 | LIT | bkm v0
BK5 | bkm v0 integral over first peak times elapsed time (call: at most 1.15) | ../bkm/bk_run.out | LIN | dg | 0.9991756269894754 | LIT | bkm v0
BK7 | bkm v0 known-bad: same integrator at 1024 samples | ../bkm/bk_run.out | KS1024 | dg | 7.008687391028133 | LIT | bkm v0
BK8 | bkm v0 known-bad rise from 8 to 1024 samples (call: at least 4; ln 128 predicted) | ../bkm/bk_run.out | KRISE | dg | 4.85333024817099 | LIT | bkm v0
<!-- /ROWS -->

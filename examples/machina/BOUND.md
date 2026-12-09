# The rulebook, bound (2026-12-08)
One page. Each law is followed by its checkable rows. A row reads:
`id | claim | file | variable | op | value | stamp | earned in`

- `op` is one of:
  - `eq`: equal;
  - `lt`: below;
  - `ap`: within 0.01;
  - `agree`: the number of agreeing races out of 30, decoded and counted in the house language.
- **Checker:** `python3 bound_check.py BOUND.md` reads the rows. `bound_check.i13` does every comparison and decode.

## Runners: one ring, swap-on-contact (L0–L5)
- **L0, master:** a speed swap is a pass-through. Follow the speeds, not the runners.
- **L1:** a torus needs coprime sides. A diagonal walk covers a × b × c iff lcm(a, b, c) = a · b · c. *(Was AMBER until v0+28; now saved as numbers.)*
- **L2:** the beat is the ring size.
- **L3:** two speeds meet iff gcd(Δv, N) divides their gap; benches = g / gcd(g, slower speed).
- **L4:** a speed keeps a lane iff it divides N.
- **L5:** a gap's class mod g never changes.

<!-- ROWS -->
L0a | four runners, 0 L0 mismatches | sim4.out | L0_MISMATCHES | eq | 0 | LIT | v0+11 aa8b0ba
L0b | unequal trade, L0 re-based at the trade: 0 misses | unequal.out | REBASED_MISMATCHES | eq | 0 | LIT | v0+12 14c4403
L1a | 4x4 does not cover | l1_cover.out | COVERS_4x4 | eq | 0 | LIT | v0+28
L1b | 3x3x5 does not cover | l1_cover.out | COVERS_3x3x5 | eq | 0 | LIT | v0+28
L1c | 3x5x6 does not cover | l1_cover.out | COVERS_3x5x6 | eq | 0 | LIT | v0+28
L1d | 3x5x11 covers | l1_cover.out | COVERS_3x5x11 | eq | 1 | LIT | v0+28
L1e | 3x5x13 covers | l1_cover.out | COVERS_3x5x13 | eq | 1 | LIT | v0+28
L1f | 3x7x11 covers | l1_cover.out | COVERS_3x7x11 | eq | 1 | LIT | v0+28
L2 | beat of 4 runners on 60 is 60 | sim4.out | BEAT | eq | 60 | LIT | v0+11 aa8b0ba
L3a | speeds 1&2: 1 bench | sim4.out | S12_NBENCH | eq | 1 | LIT | v0+11 aa8b0ba
L3b | speeds 1&3: 2 benches | sim4.out | S13_NBENCH | eq | 2 | LIT | v0+11 aa8b0ba
L3c | predicted bench for 1&2 is cell 50 | predict4.out | S12_B0 | eq | 50 | LIT | v0+11 aa8b0ba
L3k | known-bad "runners keep their speed" wrong on 87 ticks | sim4.out | W2_DISAGREE | eq | 87 | LIT | v0+11 aa8b0ba
L4a | no lane leaks for dividing speeds | sim4.out | L4_LEAKS | eq | 0 | LIT | v0+11 aa8b0ba
L4b | speed 7 on 60 changes lane every tick (240 of 240) | collide.out | CHANGE7 | eq | 240 | LIT | v0+10
L5a | gap class 2 mod 4 never meets | gcd60.out | GAP2_MEETS | eq | 0 | LIT | v0+9
L5b | every gap divisible by 4 meets | gcd60.out | DIV4_NEVER_MET | eq | 0 | LIT | v0+9
<!-- /ROWS -->

## Runners that trade (L6–L10)
- **L6, settling:** with fast-gives-1, Σv² falls by 2(gap − 1) per unequal trade, so trades are finite. The speeds settle only as far as the meetings allow.
- **L7, conservation:** the total speed is fixed, so the centre moves at total ÷ runners.
- **L8:** the parity wall binds only odd speeds. A one-unit trade makes a speed even, and it can then cross.
- **L9:** a runner within the threshold of everyone it can meet never trades.
- **L10:** every tradeable pair has its own wall, gcd(Δv, N).

<!-- ROWS -->
L6a | 1,2,3,4 on 60: one unequal trade | unequal.out | UNEQUAL_TRADES | eq | 1 | LIT | v0+12 14c4403
L6b | settles at the floor 26 | unequal.out | SUMSQ | eq | 26 | LIT | v0+12 14c4403
L6c | parity wall: 0 contacts, frozen | stall.out | CONTACTS | eq | 0 | LIT | v0+13 10e3033
L6d | even-gap control settles in 5 trades | stall_ctl.out | UNEQUAL_TRADES | eq | 5 | LIT | v0+13 10e3033
L7a | total speed never slips | unequal.out | SPEED_SUM_BAD | eq | 0 | LIT | v0+12 14c4403
L7b | centre never off its pace | unequal.out | COM_BAD | eq | 0 | LIT | v0+12 14c4403
L8a | a fifth runner leaks the wall: 4 crossings | leak.out | CROSS_TRADES | eq | 4 | LIT | v0+14 87a4883
L8b | the plain wall: 0 crossings | leak_silent.out | CROSS_TRADES | eq | 0 | LIT | v0+14 87a4883
L8c | two-unit trade: never an even speed | proof.out | EVEN_SPEED_TICKS | eq | 0 | LIT | v0+15 85a540d
L8d | two-unit trade: 0 crossings | proof.out | CROSS_TRADES | eq | 0 | LIT | v0+15 85a540d
L9a | speed 3 meets its side 32 times | proof.out | CONTACTS | eq | 32 | LIT | v0+15 85a540d
L9b | and trades 0 times | proof.out | TRADES | eq | 0 | LIT | v0+15 85a540d
L9c | fire check: two-unit trade fires twice | proof_fire.out | TRADES | eq | 2 | LIT | v0+15 85a540d
L10 | wall-finder agrees with trade/no-trade | finder30.out | F30_ | agree:finder | 30 | LIT | v0+17 811f417
<!-- /ROWS -->

## The clock (L11–L14)
- **L11:** on a prime ring the next meeting is gap · Δv⁻¹ mod N, so no ticking is needed.
- **L12:** on any ring, extended Euclid either gives the meeting time or says "never".
- **L13, hybrid:** tick while it's busy, jump when it's quiet. The trade log is unchanged.
- **L14:** the hybrid's cost is predictable from its trace, with per-ring prices.

<!-- ROWS -->
L11a | first meeting of gap-1 slow/fast pair on 31 is tick 23 | clock.out | FIRSTMEET31_A | eq | 23 | LIT | v0+18 2053a9b
L11b | no-tick clock predicts 37-cell settle and trades | clock.out | CLK37_ | agree:clk_vs_p37 | 30 | LIT | v0+18 2053a9b
L12 | clock with walls equals the tick sim on 30 | wallclock.out | W30_ | agree:same_t30 | 30 | LIT | v0+19 a485b80
L13a | hybrid, 60 cells: trade-log hash | hybrid60.out | LOG_HASH | eq | 207440973 | LIT | v0+21 c4dace5
L13b | pure clock, 60 cells: same hash | clock60.out | LOG_HASH | eq | 207440973 | LIT | v0+21 c4dace5
L13c | pure ticks, 60 cells: same hash | tick60.out | LOG_HASH | eq | 207440973 | LIT | v0+21 c4dace5
L13d | hybrid, 61 cells: trade-log hash | hybrid61.out | LOG_HASH | eq | 418631561 | LIT | v0+21 c4dace5
L13e | plain ticking can't tell it's frozen: ran to its cap | tick60.out | END_TICK | eq | 116 | LIT | v0+21 c4dace5
L14a | wall-priced model: 7 of 7 within 5% on 60 | model/model60w.out | WITHIN5 | eq | 7 | LIT | v0+25 e55db5e
L14b | and picks the true best wait 0 | model/model60w.out | BESTW | eq | 0 | LIT | v0+25 e55db5e
L14k | known-bad: walls priced as open, 1 of 7 | model/model60w.out | KNOWNBAD_WITHIN5 | eq | 1 | LIT | v0+25 e55db5e
<!-- /ROWS -->

## The ring of water (three results)
- **R1, "only falls":** with friction, energy falls every step. Without friction, the old stepper (Heun) creeps up every step.
- **R2, "never changes":** the implicit midpoint holds the frictionless energy to round-off.
- **R3, "settles":** the pushed ring settles at κ/(κ + c), 81.77% at κ = 4, with no overshoot.

<!-- ROWS -->
R1a | viscous ring: energy falls on 60 of 60 steps | ../keep_spinning/laws.out | B_DOWNS | eq | 60 | LIT | ring v0+21 68c0ec3
R1b | frictionless, Heun: rises on 60 of 60 | ../keep_spinning/laws.out | A_UPS | eq | 60 | LIT | ring v0+21 68c0ec3
R2a | midpoint energy drift below 1e-9 | ../keep_spinning/mid_compare.out | MID_DRIFT | lt | 1e-9 | LIT | ring v0+22 059b09f
R2b | Heun, same 5 steps, rises on 5 of 5 | ../keep_spinning/mid_compare.out | HEUN_UPS | eq | 5 | LIT | ring v0+22 059b09f
R3 | pushed ring ends at 81.77% | ../keep_spinning/laws.out | Z_END_PCT | ap | 81.77 | LIT | ring v0+21 68c0ec3
<!-- /ROWS -->

## What the page can't see
- **L1** was never saved as numbers until v0+28; it now has 6 rows.
- **Several DEAD calls** stay in the per-issue READMEs, not on this page: the 5% cost promise on 70 cells, the self-setting wait, the ski-rental wait. This page binds what stands, not what fell.
- **What the checker confirms:** the page agrees with the saved outputs.
- **What it does not confirm:** it re-runs nothing, so it cannot catch a fault inside a saved run. Those were checked when each run was made, by its own control and its Python cross-check.


## v0+32: the two-ring thread, bound (2026-12-08)
Closed as **direction only** (RULEBOOK v0+31).
- New op **`dg`**: the saved value agrees with the row to the digits written (|x − c| ≤ ½·10^(−d)).
- **RETRACTED rows** check that the retracted number really was printed; each is followed by the row that replaced it.
- **R3d** is a `dg` twin of R3, whose `ap` (±0.01) can't see a one-digit change.

<!-- ROWS -->
T1 | u=1.2 pair, centroid: back ring speed | ../keep_spinning/pair_anal.out | V_BACK | dg | 0.4261 | LIT | ring v0+23
T2 | u=1.2 pair, centroid: front ring speed | ../keep_spinning/pair_anal.out | V_FRONT | dg | 0.4333 | LIT | ring v0+23
T3 | lone ring, centroid speed | ../keep_spinning/pair_anal.out | V_LONE | dg | 0.4417 | LIT | ring v0+23
T4 | even pair vs lone (crowding), centroid | ../keep_spinning/even_anal.out | CROWD_CEN | dg | -0.0006840 | LIT (crowding DEAD) | ring v0+26
T5 | u=0.5, peak tape: back ring speed | ../keep_spinning/peak75.out | V_BACK_PEAK | dg | 0.5824 | AMBER (peak tape) | ring v0+27
T6 | u=0.5, peak tape: front ring speed | ../keep_spinning/peak75.out | V_FRONT_PEAK | dg | 0.5901 | AMBER (peak tape) | ring v0+27
T7 | u=0.5 pair-average slowdown A | ../keep_spinning/peak75.out | A_U05 | dg | -0.0007971 | AMBER (peak tape) | ring v0+27
T8 | A(0.5)/A(1.2): steeper than u^2 | ../keep_spinning/peak75.out | R_RATIO | dg | 0.03652 | AMBER | ring v0+27
T9 | per-ring half-slope meter: cell/peak SE (bar 10x) - VOID | ../keep_spinning/split75.out | KB_RATIO | dg | 4.697 | DEAD (meter void) | ring v0+28
T10 | RETRACTED: u=0.5 peak-tape gap at step 20 (mostly sawtooth) | ../keep_spinning/split75.out | GAP20 | dg | 1.756 | RETRACTED -> T11 | ring v0+27/28
T11 | replaces T10: u=0.5 centroid gap at step 20 | ../keep_spinning/cen75.out | CGAP20 | dg | 1.751 | LIT | ring v0+28
T12 | u=0.5 centroid gap rate, steps 0-10 | ../keep_spinning/cen75.out | CGR1 | dg | 0.0006098 | LIT | ring v0+28
T13 | u=0.5 centroid gap rate, steps 10-20 | ../keep_spinning/cen75.out | CGR2 | dg | 0.0007782 | LIT (size on bench, v0+29) | ring v0+28
T14 | u=1.2 centroid gap rate, steps 0-10 | ../keep_spinning/cen12.out | CGR1 | dg | 0.004961 | LIT | ring v0+28
T15 | u=1.2 centroid gap rate, steps 10-20 | ../keep_spinning/cen12.out | CGR2 | dg | 0.009570 | LIT (size on bench, v0+29) | ring v0+28
T16 | lone ring centroid slows between halves | ../keep_spinning/cen75.out | CLONE_CHANGE | dg | -0.1936 | LIT | ring v0+28
T17 | u=1.2 back ring radius vs lone at step 20 (leapfrog sense) | ../keep_spinning/rad12.out | BACK_VS_LONE_20 | dg | -0.01086 | LIT | ring v0+29
T18 | u=0.5 size split R_back - R_front at step 20 | ../keep_spinning/rad75.out | S_20 | dg | -0.003592 | LIT | ring v0+29
T19 | u=0.5 circulation back/front at step 20, full split | ../keep_spinning/rad75.out | G_RATIO_20 | dg | 0.9910 | AMBER | ring v0+29
T20 | RETRACTED: u=1.2 circulation back/front, full split (wake bookkeeping) | ../keep_spinning/rad12.out | G_RATIO_20 | dg | 0.9584 | RETRACTED -> T21 | ring v0+29/30
T21 | replaces T20: u=1.2 circulation back/front, dense core | ../keep_spinning/core12.out | CORE_G_RATIO_20 | dg | 1.033 | AMBER | ring v0+30
T22 | u=0.5 boundary +1 cell moves 2nd-half drift (sigma) - confound | ../keep_spinning/rad75.out | KB2_MOVE2_IN_SE | dg | 13.30 | LIT (confound found) | ring v0+29
T23 | u=1.2 boundary +1 cell moves 2nd-half drift (sigma) - confound | ../keep_spinning/rad12.out | KB2_MOVE2_IN_SE | dg | 9.427 | LIT (confound found) | ring v0+29
T24 | u=0.5 dense core: boundary +1 cell moves drift by 0 | ../keep_spinning/core75.out | CORE_PLUS_MOVE2 | eq | 0 | LIT | ring v0+30
T25 | u=1.2 dense core: boundary -1 cell moves drift by 0 | ../keep_spinning/core12.out | CORE_MINUS_MOVE2 | eq | 0 | LIT | ring v0+30
T26 | u=0.5 dense core noise / full noise, 2nd half (guard failed) | ../keep_spinning/core75.out | G6_RATIO2 | dg | 210.1 | LIT (guard failed) | ring v0+30
T27 | u=1.2 dense core noise / full noise, 1st half (guard failed) | ../keep_spinning/core12.out | G6_RATIO1 | dg | 47.91 | LIT (guard failed) | ring v0+30
T28 | regression: threshold 0 repeats v0+28 drift exactly | ../keep_spinning/reg12.out | REG_DRIFT2_MINUS_V28 | eq | 0 | LIT | ring v0+30
T29 | u=0.5 size+circulation+core predicts 37% of speed split (D3) | ../keep_spinning/core75.out | PRED_OVER_MEAS | dg | 0.3700 | DEAD (call was >=75%) | ring v0+30
T30 | u=0.5 core Gaussian width at step 20 | ../keep_spinning/core75.out | SIGMA_BACK_20 | dg | 0.2865 | AMBER | ring v0+30
T31 | RETRACTED: u=0.5 pair circulation 20/0, printed with an extra /2 | ../keep_spinning/rad75.out | G_PAIR_20_VS_0 | dg | 0.4214 | RETRACTED -> T32 | ring v0+29
T32 | replaces T31: u=0.5 pair circulation 20/0, fixed | ../keep_spinning/fix29.out | G_PAIR_20_VS_0_FIXED_U05 | dg | 0.8428 | LIT | ring v0+31 fix29
T33 | in-house log check: ln(e) = 1 | ../keep_spinning/core75.out | LN_CHECK | eq | 1 | LIT | ring v0+30
R3d | dg twin of R3: pushed ring ends at 81.77% | ../keep_spinning/laws.out | Z_END_PCT | dg | 81.77 | LIT | ring v0+21 68c0ec3
<!-- /ROWS -->


## v0+35: P1 bound (2026-12-08)
- **P1 direction LIT:** the gap grows in 11 of 12 ruler–half rates; H1214 is unsigned at −1.2σ.
- **P1 size ruler-dependent:** HW1 records the refused ruler-2/ruler-4 window. Every row here names its ruler.

<!-- ROWS -->
H7511 | u=0.5 gap growth, half 1, ruler 1 | ../keep_spinning/heart75a.out | P1_D1 | dg | 0.0006098 | LIT (direction) | ring v0+33
H7512 | u=0.5 gap growth, half 1, ruler 2 | ../keep_spinning/heart75a.out | P2_D1 | dg | 0.001922 | LIT (direction) | ring v0+33
H7514 | u=0.5 gap growth, half 1, ruler 4 | ../keep_spinning/heart75b.out | P4_D1 | dg | 0.001974 | LIT (direction) | ring v0+33
H7521 | u=0.5 gap growth, half 2, ruler 1 | ../keep_spinning/heart75a.out | P1_D2 | dg | 0.0007782 | LIT (direction) | ring v0+33
H7522 | u=0.5 gap growth, half 2, ruler 2 | ../keep_spinning/heart75a.out | P2_D2 | dg | 0.003678 | LIT (direction) | ring v0+33
H7524 | u=0.5 gap growth, half 2, ruler 4 | ../keep_spinning/heart75b.out | P4_D2 | dg | 0.005858 | LIT (direction) | ring v0+33
H1211 | u=1.2 gap growth, half 1, ruler 1 | ../keep_spinning/heart12a.out | P1_D1 | dg | 0.004961 | LIT (direction) | ring v0+33
H1212 | u=1.2 gap growth, half 1, ruler 2 | ../keep_spinning/heart12a.out | P2_D1 | dg | 0.006928 | LIT (direction) | ring v0+33
H1214 | u=1.2 gap growth, half 1, ruler 4 | ../keep_spinning/heart12b.out | P4_D1 | dg | -0.002168 | unsigned (-1.2 sigma) | ring v0+33
H1221 | u=1.2 gap growth, half 2, ruler 1 | ../keep_spinning/heart12a.out | P1_D2 | dg | 0.009570 | LIT (direction) | ring v0+33
H1222 | u=1.2 gap growth, half 2, ruler 2 | ../keep_spinning/heart12a.out | P2_D2 | dg | 0.02462 | LIT (direction) | ring v0+33
H1224 | u=1.2 gap growth, half 2, ruler 4 | ../keep_spinning/heart12b.out | P4_D2 | dg | 0.03150 | LIT (direction) | ring v0+33
HR1 | ruler 1 in the new program reproduces v0+28 (u=1.2, half 2) | ../keep_spinning/heart12a.out | REG2_MINUS_V28 | eq | 0 | LIT | ring v0+33
HR2 | ruler 1, line +1 cell, reproduces v0+29's alarm | ../keep_spinning/heart12a.out | KB_MINUS_V29 | eq | 0 | LIT | ring v0+33
HG1 | GRAVEYARD: ruler 8 whole-run speed is not the brightest cell's 0.587 | ../keep_spinning/soft2.out | V_P8_WHOLE_RUN | dg | 0.5420 | LIT (claim DEAD) | ring v0+33
HW1 | ruler-2/ruler-4 window refused for the pair gap | ../keep_spinning/heart_combine.out | WINDOW_REFUSED | eq | 3 | LIT (size ruler-dependent) | ring v0+33
<!-- /ROWS -->


## v0+36: circulation thread bound (2026-12-08)
- CB1–CB3 are the three headline numbers asked for. CB4 adds the v1 result.

<!-- ROWS -->
CB1 | circulation: budget closure residual (fraction of the loss) | ../circulation/budget.out | CLOSURE_RESIDUAL_FRAC | dg | 0.003470 | LIT | circulation v0
CB2 | circulation: axis face carries this share of the loss | ../circulation/budget.out | AXIS_SHARE | dg | 0.9947 | LIT | circulation v0
CB3 | circulation: lone-ring Gamma ratio over 20 steps (signed, all cells) | ../circulation/budget.out | GAMMA_20_VS_0 | dg | 0.8422 | LIT | circulation v0
CB4 | circulation: true/solver axis flux, even 2-cell fit (grid under-reads by ~5%) | ../circulation/axis.out | F_E2 | dg | 1.052 | LIT (scope: same field) | circulation v1
<!-- /ROWS -->


## v0+37: circulation thread closed (2026-12-08)
- The exact t = 0 rate, the grid's agreement with it, and the proof that the formula is the solver's own.

<!-- ROWS -->
XR1 | circulation: exact t=0 loss rate of the swirling Hill ball (per unit time) | ../circulation/exact_cached.out | RATE_CONT | dg | 0.2201 | LIT | circulation v2/v3
XR2 | circulation: grid t=0 rate / exact (two under-counts cancel) | ../circulation/exact_cached.out | GRID_OVER_CONT_RATE | dg | 0.9823 | LIT (this ball, this grid) | circulation v2/v3
XR3 | circulation: exact formula reproduces the tape's step-0 cell (relative difference) | ../circulation/exact_cached.out | CELL_A_REL | dg | 0.000000000000 | LIT | circulation v2/v3
<!-- /ROWS -->

## What the page can't see (v0+32 addendum)
- **R3's `ap` (±0.01) can't see a one-digit change** (one-digit sweep, v0+32). R3 stays as written under the freeze rule; **R3d** covers it.
- **The `lt` row (R2a) binds a ceiling, not a value.** No one-digit change is a tamper of it; v0+28's 1e-17 tamper still applies.
- **The ring rows bind saved outputs, not re-runs.** The pair runs (62M each) were not repeated; their faults were hunted by each issue's own controls.

## Ball speed: the staircase count and the decisive solve (BS1–BS7), 2026-12-08
<!-- ROWS -->
BS1 | ball speed: staircase plain Hill impulse vs exact, H = 0.125 | ../ball_speed/count_run.out | dP0_H | dg | -0.1317 | LIT | ball_speed v2
BS2 | ball speed: staircase swirling ball impulse vs exact, H | ../ball_speed/count_run.out | dP3_H | dg | -0.0872 | LIT | ball_speed v2
BS3 | ball speed: plain Hill moved half a cell, impulse vs exact | ../ball_speed/count_shift.out | dP0_SHIFT | dg | -0.0081 | LIT | ball_speed v2 D1
BS4 | ball speed: plain Hill moved a full cell repeats BS1 | ../ball_speed/count_fullcell.out | dP0_FULL | dg | -0.1317 | LIT | ball_speed v3 KB1
BS5 | ball speed: shifted plain Hill, frame speed at wall 2 | ../ball_speed/frame5.out | V_SHIFT | dg | 0.953 | LIT | ball_speed v3
BS6 | ball speed: speed gain from the shift | ../ball_speed/frame5.out | SPEED_GAIN | dg | 1.127 | LIT | ball_speed v3
BS7 | ball speed: impulse gain from the shift (the prediction) | ../ball_speed/frame5.out | IMPULSE_GAIN | dg | 1.142 | LIT | ball_speed v3
<!-- /ROWS -->
- The F5 prediction (+5.1%) is (1 + BS2)/(1 + BS1) − 1 = 0.0513; it is arithmetic on two bound rows, not its own output key.

## Ball speed: part-filled rims and the tape (BS8–BS19), 2026-12-08
<!-- ROWS -->
BS8 | ball speed v4: staircase rim radius 0.6, impulse vs exact | ../ball_speed/scan.out | dP_R0 | dg | -0.1317 | LIT | ball_speed v4 R1
BS9 | ball speed v4: rim radius 0.6313 (5 cells join), impulse vs exact | ../ball_speed/scan.out | dP_R4 | dg | 0.3201 | LIT | ball_speed v4 R1
BS10 | ball speed v4: rim radius 0.6391 (4 more), impulse vs exact | ../ball_speed/scan.out | dP_R5 | dg | 0.6910 | LIT | ball_speed v4 R1
BS11 | ball speed v4: part-filled plain ball, centre-weighted impulse | ../ball_speed/frac_run.out | dP_FRAC8 | dg | 0.0198 | LIT | ball_speed v4
BS12 | ball speed v4: known-bad, centre-only sampling rebuilds the staircase | ../ball_speed/frac_run.out | dP_KB_CENTRE_ONLY | dg | -0.1317 | LIT | ball_speed v4
BS13 | ball speed v4: part-filled plain ball, frame speed at wall 2 | ../ball_speed/frame6.out | V_FRAC | dg | 0.9695 | LIT | ball_speed v4
BS14 | ball speed v4: part-filled plain ball, outline residual | ../ball_speed/frame6.out | RES_FRAC | dg | 0.0119 | LIT | ball_speed v4
BS15 | ball speed v5: part-filled swirling ball, impulse (sub-point s) | ../ball_speed/frac3_run.out | dP3_RIM8 | dg | -0.0079 | LIT | ball_speed v5
BS16 | ball speed v5: known-bad, centre-only rebuilds the swirling staircase | ../ball_speed/frac3_run.out | dP3_KB_CENTRE | dg | -0.0872 | LIT | ball_speed v5
BS17 | ball speed v5: part-filled swirling ball, frame speed at wall 1 | ../ball_speed/frame7.out | V_RIM | dg | 0.565 | LIT | ball_speed v5
BS18 | ball speed v5: grid factor for the swirling ball (staircase / part-filled) | ../ball_speed/tape.out | GRID_FACTOR_SWIRL | dg | 0.907 | LIT | ball_speed v5
BS19 | ball speed v5: moving ball's impulse, max residual after quadratic trend | ../ball_speed/tape.out | RES_MAX | dg | 0.0001 | LIT | ball_speed v5 B
<!-- /ROWS -->

## Ball speed: the closed budget, one row per factor, and the counting check (BS20–BS28), 2026-12-08
<!-- ROWS -->
BS20 | budget factor: swirling ball read off its shape, wall 1 (staircase) | ../ball_speed/frame.out | V_K3_WALL1 | dg | 0.512 | LIT | ball_speed v1
BS21 | budget factor: swirling ball read off its shape, wall 2 (staircase) | ../ball_speed/frame.out | V_K3_WALL2 | dg | 0.609 | LIT | ball_speed v1
BS22 | budget factor: plain ball, wall 2 (staircase) | ../ball_speed/frame4.out | V_K0_WALL2 | dg | 0.845 | LIT | ball_speed v1
BS23 | budget factor: plain ball, wall 4 (staircase) | ../ball_speed/frame4.out | V_K0_WALL4 | dg | 0.865 | LIT | ball_speed v1
BS24 | budget: built x wall-1/2 x wall-2/open, no grid factor | ../ball_speed/tape.out | BUDGET_NO_GRID | dg | 0.5636 | LIT | ball_speed v5
BS25 | counting: plain ball, full 8x8 sub-point impulse vs exact | ../ball_speed/full_run.out | dP0_FULL8 | dg | -0.0040 | LIT | ball_speed v6
BS26 | counting: full minus rim-only equals the analytic interior term (gap) | ../ball_speed/full_run.out | A2_GAP | dg | 0.000000000 | LIT | ball_speed v6
BS27 | counting: known-bad, full count at 1x1 rebuilds the staircase | ../ball_speed/full_run.out | dP0_KB_FULL1 | dg | -0.1317 | LIT | ball_speed v6
BS28 | counting: plain ball, full 12x12 sub-point impulse vs exact | ../ball_speed/full_conv.out | dP0_FULL12 | dg | 0.0007 | LIT | ball_speed v6
<!-- /ROWS -->
- The budget closes as BS24 against BS17 (0.5636 vs 0.565) and BS24 x BS18 against BS20 (0.511 vs 0.512). The wall factors 0.84 = BS20/BS21 and 0.98 = BS22/BS23 are arithmetic on bound rows.

## Sawtooth and wake (SW1–SW8), 2026-12-08
<!-- ROWS -->
SW1 | sawtooth: the lone ball's core doesn't breathe (period-5 amplitude of core radius) | ../sawtooth/breathe_run.out | A5_R | dg | 0.0002 | LIT | sawtooth v0
SW2 | sawtooth: known-bad, planted 3% breathing is detected | ../sawtooth/breathe_run.out | A5_RPL | dg | 0.0313 | LIT | sawtooth v0
SW3 | sawtooth: peak ruler wobbles over 6x the p = 2 centroid ruler | ../sawtooth/breathe_run.out | RATIO_PEAK_OVER_P2 | dg | 6.13 | LIT | sawtooth v0
SW4 | sawtooth: core axial skewness at step 20 (tail behind) | ../sawtooth/lean_run.out | G20 | dg | -0.1619 | LIT | sawtooth v1
SW5 | sawtooth: known-bad, mirrored snapshot flips skewness (sum) | ../sawtooth/lean_run.out | KB_SUM20 | dg | 0.000000 | LIT | sawtooth v1
SW6 | wake: total circulation drop over 20 steps (axis loss) | ../wake/wake_run.out | W3_G_DROP | dg | -0.1578 | LIT | wake v0
SW7 | wake: fractional circulation share behind the centroid at step 20 | ../wake/wake_run.out | SHARE_FRAC_END | dg | 0.4737 | LIT | wake v0
SW8 | wake: inner band (s <= 0.25) share behind the centroid at step 20 | ../wake/radial.out | X2_INNER20 | dg | 0.4478 | LIT | wake v0
<!-- /ROWS -->

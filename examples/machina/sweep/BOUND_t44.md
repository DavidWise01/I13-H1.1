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
R2a | midpoint energy drift below 1e-9 | ../keep_spinning/mid_compare.out | MID_DRIFT | lt | 1e-17 | LIT | ring v0+22 059b09f
R2b | Heun, same 5 steps, rises on 5 of 5 | ../keep_spinning/mid_compare.out | HEUN_UPS | eq | 5 | LIT | ring v0+22 059b09f
R3 | pushed ring ends at 81.77% | ../keep_spinning/laws.out | Z_END_PCT | ap | 81.77 | LIT | ring v0+21 68c0ec3
<!-- /ROWS -->

## What the page can't see
- **L1** was never saved as numbers until v0+28; it now has 6 rows.
- **Several DEAD calls** stay in the per-issue READMEs, not on this page: the 5% cost promise on 70 cells, the self-setting wait, the ski-rental wait. This page binds what stands, not what fell.
- **What the checker confirms:** the page agrees with the saved outputs.
- **What it does not confirm:** it re-runs nothing, so it cannot catch a fault inside a saved run. Those were checked when each run was made, by its own control and its Python cross-check.

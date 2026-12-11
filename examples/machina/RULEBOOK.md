# The machine's rulebook (2026-12-07)

**What the machine is:** runners on a ring of N cells, counting mod N. Each runner moves by its speed every tick. Any two runners on the same cell swap speeds.

**How to read this page:** each law gives the issue that earned it, the control that made noise, and its stamp. Laws are added at the bottom (append-only).

## L0, the master law: the swap is a pass-through
Swapping speeds on contact is the same as the runners passing straight through each other.
- Follow the *speeds* instead of the runners, and every speed simply travels: p_v(t) = p_v(0) + v·t (mod N).
- A swap happens with both runners on one cell, so a speed never jumps.
- **Status: derived on 2026-12-07, tested in v0+11.**
- Every law below follows from L0 plus counting mod N.

## L1: a torus needs coprime sides
One pointer counting mod N walks an a × b × c torus cell by cell only if a, b and c share no factors (Chinese remainder theorem).
- **Earned in:** v0 (3 × 5), v0+1 (3 × 5 × 7).
- **Controls that made noise:**
  - 4 × 4: only the diagonal reached, 4 of 16 cells;
  - 3 × 3 × 5: 15 of 45;
  - 3 × 5 × 6: 30 of 90.
- **LIT.**

## L2: the beat is the size
With names ignored, the whole dance repeats every N ticks, because every speed returns after N ticks (v·N ≡ 0).
- **Earned on these sizes:** 105 (v0+2, v0+3), 165 (v0+4), 195 and 231 (v0+5), 30 (v0+6, v0+7), 60 (v0+10).
- **LIT.**

## L3: where two speeds meet (benches)
Speeds a and b (with d = b − a) meet when d·t ≡ p_a − p_b (mod N).
1. They can meet only if g = gcd(d, N) divides their starting gap.
   - **Control that made noise:** v0+6, gap 1 on 30 cells, never met.
2. The meeting ticks repeat every N/g.
3. **The number of distinct benches is g / gcd(g, a)** (refined 2026-12-07, before the v0+11 run).
   - The old line, "benches = gcd(d, N)", is the special case gcd(g, a) = 1, which held in every earlier test: slow speed 1 in v0+5 to v0+9, and 7 with 4 in v0+10.
   - L0 predicts the old line fails for speeds 2 and 4 on 60 cells: 1 bench, not 2.
- **Earned in:** v0+5 (odd rings, 1 bench at (N + 3)/2), v0+7 (2 benches on 30), v0+8 (4 on 60), v0+9 (6 on 60).
- **Status:** LIT for gcd(g, a) = 1. The refinement is tested in v0+11.

## L4: lanes
The holder of speed v keeps p mod v fixed if and only if v divides N.
- **Earned in:** v0+1 (speed 3 on 105: 35 cells, one slice), v0+3 to v0+8 (0 leaks), v0+10 (speed 4: 0 leaks).
- **Control that made noise:** v0+9, speed 7 on 60, changed lane on 14,160 of 14,160 ticks.
- **LIT.**

## L5: a gap's class is locked
The gap between speeds a and b changes only by multiples of g = gcd(d, N). So its class mod g never changes, through any number of swaps.
- On even rings with d = 2, that is parity.
- **Earned in:** v0+6 (gap 1 on 30: 0 meetings), v0+7 (gap 3: 0; gap 2: 34).
- **LIT.**

## Correction (2026-12-07)
v0+10's "the 7–1 pair used only 3 of its 6 allowed benches" is **DEAD**.
- By L0, speeds 7 and 1 coincide at all six cells: 7, 17, 27, 37, 47, 57.
- At 7, 27 and 47, speed 4 is there too, so it is a **triple meeting**.
- The logger runs the swaps pair by pair, so those triples were recorded as 7–4 twice and 4–1 once, and never as 7–1.
- It was a bookkeeping artifact, not a law.

## v0+11 test (2026-12-07): the rulebook against a case it had not seen
**Case:** four runners (speeds 1, 2, 3, 4 at cells 0, 10, 20, 30) on 60 cells. Predictions were computed from L0 before the run and committed first.

**Results:**
- **L0 LIT:** 0 mismatches in 480 speed positions.
- **L2 LIT:** beat 60.
- **L4 LIT:** 0 leaks.
- **Refined L3 LIT:** all 6 pairs' benches and meeting counts exact, including speeds 2 & 4 at 1 bench.

**Wrong lines made noise:**
- "benches = difference" (2 benches for 2 & 4, measured 1).
- "runners keep their own speed" (wrong on 87 of 120 ticks).

## v0+12 test: unequal trade (2026-12-07)
- **L0, refined:** a trade that only *permutes* speeds is a pass-through. A trade that *changes* the set of speeds re-bases L0 at that instant. Between such trades, L0 holds exactly: 0 re-based mismatches in 960 checks. **LIT.**
- **L6 (new): the settling law.** With "fast gives 1 to slow", each unequal trade lowers Σv² by 2(gap − 1) ≥ 2. Σv² is a whole number with a floor, so unequal trades are finite. The speeds settle at the most even set with the same total ({2, 2, 3, 3} for total 10), and after that L0–L5 apply to the new set. **LIT** on one case: 1 trade, Σv² 30 → 26.
- **L7 (new): conservation.** The total speed is conserved under any trade that moves speed from one runner to the other, so the centre moves at total ÷ runners per tick. **LIT:** 0 violations in 240 ticks, in both modes.
- **AMBER:** that settling always reaches the most even set. If two runners whose speeds differ by 2 or more never meet (L3 or L5 forbids it), the speeds can stall short of even. Not yet tested.

## v0+13 test: stalling the settling law (2026-12-07)
- **L6, refined:** unequal trades are finite (Σv² falls by 2(gap − 1) per trade and has a floor). The speeds reach the most even set **only if the meetings allow it**. If L3 and L5 forbid every unequal pair from ever meeting, Σv² freezes wherever it is. **LIT:** speeds {1, 1, 5, 5} with odd gaps on 30 cells froze at 52 for 240 ticks. The same speeds with even gaps fell to 36 in 5 trades.
- **DEAD:** "settling always reaches the most even set" (the v0+12 AMBER line).
- **AMBER (seen, not called):** after settling, equal speeds that share a cell clump and travel as one forever.

## v0+14 test: a leak in the wall (2026-12-07)
- **L8 (new): the parity wall binds only odd speeds.** On an even ring, two runners whose speeds differ by an even amount keep their position parity offset, so they can be walled apart. A unit trade flips a speed's parity, and an even-speed runner stops changing colour each tick, so it can carry speed across the wall.
  - **LIT:** 8 of 8 cross-side trades involved an even speed.
  - **LIT:** with a fifth runner that can trade on its own side, both the main and the mirror run reached the full floor (Σv² = 45).
- **DEAD:** "speed can drain or fill one side but never cross the wall" (H1, the pasted call for this issue).
- **Consequence for L6:** a wall freezes settling only when no trade on either side can ever happen, as in v0+13. A single runner able to trade breaks the freeze.

## v0+15 test: a leak-proof wall (2026-12-07)
- **L8 confirmed from the other side:** if every trade moves an even amount, every speed keeps its parity. The parity wall is then permanent.
  - **LIT:** 0 even-speed ticks, 0 cross-side contacts and 0 trades in 2 × 240 ticks, against 4 crossings for the 1-unit rule on the same start.
- **L9 (new): threshold freeze.** A trade that needs a gap of at least THR can also freeze settling on one side. A runner whose speed is within THR of every speed it can meet never trades. **LIT:** the speed-3 runner touched same-side runners 32 times and traded 0 times.
- **Corollary:** under the 2-unit rule, Σv² can only fall when a 1 meets a 5, and the wall forbids that. So the start Σv² = 61 is the end. With the 1-unit rule it fell to 45. **The trade's step size decides whether a wall is a wall.**

## v0+16 test: the table (2026-12-08)
- **L10 (new): every tradeable pair has its own wall.** A pair whose speeds differ by d (with d at or above the threshold) can meet only if gcd(d, N) divides their gap (L3). The gap's class modulo that gcd is fixed (L5) for as long as both speeds stay the same. Parity (g = 2) is just one case. Here, even speeds met a **mod-3 wall** (d = 3, N = 30).
  - **LIT:** it explains all 6 call misses in the 90-race table.
- **Freeze law (L6 + L9 + L10), AMBER as a general statement:** settling stops exactly when every pair able to trade (gap ≥ threshold) is walled by L10.
  - **LIT** on every stalled race in this table: 30 of 30 at step 3, 24 of 30 at step 2, and 10 of 30 at step 1. Two step-1 races also stopped after a single trade.
- **Lesson for the rulebook's user:** when calling a race, check L3 for **every** pair that could trade, not only the pairs the parity story names.
- **Language note:** in our house language `/` is float division, so integer division must be written as (T − T mod n) / n.

## v0+17 test: the wall-finder and a prime ring (2026-12-08)
- **Finder theorem:** a race makes at least one trade **iff** some tradeable pair is unwalled at the start (by L3 / L10). **LIT:** 30 of 30 on the 30-cell table, including the 4 races my v0+16 call missed.
- **Freeze theorem:** a race stops above its floor **iff**, after its last trade, every tradeable pair is walled. **LIT:** all 19 stalls on 30 cells are frozen; 0 races were live at tick 60.
- **Prime-ring theorem:** on a prime number of cells every gcd is 1, so there are no walls, and every give-1 race settles exactly at its floor. **LIT:** 30 of 30 on 31 cells, all settled by tick 48.
  - Settle bound ≤ 31 × (Σ₀ − floor)/2: true, but loose by more than 5×.
- **What remains AMBER:** the finder is checked only on 5 runners and on rings 30 and 31.

## v0+18 test: the clock (2026-12-08)
- **L11 (new): the clock needs no ticks.** On a prime ring, each tradeable pair's next meeting is t ≡ gap · Δv⁻¹ (mod N), by L0 and L3. Jumping from the earliest event to the next, and applying the ordered trades at each, reproduces the tick simulation exactly.
  - **LIT:** 30 of 30 retrodicted on 31 cells.
  - **LIT:** 30 of 30 **predicted before the run** on 37 cells, on both the settle tick and the trade count.
- **Why 23 on 31:** a speed-5 runner gains 4 cells per tick on a speed-1 runner, and 4⁻¹ ≡ 8 (mod 31). A gap-1 pair therefore first meets at 8 × (−1) ≡ 23. On 37 cells, 4⁻¹ ≡ 28, so the same pairs meet at 9.
- **Cost note:** the clock spends about 10 events per race where the tick sim spends up to 48 ticks. Its brute-force inverse costs more than it saves at this size; a table of inverses would fix that.

## v0+19 test: the clock with walls (2026-12-08)
- **L12 (new): one clock for every ring.** For each tradeable pair, solve Δv · t ≡ gap (mod N) with the extended Euclidean algorithm.
  - If g = gcd(Δv, N) does not divide the gap, the pair never meets. That is the wall (L10).
  - Otherwise the pair meets first at t ≡ (gap/g)(Δv/g)⁻¹ (mod N/g), and every N/g ticks after.
  - Jumping from event to event reproduces the tick simulation exactly, and reports **frozen** when no pair can meet. **LIT:** 30 / 30 on 30 cells (walls) and 30 / 30 on 37 cells (prime).
- **L11 is the prime case of L12** (g = 1 always).
- **The wall-finder (v0+17) is L12's "never" branch**, evaluated once at the start.

## v0+20 test: twelve runners (2026-12-08)
- **L12 holds at 12 runners.** The clock and the tick sim produce the identical trade log (hash-equal), on 60 cells and on 61 cells. **LIT.**
- **The clock's cost law (AMBER, two points only):** the clock wins only when events are sparse.
  - Cost ratio ≈ (solve cost per pair) / (compare cost per pair × ticks per event). At 12 runners the solve costs about 4–5 ticks' worth of compares.
  - 60 cells, ~2 ticks per event: the clock costs **2.3×** the tick run. 61 cells, ~9 ticks per event: **0.76×**.
- **A cheaper clock would be a hybrid:** tick while the race is crowded, switch to the clock in the sparse tail.

## v0+21 test: the hybrid clock (2026-12-08)
- **L13 (new): tick while it's busy, jump when it's quiet.**
  - **Rule:** tick while the last trade was ≤ W ticks ago (W = 5); otherwise make one L12 jump, which also detects a freeze ("never").
  - **LIT, same trade log:** the trade log matches pure ticking and the pure clock exactly, on 60 cells (frozen race) and on 61 cells (settled race).
  - **LIT, cheaper on both:** it beat the cheaper pure method on both (270K vs 342K; 318K vs 372K).
- **Why it wins:** real races are **bursty**. Trades cluster, with long empty stretches between clusters. The hybrid ticks through the clusters and jumps the stretches. An average spacing hides this, and my cost bet built on the average was **DEAD**.
- **AMBER:** W = 5 is untuned, and only 2 races have been measured.

## v0+22 test: tuning the wait (2026-12-08)
- **L13's trade log does not depend on W.** **LIT:** 14 of 14 runs, W from −1 to 8, give the same hash, and W = −1 is the pure clock to within 0.1%.
- **No single best W.** 60 cells: best W = 0. 61 cells: best W = 5. The cost curve is not a clean U.
- **DEAD:** "the cheapest W lies in 2…5 on both rings" (pasted).
- **DEAD:** "the cheapest W is the fixed ski-rental ratio" (mine).
- **Why:** the price of a jump falls as speeds converge (fewer tradeable pairs), so a fixed jump-to-tick ratio is the wrong model.
- **AMBER, next to test:** an adaptive wait, W = (tradeable pairs × solve cost) / tick cost, recomputed at each quiet stretch.

## v0+23 test: the wait that sets itself (2026-12-08)
- **DEAD:** "set the wait from the price of a jump" (W ∝ pairs left to solve).
  - It lost on all three rings: +48% on 60, +18% on 61, and 6 of 7 fixed waits beat it on 67.
  - With P frozen it did better than when recomputed.
- **What sets the best wait (AMBER, three rings):** the **gap structure** of the trades, meaning bursts separated by long silences. After a quiet tick or two the next gap is usually long, so early jumping pays even when a jump costs about 9 ticks.
- **Next:** a cost model built from the gap list. Cost(W) = Σ over gaps of ticks-or-jump. Check that it reproduces the 21 measured costs before using it to choose W.

## v0+24 test: a cost model from the gaps (2026-12-08)
- **The hybrid's path is fully predictable from the trade ticks:** gap > W + 1 means a jump. **LIT:** jump counts exact on 21 of 21 runs.
- **The cost model works on prime rings:** **LIT** on 13 of 14 runs within 5% on 61 and 67, picking the true best W on both.
- **It fails on the ring with walls, 60 cells (0 of 7):** a jump there costs less, because a walled pair skips the inverse. **AMBER:** measured at P = 55, the gap explains about half the error.
- **Fix for next time:** price a jump by its counts of walled and unwalled pairs, not by P alone.
- **The average gap is not enough.** **LIT:** replacing the gaps with their mean missed the best W on all 3 rings. The order and spread of the gaps carries the answer.

## v0+25 test: pricing the walls (2026-12-08)
- **L14 (new): the hybrid's cost is predictable from its trace.**
  - Cost = c₀ + ticks · c_tick + Σ jumps (a + b_open · open + b_wall · walled + c_tick).
  - Every constant is measured on the ring it prices.
  - **LIT:** 60 cells, 7 of 7 within 1.1%, true best W picked.
  - **LIT:** prime rings, 13 of 14 within 5% (v0+24).
- **Walled pairs cost 0.58 of an open pair**, because they skip the inverse. On composite rings, open pairs are also cheaper than on primes, since the inverse is taken mod N/g.
- **Retracted** (from v0+24 AMBER): "walled pairs at the start explain half the 60-cell error". The start has none.

## v0+26 test: an unseen ring (70 cells) (2026-12-08)
- **L14 on new data:** the model's predictions were committed before the runs.
  - **LIT:** it ranked the 3 runs right; its pick, W = 3, was the cheapest.
  - **DEAD:** the costs missed 5% on all 3 (+5.8%, −5.1%, +5.9%).
- **Both misses are calibration bias, located after the fact:**
  - Ticks timed on a trade-dense start window: +6.7%. Two runs agree on the true price within 0.2%.
  - Jumps priced from synthetic states: real jumps cost 7.1% more.
- **Rule for calibration:** time units on a **representative sample of the real run**, not on the first ticks or on built states.
- **Clock thread closed.** L12 (exact clock), L13 (hybrid) and L14 (cost model) stand. L14's precision is set by its calibration.

## v0+27: bound (2026-12-08)
- Every law above, plus the ring's three results, is bound in `BOUND.md` as 41 rows re-checked against saved outputs by `BOUND_check.i13`. **41 / 41.**
- **L1** was the one law with no saved numbers (AMBER) until v0+28, which added 6 rows. The page now has **47 rows, no amber**, and a tamper sweep caught all 47 single-row alterations.

## v0+29: ring pair rule, AMBER (2026-12-08)
- **P1 (AMBER):** two identical coaxial rings in the 2.4-radius pipe, unevenly spaced, **drift toward even spacing**.
  - Centroid gap growth, 11–49σ, at two spacings.
  - **It grows with time, so it is not a release transient.**
- **Caveats, attached:**
  - the size is small: 0.0006 of gap in 20 steps at u = 0.5;
  - only one pipe width;
  - the mechanism is unknown: on-axis induction is even, so it can't split the rings, and radial induction predicts the opposite sense; wake or wall is suspected;
  - the centroid's nearest-centre split boundary is an untested confound.
- **Instrument rule:** gaps and drifts are measured on the **centroid tape**. The sub-cell peak tape carries a cell-crossing sawtooth (v0+28) as big as small signals.

## v0+30: P1 back on the bench (2026-12-08)
- **P1 (drift toward even spacing):**
  - **sign AMBER**: it holds under a one-cell boundary shift;
  - **size and growth UNRESOLVED**: the shift moves the second-half drift by 9–13σ, so v0+28's "not a transient" depended on where the field was cut.
- **P2 (AMBER):** in the pair, the back ring ends **smaller** than the front (leapfrog-sense radial coupling) **and weaker** (Γ_back/Γ_front 0.991 at u = 0.5, 0.958 at u = 1.2).
  - Size alone predicts the back ring faster.
  - Size + circulation predicts it slower, by about half the observed split.
- **Instrument rule:** any quantity that splits one field into "ring A" and "ring B" must be re-read with the boundary moved. Wake vorticity between the rings is assigned by the cut.

## v0+31: two-ring thread closed, direction only (2026-12-08)
- **P1, final:** unevenly spaced coaxial rings in the 2.4-radius pipe **drift toward even spacing**.
  - **Direction AMBER→kept:** it holds under three cuts.
  - **Size, growth and mechanism UNRESOLVED on the M = 7 grid.**
- **P2 retracted at u = 1.2:** the "weaker back ring" was wake bookkeeping; the core says the back ring is stronger. At u = 0.5 it stays AMBER (−0.9%).
- **Instrument rules:**
  - (a) wake vorticity between rings decides any full-field split, so re-read with the boundary moved;
  - (b) a half-peak core is boundary-proof but blinks: on a core ~2.4 cells wide its centroid noise is 50–200× the full centroid's. **A threshold trades a bias for noise; check both.**
- **To reopen:** a finer grid (M = 14, about 8× cost per run), not a wider pipe.

## v0+32: binding and pricing rules (2026-12-08)
- **Bound:** the two-ring thread (T1–T33) plus R3d. The page holds **81 rows, 81/81**; a one-digit tamper on each of 80 rows is caught on its own row in 79. R3 (`ap`) is the stated exception, covered by R3d.
- **Rule, tolerance:** a bound row's tolerance must be **smaller than one step of its last written digit**. Otherwise a one-digit tamper passes; use `dg`.
- **Rule, price first:** before any multi-track program, run one track alone and read its step count. Size the batch under the 8M cap. *(Two capped programs cost 16M in v0+30.)*
- **Rule, literals:** generated programs carry plain decimals only. The house language has no exponent syntax.

## v0+33: the evidence sealed (2026-12-08)
- **SEAL.md:** 36 cited output files sealed by C = Σ(i+1)·b_i mod 1,000,000,007, computed in the house language.
  - It catches any one changed byte and any swap of two different bytes.
  - The known-bads refused 36/36, 36/36 and the swap; a plain-sum control missed the swap.
- **Rule, guard:** `bound_guard.py` (check + seal + lint + one-digit sweep) runs before any commit that touches the pages. **No new `ap` rows; R3 is the one frozen exception, twinned by R3d.**
- **Rule, a guard needs its own known-bad:** the first guard passed a planted loose row. Plant one every time the guard changes.
- **Scope:** a checksum is error detection, not forgery-proofing. The real seal is the commit hash, kept outside the repository.

## v0+35: where is a ring? (2026-12-08)
- **Shadow (LIT):** on the M = 7 grid the lone ring itself slows **~3%** between half-runs (soft centroid p = 2: 0.974 ± 0.008; p = 4: 0.966 ± 0.007). The whole-ring centroid's 19% is **~85% wake drag** on the bookkeeping point.
- **Instrument rule:** locate rings with w = s²·max(ω,0)^p at **p = 2 and p = 4 together**; they must agree.
  - p = 1 counts wake (bias).
  - p ≥ 8 collapses onto the brightest cell and inherits its cell-hop bias (p = 8 first-half speed 0.589 vs brightest-cell 0.587).
- **Consequence for the closed two-ring thread:** its drifts were measured with the p = 1 centroid (wake-biased) or the half-peak core (blinking). A p = 2/4 re-read would be the first wake-free, low-noise measurement of P1. **Not done; noted.**

## v0+36: P1's direction upgraded, its size declared ruler-dependent (2026-12-08)
- **P1 direction LIT:** unevenly spaced coaxial rings in the pipe drift toward even spacing.
  - It grows in 11 of 12 ruler–half cells (p = 1, 2, 4 × two spacings × two halves); the 12th is unsigned (−1.2σ).
  - It is boundary-proof at p = 4 (≤ 0.35σ).
- **P1 size: no ruler-free value on M = 7.** The p2/p4 window, which holds for one ring's speed, is refused 3 of 4 times for the pair's gap.
  - Ring position depends on weighting through core skew: lone-ring heart points lead the whole-ring centroid by 0.017 / 0.053 / 0.087 at p = 2 / 4 / 8.
  - The whole-cloud centroid **under**-reads the drift 2–6× (the wake masks it).
- **Graveyard:** "p = 8 copies the brightest cell" (whole-run 0.542 vs 0.587).
- **Rule:** every reported gap or position states its ruler (p). Speeds may use p = 2/4 only when the built-in window check passes.

## v0+37: ring work closed and bound (2026-12-08)
- **P1:**
  - direction **LIT** and bound (rows H7511–H1224, 11 signed of 12);
  - size ruler-dependent (HW1: window refused 3 of 4);
  - two exact regressions bound (HR1, HR2);
  - one graveyard value bound (HG1).
- **The page:** 97 rows. **Evidence:** 42 sealed files. **Metadata:** 8 sealed files. **Lock:** the commit hash.
- **Guard economics:** forging new rows is cheap (~11k each). Re-checking a changed page's own seal costs ~24 steps per byte (~0.35M for BOUND.md now), and that dominates any commit that touches the page.
- **Words:** "ruler p" (READMEs), "weight power p" (ads).

## v0+38 (2026-12-08), from ball_speed v2
- **Probe the most expensive unit, not the first one.** v2 probed the plain-Hill count (φ = 1, 24k steps) and re-priced the issue at 0.35M; the swirling-ball counts evaluate a sine series in every cell and the run cost 1.19M. A probe prices only the unit it ran.
- **A grid error can be alignment-locked.** Before calling a discretization error "random" or "shrinks with H", move the object by half a cell and count again (ball_speed D1: −13.2% → −0.8%).

## v0+39 (2026-12-08), from ball_speed v3
- **A confirmed prediction doesn't confirm its explanation.** v3 confirmed v2's speed prediction to 1.5 points, while the row-by-row count killed v2's stated reason (the shift adds a row; it doesn't fix the rim). Before writing "because", count the thing the "because" names.
- **Bit-equality is the wrong test for "repeats to the digit" in floats.** KB1 matched to 9 significant digits and failed `==` on z − z0 rounding. Use `dg` at the stated digits.

## v0+40 (2026-12-08), from ball_speed v4
- **Before scanning a knob on a grid, list the values it can actually reach.** v4's rim radius can only change the impulse when a cell centre crosses it (at 25H², 26H², …), so "find the radius that matches" had no answer; working this out first saved a solve. Run the scan anyway: it caught the miscount in the written list (two steps said, three found).
- **When a grid quantity is quantised, weight by fraction rather than moving the boundary.** The cut-cell (volume-fraction) rim gave P within 2%, the speed within 0.7% of the wall-corrected continuum, and the cleanest outline in the thread.

## v0+41 (2026-12-08), from ball_speed v4–v5
- **Default for every ball built on this grid: cut-cell (part-filled) rim.** Interior cells keep their centre value; rim cells average η over 8 × 8 sub-points. Cost ~26k steps per rim cell with constants cached (19 rim cells for a = 0.6, H = 0.125). It removes the rim bias at the source: plain ball 0.845 → 0.9695 at wall 2, swirling ball 0.512 → 0.565 at wall 1.
- **Cache a formula's constants before evaluating it per sub-point.** Recomputing them doubled the per-cell cost (51.8k → 25.8k).
- **Count impulse the way the claim needs it.** Centre-weighted and sub-point-weighted counts of the same field differed by 4 points (+1.98% vs −2.21%), enough to flip a call's sign.

## v0+42 (2026-12-08), from ball_speed v5–v6
- **Price a sampled build as (sub-points) × (measured steps per sub-point).** Swirling ball ≈ 400 steps per sub-point; plain ball ≈ 110 with the constant-η fast path. v5 would have priced at 2M, not 0.5M.
- **Skip work the formula doesn't need:** a constant field needs no square root per sub-point (27k → 7k per cell).
- **Sub-grid sampling has the same lattice effect as the grid.** Refining 4 → 8 → 12 swung the impulse error +0.18%, −0.40%, +0.07%. Quote a sampled count's error as a band from at least two sub-grid sizes, never one.
- **The axis strip s < H/2 belongs to no cell:** add ~1.6% to a plain ball's circulation before comparing with exact (0.02% for impulse).
- **Speed budgets are bound as one row per factor** (BS20–BS24), so "closed" can be re-checked.

## v0+43 (2026-12-08), from sawtooth v0–v1
- **The peak ruler is retired from speed and gap work.** It wobbles 5–8× more than every centroid ruler (0.149 H vs 0.019–0.029 H) and makes the cell-crossing drops in any gap built from two of them. Keep it only as a deliberately bad ruler for known-bads.
- **Any meter that cuts the field at a point is cell-locked unless the cut row is split by fraction.** sawtooth v1's wake share (split at the centroid, whole rows) jumped every time the centroid crossed a row.
- **A meter chosen after two others died on the same data is AMBER before it runs.** Write that down in the call.
- **Planted known-bads take their per-snapshot factors as parameters.** Recomputing a sine series per cell cost 236k per snapshot instead of 58k.
- **Mirror known-bads mirror about a row or half-row line,** so rows map onto rows and the flip is exact (10⁻¹⁶), not interpolated.

## v0+44 (2026-12-08), from wake v0
- **A share split at the centroid measures mean against median, not the size of a tail.** A tail behind pulls the mean back, so less than half the mass lies behind it. Both the brief and I read "share behind the centroid" as "amount in the tail" and called the wrong sign (W2, X2, X3). To measure the tail itself, split at a point that doesn't move with the tail: the median, or the built shape's centre carried at the measured speed.
- **Check a brief's totals against the record before calling them.** "Circulation falls like impulse (0.4%)" contradicted circulation v1 (15.7% axis loss); the run gave 15.78%.
- **Fractional cut rows are the default for every split meter** (wake share, front/back halves, per-ring splits). Whole-row splits sawtooth (5.5× here).

## v0+45 (2026-12-09), from wake v1 and the guard upgrade
- **BOUND.md is now the frozen archive; each thread binds on its own page `BOUND_t_<thread>.md`.** The guard's cost was the meta-seal re-hashing BOUND.md (23 kB, ~0.55M) at every binding, not the forgeries (8 one-row forgeries cost ~16k). A thread page re-hashes only itself. Guard v3 (`bound_guard3.py`, the hook now calls it) checks every BOUND.md and BOUND_t_*.md page, forges each new row on a one-row page (agree rows keep the full page), and refuses a row id that appears on two pages. Other `BOUND_*.md` names stay planted known-bads, outside the sweep. Known-bads run: duplicate id refused, forged value refused, true value passes.
- **The median of w is the default cut point** for front/back, wake and per-ring splits (wake v1 used it).
- **Budgets on moving regions use a fixed control volume per interval, plus a separate border-shift term.** In wake v1 the shift (+5.46) was the whole of the tail's growth; without it, "carried" would have been read with the wrong sign.
- **Price every pass that runs per snapshot, not just the costly-looking one.** wake v1 probed the rate pass and never priced the two-set circulation pass: 7.46M against 3.4M.

## v0+46 (2026-12-09), from ball_line v0
- **Check the links, not only the rows.** Every row passed; the arithmetic between rows found BS24 built from rounded factors (0.5636 vs full-precision 0.56306) and one circular comparison.
- **Before calling two numbers' agreement a check, write out whether one was built from the other.** The grid factor BS18 = BS20/BS17, so "budget × grid factor ≈ BS20" can only reproduce the first budget. A known-bad that tampers a source and leaves a "check" unchanged is how this shows.
- **Derived rows are computed from full-precision sources, never from rounded factors written into a program.**

## v0+47 (2026-12-09), from link_audit v0
- **`chain_tool.py` is the standard closing tool.** Every thread that closes writes a JSON spec (rows to re-read, sources, typed constants, links with tolerances) and runs it with one tamper known-bad. Regression: it reproduces ball_line's chain value for value.
- **`DERIVED.md` is the provenance page.** Every derived row lists its inputs and a hazard tag (CIRCULAR, ROUNDED, HANDCOPY, DEFINITIONAL, CONSTRUCTION). Add the row there when you bind it.
- **A hand copy that matches is a hazard, not a fault.** It won't follow a re-run. Read values from their files, as chain_tool does.
- **Quote the independent check, not the circular one:** the grid-corrected budget is 0.5107 against the moving ball's 0.515, never "0.511 vs 0.512".

## v0+48 (2026-12-09), from link_audit v1
- **Guard v4 is live** (the hook calls `bound_guard4.py`):
  - **HANDCOPY:** a new or changed row whose evidence program types a 10+-digit decimal on a scalar line is refused unless DERIVED.md lists the row or the program. π, e, ln 2, √2 are exempt; generated programs are exempt.
  - **SPEC:** every `BOUND_t_<thread>.md` needs `specs/<thread>.json`, and when either changes, chain_tool must report every row and link holding.
  - It deletes the check files it writes for thread pages.
  - Known-bads run: an unlisted hand copy is refused; the same copy listed passes; a page without a spec is refused.
- **Closing a thread = binding + a spec.** Write `specs/<thread>.json` with the thread page; the guard won't accept the page without it.
- **The hand-copy scan can't see short rounded factors** (0.84, 0.98 look like constants). Those are still caught only by link checks, so a spec's links should recompute every derived row from full-precision sources.
- **Record of the first full scan:** 111 typed values in 20 programs. 102 exact, 7 exact up to sign, **2 truncated** (17th digit; 11 digits). All listed in DERIVED.md.

## v0+49 (2026-12-09), from casimir v0
- **Arakawa's Jacobian is not a momentum-conserving scheme at these walls.** It keeps Σ a·J(a,b) and Σ b·J(a,b), so energy, Σ s·G² and plain-ring Σ s·η² hold to rounding. Σ J itself (angular momentum Σ s·G, circulation Σ s·η) leaks through the ghost rows: about 1e-4 to 1e-3 of the gross flux, almost all at the axis for η. Plain J++ keeps the linear sums and breaks the quadratic ones. Don't claim "conserves" without naming the weight.
- **A weight of 1 is not a field that vanishes outside.** Any conservation argument that sums by parts must check that every factor is zero on the ghost rows.
- **Check the record before pricing a call.** The energy half of the last brief was already in ring_wide's README. Grep the thread READMEs for the quantity first.
- **An orchestrator that throws away the runner's stdout produces results nobody can bind.** Every orchestrator keeps the `.out` file next to its `.i13` file. Python `float` values in a JSON file are not evidence.

## v0+50 (2026-12-09), from casimir v1
- **A closure residual is a measurement, not slack.** The circulation thread's 0.35% "time-step" residual was an inviscid boundary leak, 98% of it. Before calling a residual error, compute every term the scheme can produce, ghost rows included.
- **Check the record across every thread, not just the one being written.** casimir v0's K1 had already been measured in keep_spinning v0+20, two days earlier. The grep is over `examples/*/README.md`.
- **A ν-doubling control is definitional when the other term contains no ν.** It catches wiring slips only. Prefer a control that drops the term (KB2), which shows the budget can tell the terms apart.
- **Price the Arakawa pass at about 0.64M per 224-cell snapshot,** and ψ at 0.51M (M = 7, NZ = 32).

## v0+51 (2026-12-09), from casimir v2
- **Folding the ghost-row J back into the grid keeps the linear sums by construction and breaks every square.** The cost is exactly Σ (boundary-row field × ghost-row J), and it sits at the axis. On these states it was worse than plain J++ for plain-ring enstrophy. Don't patch the Jacobian; book the leak as a named budget term.
- **Run the cross-thread grep before writing the claim, not in the same command as the commit.**
- **Closing is one command now:** `close_thread.py SPEC OUT TAMPER_FILE KEY EARNED EVIDENCE...` runs the chain, the tamper known-bad, the seals and reseal_meta, in that order, then stops. The commit stays a separate step.

## v0+52 (2026-12-09), from casimir v3
- **The order of a boundary leak is a count of powers of h.** Each field's vanishing order at the ghost row, plus one for the z-difference, minus two for the J denominator, minus one for the sum along the row, plus two for the cell area. Count each field separately: angular momentum at the axis is h⁴ (ψ and G both ~s²); circulation is h² (η finite).
- **A ghost-row J of two fields proportional along the row is zero.** The tilting term J(G, G/s²) never leaks.
- **Test fields can carry symmetries the scheme doesn't.** Check a family for s ↔ 1−s symmetry before reading totals across rows.
- **A series written with a repeated recursive call is exponential.** I-13 refused it at compile time this turn; write the tail call once.

## v0+53 (2026-12-09), from psi_mms v0: the hard stop failed (21.5M against 12.5M)
- **Project the next launch before it starts.** Take next cost = last measured cost × the scaling of the unit (M·NH·NZ for a ψ solve, ×8 per halving). Do not launch if spent + projected + guard > the stop. A tally checked after a program finishes is a report, not a stop.
- **Price what the program does, not the routine it calls.** Field evaluation and error loops with series trig per node can cost as much as the solve. Price them from a measured small grid.
- **Treat the 8M-per-program cap as a wall.** Any program projected above 7M is split or slimmed before launch.
- **Tabulate separable fields.** f(s) once per row and Z(z) once per column, not trig at every node.

## v0+54 (2026-12-09), from psi_mms v1
- **Admission control works when it's code.** `launch()` projected 31×64 at 3.64M and 5.51M; measured 3.22M and 4.61M (0.89×, 0.84×). Project from measured parts: per-node work ×(M·NZ ratio), DFT loops ×(M·NH·NZ ratio).
- **A "generated" header exempts the program but not its template.** A number typed into a generator's template string is a hand copy. Before binding, read every literal in a generated program's template, or extend handcopy.py to scan generator .py files for decimals of 10+ digits.
- **The ψ solve is second order (2.00 on 15→31).** Trust its ψ to O(h²) for fields regular at the axis; expect order ~0.7 where a field breaks the axis condition.

## v0+55 (2026-12-09), from visc_mms v0
- **The axis circulation term is second order for physical fields** (η even at the axis), first order if η has an axis slope. The wall term is first order (face at 1 − h/2): expect ~6% error at 31×64 if a field reaches the wall.
- **A summed conservative stencil telescopes to its face terms.** Test the code against that identity (exact to rounding) before trusting a budget built on the faces.
- **Price the first grid as a probe, not as a guess.** e2w costs ~670 steps per node; my guess was 150. The 1.5× re-pricing rule turned a sure overrun into a recorded deviation.

## v0+56 (2026-12-09), from visc_mms v1
- **Run `prior.py` before writing a recommendation, not only before a call.** Three of the last five briefs repeated work already on disk (casimir K1, casimir v0's energy half, visc_mms v1). The grep belongs at the moment the idea is written down.
- **Local truncation is not global error.** Re-evaluating one face on the computed field measures that face's consistency. How much a result would move on a finer grid needs a finer grid.

## v0+57 (2026-12-09), from helicity v0
- **Hd = Σ s·G·η is kept exactly by Arakawa's J** (4e-17), by antisymmetry plus polarization of Σ x·J(x,b) = 0. J++ breaks it (5e-3). The grid keeps three quadratics: energy, Σ s·G², Hd.
- **An overlap decays with its least-concentrated factor.** Helicity tracked swirl-squared (−46% against −45%), not circulation (−16%).
- **Price literal arrays.** Building an I-13 array literal costs ~48 steps per value; 21 snapshots of 448 values is 0.45M before any arithmetic.

## v0+58 (2026-12-09), from helicity v1
- **The discrete E² is self-adjoint under the weight 1/s** (zero ghosts): Σ (a/s)·E²ₕb = Σ (b/s)·E²ₕa. Consequences: helicity's two viscous channels are equal, so dHd/dt = 2ν·Σ s·η·e2(G). Check an operator's symmetry before asking which channel dominates.
- **Name the time stepper's share only when the residual exceeds the quadrature uncertainty.** Here both budgets closed to < 0.07% with Q ≈ 1%, so the share is bounded, not measured.

## v0+59 (2026-12-09), from helicity v2
- **Estimate quadrature error by Richardson on the samples you have** (|S_h − S_2h|/15 for Simpson). On the helicity budget it fell from ~1% (5 points) to ~1e-6 (21 points), and the clock's share appeared: −0.105% of each loss, the grid over-damping.
- **Sign arguments from isolated linear cases can fail on the coupled system.** Pure decay and pure rotation both said Heun under-damps; the coupled run over-damps. Test the scaling (×4 per dt halving) before trusting a mechanism.
- **"Every digit" claims across differently ordered sums fail in the last digit.** State them as "to summation-order rounding".

## v0+60 (2026-12-09), from helicity v3
- **Read the prior record for signs, not just topics.** casimir v0's tilting −613 reversed the brief's guess before the run, and the reversal held: tilting removes spin-squared (3.3% of the loss), friction removes 96.7%.
- **A z-symmetric start silences every J of z-symmetric fields** (T = 1e-14 at t = 0). Never call "at every snapshot" across a symmetric start.
- **Write budget links with the sign convention of the residual.** A residual over |Δ| with Δ < 0 flips the sign in the identity. The link checker caught mine before the guard did.

## v0+61 (2026-12-09), from helicity v4 (thread closed)
- **When several quadratics fade by the same fraction, test their alignment ratio before inventing a shared clock.** Here ρ = Hd/√(C2·Z) held within 1.2% (0.867 → 0.856), and that alone explains the matching ~45% losses.
- **Sharp initial edges make a first-step transient.** ρ rose 0.04% at step 1 and declined after. Carve the first step out of monotonicity calls, as with symmetric starts.
- **Price a series program by literals and by every per-snapshot pass.** The cross sums and a 60-iteration square root ran the program to 1.74× its projection.

## v0+62 (2026-12-09), from ns_review v0+1
- **The ceiling holds, the floor leaks.** On the grid, max G = s·u_φ fell at every one of 20 steps (0.2774 → 0.1892), as the maximum principle requires. But min G went from 0 to −0.0025 (0.9% of the max): counter-rotating swirl that the continuum forbids. It peaked at snapshot 5 and was smoothed back to −0.0010. The central Jacobian undershoots at the vortex's sharp edge; the smooth top stays clean. Check both sides of a maximum principle, because a non-monotone stencil breaks it where the field has a kink, not where it peaks.
- **A planted known-bad must land where the detector looks.** The first spike went on a node with G = 1.7e-5, so the max never saw it and the known-bad stayed silent (DEAD). Put a spike for a max detector on the argmax, found by the program itself.
- **A maximum principle binds the conserved-along-paths quantity, not its speed.** G is capped; u_φ = G/s is not (spin-up). Here both fell, u_φ less (×0.731 against ×0.682).

## v0+63 (2026-12-09), from ns_review v0+2
- **Central differences make wakes, not bow waves.** The second-order central stencil carries wavenumber k at c·sin(kh)/(kh) < c, so grid-scale ripples from a sharp edge fall behind a moving feature. Predict an artifact's position from the scheme's dispersion relation before guessing "just outside the edge". Here all 38 negative-G nodes trail the ball; none lead.
- **"Within n cells of the edge" fails once an artifact has time to travel.** Pick the snapshot for a locality call by how far the slowest waves can move, or test locality at the first step it appears.
- **A brief's price can omit the literals.** 15k became 359k once the two 448-value snapshots and the neighbour scans were counted. Re-price every brief against RULEBOOK v0+57 before running it.
- *Correction to v0+63, bullet 1 (same day):* "all 38 trail; none lead" was read off a periodic map and is withdrawn. By stencil reach (≤ 2 cells per Heun step), (6, 22) can only have come from the ball's front edge. What stands: the deepest negative trails (dj = −5). **Before assigning a side in a periodic box, bound how far each signal can have travelled.**

## v0+64 (2026-12-09), from ns_review v0+3
- **When a field starts exactly zero outside a region, its domain of dependence is exact and testable.** A local stencil of width 1, applied s times, can make G nonzero at most s cells away, because 0·x = 0 holds exactly in floating point. Check that nothing exceeds the bound and that something reaches it. Here both held to the cell at all 5 steps, which certifies there is no hidden global coupling in the update.
- **Measure origins from where the information was, not where the object is now.** The 2D Chebyshev reach from the snapshot-0 support split last turn's "37 rear" into 34 rear-only and 3 reachable from both. A count stated under one distance doesn't carry over to another.
- **The undershoot is born at the outflow edge.** 10 of the 11 first negatives are rear-only and none are front-only, because the scheme ripples where a sharp profile is carried out of its support into zero. The mechanism is AMBER until the mirrored run flips it.

## v0+65 (2026-12-09), from ns_review v0+4
- **Name the frame before naming inflow or outflow.** In the lab frame a moving body's surface has u·n = U·n_z: outflow at the front, inflow at the back. In the body's frame it is a streamline, with u·n = 0. The grid computes in the lab frame, so its artifacts follow lab-frame inflow. My "outflow at the rear" mixed the two frames and died 0 for 11. The counter-call, written from the stencil, went 11 for 11.
- **A central difference at an inflow edge reads the downstream value.** Where flow enters a sharp-edged positive region, −u·∂G from a centred difference is negative at the first outside node (7 of 7 here, beating viscosity every time). An upwind difference would read the upstream 0. This is the whole local mechanism of the swirl undershoot.
- **Price every scan the program runs, including the known-bad copy.** I priced the edge scan once and ran it twice, so the analysis cost 1.86×.

## v0+66 (2026-12-09), from ns_review v0+5 (thread closed)
- **Upwinding removes the floor leak, and a margin proves it.** A 5-point upwind step is a weighted average with non-negative weights when the centre weight 1 − Σc − ν·DT·(ca + cc + 2/h²) ≥ 0 (here +0.325). That makes "0 negatives" a theorem for this step, and the run confirmed exactly 0.
- **Count calls across stencils of different reach fail on reach, not strength.** Downwind pushes twice as hard as central (5× deeper here) but makes fewer negatives, 6 against 7, because Arakawa's 9-point J touches diagonal nodes a 5-point stencil can't. Compare depth when reaches differ.
- **Admission control checks projections, not results.** `launch.py` refuses a projection over the stop but let a run measured at 2.54× over its stop finish and record. Re-price per-node costs by measurement: Arakawa J plus e2 at a node is about 3.4k steps.
- **No backslashes or pipes in a bound row's description.** A `|` inside the text splits the row and the chain tool can't find it.

## v0+67 (2026-12-10), from leak_scale (thread closed)
- **The launcher now checks the bill.** `Ledger.check` runs after every launch: red at over 1.5× the projection or spend past the stop; red refuses the next launch; `reprice(note)` is the only way out, and it leaves a record. It caught this thread's own first program (1.51×) within the hour it was written.
- **"Second order" assumes smoothness.** At a kink (G linear to the edge, zero beyond) the h² bound doesn't apply. Predict the birth amplitude directly: about DT·u·G_edge/(2h).
- **One ratio from two grids is not an order when the extreme can change hosts.** Here the minimum moved from a 4-adjacent node (viscosity cancelling 69%) to a diagonal-only node (viscosity 0), and ×3.02 came from that switch. Check that the extreme's stencil class is the same on both grids before reading log₂ of a ratio as an order.
- **Pre-registered bands for one quantity must agree with each other.** B3's fixed-DT band mapped to 3.2 at fixed Courant while B2 stopped at 2.8. Derive every band from one model.

## v0+68 (2026-12-10), from ns_review v0+6
- **A page check that restates its input is definitional.** Ampère summing the B it assumed, or a round-trip inversion, can only fail on a typo. Stamp such badges LIT for arithmetic and AMBER as evidence; count them separately.
- **Read the physics a check leaves out, not just the check.** Millikan's page passes its own check and still misses the slip correction, which is 8.5% at 1 µm in air. Passing your own test is not the same as being complete.
- **An alternating series for e^(−x) at large x is a trap.** 40 terms at x = 16.2 gave 1.107 where 1.0855 was right. Use 1/e^(+x), and keep a control that reproduces e.

## v0+69 (2026-12-10), from ns_review v0+7
- **Scale a rounding tolerance with ε.** A centred second difference carries rounding of about ε·|f|/h². A tolerance written as "1e-9 × (problem scale)" without ε loosens the alarm by the scale itself, which here would have been about 4.5×10⁶.
- **Before editing a sealed page, find out what the seal covers.** Both worlds seal `sha256(name|slug|blurb)`, so body fixes leave the seals and the Merkle root alone. Check that before every edit to someone else's corpus.
- **Fixes to the owner's published pages go up as pull requests.** Push a branch, open the PR, leave the merge to the owner.

## v0+70 (2026-12-10), from ns_review v0+8
- **Measure a reported gap before patching it.** "14 pages missing" turned out to be 608 unlisted registry spheres, 446 unregistered pages and a stale count field. A patch sized to the report would have hidden the real gap.
- **When the fix depends on a membership rule only the owner can set, ship the instrument, not the guess.** The checker reports every gap and reruns after any change; what to include is the owner's call.

## v0+71 (2026-12-10), from ns_review v0+9
- **Before regenerating someone's page, make the generator reproduce the current page byte for byte from the old inputs.** Here 31 register entries gave the old index exactly. Only then is the rebuild a change of data, not of format.
- **Never hard-code a total that the change itself moves.** The first generator shifted "4,181" literally, so a second run would have left the totals stale. Shift the current value, and test that a rerun is idempotent.

## v0+72 (2026-12-10), from ns_review v0+10
- **Register from the artifact's own proof, not from a summary of it.** Each new entry was built only from its seal, and only after the seal reproduced. A seal that fails is left out, not repaired.
- **Match a file's exact formatting before rewriting it.** The register round-tripped byte for byte at indent 2 without ASCII escaping, so the diff shows only what was added.
- **Disclose a check run before its pre-registration.** It becomes a control, not a prediction, and is stamped that way.

## v0+73 (2026-12-10), from ns_review v0+11
- **Before regenerating a page, check the generator still produces it.** Here `build.py` had drifted from the live front door by 5 links; a rebuild would have deleted them. Edit the live file and report the drift instead.
- **A number copied from another page should be read from that page, and the build should stop if it can't be.** A missing source must fail loudly, never fall back to an old literal.

## v0+74 (2026-12-10), from ns_review v0+12
- **Measure drift only with the generator's real inputs.** Without its images and chain file the build looked 1,018 lines off; with them it was 2 differences. A comparison run without the inputs measures the missing inputs, not the drift.
- **Price a fetch from metadata first.** Tree sizes said 42 files and 2.7 MB before anything was downloaded. An unpriced `ls-tree -l` on a partial clone started downloading the whole repo and had to be stopped.
- **Insert rows at the last block, never with a global replace.** (v0+11's ×10 duplicate rows.)

## v0+75 (2026-12-10), from ns_review v0+13
- **Check which host actually serves a page before linking it as "live".** For three turns this thread linked 0root.ai as the ud0 front door. ud0 is published at davidwise01.github.io/ud0/ and has no CNAME. 0root.ai serves a different page.
- **A checker needs a known-bad for each way it can fail.** Here there are two: a changed page and an orphan page. Each was tested on its own.

## v0+76 (2026-12-10), from ns_review v0+14
- **Before calling a mismatch, check whether the two sides store the key the same way.** THE INDEX keeps lowercase search strings (0 of 5,241 contain an uppercase letter); the build keeps 2 slugs capitalised. The exact match said 2 missing; the case-folded match said 0. Case folding was decided after seeing the 2, so it is disclosed as a reading, backed by the uppercase count.
- **A near-match between two counts is not a relation until the members are compared.** THE FOLD (2,048) is one short of World I (2,049), but only 131 slugs are shared. They are different sets, not a fold of one another.

## v0+77 (2026-12-10), from ns_review v0+15
- **Test the property you care about, not a pattern standing in for it.** A "clean name" regex called two entries broken. The property that matters is whether the link opens a page, and both do.
- **A name that looks like a path may be the owner's choice.** `../the-4096` is in the owner's own `fold.json`. Read the source before proposing a fix to it.

## v0+78 (2026-12-10), from ns_review v0+16
- **A comparison rule must fit both sides' conventions.** World I's link text is its repo slug (`the-adsr`), so "titles match ignoring case and spacing" could almost never hold against `THE ADSR`. The registered measure gave 14.5%; read with hyphens as spaces it gave 90.3%. The rule I registered measured a formatting difference, not whether the spheres are the same. The post-hoc reading is disclosed as such.
- **Don't let control rows sit inside a key you count.** The 8 stewards' search texts start with the word "the", so they show up as one name listed 7 times. They are separated before any sphere count.

## v0+79 (2026-12-10), from upwind_order v0
- **Price I-13 from a measured unit cost, never from an op count in your head.** Four reds in one thread: 40 steps per cell guessed against about 600 measured; trig at about 400 steps each; a trim that saved 4% when I projected 40%. The gate caught every one before the spend ran away.
- **Calculate the grid's trig by rotation.** One cos/sin pair plus angle addition replaces N range-reduced series, about 8× cheaper, and it reproduced the original run to 6e-16.
- **An order from the two coarsest grids is not an order.** The truncation error was asymptotic by N = 32 (ratios 3.98 and 1.95), but the evolved error on 16→32 was not (4.74 and 1.62). Measure the operator first; it costs about 1/100 of an evolved run.

## v0+80 (2026-12-10), from upwind_order v0+5
- **A run that dies before printing a step count isn't worth 7M.** `launch.py` charges its cap when no count is printed. Twice this turn it booked a phantom 7M: once for a compile error (0 steps run), once for a runtime error at the very end (real steps unknown, booked at the 175k projection). Both corrections are appended entries, not edits. Fix in the launcher: a compile error should charge 0, and a runtime error should be flagged "unmeasured", not charged the cap.
- **I-13 has no top-level `if` with declarations and no arrays of arrays.** Choose the program shape in the generator, and return a scalar from its own function.

## v0+81 (2026-12-10), from upwind_order v0+6
- **launch.py v0+2: a run is charged what it cost, or flagged as unknown.**
  - Compile errors (any code but E05xx) cost 0.
  - Runtime errors (E05xx) cost their projection and turn the ledger amber, so every summary says how many estimates it holds; `reprice()` clears it.
  - Run records now keep the runner's error text. Before this, `.out` files held stdout only, and the diagnostics were lost.
- **Recreating a failure class from a small program counts as evidence.** Saying so counts too: the original failing programs had been overwritten by their successful reruns.

## v0+82 (2026-12-10), from upwind_order v0+7
- **Check a guessed number against its own reasoning before writing it down.** v0+6's "margin about +0.16 via a factor-2 bound" was arithmetically −0.23 under that bound. The right bound (1.5ν for MUSCL-minmod in incremental form) gives +0.048, and I-13 measured 0.0479.

## v0+83 (2026-12-10), from upwind_order v0+8
- **Price from the run you are repeating, not from a figure in another thread.** "1.35M per Heun step" came from a different setup. The leak's own run records 3.0M per step at its grid. The scope was cut before launch, not after a red.
- **A floor watcher needs a case where it must fire.** The central control's stage A had to report v0+7's 7 negatives, and it did. A watcher that only ever reports 0 has not been tested.

## v0+84 (2026-12-10), from upwind_order v0+9
- **Count it two ways before naming a peak.** Central's leak, counted in nodes, kept growing to the last stored step (53 at step 20). Its depth peaked at step 5 (−0.00248) and then healed by more than half. "The leak peaks early" is true of the depth and false of the count.
- **Literal arrays cost about 20 steps per value to build.** Price a scan of stored snapshots by values copied, not by the loop.
- **When a Python error kills a run between programs, reuse the finished I-13 outputs.** Don't rerun them. The ψ for stage 2A was read back from its own `.out` file.

## v0+85 (2026-12-10), from upwind_order v0+10
- **Check what an earlier run actually printed before naming it as a control.** pair_anal.out kept only the lone ring's first and last values, so R4 compared snapshot 0, not snapshot 3. That's disclosed with the result.
- **A difference is meaningful only next to the motion.** The minmod-vs-central centre gap (3.2e-4) means something because it sits beside the ring's own travel (0.063): a separation of 200×.

## v0+86 (2026-12-10), upwind_order closed
- **A summary page is a claim set: bind it.** Every number on the hand-off page cites its row, and a checker compares each at printed precision. The checker's first run caught my own phrasing: "53 by step 20" bound the citation to 20.
- **Sum a thread's spend from its ledgers, never from memory.** My draft said about 15.9M; the ledgers say 16,907,004.

## v0+87 (2026-12-10), from wide_limiter v0
- **Changing a library many scripts import: prove the default is untouched, by text and by result.** Hash the generated program text before and after for the common argument sets, then rerun one stored result bit for bit. A new mode goes behind an argument that defaults off and rejects unknown values.
- **Price a stage with its ψ solve.** "About 1.0M per stage" left out the 0.51M fwd + inv. The correction was registered before running; measured total 3,169,039.

## v0+88 (2026-12-10), from runner_steps v0
- **A recursive program's clean count includes its return path.** "Crash count between the 49- and 51-iteration runs" ignored the ~50 returns a finished recursion unwinds and a crash never reaches. The right check is the trace: the printed count equals the failing instruction's step number (1023 = 1023).
- **Build a change to a shared binary in a separate worktree and target folder.** The installed runner every thread uses stayed untouched; the change waits for the owner's merge.

## v0+89 (2026-12-10), from wide_limiter v0+1
- **Halving H and DT together keeps Courant, not diffusion.** The viscous number NU·DT/H² doubles (0.119 → 0.239). My "same regime" guess for the fine-grid margin ignored that, and the margin went to −0.20.
- **A failed sufficient condition is not a failure.** The fine grid's minmod stage still had 0 negatives. What failed is the guarantee, and the step that restores it is computed: DT ≤ 0.01665.

## v0+90 (2026-12-10), from wide_limiter v0+2
- **A smoke run of the shared object is not optional after editing it.** My trailing `#` comment, inserted mid-line in `Sim.__init__`, silently commented out `s.vm=0; s.nsl=nsl; s.peak=0`. That broke every `Sim`, central included. The text-hash check could not see it, because it only checks `lib()`. The 3 × 8 smoke run did. It was fixed before commit.
- **Linear in the step means one point predicts the rest.** The margin is 1 − c·DT, so margin(0.0166) follows from margin(0.02) exactly (link L8). The pre-registered "+0.0005" was a ratio of steps mistaken for a margin, corrected before running.

## v0+91 (2026-12-10), from ns_close v0
- **"Sum the ledgers" needs a definition of ledger and a definition of spend.** Glob by name and you miss a test ledger (upwind_order's closing total missed g2.json's 178,002). Glob by shape and you count replays, which re-bill runs charged elsewhere (1,051,905 in leak_scale's gate tests). A closing total now reports four figures: the ledger total, minus replays, giving charged, of which estimates, giving measured.
- **My pre-registered C2 was computed under one definition and checked under another.** That is why it died (miss 1,229,911, explained to the step by link N7). Before predicting a total, run the definition over the inputs, not over memory of them.
- **A closing page is checked against bound rows, and the rows are re-derived from source on every check** (STALE_ROWS). So a page cannot drift away from the threads it summarises without the checker saying so.

## v0+92 (2026-12-10), from ns_close v0+1
- **A ledger says what it is.** `Ledger(..., test=True)` writes `"test": true`. Totals split real from test by that flag, not by reading words inside entries. The real charged total (37,028,596) now depends on no note. One old figure still does: uo2's 175,000 crash estimate, made before the runner printed steps on error.
- **Excluding a test ledger whole also drops the real steps it measured** (1,029 here). So the grand measured total adds the test side back, and it matches the note-reading total exactly (link N9).
- **"Byte-identical before and after" must exclude the ledger the check itself writes to.** F2 called 25 of 25 and got 24, because this thread's own ledger gained two runs while the check ran. That difference is append-only (old runs kept as a prefix), but the call as written is DEAD.

## v0+93 (2026-12-10), from ns_close v0+2
- **A rule only bites where its trigger fires.** The pre-commit hook ran the guard only when BOUND or SEAL files were staged, so a ledger-only commit would have skipped any ledger rule. The hook now runs `ledger_guard.py` whenever an `examples/**/*.json` is staged. It is cheap, needs no VM, and does not start the full guard.
- **Refuse the marker that proves "not real", not the one that means "uncertain".** `replayed` never ran anything, so it must sit in a flagged test ledger. `unmeasured` is a real crash billed at its estimate, so it is allowed in real ledgers and reported as an estimate. My first draft refused both, and that would have blocked an honest real crash (G4 is the known-good that guards against it).
- **Prefer a rule that needs no exemption list.** The corrected rule passes uo2 as written, so there is no named exemption to keep up to date.
- **AMBER, disclosed:** `bound_guard4.py`'s own step 8 has passed on clean trees. Its refuse path has not been exercised; the hook's has (NC69).

## v0+94 (2026-12-10), from ns_close v0+3
- **Test a rule in every place it lives.** The ledger rule runs in two places, the hook and `bound_guard4.py` step 8, and each copy's refusal was tried separately: G5 for the hook, H1 for the guard. A rule copied into two checks is two rules until both have refused something.
- **Price from the matching run, not the nearest one.** I priced a direct guard run from binding-commit runs (about 1.8M), but those forge every new row. With no new rows a run costs 51,146, 35× less. Over-pricing is safe but wastes the stop's headroom; name which run the price was copied from.

## v0+95 (2026-12-10), from fine_step v0
- **Halving the grid sharpens the gradients the start state carries, so energy calls can't be carried over from the coarse grid.** I called the fine step's energy loss at under 0.5% by scaling the coarse step's −0.41%. The fine grid resolves steeper gradients, and viscous dissipation goes as ν|∇|², so the loss was −1.15%. 95% of it is the solver's own viscous dissipation (DIS at both ends, trapezoid); the scheme's own share is −0.058%. Before calling an energy change, compute the viscous loss from DIS first. It costs about 0.4M steps.
- **Heun is two Euler steps and an average, so positivity needs both stage margins.** Stage 2's margin, from the fresh ψ at X1, was +0.0053, larger than stage 1's +0.0029. The guarantee holds for the whole step.
- **A sign convention can mislead one derived line.** DIS prints as a positive loss rate. diag2's REST line subtracted it from a negative change and printed −2.25%. diag3 corrects it in I-13 (−0.058%), and the wrong line is kept in diag2.out, not bound.

## v0+96 (2026-12-10), from fine_step v0+1
- **Check that a call's bands can all hold at once.** I called the central residual at 0 to +0.01% *and* its viscous share at 90 to 100%. A positive residual makes the share exceed 100%, so the two calls could not both pass. The residual came in at +0.000234% and the share at 100.02%. Before freezing a pre-registration, derive each band from the others where they're linked.
- **A smaller time step can only lose first-stage negatives.** G1 = G0 + dt·R, so a node with G0 = 0 and R < 0 is negative at any dt, and every other node needs dt > G0/|R|. So the 12 at DT 0.02 bounds the count at 0.0166 from above. It came in at exactly 12: every one is a G0 = 0 node.
- **Heun on an energy-conserving operator gains energy, slightly** (|1 + z + z²/2|² = 1 + |z|⁴/4). Central came in at +0.000234% per step, so the limiter's own energy cost is −0.0579% per step.

## v0+97 (2026-12-10), from fine_step v0+2
- **A closing table is checked against its page by `machina/closing_check.py`** (generic, for any thread): every DEAD row needs a `- ID: reason` line of 20+ characters, and a `**Stamps:**` line must match the page's counts. The known-bad (one reason removed) must fail and name the row.
- **Binding the check changes what it checks.** The closing rows added 5 to the page, so the stamps line had to state the post-binding count, and both checks were re-run after binding. Likewise, summing a ledger through that ledger adds the sum's own steps (8 here). State the figure before and after.

## v0+98 (2026-12-10), from close_audit v0
- **Look at the data before predicting its format.** I called "the older tables fail on counts" without opening them. Two of the four use a `###` heading, so the check never found them. A 10-second grep (`grep -n 'Closing table'`) would have caught that.
- **A reason can be keyed by call label or by row id, so a check should know both.** The older threads write "C3 … DEAD"; the row is NR4. A row's description names its call label, so map through the description before calling a reason missing. Finding a reason by id alone gave 9 of 21; by label 19; by both 21.

## v0+99 (2026-12-10), from close_audit v0+1
- **Never put a `#` comment mid-line, in any file.** This is the second time: the comment swallowed the statement after it (`sec = …`), and the check crashed on its first run. Comments go on their own line. Run the edited file once before anything depends on it.
- **To standardise old records, append a restatement in the new form, with reasons quoted from the record's own lines.** Then prove two things: the quotes are verbatim (each source line existed before the turn), and the diff deleted nothing.

## v0+100 (2026-12-10), from close_audit v0+2
- **A trigger should match the structure the check reads, not a word that also appears in prose.** "Contains `## Closing table`" would have refused close_audit, an open thread whose pre-registration quotes the heading. A line that *starts* with the heading matched exactly the 7 closed threads.
- **After editing the inspection itself, reseal before testing it.** `bound_guard4.py` seals its own file (SEAL_META M16), so the first planted run failed twice, and only one failure was the one under test. Run `reseal_meta.py`, then test, so the known-bad fails for one reason only.
- **A direct inspection run costs more when the inspection file changed** (237,273 steps against 51,146): it re-checks its own seal. Price from a run with the same files changed.

## v0+101 (2026-12-10), from close_audit v0+3
- **A pre-commit check reads the index, not the working tree.** The commit records the staged bytes. With a bad copy staged and a good working tree, the working-tree mode passed it (E2) and the index mode refused the real commit (E3). `closing_gate.py --staged` uses `git show :path` for the README and the bound page.
- **When quoting a reason, quote the result, not the forecast.** Pre-registered calls often contain the word DEAD ("every DEAD id …"), so an extractor that takes the first line naming the label and DEAD can quote the call instead of its verdict. Restrict extraction to result-table lines, and read every quoted line once before committing.

## v0+102 (2026-12-10), from fine_run v0
- **Seal big evidence in batches.** `close_thread.py` checksums every new evidence file in one I-13 program, and the VM caps a program at 8M steps. Twelve files of about 54 KB of printed stage values went over the cap. Four batches of at most about 220 KB each passed. A crash there writes nothing, so it's safe to retry in smaller batches.
- **The floor margin grows as the flow decays.** Over five fine steps at DT 0.0166 the minimum stage margin rose by about +0.0035 per stage, from +0.0029 to +0.0196. So step 1 is the tightest, and a run that is safe at step 1 has more headroom afterwards, at least while the swirl is decaying.

## v0+103 (2026-12-10), from fine_run v0+1
- **`close_thread.py` seals through `seal_batch.py`.** Evidence is grouped to at most 200 KB per I-13 checksum program. The bound is measured: about 20 steps per byte literal plus the checksum work, against the 8M cap. The batched path reproduced 18 recorded seals exactly; the one-program path still fails.
- **A thread can close with 0 DEAD.** When every call holds, the closing block says so in a sentence instead of listing reasons, and the check passes on the stamps line alone.

## v0+104 (2026-12-10), from driven v0
- **"The first step is the tightest" holds only while the flow decays.** Growing the meridional vorticity at rate 0.45 turned fine_run's rising margin (+0.003 per dt) into a falling one (−0.003 per dt). The gauge crossed zero at stage 3B, as forecast from fine_run's own numbers. In a driven run, the gauge has to be read every stage.
- **A negative margin is a warning, not a failure.** Three stages ran with a negative margin and produced 0 negatives. The bound is sufficient, not necessary.
- **Read prior.py's output before writing it into the record.** I wrote "0 hits" in the pre-registration before the command had printed. The real output had 14 hits. The correction was appended before any run.

## v0+105 (2026-12-10), from driven v0+1
- **Count time in steps, not stages.** Stage B of step n and stage A of step n+1 use the same moment's state. My first run-on forecast treated each half-step as a full dt and doubled the slope. The corrected forecast held within 0.002 at all 8 stages.
- **The positivity margin can be very conservative.** Ten half-steps ran with it negative, down to −0.0106, and produced 0 negatives. The margin is a worst case over every node, including nodes with no swirl, where minmod keeps G exactly 0. A margin restricted to nodes that can actually undershoot is the sharper gauge, untested here.
- **A stop-on-event run needs a lower bound stated for when the event never comes.** Here: lead > 10 half-steps, with W2 DEAD.

## v0+106 (2026-12-10), from driven v0+2
- **An appealing explanation is still a hypothesis until it's measured.** "The gauge watches empty squares" was wrong: the active-set margin equals the full margin at all 14 stages, so the worst node always sits where swirl can move. Measure the explanation before writing it into a summary as the reason.
- **Price per-node checks at every node.** The radius-2 activity test reads 9 values at all 960 nodes whether or not the node is active, about 0.95M per stage, not the 0.3M I priced from the margin pass alone.

## v0+107 (2026-12-10), from driven v0+3
- **The positivity margin's worst node is set by velocity and radius alone.** Here it is the row beside the axis, under the axial jet and the 1/s² viscous terms, not the edge of the swirl. There the update is effectively upwind (zero upwind slopes, axis ghost value 0) with about +0.26 of upwind margin. A slope-aware margin, using factor 1 where the upwind slopes are zero and 1.5 elsewhere, would be the sharper sufficient condition.
- **Don't call "exactly equal" between two programs that group the same arithmetic differently.** Reassociation changes the last bits (1e-19 to 1e-16 here). Call exact equality only for the identical expression; otherwise call a tolerance.

## v0+108 (2026-12-10), from driven v0+4
- **A table cell can contain an escaped bar (`\|`).** Splitting a markdown row on `|` without protecting `\|` cuts formulas like `\|u_s\|` into pieces. The closing extractor must protect escaped bars before splitting. driven's K3a reasons were caught and regenerated before the commit, by reading the printed reason lines.

## v0+109 (2026-12-10), from slope_k v0
- **The minmod update along an axis is G_i − c·k·Δ, with k = 1 ± (φ − ψ)/2 ∈ [½, 3/2].** φ is the node's own limited slope, ψ the upwind neighbour's. A zero upwind slope does not make the update upwind. The node's own slope can still put k at 1.5. Checked to 7.8e-18 against the solver's `madv`.
- **Positivity can hold with a negative self-coefficient** when the swirl is flat along the flow: G_new = G − c·k·(G − G_up) stays positive if G_up ≈ G. A coefficient bound cannot see that; only the update's value can.
- **Third mid-line comment bug.** An edit that appends a comment to a line must check that nothing follows on that line. This one cost no VM steps; the next might not.
- **Bind tiny numbers in a scaled form.** A row valued at about 1e-18 can't detect a one-digit forgery under an absolute tolerance, and the inspection refuses it. Scale it into an ordinary range (×1e18), or bind the yes/no fact it supports (under 1e-12 → 1).

## v0+110 (2026-12-10), from slope_k v0+1
- **The door now refuses code swallowed by an inline comment** (comment_lint.py, in the pre-commit hook for staged `.py` files). It flags a `#` comment that follows code on its line and holds `; name =` (or `+=`-style, `.`, `(`, `[`). Over 202 files: 0 flags; the three real bugs, rebuilt: 3 of 3 refused at the door.
- **Scope a lint by the mechanism of the bug, not by its surface pattern.** The first run also looked at whole-line comments and flagged 2 prose lines. A comment can only swallow code that is on its own line, so only inline comments count.
- **Count the set before calling a number about it.** I called 12 closed threads (11 earlier); there were 10 earlier. Every thread passed, but the call was DEAD. A count belongs in the pre-registration only after it's been listed.
- **Known blind spot:** swallowed statements that start with a keyword (`; return x`, `; if …`) are not matched.

## v0+111 (2026-12-10), from value_margin v0
- **A value margin, E/G of each Euler stage computed before stepping, sees what a coefficient margin can't.** In the driven run it stays at 0.78–0.89 and rises, while the coefficient margin falls to −0.0106. Heun's step is non-negative whenever both of its Euler stages are (strong stability preservation), so this is a real positivity margin. It is exact, not a bound: it's the stage's own value, predicted.
- **The worst value sits where flow is slow and swirl steep along it,** not where swirl is empty and not where the coefficient is worst. Two calls about its location failed, one on paper and one in the run (V4).
- **A workspace can lose folders between turns.** Restore from the branch, rebuild the runner, and before trusting either, re-run stored programs for identical step counts and regenerate stored sources byte-for-byte.

## v0+112 (2026-12-10), from headroom v0
- **For a fixed state the minmod update is linear in the velocity scale.** Face values depend on u only through its sign, and slopes not at all, so E(λ) = (G + DT·ν·e2) + λ·DT·madv per node. The first zero of that line, minimized over nodes, is the exact speed headroom.
- **The driven run sits 4.3 to 8.2 times below its first real negative, and the headroom grows.** The coefficient margin's limit is about 1×. The 1% bracket either side of λ* flips 0 → 1 negative, at the predicted node.
- **Three questions, three different worst nodes:** the coefficient's (0,17/18), the value's (1–3,8–9), the headroom's (5,9). Say which margin a "worst node" belongs to.
- **Run the inspection by hand before the commit** when a thread adds many rows. A refused commit costs a full extra inspection.

## v0+113 (2026-12-10), from faster_step v0
- **Per-stage positivity is sufficient, not necessary, for the Heun step.** Run 7.2 times faster, the second Euler stage spilled (E/G = −0.114) but the averaged final value didn't. At 7.96× the average healed three stage-A negatives. Headroom from per-stage margins is a floor on the step's real headroom.
- **The frozen line predicts the first stage exactly and says nothing about the second.** A faster flow reshapes the state within one stage; measure the second stage from its own input.
- **Check new row IDs against every bound page before writing the page** (done here in the binding script; `FS` was taken, `FT` used).

## v0+114 (2026-12-10), from step_edge v0
- **The real Heun step stays positive past 1.5× the frozen per-stage headroom** (11.4× the run's speed from 8A), while stage A's negatives grow 0 → 30. The convex average with the clean old state absorbs them. Per-stage positivity is a conservative floor; the step's edge is a separate, larger number.
- **Fix a stopping rule before a search, and obey it.** The bracket rule stopped this search at 31.6M of 48M, when c = 1.5 came out clean.
- **Extrapolating one stage's margin to the whole step failed twice** (faster_step F4, step_edge E2). Measure the whole step.

## v0+115 (2026-12-10), from step_edge v0+1
- **Four positivity threads closed** (value_margin, headroom, faster_step, step_edge): 15 of 15 threads pass the gate. The listing came before the number this time, and the number held.
- **The positivity line, in one sentence:** the coefficient margin goes negative at the run's own speed; the value margin never drops below 0.776; the frozen per-stage headroom is 4.3–8.2×; and the real step from 8A stays clean past 11.4×. Each is a floor on the next.

## v0+116 (2026-12-10), from ns_map v0
- **The NS map:** of the owner's 11 inventory items plus 2 concept flags, 5 settled, 1 settled with a failure (the axisymmetric line), and 7 untouched. Every checkable numerical claim in the history has been tested. The untouched real topics are the 2D periodic solver and a true vortex ring with a hole.
- **A map's prose counts are claims too.** The checker counted the statuses and caught my hand count (6/6 written, 5/7 true).

## v0+117 (2026-12-10), from thin_ring v0
- **A thin Gaussian vortex ring (R 0.45, a 0.11) travels in +z at U/Γ = 0.371, 72% of open-space Kelvin–Saffman** (0.518). The logarithm is real: the 2D pair formula is off by a factor of 2.1. The slowdown has two candidate causes, the wall and a 1.8-cell core; separating them needs two more rings.
- **Read the owner's own definition before naming what his word means.** "Torroid" was defined in toroidal_flow ("a torroidal flow not a dougnat"); the map's C12 had it wrong.
- **No `|` in a bound-row description:** it splits the row's columns.
- **A stage that reads arrays as literals costs more than one that prints them:** about 4.1M for 1,920 inputs plus the rhs.

## v0+118 (2026-12-10), from thin_ring v0+1
- **Ring speed over Kelvin–Saffman falls as the core nears the wall:** 0.779, 0.717, 0.641 for outer edges at 0.68, 0.78 and 0.93 of the tube radius. A fatter core came out slower, against the resolution guess.
- **Change one variable per comparison.** Fattening the core also moved its edge to the wall and raised a/R. Four of five calls died on a confounded design. The clean wall test keeps the ring fixed and moves the wall (more radial rows).
- **A byte-for-byte regeneration is a 0-step known-bad** for a deterministic runner. Twice now it has replaced a priced re-run.

## v0+119 (2026-12-11), from thin_ring v0+2
- **Moving only the wall lifts the thin ring's speed over Kelvin–Saffman from 0.717 to 0.828 to 0.861** (walls at 1.0, 1.31, 1.56). Fitted, it heads for about 0.90 with no wall (AMBER). The wall is about two-thirds of the shortfall; the rest is likely the 1.8-cell core.
- **prior.py output is read before anything is written about it.** Broken again here ("0 hits" written; 9 and 4 true). The miss also cost v0+1 a design ball_speed had already informed. Search the field's words ("confinement", "blockage"), not only my own.
- **One variable per comparison** paid off at once: the clean test settled what the confounded one only suggested.

## v0+120 (2026-12-11), from thin_ring v0+3
- **thin_ring closed; 16 of 16 threads pass the gate.** The listing came first and the number held.
- **Counts in recommendations are claims too:** "31 LIT" was typed without counting (37 true). Every count in a reply now comes from a tool's output line.

## v0+121 (2026-12-11), from cross_check v0
- **The owner's 2D solver and the swirling solver share a fingerprint to round-off:** Heun's factor on a diffusion eigenmode, missed by 1.1e-16, 1.1e-15 and 1.65e-16; a 1% ν error shows at 3e-5 to 9e-5. The swirl's lowest radial eigenvalue (−14.61) sits near the continuum's −14.68.
- **A program that hits the 8M cap burns 8M, whatever the ledger books.** The ledger charges a failed run at its projection; record the real cost (about 8M a run) by hand. Price a full rhs over both equations at about 2.5M per pass on 960 nodes; two passes plus set-up don't fit in one program.
- **Bind values below about 1e-12 scaled** (×1e18, plus a flag), from the start. The chain's tamper test misses them.
- **chain_tool refuses a `|` in a description; map_check prints CITES.**

## v0+122 (2026-12-11), from cross_check v0+1
- **launch.py charges a cap hit the count the runner states** ("exceeded N steps"; kind 'cap-hit'), not the projection. Tested at 0 steps on the real stored failures; ok runs and other runtime errors unchanged. cross_check's ledger re-booked (+15M).
- **cross_check closed; 17 of 17 at the gate.** Every checkable numerical item in the owner's NS material is now tested (ns_map).
- **A known-bad can often run on stored evidence instead of a fresh failure.** Here that saved an 8M deliberate cap hit.

## v0+123 (2026-12-11), from ns_map v0+1
- **The Navier–Stokes topic is closed out:** map v0+1 has 7 settled, 1 settled with a failure and 5 untouched; every checkable numerical claim in the owner's NS material is tested. One close-out page, every figure traced (28 spans, 28 data values).
- **A figure on a page is a claim:** fill it from the bound row by script and check it with trace_check. The rule caught five typed labels in its author's own first draft.
- **map_check reads the last table** (like closing_check), so a map can be re-frozen append-only.

## v0+124 (2026-12-11), from thin_ring v0+4
- **The thin ring's last ~10% is not in ψ's size:** with the wall removed, the grid's ψ near the core is about 2% stronger than the continuum's (exact ring by filament-kernel quadrature), and 0.27% in the hole. The gap must lie in the core's velocity gradient, the thin-core formula at a/R = 0.24, or the unrelaxed start (AMBER).
- **A known-bad's threshold is a call too.** The AGM without weights missed by 2.75e-4: visible, 8 orders above the match, but under the 1e-3 I'd called. Size a known-bad threshold from first principles, not by round number.
- **A thread reopened after closing needs a refreshed closing table,** or the gate refuses it on counts.

## v0+125 (2026-12-11), from thin_ring v0+5
- **The grid under-resolves the thin ring's core velocity by about 6%** (u_z inside the core, against the exact quadrature, wall removed), and over-reads it in the hole by about 2%: a smeared core. That partly explains the ring's ~10% speed gap; the thin-core formula and the unrelaxed start remain (AMBER).
- **Cut a script's text at the line that defines what you need,** not at the first matching keyword (BASE came after `job=`).

## v0+126 (2026-12-11), from thin_ring v0+6
- **Extend the spec's `rows` list with every new row ID before closing.** Links that name a row missing from `rows` make the chain program fail to compile, and the chain tool printed nothing. `close_thread.py` then crashed on a missing `A_ALL` rather than saying why. Caught by the tool, not by a person.
- **The unsettled start does not move the thin ring's speed:** 0.0015 of Kelvin–Saffman over one full step, with Kelvin taken at a² = a₀² + 4νt.

## v0+127 (2026-12-11), from thin_ring v0+7
- **Price a kernel by running a few calls of it first, in the check program.** The chk program measured about 2,000 steps per call. That figure was 10 ψ calls (whose sums are cheap) mixed with 2 kernel calls; inside the double sum a kernel call cost 2,770 to 3,330 steps. Taking the price from the first real part, before the rest ran, kept the stop.
- **The thin-core formula is about 7% fast at a/R = 0.24** for a Gaussian ring with no grid (0.927 measured, 0.932 extrapolated). Treat Kelvin–Saffman as a thin-limit check, not a target, for any core over about a/R = 0.1.
- **The impulse centroid's speed has no viscous term:** L*(z s²) = 0. Any change of it in a viscous run is advection.

## v0+128 (2026-12-11), from thin_ring v0+8
- **When a calibration misses, look for a shared floor before blaming the thing calibrated.** The thin ring and v0's ring rose by the same amount per refinement (0.0043 and 0.0041). So the method's floor is common to both, and the ratio of the two cancels it: the formula is about 6% fast at a/R 0.24 (0.943), not 7.3%.
- **A combiner that re-reads old parts must reproduce the old result** (R25L). That is the cheapest known-bad for a handcopy.

## v0+129 (2026-12-11), from thin_ring v0+9
- **"No kernel calls" is not the same as cheap.** Building node arrays with a log and two series per node cost about 3,000 steps a node, 7.8× the price. Price the setup, not only the inner loop. The 1M stop refused the remaining programs, and finishing on a second ledger is booked openly as a 5.4× miss.
- **A floor that is common to every case is a skipped term.** Find the term and add it back: the thin ring went from 1.6% short to 0.13%. That beats cancelling the floor.
- **Kelvin–Saffman at a/R 0.24 for a Gaussian ring is 5.6% fast** (0.944, converged to 0.09%). Cite TN117 and TN115.
- **The guard refused the first commit.** The cut constant UL = e⁻⁹ is computed in Python by the generator and typed into every rk/rs program; it is now listed in DERIVED as a generator constant. The same literal sits unlisted in v0+7/v0+8's rk programs: the guard checks only new rows, so it missed them then. Caught by a control.

## v0+130 (2026-12-11), from thin_ring v0+10
- **Kelvin–Saffman's error for a Gaussian ring grows as (a/R)²** (p = 2.10 from a/R 0.12 and 0.24): fast by about 0.97·(a/R)². Use it to correct the formula, or to decide whether a ring is thin enough for the formula alone.
- **A script's catch-all `else:` runs on any new job name.** Name every job branch before adding one.
- **Correction to the line above:** the 0.97 coefficient was typed from one point. Computed, e/(a/R)² is 0.966 (0.24) and 0.902 (0.12), so use about 0.9·(a/R)² for 0.12 ≤ a/R ≤ 0.24, AMBER. The rule that counts come from tool output covers coefficients too.

## v0+131 (2026-12-11), from thin_ring v0+11
- **A fit with as many parameters as points earns LIT only out of sample.** v0+2's three-point wall fit predicted the fourth wall to 0.024%; the refit's no-wall limit stays AMBER because it is still an extrapolation.
- **Check a run's cost against the VM's hard cap before quoting.** Stage cost grows about 0.274M per radial row at NZ 64; M = 28 would reach about 7.7M of the 8M cap, so M = 26 ran instead.
- **The thin_ring answer:** 0.828 at the 20-row wall = formula 0.944 × grid 0.959 (AMBER) × wall 0.9145.

## v0+132 (2026-12-11), from brace v0 and v0+1
- **Test every gate on the honest case at its edge.** brace v0's bound refused the honest self on all 16 rounds because I'd set its step exactly on the bound (2e-17 over after rounding). A gate that is too tight looks like one that works until the honest run is checked.
- **Pass values between programs as the runner printed them.** brace v0+1's separate rooms reproduced v0's record to every digit because no number was re-typed.
- **Keep the truth where the checked party has no path.** The gate's private copy undid a trespasser's forgery every round. It holds only while the trespasser can't reach the copy.
- **reseal_meta.py v1:** the single seal program over SEAL_META's files passed the 8M-step cap (E0502) once SEAL.md grew. It now batches through seal_batch, as close_thread does. Before trusting it, the 38 files unchanged since HEAD reproduced HEAD's stored checksums exactly (0 mismatches). Caught by a control: the commit guard refused.

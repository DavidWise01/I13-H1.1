# bkm — a blow-up monitor: the running integral of peak vorticity

## v0 · 2026-12-11 · pre-registration (before any run; frozen, later material appended as v0+n)

**prior.py, count lines verbatim:**
- "Beale": `PRIOR: 0 hit(s) outside any own thread`;
- "vorticity max": `PRIOR: 0 hit(s) outside any own thread`.

**The criterion** (Beale, Kato and Majda, 1984), stated because the brief names it: a smooth 3-D Euler/Navier–Stokes solution on [0, T) can be continued past T unless ∫₀ᵀ ‖ω‖∞ dt = ∞. This thread builds the **monitor**. It cannot reach the prize question (C13).

**Step 1 of the brief, done before writing this: do the logs exist?** No thread logged ‖ω‖∞ per step. A search of every `.out` for per-step peak keys (EMAX_, WMAX…) found only single-stage diagnostics. But **driven saved its full state every step**: `driven/stepnA.json` (X at the start of step n) and `stepn.json` (X2 at its end), for n = 2..8. A text check shows each step's X2 equals the next step's X exactly, so they form **one trajectory of 8 states, DT = 0.0166 apart** (0.116 time units), on the 15 × 64 grid.

**Ambiguity flags, best guesses (CONTINUANCE):**
1. **Which flow.** driven is **forced**: driven.py adds AF·η with AF = 0.45, so the meridional vorticity grows on purpose. It is not a free decay. Best guess: run the monitor on it anyway, because it's the only saved trajectory, and label it "forced".
2. **The two-grid call can't be met from saved data.** There is one grid. **The brief's rerun price was wrong, and it was mine.** driven measured **15.9M steps per step** on this grid. A useful horizon (30 steps ≈ 0.5 time units) is about 477M on 15 × 64. A 30 × 128 grid has 4× the nodes and needs half the DT, so about 8× per unit time, roughly **3.8G**. That is 30–300× my "10–15M". Per the brief's own gate ("ask before spending"), the rerun is **not run**; the question is put to you in the reply.
3. **Peak vorticity from the stored variables.** η = ω_φ/s and G = s·u_φ. So ω_φ = s·η, ω_s = −(1/s)·∂G/∂z, ω_z = (1/s)·∂G/∂s (central differences, zero outside the tube in s, periodic in z). ‖ω‖∞ = √(max over nodes of ω_s² + ω_φ² + ω_z²): the square root taken once, of the maximum. These are floats by design, and all values are far below 2⁵³.

**The monitor** (one I-13 function, used for both the real series and the known-bad): the trapezoid running integral I_k = Σ (W_i + W_{i+1})/2 · Δt.

| call | pass if |
|---|---|
| B1 | ‖ω‖∞ computed at all 8 states |
| B2 | the peak stays within [0.9, 1.15] × its first value (forcing at 0.45 over 0.116 predicts about ×1.05), and I_7 ≤ 1.15 · W_0 · 0.116 (at most linear growth) |
| B3 | two grids agree within 5%: **not run** (gated; see flag 2) |
| KB | synthetic W = 1/(T − t) with T = 1, sampled on n uniform points t_k = k/n (k = 0..n−1), through the **same integrator**: the integral climbs by about ln 2 per doubling of n, so I(1024) − I(8) ≥ 4 (prediction ≈ ln 128 ≈ 4.85) |
| Lean | `Harmonic.lean`: the harmonic sum in integer-scaled form, 2·Σ_{k=1}^{2^m} (L/k) ≥ (2 + m)·L with L = lcm(1..2^m), by `decide` for m = 0..6. A finite check, not the general induction, said now. Known-bad: (3 + m) in place of (2 + m) at m = 6 must fail |

**Price:** the monitor is about 8 × 960 nodes × about 40 steps ≈ 0.35M including array passing; the known-bad is under 0.05M. Guard about 2.8M. **About 3.2M.** Ledger `bk_ledger.json`, stop 0.8M. Rows BK.

## v0+1 · 2026-12-11 · results (appended)

`bk_run.out` (one I-13 program, 1,894,046 steps):

| state | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 |
|---|---|---|---|---|---|---|---|---|
| ‖ω‖∞ | 7.6165 | 7.6045 | 7.5851 | 7.5782 | 7.6038 | 7.6249 | 7.6406 | 7.6517 |

| call | result | stamp |
|---|---|---|
| B1 peak at all 8 states | computed (table above) | LIT |
| B2 peak within ×[0.9, 1.15], integral ≤ 1.15·W₀·t | ratio **1.0046**; I₇ = **0.8843**, which is **0.9992**·W₀·t: flat, linear | LIT |
| B3 two grids within 5% | **not run**: gated on price (v0 flag 2) | open, your call |
| KB 1/(T − t) through the same integrator | 2.1554 at n = 8, 7.0087 at n = 1024, **rise 4.8533** against ln 128 = 4.8520 | LIT: it ran away as it must |
| Lean `Harmonic.lean` | m = 0..6 by `decide`, **no axioms**, 0 `sorry`; `exact_terms` (L/k exact for k ≤ 64), no axioms | LIT |
| Lean known-bad | **first try was miscalibrated:** (3 + m) at m = 6 is *true* (H(64) ≈ 4.74 ≥ 4.5), and Lean accepted it (`lean_harmonic_kb_miscalibrated.out`). Recalibrated to m = 2, where H(4) = 25/12 < 5/2: exit 1 | LIT after recalibration |

**What the numbers say:** over these 0.116 time units the forced flow's peak vorticity barely moves (it dips 0.5%, then rises 0.5%), and its integral is a straight line. Nothing here approaches the criterion. At this scale, on this grid, that's the expected answer, and it can't speak to C13.

**Two things the guard and the checks caught:**
1. **BK6 removed before commit.** The known-bad's n = 8 integral, 2.1553571428571425, has a 17th digit below double resolution (…424, …425 and …426 parse to the same double). The guard's one-digit forgery of it was invisible, and GUARD4 refused. The row and its link K2L were dropped; BK8 (the rise) carries the result. The first close's seals S712–S718 stay in SEAL.md and still check. The final close is S719–S725.
2. **The Lean known-bad** (above).

**Price:** bk ledger 1,894,046 (**5.41×** my 0.35M projection: every g()/at() call passes the 1,920-entry state; reprice recorded); guard 2.70M **twice** (the BK6 refusal, then the pass); close ×2; reseals. **About 7.3M**, against the pre-registered 3.2M. Flagged.

## v0+2 · 2026-12-11 · the monitor on two grids, from the analytic ring. Pre-registration (before any run)

**prior.py, count lines verbatim:**
- "two grids": `PRIOR: 4 hit(s) outside any own thread` (2 in this thread's own v0 block, 2 in leak_scale: its coarse-vs-fine nesting check, the same idea for a different quantity);
- "analytic ring": `PRIOR: 0 hit(s) outside any own thread`.

**The analytic start, read from the code:** `wide.INIT_RING(3)` (ring_wide/wide.py), used for the 15 × 64 start in leak_scale/fine.py. It is a compact spinning vortex ball of radius RA = 0.6 centred at z₀ = 1.0, with swirl parameter K = 3. With p = s′²·g(r): η = (K²p + C·s′²)/(s′·RA·s), G = RA·K·p, and both vanish for r ≥ 1.

**The two grids:** 7 × 32 (H = 0.125), the coarse grid keep_spinning used, and 15 × 64 (H = 0.0625). They nest: fine node (2i+1, 2j) sits at coarse node (i, j), and the z-period is 4.0 on both.

**Ambiguity flags, best guesses (CONTINUANCE):**
1. **"Agree within 5%"** = |W_fine − W_coarse| / W_fine ≤ 0.05, with W = ‖ω‖∞ computed the same way on each grid (bkm v0's formula, central differences, the solver's own `sv`/`g`/`at` for that grid).
2. **The known-bad** drops ω_z = (1/s)·∂G/∂s on the coarse grid and compares with the full fine value. **I can't predict from first principles that it moves by more than 5%**: the peak may be dominated by ω_φ. If it doesn't move, the known-bad makes no noise. It is then stamped DEAD, and the 5% test is declared blind to ω_z. Said now, not after.
3. **First principles on the expected gap:** central differences are second order, so the derivative error scales as H². Halving H cuts it about 4×. But the peak is a **maximum over sampled nodes**, and the fine grid samples more points, so it can only find an equal or higher peak of the sampled field. Predict the fine value ≥ the coarse value, within a few percent. **Not** a proof of convergence: two grids give one ratio, not an order.

| call | pass if |
|---|---|
| T1 | W_coarse and W_fine computed from INIT_RING(3) on each grid |
| T2 | relative gap ≤ 5% |
| T3 | W_fine ≥ W_coarse (the sampling argument) |
| KB | coarse grid without ω_z: its gap to W_fine > 5% (or DEAD, flag 2) |
| Lean | `Block.lean`: the **general** harmonic block lemma. For every j: Σ over the block k = 2^j+1 … 2^(j+1) of ⌊2^(j+1)/k⌋ ≥ 2^j, because each term is ≥ 1 (k ≤ 2^(j+1)). Hence the block's Σ 1/k ≥ 2^j / 2^(j+1) = ½. Proved by induction, not `decide`. Known-bad: claiming the sum is ≥ 2^j + 1 must fail at j = 0 |

**Price:** init and peak on 15 × 64 about 0.4M + 0.24M; on 7 × 32 about a quarter of that; the known-bad about 0.06M. **About 0.9M**, plus guard 2.7M, so **about 3.6M**. Ledger `bk2_ledger.json`, stop 1.4M. Rows BK9 onward.

## v0+3 · 2026-12-11 · results of v0+2 (appended)

| | H | ‖ω‖∞ from INIT_RING(3) |
|---|---|---|
| coarse 7 × 32 | 0.125 | **7.4922** |
| fine 15 × 64 | 0.0625 | **7.6671** |
| coarse without ω_z (known-bad) | 0.125 | 7.4127 |

| call | result | stamp |
|---|---|---|
| T1 both computed | yes | LIT |
| T2 gap ≤ 5% | **2.28%** | LIT |
| T3 fine ≥ coarse | 7.6671 ≥ 7.4922 | LIT |
| KB dropping ω_z moves the coarse value > 5% from fine | **3.32%: no noise** | **DEAD.** As pre-registered, the 5% test is **blind to ω_z** for this ring: dropping a whole vorticity component moves the peak less than the grid gap tolerance. A 5% grid test doesn't certify the monitor's ω_z term; only the formula and the code do |
| Lean `Block.lean` | **general** block lemma by induction: ∀ j, 2^j ≤ Σ_block ⌊2^(j+1)/k⌋ (propext, Quot.sound). Known-bad (≥ 2^j + 1) exit 1, and `kb0` refutes it at j = 0 with no axioms. `#eval` shows the bound is **tight**: block sums are exactly 1, 2, 4, 8, 16, 32 | LIT |

**A dead run, kept:** `bk2_coarse_wrongbox.out`. The library hard-codes H = 0.0625, so `wide.lib(7, 32, …)` built a **smaller box** (radius 0.44, which cuts through the ring's 0.6), not a coarser grid. Its "gap" of 17.8% compared different domains. It was caught by reading the printed H before trusting the number. grids.py now replaces H for the coarse grid (as keep_spinning does) and asserts both printed H values before comparing.

**What this says about the monitor:** its value converges under refinement, with a 2.3% gap at one halving (one ratio, not an order). At t = 0 the fine grid gives 7.667. The driven trajectory, which started later on the same grid, ran 7.58–7.65. That's consistent.

**Price:** bk2 ledger 1,443,370 (wrong-box coarse 405,198 is the waste; real coarse 244,174; fine 793,877; comparisons 121); 3 compile failures booked as estimates; guard 2.76M; close and reseals. **About 4.3M**, against the pre-registered 3.6M.

**Correction to the price line above, appended:** the 3 compile failures are in bk2_ledger.json with **0 measured steps** (a compile error runs nothing), not booked as estimates. The total stands at 1,443,370 on this ledger.

## v0+4 · 2026-12-11 · component-wise grid check. Pre-registration (before any run)

**prior.py, count lines verbatim:**
- "component": `PRIOR: 10 hit(s) outside any own thread` (visc_mms, swirl_ring, toroidal_drift, reobserve, …: "component" in its ordinary sense);
- "per component": `PRIOR: 0 hit(s) outside any own thread`.

**Ambiguity flags, best guesses (CONTINUANCE):**
1. **"Each component agrees within 5%"** = for c in {s, φ, z}: |M_c^fine − M_c^coarse| / M_c^fine ≤ 0.05, with M_c = max over nodes of |ω_c|, from INIT_RING(3), with the same formulas as v0+2. **The maxima of different components sit at different nodes.** That's fine; each is compared only with itself.
2. **The Lean statement as written is true but loose.** The brief asks for 2·S(m) ≥ (m+2)·2^(m−1), with S(m) = Σ_{k=1}^{2^m} ⌊2^m/k⌋. From first principles: for k ≤ 2^m, ⌊2^(m+1)/k⌋ ≥ 2·⌊2^m/k⌋, and each of the 2^m new terms k ∈ (2^m, 2^(m+1)] gives ⌊2^(m+1)/k⌋ ≥ 1. So **S(m+1) ≥ 2·S(m) + 2^m**, with S(0) = 1. This gives the tighter **2·S(m) ≥ (m+2)·2^m**, a factor of 2 above the brief's, which follows from it. Best guess: prove the tighter form by induction on m and derive the brief's as a corollary. It's exact for m ≤ 3 (S = 1, 3, 8, 20).
3. **Prediction, with a stated uncertainty:** ω_φ = s·η is read directly, so its gap is only a sampling gap. ω_s and ω_z are central differences, with error ∝ H². At H = 0.125 against a ring radius of 0.6, that's of order (0.125/0.6)²/6 ≈ 0.7%, plus the sampling gap. **Predicted: all three within 5%.** Not certain for the derivative components; if one misses, it's reported as missing.

| call | pass if |
|---|---|
| C1 | all six maxima computed (3 components × 2 grids), from programs that assert their H |
| C2 | ω_s within 5% |
| C3 | ω_φ within 5% |
| C4 | ω_z within 5% |
| KB | coarse with ω_z dropped: M_z = 0 against the fine value, gap = **100%** (> 5%): **noise** |
| Lean | `Harmonic2.lean`: ∀ m, 2·S(m) ≥ (m+2)·2^m by induction (general), and the brief's 2·S(m) ≥ (m+2)·2^(m−1) as a corollary. Known-bad: 2·S(m) ≥ (m+3)·2^m for all m must fail (m = 0: 2 ≥ 3 is false) |

**Price:** coarse about 0.25M (one sweep plus the known-bad sweep); fine about 0.8M; comparison negligible. **About 1.1M**, plus guard 2.8M, so **about 3.9M**. Ledger `bk3_ledger.json`, stop 1.6M. Rows BK17 onward.

## v0+5 · 2026-12-11 · results of v0+4 (appended)

| component | coarse (H 0.125) | fine (H 0.0625) | gap | call |
|---|---|---|---|---|
| ω_φ = s·η | 7.4127 | 7.4769 | **0.86%** | C3 **LIT** |
| ω_s = −(1/s)∂G/∂z | 1.9809 | 2.3457 | **15.6%** | C2 **DEAD** |
| ω_z = (1/s)∂G/∂s | 5.8061 | 7.0585 | **17.7%** | C4 **DEAD** |
| ω_z dropped (known-bad) | 0 | 7.0585 | **100%** | KB **LIT**: noise |

**My prediction (v0+4 flag 3, about 0.7% for the derivative components) was wrong by about 20×.** I looked for the cause in the same turn (`kink.py`, I-13). The ring's swirl profile g(r) is 0 at the ball's edge, but its slope there is **−1.027**, while outside the ball G ≡ 0. So **∂G jumps at r = 1, and ω_s and ω_z are discontinuous in the starting field.** Central differences don't converge like H² across a jump: the value depends on where nodes fall relative to the edge. That's why only the two derivative components miss, and ω_φ (no derivative) agrees to 0.86%. Cause **LIT** (slope ≠ 0, measured); the link from the jump to the 15–18% gap is **AMBER** (argued, not yet measured: it needs the argmax location of each component).

**What it means for the monitor:** v0+2's 2.28% total agreement came from ω_φ dominating the peak. The derivative components of this starting field are not grid-converged at these resolutions, and couldn't be, because the field isn't smooth there. BKM's criterion is about smooth solutions. This starting vorticity is bounded but discontinuous, so the monitor reads it correctly in L∞ but can't claim H² accuracy for ω_s and ω_z.

| Lean `Harmonic2.lean` | result | stamp |
|---|---|---|
| `step`: S(m+1) ≥ 2·S(m) + 2^m | proved (propext, Quot.sound) | LIT |
| `bound`: ∀ m, (m+2)·2^m ≤ 2·S(m) (tighter than the brief by 2×) | induction (propext, Quot.sound) | LIT |
| `brief_form`: (m+2)·2^(m−1) ≤ 2·S(m) | corollary | LIT |
| known-bad (m+3) | exit 1; `kb0` refutes it at m = 0, no axioms | LIT |
| `#eval` S(0..6) | 1, 3, 8, 20, 50, 119, 280 | (equality with the bound for m ≤ 3) |

**Binding:** 4 values are left unbound (bk3_unbound.json), still sealed inside their .out files. Three have 17 significant digits. One, GMP 0.008590858491687397, has 16 digits but a last digit below double resolution. GUARD4 refused that one (BK23) after binding; it was dropped and the thread re-closed (S742–S749; the first close's S734–S741 stay valid). **The correct test is not a digit count but whether changing the last digit changes the parsed double.** I ran that test by hand this turn; it belongs in bound_guard4 at bind time.

**Price:** bk3 ledger 1,161,782 (coarse 260,557; fine 829,343; comparison 107; kink 71,775, 3.59× its projection: the library's tables); guard 2.82M (refused) + 2.83M (pass); two closes; reseals. **About 7.1M**, against the pre-registered 3.9M. The overrun is the second guard run plus the kink probe I added mid-turn.

## v0+6 · 2026-12-11 · seal the seam question: where the peaks sit, and a smoothed ring. Pre-registration (before any run)

**prior.py, count lines verbatim:**
- "argmax": `PRIOR: 3 hit(s) outside any own thread` (this thread, inference, ns_review: ordinary uses);
- "smoothed": `PRIOR: 2 hit(s) outside any own thread` (ball_speed, helicity: smoothing of other fields, a different object).

**Ambiguity flags, best guesses (CONTINUANCE):**
1. **"Smoothed ring g·(1 − r²)": smooth only the swirl G, not η.** The seam is in G: η's own edge jump is not differentiated by the monitor (ω_φ = s·η is read directly, and it already agreed to 0.86%). So G_s = G·(1 − r²), and η is left as built. The result is an initial field for testing the monitor, not a steady solution, said now. dG_s/dr at r = 1 is g′(1)·0 + g(1)·(−2) = 0, so G_s is C¹ across the edge.
2. **"r ≈ 1"** = 0.85 ≤ r ≤ 1. The node nearest the seam sits within one cell (H/RA = 0.21 coarse, 0.10 fine, in r units) inside the edge, because nodes with r ≥ 1 have G = 0.
3. **Cost design:** one program per grid builds the ring once, makes the smoothed copy by scaling each G entry by (1 − r²) at its node, and sweeps both, tracking each component's argmax and its r.

| call | pass if |
|---|---|
| S1 | original ring: the ω_s and ω_z argmax sit at 0.85 ≤ r ≤ 1 on **both** grids (AMBER link → LIT if so) |
| S2 | original ring: ω_s and ω_z still miss 5% (the known-bad must make noise; same numbers as v0+4 expected) |
| S3 | smoothed ring: ω_s within 5% |
| S4 | smoothed ring: ω_z within 5% |
| S5 | smoothed ring: ω_φ within 5% (unchanged from the original, since η isn't touched) |
| Lean | `Edge.lean`: for f(x) = g(x)·(N² − x²) on an integer grid with g(N) = 0: f(N) − f(N−h) = −g(N−h)·h·(2N − h). The difference quotient therefore carries g(N−h), which goes to g(N) = 0, where the unsmoothed g(N) − g(N−h) = −g(N−h) doesn't shrink with h. Proved as a ring identity (`grind`), with a known-bad (the unsmoothed difference claimed to have the factor h) that must fail |

**Price:** two programs. Each costs about the ring build plus three sweeps, about 1.3× v0+4's single sweep: coarse about 0.35M, fine about 1.1M, comparison negligible. **About 1.5M**, plus guard 2.8M, so **about 4.3M** (under the brief's 5.1M, because both rings share one build per grid). Ledger `bk4_ledger.json`, stop 2.2M. Rows BK32 onward.

## v0+7 · 2026-12-11 · results of v0+6 (appended)

| | ω_s | ω_φ | ω_z |
|---|---|---|---|
| original: r at peak, coarse / fine | **0.884 / 0.884** | 0.625 / 0.729 | **0.208 / 0.104** |
| original: gap | 15.6% | 0.86% | 17.7% |
| smoothed: r at peak, coarse / fine | 0.589 / 0.667 | 0.625 / 0.729 | 0.208 / 0.104 |
| smoothed: gap | **6.6%** | 0.86% | **28.9%** |

| call | result | stamp |
|---|---|---|
| S1 ω_s and ω_z peaks at 0.85 ≤ r ≤ 1 on both grids | ω_s **yes** (0.884, the same shared node on both grids); ω_z **no**: r = 0.208 / 0.104, which is H/RA, the first node off the axis at the ball's centre height | **DEAD** as a joint call. **The seam explains ω_s and not ω_z** |
| S2 original still misses (known-bad noise) | ω_s 15.6%, ω_z 17.7%, reproducing v0+4 exactly | LIT |
| S3 smoothed ω_s within 5% | **6.6%**: down from 15.6%, peak moved off the edge, but still over | DEAD |
| S4 smoothed ω_z within 5% | **28.9%**: worse | DEAD |
| S5 smoothed ω_φ within 5% | 0.86% (η untouched) | LIT |
| Lean `Edge.lean` | `smoothed_diff`: f(N) − f(N−h) = −g(N−h)·h·(2N−h) when g(N) = 0 (`grind`); `unsmoothed_diff`; known-bad (unsmoothed carries h) exit 1, refuted directly (`kb_refuted`). Axioms: propext, Classical.choice, Quot.sound (grind) | LIT |

**What was learned:**
1. **ω_s: the seam was the cause, confirmed by both tests.** Its peak sat on the edge; smoothing moved it inside and cut the gap from 15.6% to 6.6%. The remaining 6.6% sits at r ≈ 0.6–0.67, where the two grids' peaks also fall at different positions.
2. **ω_z: the seam was not the cause. My v0+5 "argued" link is retracted for ω_z.** Its peak is at the innermost node, s = H, which is a **different point on each grid** (s = 0.125 coarse, 0.0625 fine). Neither grid has a node on the axis. Comparing "max over nodes" between grids compares ω_z at two different distances from the axis, where it changes fast. Smoothing G by (1 − r²) changes G near the centre too (r ≈ 0.1–0.2), which is why ω_z's gap moved (to 28.9%) rather than shrank. **The candidate cause is the axis, not the edge.** AMBER, untested: it needs ω_z at matched s, or an on-axis limit.
3. **For the monitor:** ‖ω‖∞ on these grids is set by ω_φ, which agrees. The derivative components are not grid-converged here, for two different reasons: the edge (ω_s) and the axis sampling (ω_z).

**Binding:** 17 rows (BK32–BK48). 2 values failed the bind-time resolution test and stay unbound but sealed (bk4_unbound.json): the coarse ω_z r, 0.20833333333333334, and the fine smoothed ω_s max, 1.6530529038627075. GUARD4 passed first time; the test worked.

**Price:** bk4 ledger 1,390,606 (coarse 274,113, 0.78×; fine 1,116,260, 1.01×; comparison 233); guard 2.91M; close and reseals. **About 4.4M**, against the pre-registered 4.3M and the brief's 5.1M.

## v0+8 · 2026-12-11 · test the axis with a point evaluator. Pre-registration (before any run)

**prior.py, count lines verbatim:**
- "point evaluator": `PRIOR: 0 hit(s) outside any own thread`;
- "on the axis": `PRIOR: 20 hit(s) outside any own thread` (ns_review, keep_spinning, thin_ring, axial_flow, …: axial velocity and swirl on the axis, the same geometric place for other quantities).

**The evaluator:** G(s, z) = RA·K·s′²·g(r), with s′ = s/RA, z′ = (z − z₀)/RA, r = √(s′² + z′²), and G = 0 for r ≥ 1. It uses INIT_RING(3)'s own g, so it's the same field the grids sampled, evaluated at any point. Then ω_z(s, z; h) = (G(s+h, z) − G(s−h, z)) / (2h) / s, with G(−h) = −G(h)·0 = 0 handled as the grid does (G = 0 at s ≤ 0).

**Ambiguity flags, best guesses (CONTINUANCE):**
1. **"Analytic reference from a very small h":** h = 10⁻⁴ at the same point (s = 0.125, z = z₀). A double-precision central difference at h = 10⁻⁴ has rounding error of about 10⁻¹²/10⁻⁴ ≈ 10⁻⁸ relative, far below 5%.
2. **"The analytic value along the axis":** ω_z on the axis is the limit s → 0. There, G ≈ RA·K·(s/RA)²·g(|z′|), so ω_z → 2K·g(|z′|)/RA. At z = z₀ (r = 0) that's **2·3·g(0)/0.6 = 10·g(0)**. Computed two ways in I-13: from that formula, and from the small-h difference at s = 10⁻³. They should agree.
3. **A consistency check, added:** the evaluator at the two grids' innermost nodes must reproduce v0+4's grid values (5.8061 coarse, 7.0585 fine) to about 10⁻¹². If not, the evaluator isn't the same field, and nothing else here stands.

**First principles on the call:** at a matched point, the coarse stencil (h = 0.125) and the fine one (h = 0.0625) differ only by stencil error. For G = a·s² near the axis that error is exactly 0 (the Lean target), so what remains comes from g's variation with r. **Predicted: within 5%, with the fine stencil closer to the h = 10⁻⁴ reference.**

| call | pass if |
|---|---|
| X0 | evaluator at the innermost nodes reproduces v0+4's grid ω_z maxima (|Δ| < 10⁻⁹) |
| X1 | matched point s = 0.125: coarse vs fine stencil gap ≤ 5% |
| X2 | the axis value (s → 0) is above both innermost-node readings |
| KB | mismatched (each grid's innermost node) gap > 5% (v0+4's 17.7% expected) |
| Lean | `Quad.lean`: for G = a·s², (G(2h) − G(0)) = 2a·(2h·h), i.e. the quotient is exactly 2a for any h ≠ 0 (`grind`). Known-bad: quotient = a must fail |

**Price:** one program: the library's tables (about 70k) plus about 12 evaluations of g. **About 0.1M**, plus guard 2.9M, so **about 3.0M**. Ledger `bk5_ledger.json`, stop 0.3M. Rows BK49 onward.

## v0+9 · 2026-12-11 · results of v0+8 (appended)

`bk5_axis.out` (one I-13 program, 83,276 steps; no grid built):

| ω_z at z = z₀ | value |
|---|---|
| s = 0.125, h = 0.125 (coarse stencil; = the coarse grid's innermost reading) | 5.8061 |
| s = 0.125, h = 0.0625 (fine stencil, **matched point**) | 6.4156 |
| s = 0.125, h = 10⁻⁴ (reference) | 6.6231 |
| s = 0.0625, h = 0.0625 (= the fine grid's innermost reading) | 7.0585 |
| **on the axis**: 2K·g(0)/RA (formula) / difference at s = 0.001 | **7.5000** / 7.4999 |

| call | result | stamp |
|---|---|---|
| X0 evaluator reproduces both grids' innermost ω_z | difference **0** on both | LIT: the evaluator is the grids' field |
| X1 matched point: coarse vs fine stencil within 5% | **9.5%** | **DEAD.** At s = 0.125 the coarse stencil is 12.3% off the reference and the fine 3.1%. Ratio **3.937** (per mille 3937, BK62): **second-order convergence, measured**. The coarse h is too large for 5% there |
| X2 axis value above both innermost readings | 7.5 > 7.0585 > 5.8061 | LIT: **ω_z's true peak is on the axis, where no node sits** |
| KB mismatched gap > 5% | 17.7% (per mille 177) | LIT |
| Lean `Quad.lean` | `innermost_exact`: G(2h) − G(0) = 2a·(2h·h) for G = a·s²; `any_node_exact` at every node; known-bad (a, not 2a) exit 1, refuted directly (`kb_refuted`) | LIT |

**The ω_z gap, fully accounted for:** the grids' ω_z peaks fall short of the true axis value 7.5 by **22.5%** (coarse) and **5.8%** (fine) (per mille 225 and 58, floored). There are two causes, now both measured:
1. **Sampling:** the innermost node is at s = H, not on the axis, and ω_z falls away from the axis (7.5 at s = 0 → 6.62 at s = 0.125).
2. **Stencil error:** second order (ratio 3.94), 12.3% at h = 0.125, 3.1% at h = 0.0625. It comes from g's variation with r; the quadratic part is exact (Lean).

The seam (v0+5/v0+7) was the cause for ω_s only. Every gap in the three components now has a measured cause.

**For the monitor:** on these grids ‖ω‖∞ reads the largest of the sampled components. The true ‖ω‖∞ of this field includes ω_z = 7.5 on the axis, which both grids miss (fine by 5.8%). **A monitor on an axis-staggered grid should add the axis limit** ω_z(0, z) = 2·∂G/∂(s²) at s = 0, which can be computed from the innermost node.

**Binding:** 17 rows (BK49–BK61 direct, BK62–BK65 as I-13-floored per-mille integers). GUARD4's handcopy rule first refused BK60–BK61: it wanted `bk5_axis.i13` itself listed in DERIVED.md, not just the script that writes it. Listed, re-closed S764–S771 (the first close's S757–S763 stay valid).

**Price:** bk5 ledger 83,347; guard 3.01M (plus the refused first pass, about 3M); closes and reseals. **About 6.2M** against the pre-registered 3.0M, flagged: the overrun is entirely the guard running twice.

## v0+10 · 2026-12-11 · give the monitor its axis. Pre-registration (before any run)

**prior.py, count lines verbatim:**
- "axis limit": `PRIOR: 2 hit(s) outside any own thread` (this thread's own v0+9 block);
- "extrapolat": `PRIOR: 32 hit(s) outside any own thread` (thin_ring, visc_mms, circulation: Richardson extrapolation of other quantities, the same tool).

**The brief arrived cut off after its second call.** The known-bad, the Lean target, the prior.py words and the price are taken from the recommendation it pastes (v0+9's reply).

**STOP · FLAG on call 2 as written.** "With the axis added, the monitor's ‖ω‖∞ on the fine grid is within 1% of the field's true peak" assumes the axis is the field's overall peak. **It isn't known to be, and the record says otherwise:** the fine grid's total ‖ω‖∞ is **7.6671** (bk2_fine.out), at an off-axis node, already above the axis value 7.5. The field's true global peak was never computed: that needs |ω| at every point, not only ω_z on the axis. **Best guess:** split it into what can be checked:
- **A2a:** the monitor's **ω_z component**, with the axis estimate added, is within 1% of the true ω_z peak 7.5, on both grids;
- **A2b:** report, without a call, what adding the axis does to each grid's total ‖ω‖∞: max(grid value, axis estimate).

**The estimates** (point evaluator at z = z₀, the grids' own node positions s = H and 2H, proved identical to the grids in v0+9):
- **one node:** ω_z(0) ≈ 2·G(H)/H². For G = a·s² + b·s⁴ this is 2a + 2b·H², so its error is O(H²).
- **two nodes:** 16·G(H) − G(2H) = 12·a·H², so ω_z(0) ≈ (16·G(H) − G(2H)) / (6·H²). Error O(H⁴) for a smooth even G.

| call | pass if |
|---|---|
| A1 | two-node estimate within 1% of 7.5 on **both** grids (one-node reported alongside) |
| A2a | the ω_z component with the axis added (max of the innermost reading and the two-node estimate) within 1% of 7.5, both grids |
| A2b | reported: total ‖ω‖∞ with the axis added, per grid |
| KB | uncorrected innermost readings (5.8061, 7.0585) still miss 7.5 by > 5% |
| Lean | `TwoNode.lean`: for G(s) = a·s² + b·s⁴, 16·G(H) − G(2H) = 12·a·H² (`grind`). Known-bad: the one-node G(H) = a·H² claimed exact must fail (it's off by b·H⁴) |

**Price:** one small evaluator program (about 70k of library tables plus 4 g calls), about 0.08M, plus guard about 3.0M, so **about 3.1M**. Ledger `bk6_ledger.json`, stop 0.2M. Rows BK66 onward. **Pre-close step this time:** list every generated .i13 holding typed decimals in DERIVED.md **before** closing, so the guard isn't refused after the fact.

## v0+11 · 2026-12-11 · results of v0+10 (appended)

`bk6_axis.out` (one I-13 program, 84,706 steps; truth 2K·g(0)/RA = 7.4999999999897):

| estimate of ω_z on the axis | coarse (H 0.125) | fine (H 0.0625) | error ratio per halving |
|---|---|---|---|
| uncorrected innermost reading (known-bad) | 5.8061 (22.5% short) | 7.0585 (5.8% short) | |
| one node, 2·G(H)/H² | 7.0585 (5.89%) | 7.3885 (1.49%) | **3.958** (H², 4 expected) |
| two nodes, (16·G(H) − G(2H))/(6H²) | **7.4759 (0.32%)** | **7.4985 (0.02%)** | **15.597** (H⁴, 16 expected) |

| call | result | stamp |
|---|---|---|
| A1 two-node within 1% on both grids | 0.32%, 0.02% | LIT |
| A2a ω_z component with the axis added within 1% of 7.5, both grids | 7.4759, 7.4985 | LIT |
| A2b total ‖ω‖∞ with the axis added (reported, no call) | coarse **7.4922**, fine **7.6671**: **unchanged**. The axis value is below each grid's off-axis total peak, as flagged: the axis is the ω_z peak, not this field's overall peak | as flagged |
| KB uncorrected readings miss > 5% | 22.5%, 5.8% | LIT |
| Lean `TwoNode.lean` | 16·G(H) − G(2H) = 12aH² for G = as² + bs⁴ (`grind`); one-node residual b·H⁴; known-bad (one-node exact) exit 1, refuted (`kb_refuted`) | LIT |

**A coincidence that isn't one:** the coarse one-node estimate equals the fine grid's innermost reading **exactly** (SAMEONE = 1). The fine grid's innermost central difference at s = h is (G(2h) − G(0))/(2h)/h = 2·G(2h)/(2h)², which is the one-node formula at H = 2h = 0.125.

**For the monitor:** the axis limit closes ω_z's sampling gap with a two-node extrapolation whose error is O(H⁴), measured 15.6× per halving. With it, every component's peak is accounted for. For this ring the total ‖ω‖∞ is still set off the axis, and the fine grid's 7.6671 stands. Whether that off-axis peak is itself converged is the one question the record still can't answer: it needs |ω| at arbitrary points, from η as well as G.

**Price:** bk6 ledger 84,744; guard 3.11M, **passed first time** (handcopies listed before closing); close and reseals. **About 3.3M**, against the pre-registered 3.1M.

## v0+12 · 2026-12-11 · find the field's true peak. Pre-registration (before any run)

**prior.py, count lines verbatim:**
- "true peak": `PRIOR: 3 hit(s) outside any own thread` (listed in the reply's table of hits);
- "refined scan": `PRIOR: 0 hit(s) outside any own thread`.

**The brief arrived cut off after the calls.** The known-bad, the Lean target, the prior.py words and the price are taken from v0+11's recommendation.

**The full evaluator** (INIT_RING(3)'s own formulas, at any point, no grid): p = s′²·g(r);
- ω_φ = s·η = (K²·p + C·s′²)/(s′·RA), read directly;
- ω_s = −(1/s)·∂G/∂z;
- ω_z = (1/s)·∂G/∂s, both by central difference with h = 10⁻⁴;
- |ω| = √(ω_s² + ω_φ² + ω_z²), and 0 outside the ball.

**Ambiguity flags, best guesses (CONTINUANCE):**
1. **Call C1 ("true peak ≥ 7.6671") isn't guaranteed.** The grid's 7.6671 includes central differences at h = 0.0625, and a central difference can overshoot the true derivative: v0+9 measured stencil errors in both directions near features. It's pre-registered as stated. If it fails, that means the grid overshoots.
2. **Symmetry halves the scan.** The ring is symmetric about z = z₀: G and η depend on z only through z′², so |ω| is even in z′. Scan z ≥ z₀ only, and check the symmetry at 3 mirror pairs in the same program.
3. **The supremum may sit at the ball's edge, approached from inside.** ω_φ and the G-derivatives jump there (v0+5). The scan stays at r < 1, and the refined scan finds how close the peak sits to r = 1. The finite-difference stencils are only valid at least h inside the edge, so points within 2×10⁻⁴ of r = 1 are skipped.
4. **Scan design:** s = 0.03·i (i = 1..20), z = z₀ + 0.03·j (j = 0..20), r < 1. Then the refined scan, spacing 0.006, 11 × 11 around the best point.

| call | pass if |
|---|---|
| C1 | true peak ≥ 7.6671 (see flag 1) |
| C2 | |7.6671 − true| / true ≤ 5% |
| C3 | the true peak lies off the axis (s at the argmax > 0.06, two scan cells) |
| KB | the same scan with ω_φ dropped reports a smaller peak |
| SYM | the three mirror pairs agree to 10⁻¹² |
| Lean | `NestedMax.lean`: max over a list ≤ max over that list with more points appended (∀ l m), by induction. Known-bad: the reverse inequality claimed for all lists must fail |

**Price:** a g call costs about 1.1k steps (v0+9: (83k − 70k tables) / 12). There are 5 g calls per point, about 300 points in the half-ball scan plus 121 refined, plus the known-bad's half-scan. **About 3.0M**, above the brief's 1.5M, because I priced g at 1k steps there without measuring. Two programs (scan, then refine), each under the cap. Plus guard 3.1M, so **about 6.1M**. Ledger `bk7_ledger.json`, stop 4.0M. Rows BK84 onward. Handcopies listed before closing.

## v0+13 · 2026-12-11 · results of v0+12 (appended)

prior.py note for v0+12: "true peak" hit bkm (2, this thread) and sawtooth (1).

| scan | |ω| peak | where |
|---|---|---|
| half-ball, spacing 0.03 (420 points) | 7.7949 | s = 0.57, z = z₀ (r = 0.95) |
| refined, spacing 0.006 (121 points) | **7.8426** | s = 0.594, z = z₀, **r = 0.99: the last point inside the ball in the window** |
| edge probe | **7.8530 at r = 0.999; 7.8538 at r = 0.99975** | z = z₀, the equator |
| known-bad: ω_φ dropped | 7.4485 | |

| call | result | stamp |
|---|---|---|
| C1 true peak ≥ 7.6671 | refined 7.8426, edge 7.8538 | LIT (v0+12 flag 1's caution was not needed here) |
| C2 grid within 5% of the true peak | the fine grid's 7.6671 is **2.24%** below the refined peak, and about **2.4%** below the edge limit | LIT |
| C3 off the axis | s = 0.594 of the ball's 0.6 | LIT |
| KB ω_φ dropped gives a lower peak | 7.4485 < 7.8426 | LIT |
| SYM three mirror pairs within 10⁻¹² | two exactly 0; one **5.3×10⁻¹²** | **DEAD as written.** The pair differs by rounding amplified by 1/h (h = 10⁻⁴). The field is symmetric; my tolerance was set below what an h = 10⁻⁴ difference can deliver |
| Lean `NestedMax.lean` | `le_append` (max over l ≤ max over l ++ m) and `mem_le` (any listed point ≤ the max), by induction; known-bad (refining lowers the max) exit 1, refuted (`kb_refuted`). The refine window contains the coarse best point, so `mem_le` is the step that makes 7.8426 ≥ 7.7949 a guarantee, not luck | LIT |

**What the true peak is:** this field's ‖ω‖∞ is a **supremum at its own jump**: the one-sided limit at the ball's equatorial edge, r → 1⁻, where ω_φ and the G-derivatives drop to 0 outside. Its value is about **7.854**, approached from inside: 7.8426 → 7.8530 → 7.8538 as r = 0.99 → 0.999 → 0.99975. It isn't attained at any point (it's a limit). The fine grid's total (7.6671) reads it about 2.4% low, the coarse (7.4922) about 4.6% low. **Both are within 5%**, and the monitor is honest about this field to that accuracy, but its readings are lower bounds of a supremum the grid can't sit on.

**Binding:** 14 rows (BK84–BK97). The refined peak and its gap failed the resolution test and stay sealed in bk7_refine.out, unbound: binding integer versions would cost another close and guard (about 3M) for values the edge probe (BK96, BK97) already supersedes.

**Price:** bk7 ledger **8,000,153** (scan 6,693,523 at 3.35×; refine 1,218,455 at 1.22×; edge 88,175); two stop raises recorded before each run; guard 3.17M; close and reseals. **About 11.4M**, against the pre-registered 6.1M and the brief's 4.6M. My per-point price (5.5k steps) was 30% low, and the scan included the full known-bad scan. Flagged.

**Check of v0+13's percentages, appended:** "about 2.4%" and "about 4.6%" were my arithmetic when written. `bk7_short.out` (I-13, 35 steps, ledger bk7b) gives the shortfalls against the edge value 7.853847907620777 as **237** and **460** per ten thousand, floored: 2.37% (fine) and 4.60% (coarse). Unsealed (a check of prose, not a bound row).

## v0+14 · 2026-12-11 · the corrected monitor on driven's trajectory. Pre-registration (before any run)

**prior.py, count lines verbatim:**
- "corrected monitor": `PRIOR: 0 hit(s) outside any own thread`;
- "axis estimate": `PRIOR: 2 hit(s) outside any own thread` (this thread's own v0+11 and v0+13 blocks).

**Ambiguity flag, best guess (CONTINUANCE): the known-bad needs a reference that doesn't exist here.** The driven states are an evolved, forced flow with no analytic ω_z on the axis. Best guess: the reference is a **three-node fit**, G = a·s² + b·s⁴ + c·s⁶ through s = H, 2H, 3H. Solving the 3 × 3 system by Cramer's rule (exact fractions, worked in Python as a formula derivation) gives **a·H² = (3/2)·G₁ − (3/20)·G₂ + (1/90)·G₃**, error O(H⁶). The I-13 program checks that formula on a pure polynomial (exact recovery of a) before using it. Known-bad, then: per state, at the z where the two-node estimate peaks, |one-node − three-node| > |two-node − three-node|.

**The corrected monitor** (per state k, on the 15 × 64 grid, H = 0.0625):
- **axis estimates at every j:** A2_k(j) = |16·G(0, j) − G(1, j)| / (6H²), where G(i, j) = X[MN + i·NZ + j] is G at s = (i+1)H. Likewise A1 (one node) and A3 (three nodes) at the same j;
- **corrected peak:** Wc_k = max(W_k, max_j A2_k(j)), with W_k from bk_run.out (bkm v0, same states, same formula) copied in (DERIVED.md);
- **running integral:** trapezoid of Wc over the 8 states, DT = 0.0166; LIN = I₇ / (Wc₀ · 7·DT).

| call | pass if |
|---|---|
| M1 | Wc_k ≥ W_k at every state (true by construction; Lean says why) |
| M2 | LIN ≤ 1.15 (at most linear growth) |
| M3 | reported: whether the axis ever sets the peak (Wc_k > W_k at any state) |
| KB | at every state, |A1 − A3| > |A2 − A3| at the two-node peak's j |
| T | the three-node formula recovers a exactly from a·s² + b·s⁴ + c·s⁶ samples (I-13 check) |
| Lean | `MaxGe.lean`: ∀ a b, a ≤ max a b, and ∀ a b, b ≤ max a b (Nat). Known-bad: max a b ≤ a for all a, b must fail |

**Price:** 8 states × 64 axis points × 3 estimates, with the state array passed per call: about **0.6M**, plus guard 3.2M, so **about 3.8M**. Ledger `bk8_ledger.json`, stop 1.2M. Rows BK98 onward. Handcopies listed before closing.

## v0+15 · 2026-12-11 · results of v0+14 (appended)

`bk8_corr.out` (one I-13 program, 62,921 steps; no solver library):

| state | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 |
|---|---|---|---|---|---|---|---|---|
| grid peak W | 7.6165 | 7.6045 | 7.5851 | 7.5782 | 7.6038 | 7.6249 | 7.6406 | 7.6517 |
| axis ω_z (two-node) | 7.4279 | 7.3651 | 7.3061 | 7.2475 | 7.1868 | 7.1286 | 7.0844 | 7.0424 |

| call | result | stamp |
|---|---|---|
| T three-node formula exact on a polynomial | error 0 | LIT |
| M1 corrected ≥ uncorrected at every state | 8/8 | LIT (by construction; `MaxGe.lean`) |
| M2 corrected integral at most linear | LIN **0.9992**, I₇ = 0.8843: identical to v0, because the axis never wins | LIT |
| M3 states where the axis sets the peak | **0 of 8** | reported |
| KB one-node further from the three-node reference than two-node, every state | 8/8 | LIT |
| Lean `MaxGe.lean` | a ≤ max a b, b ≤ max a b, and the pointwise version over a trajectory (`zipWith max`); known-bad (max a b ≤ a) exit 1, refuted | LIT |

**What it shows:** over the 7 forced steps, ω_z on the axis **falls steadily**, by **5.1%** (per mille 51, from `bk8_drop.out`), while the off-axis peak dips and recovers. The axis sat 2.4% below the grid peak at the start and 7.9% below at the end (per mille 24 and 79). In this run the forcing (AF·η, which grows the meridional vorticity) feeds the off-axis peak, not the axial spin, so the axis estimate never changes the monitor's reading. The correction is in place and does nothing here, for a measured reason.

**Price:** bk8 ledger 62,921; drop check 49 (bk8b, unsealed); guard 3.28M, passed first time; close and reseals. **About 3.5M**, against the pre-registered 3.8M.

## v0+16 · 2026-12-11 · close the monitor thread and put it on the map. Pre-registration (before any run)

**prior.py, count lines verbatim:**
- "close-out": `PRIOR: 4 hit(s) outside any own thread` (ns_map's two close-out pages: the form reused here);
- "C14": `PRIOR: 0 hit(s) outside any own thread`.

**The brief arrived cut off after its calls.** The known-bad, the Lean target, the prior.py words and the price are taken from v0+15's recommendation.

**Ambiguity flags, best guesses (CONTINUANCE):**
1. **The convergence orders as asked (3.94, 3.958, 15.597) aren't all bound rows.** 3.94 was bound only as the floored per-mille integer 3937 (BK62), because the double 3.9375099854839375 failed the resolution test. 3.958 and 15.597 are BK112 and BK113 per mille (3958, 15597). **The page shows the bound integers, labelled "per mille".** A script dividing by 1,000 would be a new number with no sealed row, which is exactly what the trace check refuses.
2. **"Settled" on the map.** All 119 bkm rows are bound LIT: they record measured values. The calls that failed (v0+4's ω_s and ω_z grid gaps, v0+6's smoothed-ring calls, v0+8's matched-point 5%, v0+12's symmetry tolerance, the first known-bads) are recorded as DEAD in the README's call tables, not as DEAD rows. map_check's rule (a row citing a DEAD row is "settled with a failure") therefore gives C14 **settled**. **The page must still list those failed calls**, or the map would read cleaner than the thread was. They go in a plain-text list on the page (no digits inside figure blocks), each pointing to its README block.
3. **Map item number.** C14 is item 14, a new inventory item (this repo's own monitor, not part of the owner's 11-item inventory). map_check requires items 1–11 and counts rows; the Lean file is written from its output.

| call | pass if |
|---|---|
| P1 | trace_check on `bkm/closeout.html`: 0 faults; every figure traces to a bound row (TRACED = every figure span) |
| P2 | map_check on the v0+5 table (C1–C14): 0 faults, C14 settled |
| P3 | closing_gate for bkm passes (a '## Closing table' section with the stamp line matching BOUND_t_bkm.md: 119 rows, 119 LIT, 0 AMBER, 0 DEAD) |
| KB | a copy of the page with one hand-typed digit inside a figure block: trace_check faults |
| Lean | `NSMap2.lean`, written by script from map_check's output: settled + settled-with-failure + untouched = rows; known-bad (rows + 1) must fail |

**Price:** text checks only (trace, map, gate: no machine steps), Lean 3 runs, guard about 3.4M. **About 3.4M**, below the brief's 4.8M because the checks are text checks, not I-13 runs.

**Correction to v0+16 flag 1, appended before any build:** I wrote BK112 and BK113 for the per-mille ratios 3958 and 15597. Those IDs are v0+14's known-bad flags. The ratios are **BK81 (R1 = 3958) and BK82 (R2 = 15597)**, found by searching the bound page for their keys. The page script looks rows up by ID from the bound page, so a wrong ID would have shown the wrong value with a valid trace. Caught by checking before building.

## v0+17 · 2026-12-11 · results of v0+16 (appended above the closing table)

| call | result | stamp |
|---|---|---|
| P1 every figure on closeout.html traces | TRACED 28, data block 10, figure blocks 7, **FAULTS 0** | LIT |
| P2 map_check with C14 | 14 rows: 11 settled, 1 settled with a failure, 2 untouched; **FAULTS 0** | LIT |
| P3 closing gate for bkm | PASSED 1, REFUSED 0 (stamp line 125 rows, all LIT, matching the bound page) | LIT |
| KB planted digit in a figure block | caught: FAULTS 1 | LIT |
| Lean `NSMap2.lean` (written from pc_map.out) | 11 + 1 + 2 = 14, no axioms; known-bad (rows + 1) exit 1 | LIT |

**Two slips, caught:** the pre-registration named BK112/BK113 for the per-mille ratios (they're known-bad flags; the ratios are BK81/BK82), corrected before building. And the close sealed `pc_gate.out` before the gate was re-run; `seal_check --only S800` confirms the re-run wrote identical bytes (CONFIRMED 1).

**Price:** no I-13 steps (text checks); guard 2.06M; close and reseals; Lean 3 runs. **About 2.2M**, against the pre-registered 3.4M.

## Closing table · bkm · 2026-12-11 (thread closed)

| block | question | answer | stamps |
|---|---|---|---|
| v0 | can the BKM monitor read a real run and ring on a fake blow-up? | on the forced run the integral is linear (ratio 0.9992); the 1/(T − t) known-bad rises by ln 128 | all LIT |
| v0+2 | do two grids agree on the peak? | within 2.28% on the analytic ring | all LIT |
| v0+4 to v0+7 | per component? | ω_φ agrees; ω_s's gap is the edge seam (slope −1.027); ω_z's is the axis, where no node sits | all LIT |
| v0+8 to v0+11 | the axis | ω_z = 7.5 on the axis; the two-node limit reaches it within 0.32% and 0.02%; errors fall 3.958× and 15.597× per halving | all LIT |
| v0+12 to v0+13 | the field's true peak | a supremum at the ball's edge, about 7.854; grids read it 2.37% and 4.60% low | all LIT |
| v0+14 to v0+15 | the corrected monitor on the run | never below the uncorrected one; the axis never wins (0 of 8) | all LIT |
| v0+16 | close-out and map | every figure on closeout.html traced (28, 0 faults); C14 settled on the map (14 rows, 0 faults) | text checks |

**Stamps:** 125 rows, 125 LIT, 0 AMBER, 0 DEAD

**The rows are all LIT because they record measured values.** The calls that failed are DEAD in their blocks' call tables and listed on closeout.html: the grid checks of ω_s and ω_z (v0+4); the seam as ω_z's cause (v0+6); the smoothed-ring checks (v0+6); the matched-point 5% (v0+8); the symmetry tolerance (v0+12); and two known-bads that made no noise (v0, v0+2).

**What the board can't see:** any unforced 3-D flow; whether a run can drive the BKM integral up (none here does); a grid fine enough to read the edge supremum itself; the prize question (C13).

Bound: BK1–BK127, minus BK6 and BK23 (dropped before commit: last digits below double resolution).

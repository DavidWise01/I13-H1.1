# upwind_order: what the upwind fix costs in accuracy (I-13, manufactured solution, 1-D)

## v0 · 2026-12-10 · pre-registration, written before any run

### Why
ns_review v0+5 bound that one-sided (upwind) advection of G removes the swirl floor leak, with positivity margin +0.325. On paper, upwind is first order in h and central is second order. So the fix may trade accuracy for positivity. Nobody has measured it (`prior.py "convergence order"`: leak_scale found a stencil-class crossover, not an order; psi_mms measured the ψ solve, not advection).

### Ambiguity flagged, best guess committed
The swirl advects G = s·u_φ in 2-D, with u from ψ and the Arakawa Jacobian as its central scheme. **Committed reading:** measure the *stencils* in 1-D first, where Arakawa reduces to the plain central difference. The 1-D model keeps the three things that matter here:
- the same one-sided rule as `ns_review/upwind.py` (backward difference where u > 0, forward where u < 0);
- the same Heun two-stage time step;
- a velocity that **changes sign**, like the lab-frame inflow and outflow edges where the leak was born.

What it leaves out: 2-D, the s-weighting and viscosity. A 1-D order is a statement about the stencils, not yet about the swirl solver.

### The test (first principles)
- Periodic x in [0,1), grid h = 1/N, N = 16, 32, 64; u(x) = 0.3 + sin 2πx (max |u| = 1.3, changes sign twice).
- Equation G_t + u·G_x = S. Manufactured G_e = sin(2πx)·cos(2πt) + 0.3·cos(4πx + 1), and S = ∂t G_e + u·∂x G_e is evaluated in I-13 from the exact derivatives.
- Heun to T = 0.25 with N steps (dt = h/4, Courant max 0.325), so the time error O(dt²) = O(h²) can't mask a first-order space error.
- Truncation: central −u·(G_{i+1} − G_{i−1})/2h is O(h²); upwind is O(h), with leading term (|u|h/2)·G_xx.
- Error at T: max |G − G_e| and RMS over the grid. Ratio = E(N)/E(2N); order 1 means ratio 2, order 2 means ratio 4.

| call | statement |
|---|---|
| U1 | upwind max-error ratio 32→64 in [1.80, 2.22] (order 1.0 ± 0.15) |
| U2 | central max-error ratio 32→64 in [3.61, 4.44] (order 2.0 ± 0.15) |
| U3 | at N = 64, upwind max error ≥ 5× central |
| U4 known-bad | "central" plus a hidden first-order term, 0.25·h·u·G_xx, gives a ratio 32→64 in [1.80, 2.22]: the label can't hide the order |
| U5 control | at N = 64 the source is consistent: the error of a run with the exact G_e put back at each step is tiny next to E (one-step defect check, reported, not a pass/fail) |

### Price
About 40 VM steps per cell per stage, so ≈ 80·N² per run: N = 16 → 20k, 32 → 82k, 64 → 330k. For three schemes ≈ 1.3M in total.
- **Calibration:** the first run (central, N = 16) calibrates the price; the later ones are projected from it by N².
- **Ledger:** stop 2.5M, guard 0.3M.
- **Gate:** the launch.py gate refuses the rest if a run comes in over 1.5× its projection.

## v0+1 · 2026-12-10 · RED on the first run: rethink and reprice (before any further run)

**What happened.** The calibration run `uo_0_16` cost **163,325** steps against a projection of 20,000 (8.17×). The gate turned the ledger red, as built.

**Rethink (house rule).** My price assumed about 40 VM steps per cell per stage. Measured: about **300**, because every operator, branch and call in the right-hand side is a step. Arrays are copied by value at calls, and a fill loop measured linear at about 19 steps per element (`/tmp/sem.i13`), so the cost does scale as N²: N = 64 costs about 2.6M per run. The full v0 plan would cost about **9.9M**, four times the 2.5M stop. Not proportionate.

**Changes, registered before running:**
1. **The inner loop is trimmed:** inline neighbour indices, no leftover array work. I project 0.6× the calibration cost.
2. **Spatial order, measured cheaply:** the truncation error TRUNC = max |u·(D G_e − ∂x G_e)| at t = 0, for all three schemes at N = 16, 32, 64, 128. That costs no time stepping.
3. **Evolved order on 16 → 32:** central and upwind, plus the known-bad at 16 and 32. This replaces 32 → 64.

**Amended calls:**

| call | amended statement |
|---|---|
| U1 | upwind ratio in [1.80, 2.22]: TRUNC on 64→128 **and** evolved EMAX on 16→32 |
| U2 | central ratio in [3.61, 4.44]: TRUNC on 64→128 **and** evolved EMAX on 16→32 |
| U3 | at N = 32 (evolved), upwind EMAX ≥ 5× central |
| U4 known-bad | ratio in [1.80, 2.22] on TRUNC 64→128 and evolved 16→32 |

**Ledger:** the stop goes from 2.5M to 3.0M, recorded through `reprice()`. The uo_0_16 result stands as the old-loop control: the trimmed loop must reproduce its EMAX to 1e-12.

## v0+2 · 2026-12-10 · RED again (1.60×): the trim saved 4%, not 40%. Reprice (before further runs)

- **The control held:** the trimmed loop reproduces the first run's EMAX exactly (difference 0.0), so trimming changed the cost and not the arithmetic.
- **Measured cost:** 156,891 steps at N = 16, about **610 steps per cell per time step**. Neighbour indexing was never the cost. Each time step does two right-hand sides, a stage update and a final update, and every one of them is a step-counted expression.
- **Price from measurement:** evolved ≈ 610·N², so N = 32 ≈ 630k. TRUNC-only ≈ 800·N, calibrated on its first run.
- **Cut to fit the 3.0M stop** (320k spent, 0.3M guard): evolved central 32, upwind 16 and 32 (≈ 1.41M); TRUNC for central and upwind at 32, 64, 128 and for the known-bad at 64, 128 (≈ 0.51M).
- **U4 (known-bad) is now judged on TRUNC 64→128 only.** The evolved known-bad is dropped.

## v0+3 · 2026-12-10 · RED a third time (4.31×). Full rethink before anything else runs

- **Measured:** TRUNC-only at N = 32 cost 112,040 steps, about 3,500 per cell.
- **The cost is the trig.** Each `sinr`/`cosr` is a 16-term recursion plus range reduction, about 400 steps, and setup plus TRUNC call it 6 times per cell. The same trig was about 38k of the 157k evolved run at N = 16. The time loop itself is about 465·N².
- **First-principles fix:** the grid angles are k·(2πh). One `cosr`/`sinr` pair, then the angle-addition rotation cos((k+1)θ) = cosθ·cos kθ − sinθ·sin kθ, gives every grid value in a few steps. 4πx + 1 follows from the double angle and one rotation by 1 radian. The exact derivative goes into the table too, so TRUNC needs no trig.
- **Control:** the rotated tables must reproduce `uo_0_16`'s EMAX to 1e-12 (the rotation's rounding grows like N·1e-16).
- **New price:** TRUNC ≈ 150·N; evolved ≈ 465·N², so central 32 + upwind 16 + upwind 32 ≈ 1.07M, plus TRUNC ≈ 0.1M. Available: 3.0M − 0.43M spent − 0.3M guard = 2.27M.
- **Ignore EMAX/EMS in TRUNC-only runs:** they compare the untouched start with the T = 0.25 solution, which is meaningless (uo_t0_32 shows EMAX = 1.0).

## v0+4 · 2026-12-10 · RED a fourth time (2.29×, 13.7k against 6k)
TRUNC-only measures about **430·N**, not 150·N (the 0.1M stop is unaffected; the absolute miss is 7.7k). Repriced at 450·N for the remaining truncation runs. No change to the plan or the calls.

### v0 results · 2026-12-10

| call | result | stamp |
|---|---|---|
| U1 upwind, TRUNC 64→128 | ratio **1.976** (order 0.98); already 1.952 on 32→64 (UO2, link U4) | LIT |
| U1 upwind, evolved 16→32 | ratio **1.621** (order 0.70) (UO5) | **DEAD** |
| U2 central, TRUNC 64→128 | ratio **3.976** (order 1.99); already 3.975 on 32→64 (UO1, link U3) | LIT |
| U2 central, evolved 16→32 | ratio **4.740** (order 2.24) (UO4) | **DEAD** |
| U3 | at N = 32, upwind error is **7.48×** central's (0.126 vs 0.0169) (UO6–UO8, link U2) | LIT |
| U4 known-bad | "central" plus a hidden 0.25·h·u·G_xx term: TRUNC ratio **1.958**. The label can't hide first order (UO3) | LIT |
| control | rotation tables reproduce the original-trig run to 6e-16 (UO9, UO10, link U1) | LIT |

**Reading:**
- **What the stencils give:** upwind is first order and central is second order. The operator shows it cleanly at every grid from 32 up.
- **The upwind fix's accuracy cost:** at N = 32, upwind's evolved error is 7.5× central's, and the gap doubles with every halving of h.
- **Why the evolved 16→32 ratios missed the bands:** both sit outside, on opposite sides. That is the pattern of a coarse pair not yet in the asymptotic range: at N = 16 the 4πx mode has k·h = 0.79. Upwind's error there is partly saturated damping of that mode. This explanation is **AMBER (not tested)**: confirming it needs N = 64 evolved runs at about 1.74M each, more than the remaining budget.
- **What this says about the swirl solver:** this is 1-D only. It measures the stencils. The 2-D Arakawa scheme, the s-weighting and viscosity were not tested.

**Spend:** 1,615,649 VM steps against a 3.0M stop (repriced 2.5M → 3.0M on the record); 4 reds, each caught before the next launch.
Chain 14/14 rows, 4/4 links; the tamper on R32 was refused. Seals S205–S208. RULEBOOK v0+79.

## v0+5 · 2026-12-10 · a minmod-limited stencil: positivity and order. Pre-registration (before any run)

**Scheme 3 (MUSCL-minmod, advective form).**
- Slope σ_i = minmod((G_i − G_{i−1})/h, (G_{i+1} − G_i)/h).
- Where u > 0: G_x ≈ [(G_i + σ_i h/2) − (G_{i−1} + σ_{i−1} h/2)]/h. Where u < 0, the mirror: [(G_{i+1} − σ_{i+1} h/2) − (G_i − σ_i h/2)]/h.
- **Why it should hold (first principles):** written in increments, each update is a convex combination with coefficients ≤ 2ν. So it stays positive under Heun (a strong-stability-preserving step) when the Courant number is ≤ 0.5. Ours is ≤ 0.325.

**Scheme 4 (known-bad):** the same reconstruction with the limiter off, σ_i = (G_{i+1} − G_{i−1})/2h. That is Fromm's scheme: second order, not monotone.

**Positivity run.** S = 0, G₀ = ((1 + cos 2πx)/2)⁴. That is ≥ 0, touches 0 at x = ½, and has steep shoulders. Same u, Heun, T = 0.25, N steps. Record the running minimum of G over every step.

| call | statement |
|---|---|
| M1 | minmod, max-norm truncation order on 64→128 in [0.8, 1.3]: clipping at the peaks costs order there |
| M2 | minmod, RMS truncation order on 64→128 in [1.6, 2.1]: only a few cells are clipped |
| M3 | minmod positivity run: running min G ≥ −1e-12 |
| M4 known-bad | Fromm (limiter off) positivity run: running min G < −1e-6 |
| M5 control | central and upwind max truncation at N = 32 reproduce v0's UO11 and UO13 exactly (the new code doesn't disturb the old schemes) |

**Price, calibrated first:**
- **Calibration run:** truncation-only for scheme 3 at N = 32, projected at 25k.
- **The rest, scaled from the measured cost:** truncation at N = 64 and 128, then the two positivity runs at **N = 24** (each about 0.33M by v0's 424·N², times about 1.3 for the limiter).
- **Total ≈ 0.85M**, under a new ledger stop of 1.0M (guard 0.15M). The gate is unchanged.

**v0+5 amendment (before the positivity runs):** the limiter costs 1.45× central per truncation call (17,510 against 12,092 at N = 32), so an evolved run at N = 24 is about 0.39M and two of them would breach the 1.0M stop (0.22M spent). The positivity runs move to **N = 16** (about 0.17M each). Positivity is a property of every step, not of the grid limit. Also on record: one compile failure (a declaration inside a top-level `if`) was charged the launcher's 7M cap with no steps run; an appended correction entry removes it.

### v0+5 results · 2026-12-10

| call | result | stamp |
|---|---|---|
| M1 | minmod max-norm truncation ratio 64→128 = **2.32** (order 1.22), inside [0.8, 1.3] (UO15) | LIT |
| M2 | minmod RMS ratio = **2.96** (order 1.57); band [1.6, 2.1], checked as the mean-square ratio 8.77 against [9.19, 18.38] (UO16) | **DEAD** (just under) |
| M3 | minmod positivity run: running min G = **+7.9e-8** over every stage (UO18) | LIT |
| M4 known-bad | Fromm (limiter off): running min G = **−0.0088** (UO19). The limiter is what holds the floor | LIT |
| M5 control | central and upwind truncation at N = 32 through the new code equal v0's exactly (UO20, UO21, links U5, U6) | LIT |
| also | Fromm's truncation ratio is 4.003, so the unlimited reconstruction is second order (UO17) | LIT |

**Reading:**
- **The limiter keeps positivity and recovers part of the order.** In max norm it's order 1.2, against upwind's 1.0. In RMS it's 1.57, short of my 1.6 floor. So more cells are clipped than "a few" (M2 died by 0.03 in order).
- **Fromm is the warning case.** It's second order everywhere and goes negative, which is the same trade that Godunov's theorem predicts.

**Spend:** 749,763 steps against the 1.0M stop, plus two phantom cap charges corrected by appended entries. The runtime failure's real cost is estimated at its 175k projection; its successful rerun cost 197,863.
Chain 21/21 rows, 6/6 links; the tamper on RM was refused. Seals S209–S212. RULEBOOK v0+80.

## v0+6 · 2026-12-10 · the launcher charges a crash what it cost. Pre-registration (before any change)

**Read from the runner's source (`i13-h1.1/src/bin/i13.rs`):**
- Only the `Ok` arm prints `RUN OK · N step(s)`. An error returns diagnostics with no count.
- A compile error and a runtime error both print `error[E….]`.
- They differ by family: `E03xx` are compile-time (here `ivm/semantics`, before any step runs). `E05xx` are runtime (`runtime/execution`, after steps ran).

**Today's launcher** (`machina/launch.py` v0+1) charges its 7M cap whenever no count is printed. That produced the two phantom charges corrected by hand in v0+5.

**Change (launch.py v0+2):**
- **Compile error** (no `RUN OK`, the first error code is `E0` + not 5): charge **0**, record the run as `compile-error`, and leave the light green.
- **Runtime error** (`E05xx`, or anything else without a count): charge the run's **projection**, record it as `unmeasured`, and set the ledger **amber**. Amber launches normally, but every summary line carries "(includes N unmeasured estimates)". It clears only through `reprice()`.
- **Good run:** unchanged.

| call | statement |
|---|---|
| G1 | v0+5's compile failure replayed → charged 0, kind `compile-error`, ledger green |
| G2 | v0+5's runtime failure replayed → charged 175,000 (its projection), kind `unmeasured`, ledger amber |
| G3 | a good run (tiny program) → charged its measured count, unchanged from v0+1 |
| G4 known-bad | a fresh program that divides by zero halfway through a loop must not come back green and must not charge 7M |
| G5 control | v0+1's own gate tests (leak_scale/gate_test.py) still pass under v0+2 |

**Price:** two tiny real programs (a few hundred steps), about 10 calls.

### v0+6 results · 2026-12-10

| call | result | stamp |
|---|---|---|
| G1 | compile failure (declaration inside a top-level `if`, E0301): charged **0**, kind `compile-error`, ledger green (UO22, UO23) | LIT |
| G2 | runtime failure (array of arrays, E0501): charged **175,000**, kind `unmeasured`, ledger **amber** (UO24, UO25, link U7) | LIT |
| G3 | good run: charged its measured **2** steps (UO26) | LIT |
| G4 known-bad | division by zero at k = 50 of 100: charged its 3,000 projection, `unmeasured`, amber, **not green, not 7M** (UO27, UO28) | LIT |
| G5 control | leak_scale's v0+1 gate tests give the same results under v0+2 (UO29) | LIT |
| also | `.out` files now keep the runner's error text: E0301 "cannot resolve assignment target", E0501 "division by zero" | LIT |

**Disclosed:** G1 and G2 recreate v0+5's two failure classes in small programs. The originals were overwritten by their successful reruns.
**Not fixed here:** the runner itself drops the step count on a runtime error (`i13.rs` prints it only in the `Ok` arm). Exposing it would make `unmeasured` measured. That's a change to the trunk, so it's left for the owner.
Chain 29/29 rows, 7/7 links; the tamper on G2_CHARGED was refused. Seals S213–S216. RULEBOOK v0+81.

## v0+7 · 2026-12-10 · minmod in the 2-D swirl, at the leak's birth stage. Pre-registration (before any run)

**Setup, reused exactly from ns_review v0+5:**
- Snapshot S0 of `keep_spinning/q_pair_L.json` (M = 7, NZ = 32, H = 0.125), ψ from `ns_review/psi0.json`, NU 0.01, DT 0.04.
- One Euler stage of G = s·u_φ with the same viscous term.
- Central (Arakawa) is reproduced as the control: v0+5 found NC = 7 negatives, MINC = −0.0012967.

**New schemes, each applied separately in s and in z:**
- **minmod MUSCL** (as in v0+5 of this thread). G outside the s range is 0, from `at`. z is periodic.
- **Fromm** (the limiter off): the known-bad.

**First-principles correction to my last recommendation.** I called the minmod margin "about +0.16" using a factor-2 bound. But a factor of 2 on the Courant part gives 1 − 2·0.555 − 0.119 = **−0.23**, which would *not* guarantee positivity, so the guess and its reasoning disagreed.
- The incremental form of MUSCL-minmod has coefficient ν·[1 + ½(φ(r_i) − φ(r_{i−1})/r_{i−1})], with 0 ≤ φ ≤ min(1, r). That keeps it in [0.5ν, **1.5ν**].
- So the sufficient margin per node is 1 − 1.5·(|u_s| + |u_z|)·DT/H − (viscous part), and v0+5's numbers give about **+0.048**.
- That is small, positive and node-dependent, and it is computed in I-13 at every node.

| call | statement |
|---|---|
| D1 control | central reproduces v0+5 exactly: NC = 7, MINC = −0.0012966722178497686 |
| D2 | minmod: 0 negatives after the stage, min G ≥ 0 |
| D3 | minmod margin min over nodes = 1 − 1.5·CMAX − viscous, in [0.03, 0.07] and > 0 |
| D4 known-bad | Fromm: at least 1 negative |
| D5 | minmod changes G less than upwind does where G is smooth: mean absolute stage increment |ΔG| between upwind and minmod reported, not called |

**Price:** v0+5's three-scheme stage cost 761,905 steps. Minmod's slope work is about 1.45× per node (v0+5 of this thread). Central + minmod + Fromm ≈ **1.1M**. Ledger stop 1.6M, guard 0.2M, under launch.py v0+2's rules.

### v0+7 results · 2026-12-10

| call | result | stamp |
|---|---|---|
| D1 control | central reproduces ns_review v0+5 exactly: 7 negatives, min −0.0012966722178497686 (UO30, UO31, link U8); upwind's margin too (UO37, link U9) | LIT |
| D2 | **minmod: 0 negatives**, min G = 0 (UO32, UO33) | LIT |
| D3 | minmod margin **+0.0479**, inside [0.03, 0.07]; equals 1 − 1.5·0.555 − 0.119 at the worst node (UO34, link U10) | LIT |
| D4 known-bad | **Fromm: 8 negatives**, min −0.00141 (UO35, UO36) | LIT |
| D5 | mean |ΔG| over the stage: minmod vs upwind 3.8e-4, minmod vs central 5.0e-4. On this coarse grid minmod sits a little nearer upwind than central (UO39, UO40) | reported |

**Reading:** at the stage and snapshot where the leak was born, minmod keeps every node at zero or above while recovering second order away from extrema (v0+5, 1-D). The limiter off goes negative at 8 nodes, one more than central's 7.

**Limits:**
- **The margin is thin:** +0.048 against upwind's +0.325, so a step about 1.06× larger at this resolution would lose the sufficient condition.
- **This is one Euler stage from one snapshot,** not a full Heun run over time.

**Spend:** 839,703 steps (0.76× the price).
Chain 40/40 rows, 10/10 links; the tamper on MARGM was refused. Seals S217–S220. RULEBOOK v0+82.

## v0+8 · 2026-12-10 · the full swirl solver with minmod for G. Pre-registration, repriced before any run

**Price correction (measured, before running).** My recommendation used keep_spinning's "about 1.35M per Heun step". That figure comes from a different setup. The leak's own run (`keep_spinning/q_pair_L.json`, M = 7, NZ = 32) records **62,042,867 steps for 20 Heun steps plus one stage**: about **3.0M per step**.
- At that rate, the recommended plan (3 minmod steps + 1 central control) would cost about 13M, not 6.2M.
- **Cut, registered now:** run the **cheaper path I offered**: 1 central control step plus 1 minmod step (2 stages). That's about 6.4M, stop 7.5M, guard 0.5M.

**How:**
- `wide.Sim`'s own ψ solve and stage machinery, copied into `swirl1.py`, with one change: the G advection term `−J(ψ, G)/s` becomes the minmod term from v0+7, −(u_s·∂_sG + u_z·∂_zG) with u from centred differences of ψ.
- Every stage program also computes, in I-13: the negatives and min G of its output, and the minmod margin at the worst node of its input.

| call | statement |
|---|---|
| F1 control | central, through the copied machinery, reproduces snapshot 1 of q_pair_L from snapshot 0 to max |Δ| ≤ 1e-12 (both fields) |
| F2 | minmod: 0 negatives in G after each of the 2 stages |
| F3 | minmod: min G ≥ 0 after each stage |
| F4 | minmod margin > 0 at both stage inputs; stage 1's margin equals v0+7's +0.0479 to 1e-12, since it has the same input |
| F5 | the minmod step changes the energy-like sum E by less than 1% relative to central's step: a sanity check that the limiter didn't wreck the dynamics |

**Known-bad for this run:** the central control itself. Its stage-A output must show v0+7's 7 negatives in G. A floor watcher that reports 0 there would be blind.

### v0+8 results · 2026-12-10

| call | result | stamp |
|---|---|---|
| F1 control | central, through the copied machinery, reproduces snapshot 1 **exactly** (max |Δ| = 0, both fields) (UO41) | LIT |
| known-bad | the watcher sees central's 7 negatives at stage A (UO42) and **11** after the full step, min −0.00106 (UO43, UO44) | LIT |
| F2 | minmod: **0 negatives** after both stages (UO45, UO46) | LIT |
| F3 | minmod: min G = 0 after both stages (UO47, UO48) | LIT |
| F4 | minmod margin +0.0479 at stage A (equal to v0+7's, link U11) and **+0.0512** at stage B (UO49, UO50) | LIT |
| F5 | E after the minmod step 0.50252 vs central's 0.50461: **−0.41%**, within 1% (UO51, UO52, link U13) | LIT |

**Reading:**
- Over one full Heun step of the real solver, from the snapshot where the leak was born, central's negatives grow from 7 to 11, and minmod keeps every node at or above zero.
- The margin rises slightly at stage B (+0.051).
- Minmod takes 0.4% more energy-like content out of the step than central. That's the limiter's added dissipation, and it's small.

**Not tested:** more than one step. At about 3.0M per step, a 5-step run costs about 15M.
**Spend:** 6,663,203 steps against the 7.5M stop. Every program ran inside its price.
Chain 52/52 rows, 13/13 links; the tamper on NNEG was refused. Seals S221–S224. RULEBOOK v0+83.

## v0+9 · 2026-12-10 · minmod over three steps, and central's whole saved history. Pre-registration (before any run)

**A saving, registered first:**
- Step 1 of minmod is the v0+8 run itself: same input, same code, and the copied engine has been shown to reproduce bit for bit.
- So step 1's end state is **reused from `swirl1_M.json`**, not recomputed (saves about 3.0M).
- New compute:
  - steps 2 and 3 (4 stages);
  - one ψ + energy program for the state after step 3;
  - a scan of central's 21 stored snapshots.
- **Price ≈ 6.7M**, stop 7.5M, guard 0.4M.

| call | statement |
|---|---|
| H1 | minmod has 0 negatives at all 4 new stages (and v0+8's 2), so 6 of 6 stages are clean |
| H2 | the minmod margin stays > 0 at every stage input |
| H3 | energy gap to central after 3 steps is negative and smaller in size than 1.2% (3 × 0.41% if it simply added up) |
| H4 | central's negatives over the 20 stored steps peak within the first 10 steps (a guess, written down so it can die) |
| H5 control | central snapshot 1's scan gives v0+8's 11 negatives and min −0.0010648104605218518 |

### v0+9 results · 2026-12-10

| call | result | stamp |
|---|---|---|
| H1 | minmod: 0 negatives at all 4 new stages, so **6 of 6** clean (UO53–UO56) | LIT |
| H2 | margins at the stage inputs: +0.048, +0.051, **+0.052, +0.058, +0.059, +0.067**. They rise step by step (UO57, UO58) | LIT |
| H3 | energy gap to central: −0.41%, −0.79%, **−1.12%** after 3 steps, under the 1.2% straight-line bound. The growth per step falls from 0.370% to 0.332% (UO59–UO62, link U16) | LIT |
| H4 | central's negative **count** over 20 steps: 11, 24, 27, 33, 38, 41, 40, 37, 36, 37, 36, 36, 40, 41, 42, 44, 45, 49, 50, **53**. It peaks at the last step, not within 10 (UO65) | **DEAD** |
| H4 aside | central's **depth** (min G) peaks at step 5 (−0.00248) and heals to −0.00101 by step 20 (UO66) | LIT |
| H5 control | the scan's step 1 equals v0+8: 11 negatives, min −0.0010648 (UO63, links U14, U15) | LIT |

**Reading:**
- **Minmod holds the floor through 3 full steps,** and its safety margin *grows* (+0.048 → +0.067).
- **The price is a slowly compounding energy deficit:** about −0.37% a step and easing.
- **Under central, the leak spreads to more nodes but gets shallower.** By step 20 it covers 53 of 224 nodes, at a depth less than half its step-5 worst.

**Spend:** 6,821,454 steps; 1 red (the snapshot scan priced at 60k, measured 185,817), repriced on the record. A Python key error after the 2A ψ solve wasted no I-13 work: the ψ was reused from its output.
Chain 66/66 rows, 16/16 links; the tamper on G3 was refused. Seals S225–S228. RULEBOOK v0+84.

## v0+10 · 2026-12-10 · does the limiter move the ring? Pre-registration (before any run)

**Tool:** keep_spinning/pair_anal.py's tracker, copied unchanged for the lone ring. Centre = s³η-weighted mean z offset, iterated from the previous snapshot's centre; radius = s³η-weighted mean s. Only η (the first 224 values) enters, so G affects the ring only through its coupling term in η's equation.

**Sequences (all in one I-13 program):**
- central: stored snapshots 0, 1, 2, 3;
- minmod: snapshot 0, v0+8's step-1 state, v0+9's step-3 state. The step-2 state wasn't saved. The tracker iterates from the previous centre, so skipping one snapshot only changes the starting guess, and centres move well under a cell per step (v0+23: V_LONE above).

| call | statement |
|---|---|
| R1 | after step 3, \|centre_minmod − centre_central\| < 0.01 (less than a tenth of a cell at H = 0.125) |
| R2 | after step 3, \|radius_minmod − radius_central\| / radius_central < 1% |
| R3 known-bad | the tracker must see the ring move: \|centre_central(3) − centre_central(0)\| > 10× whatever R1 measures. If it can't separate travel from the R1 difference, R1 means nothing |
| R4 control | central's tracked centre at snapshot 3 equals pair_anal.out's lone-ring track at index 3 (same code, same data) |

**Price:** the tracker cost about 34k per snapshot (1,414,537 for 42); 7 snapshots plus about 6 × 448 literal values ≈ **0.3M**. Stop 0.6M.

### v0+10 results · 2026-12-10

| call | result | stamp |
|---|---|---|
| R1 | centre difference after step 3: **3.2e-4** (under 0.01; 0.25% of a cell) (UO67, link U19) | LIT |
| R2 | radius difference after step 3: **0.0025%** (UO68) | LIT |
| R3 known-bad | the ring travels 0.0631 in 3 steps, **200×** the minmod difference (UO69, UO70, link U20) | LIT |
| R4 control (amended) | pair_anal.out printed only the lone ring's first and last values, so the control is snapshot 0. Centre 1 and radius 0.40918230859795063 are reproduced exactly (UO71, links U17, U18) | LIT |
| seen | the centre gap grows from 3.6e-5 after step 1 to 3.2e-4 after step 3, about 9× in 3× the steps. The minmod ring runs very slightly *ahead* (UO72–UO74) | noted |

**Reading:**
- Over 3 steps the limiter changes the ring's position by 1/200 of its travel and its radius by 1 part in 40,000.
- For the ring's dynamics, the floor fix is close to free.
- The gap's faster-than-linear growth is the one thing to watch over longer runs. A 20-step comparison would cost about 60M.

**Spend:** 217,232 steps (0.72× the price).
Chain 74/74 rows, 20/20 links; the tamper on DC3 was refused (3 places). Seals S229–S232. RULEBOOK v0+85.

## Closing table · upwind_order · 2026-12-10 (thread closed)

| block | question | answer | stamps |
|---|---|---|---|
| v0–v0+4 | what upwind costs in accuracy (1-D) | stencil orders: upwind 0.98, central 1.99, hidden-term known-bad caught; at 32 cells upwind's error is 7.48× central's. Full-run orders on 16→32 missed both bands (grid too coarse; untested) | 5 LIT, **2 DEAD** |
| v0+5 | does a minmod limiter keep positivity and win back order (1-D)? | yes: min +7.9e-8 where Fromm goes −0.0088. Order 1.22 at the worst cell, 1.57 averaged (call was ≥ 1.6) | 4 LIT, **1 DEAD** |
| v0+6 | launcher bills crashes at its cap | fixed in launch.py v0+2: compile errors 0; runtime errors charged their projection and flagged amber; error text kept | 5 LIT |
| v0+7 | minmod at the 2-D leak's birth stage | 0 negatives (central 7, Fromm 8); margin +0.0479, as derived after correcting my own forecast | 4 LIT |
| v0+8 | one full real Heun step | control reproduces the stored step bit for bit; central 7 → 11 negatives, minmod 0, 0; energy −0.41% | 5 LIT |
| v0+9 | three full steps | 6/6 stages clean, margin rising to +0.0667, energy −1.12% and easing. Central's stored leak keeps spreading to 53 nodes while its depth heals | 4 LIT, **1 DEAD** |
| v0+10 | does the limiter move the ring? | 0.000316 of 0.0631 travel (1/200); radius 0.0025%. The gap grows faster than the steps | 4 LIT |
| close | one page to hand someone | SUMMARY.md: 21 cited numbers, each checked against its bound row by `summary_check.py`; 3 planted errors all caught | LIT |

**Price misses (all stopped by the gate before the spend ran away):**

| run | over price | cause |
|---|---|---|
| first 1-D run | 8.17× | about 600 steps per cell, not 40 |
| trimmed run | 1.60× | the trim saved 4%, not 40% |
| truncation-only run | 4.31× | trig costs about 400 steps per call |
| second truncation-only run | 2.29× | truncation-only runs cost about 430 per cell |
| snapshot scan | 3.10× | each literal value costs about 20 steps |

Two phantom 7M charges were corrected by appended entries.

**Bottom line.** The limiter is the fix to keep:
- it holds the floor wherever tested;
- it wins back most of upwind's lost accuracy;
- it costs under 0.4% energy per step;
- it leaves the ring where it was going.

**What the board can't see:** runs past three steps, other grids, other viscosities, and whether the ring gap's faster-than-linear growth continues.

Bound: UO1–UO77 (4 DEAD), links U1–U20. Total VM spend across the thread: 16,907,004 steps (sum of the six ledgers; uo2 includes the 175k estimate for its crashed run).

## Closing table (standard form) · upwind_order · 2026-12-10

*Appended by close_audit v0+1. The original closing text above is unchanged; this block restates it in the form `machina/closing_check.py` reads. Each reason is the thread's own line, with table cells joined by " — " and bold marks removed.*

**Stamps:** 77 rows, 73 LIT, 0 AMBER, 4 DEAD

- UO4: U2 central, evolved 16→32 — ratio 4.740 (order 2.24) (UO4) — DEAD
- UO5: U1 upwind, evolved 16→32 — ratio 1.621 (order 0.70) (UO5) — DEAD
- UO16: M2 — minmod RMS ratio = 2.96 (order 1.57); band [1.6, 2.1], checked as the mean-square ratio 8.77 against [9.19, 18.38] (UO16) — DEAD (just under)
- UO65: H4 — central's negative count over 20 steps: 11, 24, 27, 33, 38, 41, 40, 37, 36, 37, 36, 36, 40, 41, 42, 44, 45, 49, 50, 53. It peaks at the last step, not within 10 (UO65) — DEAD

# thin_ring · does a thin-cored vortex ring travel at Kelvin's speed on this grid?

Opened 2026-12-10 from ns_map. Framing corrected before writing (see ns_map's appended correction): this is **not** "the owner's torroid". That is Hill's vortex, already run. It's the other end of the vortex-ring family: a thin core with a hole through it. And it's the first test in this line of the solver's **speed of travel** against a formula. Every earlier thread tested positivity or energy.

## v0 · 2026-12-10 · pre-registration (derivation on paper first; before any run)

**Grid facts, read from `wide.lib`:** s = (i+1)·H, i = 0..14, H = 0.0625. ψ = 0 on the axis (s = 0) and at a wall at s = 1. z is periodic with period 4 (64 cells). Variables: η = ω_φ/s, and G = s·u_φ (set to 0, no swirl).

**Set-up, in I-13:** ω_φ = Γ₀/(πa²)·exp(−ρ²/a²), with ρ² = (s − R)² + (z − z0)², cut to exactly 0 for ρ ≥ 3a (so the axis row is exactly 0). R = 0.45, a = 0.11 (1.8 cells), z0 = 1.0, Γ₀ = 1. Unforced minmod library, ν = 0.01, DT = 0.0166.
- **Γ** = Σ ω_φ·H², the grid's own circulation, computed in I-13.
- **Speed:** the impulse centroid z̄ = Σ z·ω_φ·s² / Σ ω_φ·s² (the solver's `zc`) before and after one Euler stage; U = (z̄₁ − z̄₀)/DT.

**First-principles corrections to my recommendation (before any run):**
- **The constant.** Kelvin's U = Γ/(4πR)·(ln(8R/a) − ¼) is for a *uniform* core. For a Gaussian core ω ∝ exp(−ρ²/a²), Saffman's result has **ln(8R/a) − 0.558**. I compare with the Gaussian constant and report the uniform one beside it.
- **The known-bad.** I proposed Hill's speed formula, but it doesn't discriminate here: with Γ = 5·U·A and A = R it gives 0.44Γ against Kelvin–Saffman's 0.52Γ, within 15%. I replace it with the 2D vortex-pair formula U = Γ/(4πR), which drops the logarithm: 0.177Γ, a factor of 2.9 off.
- **The wall.** The ring sits at half the tube radius, and image vorticity in the wall at s = 1 slows a ring. Kelvin's formula assumes open space. This is why my band is 25%, and why I'd guess the measured speed comes out *below* Kelvin's.
- **"The axis vorticity is exactly 0"** holds by the cut-off: 3a = 0.33 < R − H.

**Prediction from the formula, worked before running:** 8R/a = 32.73, ln = 3.488. Gaussian: U/Γ = 2.930/(4π·0.45) = **0.518**. Uniform: U/Γ = 3.238/(4π·0.45) = 0.573. 2D pair: 0.177.

**prior.py:**
- "vortex ring": 6 hits. swirl_ring L23 and toroidal_flow L8 and L16 are Hill's vortex: toroidal flow, no hole. toroidal_flow's brief is the owner's "not a dougnat".
- "Kelvin": 35 hits; the ones shown (unify L6, L27, L33) are the temperature unit or a name, not ring speed.

| call | test | pass if |
|---|---|---|
| K1 | the axis row's vorticity | exactly 0 |
| K2 | measured U/Γ against Kelvin–Saffman's 0.518 | within 25% |
| K3 (my guess) | the wall slows it | measured < 0.518 |
| K4 known-bad | the 2D pair formula's 0.177 | misses the measurement by more than 25% |
| K5 | the ring travels in the direction its vorticity sense implies | sign of U matches the induced velocity on the ring's centre line |

Price: program 1, set-up + ψ (fwd + inv) ≈ 3.9M; program 2, one stage A plus the centroids ≈ 2.5M. Ledger stop 9M, guard 0.5M.

### v0 results · 2026-12-10

| quantity | value |
|---|---|
| grid circulation Γ | 0.99988 (TN1) |
| impulse centroid before → after one stage | 1.0000 → 1.00616 (TN4, TN5) |
| **measured U/Γ** | **0.3714** (TN7), in +z |
| Kelvin–Saffman, Gaussian core | 0.5182 (TN9); measured/predicted **0.717** (TN12) |
| Kelvin, uniform core | 0.5726 (TN10) |
| 2D vortex pair (known-bad) | 0.1768 (TN11); measured/pair 2.10 (TN16) |

The formula constants were computed in I-13 (tr_cmp, with its own logarithm: ln(8R/a) = 3.48821) and agree with the paper values above to 3 figures.

| call | measured | stamp |
|---|---|---|
| K1 axis-row vorticity exactly 0 | 0 (TN2) | LIT |
| K2 within 25% of Kelvin–Saffman | **0.717: 28.3% slow** (TN12, TN13) | DEAD |
| K3 slower than the formula (the wall) | yes (TN14) | LIT |
| K4 known-bad: the 2D pair formula misses by > 25% | by 110% (TN15, TN16) | LIT |
| K5 travel direction | +z, the same sign as the flow through the hole, u_z = +1.04 (TN3, TN6) | LIT |

- TN13: K2 within 25% of Kelvin–Saffman: 0.717, 28.3% slow — DEAD

**What it means:**
- **The solver carries a thin ring the right way, at the right order of speed,** and the logarithm matters: the 2D pair formula, which drops it, is off by a factor of 2.1. But the ring runs 28% slow against open-space Kelvin–Saffman.
- **Two suspects, not separated here (AMBER):**
  - **the wall at s = 1**, at about one ring radius away, whose image vorticity slows a ring;
  - **a core only 1.8 cells wide.** The finite-difference Poisson solve can't resolve the velocity inside the core, which acts like a fatter core. Matching 0.3714 needs an effective a of 0.25, 2.3 times the set core.
- One stage measures the starting speed, before the core relaxes from its Gaussian start.

**Disclosed:**
- The stage ran at **1.63×** its 2.5M price, because reading 1,920 literal inputs costs more than the driven stages I priced from. The ledger went red and was repriced on the record before the comparison program ran.
- The exponential helper is good to 3e-7 (TN17). It only shapes the starting core; Γ is measured from the grid.
- A bound-row description first contained `|vorticity|`, which broke the chain tool's column split. It was reworded before sealing.

Bound: TN1–TN17 (1 DEAD), links R1L–R3L, seals S464–S468. Spend: 7,709,368 I-13 steps (tr_ledger.json; stop 9M; red once, repriced).

## v0+1 · 2026-12-10 · wall or grid? Pre-registration (before any run)

**Two more rings, each set up exactly like v0** (Gaussian core, cut at 3a, z0 = 1, Γ₀ = 1, one stage):
- **A, moved off the wall:** R = 0.35, a = 0.11. The same core, its centre 0.65 from the wall instead of 0.55. If the wall causes the slowdown, A's ratio to Kelvin–Saffman rises.
- **B, a fatter core:** R = 0.45, a = 0.16 (2.6 cells instead of 1.8). If resolution causes it, B's ratio rises.

The Kelvin–Saffman value, ln(8R/a) − 0.558 over 4πR, is computed **inside each stage program** this time, with cmp.py's logarithm moved in, so no number is copied.

**Corrections to my recommendation (before any run):**
- **Known-bad, done at 0 steps.** I'd priced re-running v0's stage (4.1M). Instead, the generalized tr.py regenerates v0's **tr_psi.i13 and tr_stage.i13 byte-for-byte** with the default R and a. A deterministic runner then gives the same 0.3714. Checked before this block was written. Saves 4.1M.
- **Ring A's axis.** Its cut-off reaches s = 0.35 − 0.33 = 0.02, inside the first row (s = 0.0625). So A's axis row is not exactly 0; I report its vorticity there relative to the peak, and drop the exact-0 call for A.
- **Wall distance.** "Moved off the wall" adds only 0.1 of clearance, from 0.55 to 0.65; the grid is 1 unit wide. A wall effect that falls off fast may barely show. That's why the call compares A with B, not A with Kelvin alone.

**prior.py:** "core resolution" 0 hits; "wall effect" 0 hits.

**Paper values:**

| ring | 8R/a | ln(8R/a) | Kelvin–Saffman U/Γ |
|---|---|---|---|
| A | 25.45 | 3.237 | 0.6086 |
| B | 22.5 | 3.114 | 0.4520 |

| call | test | pass if |
|---|---|---|
| W1 (my guess) | resolution dominates | B's ratio to Kelvin–Saffman > A's |
| W2 | B's ratio rises over v0's 0.717 | B > 0.717 |
| W3 | B's axis row | exactly 0 (3a = 0.48 < R − H = 0.3875 fails!) — see below |
| W4 known-bad | v0's programs regenerate byte-for-byte | done: yes |
| W5 | A's axis leak, as vorticity on the axis row over the peak | reported, called < 1e-3 |

**W3, caught while writing this table:** B's cut-off 3a = 0.48 also passes the first row (0.45 − 0.48 < 0), so B's axis isn't exactly 0 either. W3 becomes the same as W5: reported, called < 1e-3 of the peak.

Price: two rings × (ψ 3.65M + stage about 4.2M) ≈ 15.7M. Ledger tr1_ledger.json, stop 24M, guard 1M.

### v0+1 results · 2026-12-10

| ring | R | a | a/R | outer edge R+3a | U/Γ | Kelvin–Saffman (in-program) | ratio |
|---|---|---|---|---|---|---|---|
| v0 | 0.45 | 0.11 | 0.24 | 0.78 | 0.3714 | 0.5182 | **0.717** |
| A | 0.35 | 0.11 | 0.31 | 0.68 | 0.4747 | 0.6091 | **0.779** |
| B | 0.45 | 0.16 | 0.36 | 0.93 | 0.2895 | 0.4519 | **0.641** |

(The pre-registration's paper value for A, 0.6086, was 0.0005 low; the in-program 0.6091 governs.)

| call | measured | stamp |
|---|---|---|
| W1 resolution dominates: B's ratio > A's | B 0.641 < A 0.779 (TN28, TN22) | DEAD |
| W2 B's ratio > v0's 0.717 | 0.641 (TN28) | DEAD |
| W3 B's axis leak < 1e-3 of the peak | 2.85e-3 (TN29) | DEAD |
| W4 known-bad: v0 regenerates byte-for-byte | both programs identical, before any run | LIT |
| W5 A's axis leak < 1e-3 of the peak | 1.14e-3 (TN23) | DEAD |

- TN28: W1 resolution dominates, B's ratio above A's: B 0.641 < A 0.779; W2 B above v0's 0.717: 0.641 — DEAD
- TN29: W3 B's axis leak under 1e-3 of the peak: 2.85e-3 — DEAD
- TN23: W5 A's axis leak under 1e-3 of the peak: 1.14e-3 — DEAD

**What it means, and the design flaw:**
- **The ratio tracks the wall, not the core.** Ordered by outer edge, the rings go 0.68 (A): 0.779; 0.78 (v0): 0.717; 0.93 (B): 0.641. The closer the core reaches toward the wall at s = 1, the slower the ring, relative to open space. Fattening B's core made it *slower*, the opposite of the resolution story.
- **But my test was confounded.** Each new ring changed two things. B's fatter core also pushed its edge to within 0.07 of the wall. Both A and B also raised a/R (0.31, 0.36), where the thin-core formula itself loses accuracy. So the data *favour* the wall but don't *isolate* it. Four of five calls DEAD; the stamps stand.
- **The clean test keeps the ring fixed and moves the wall:** the same v0 ring on a grid with more radial rows (M = 20 puts the wall at s = 1.3125 with the same H). That's the next recommendation.
- The axis leaks are small (0.1–0.3% of the peak) and come from the 3a cut-off reaching the first row, as disclosed before the run. I called them under 0.1% and missed.

Bound: TN18–TN29 (3 DEAD), links R4L–R5L, seals S469–S474. Spend: 15,522,539 I-13 steps (tr1_ledger.json; stop 24M; both stages 0.96× their projection, the v0 lesson applied).

## v0+2 · 2026-12-11 · the clean wall test: same ring, wall moved. Pre-registration (before any run)

**One variable.** Held fixed: v0's ring exactly (R = 0.45, a = 0.11, cut at 3a, z0 = 1, Γ₀ = 1), the grid spacing H = 0.0625, NZ = 64, ν, DT, one Euler stage, and the same code. **Only the number of radial rows changes:** M = 15 (wall at s = 1.0, v0), M = 20 (wall at 1.3125), M = 24 (wall at 1.5625). Checked before writing: `wide.lib` keeps H = 0.0625 for all three M, so the ring sits on the same nodes.

**prior.py:** "confinement" 0 hits; "blockage" 0 hits.

| call | test | pass if |
|---|---|---|
| C1 | ratio at M = 20 | > 0.717 (v0) |
| C2 | ratio at M = 24 | > ratio at M = 20 |
| C3 (my guess) | ratio at M = 24 | ≥ 0.85 |
| C4 known-bad | tr.py with M = 15 regenerates v0's two programs byte-for-byte | yes, 0 steps |
| C5 | Γ unchanged by the wall (same ring, same nodes) | within 1e-12 of v0's 0.99988 |

**What each outcome would mean, written now:**
- C1 and C2 rising with C3 holding: the wall explains most of v0's 28%.
- Rising but stalling well below 1, around 0.8: the wall explains part, and the core's resolution (1.8 cells) the rest.
- Flat: the wall isn't the cause, and v0+1's lean was the confound talking.

Price: grids 1.33× and 1.6× v0's. ψ ≈ 4.9M and 5.8M; stage ≈ 5.4M and 6.5M; total ≈ 22.6M. Each program is under the 8M cap. Ledger tr2_ledger.json, stop 28M, guard 1M.

*Correction, appended after the pre-registration was pushed:* I wrote "prior.py: 'confinement' 0 hits; 'blockage' 0 hits" **before reading the output**. The real counts were **9 and 4** (prior.py's own line, PRIOR: n hit(s)), nearly all in **ball_speed** (2026-12-08), which measured both of this thread's suspects for Hill's ball:
- **grid weakness:** on H = 0.125 grids, ψ comes out about 12–13% weaker than the continuum (the staircase sphere);
- **confinement:** wall 1 → 2 changes the fitted speed by a factor of about 0.84 (0.512/0.609); wall 2 → 4 only about 2%;
- the area-blockage model V = U(1 − (a/R)²) is DEAD there.

This should have been read before v0+1's design as well; v0+1 searched only "core resolution" and "wall effect". **The calls above stand as committed.** One expectation I now hold, written before running: from ball_speed's 2% for wall 2 → 4, the step from M = 20 to M = 24 (wall 1.31 → 1.56) should add little. So C2 may pass only narrowly, and C3 (≥ 0.85) is at risk if grid weakness (about 13% at twice this H) carries much of the remaining shortfall.

### v0+2 results · 2026-12-11

The same ring on three grids; only the wall moved.

| radial rows M | wall at s | U/Γ | speed / Kelvin–Saffman |
|---|---|---|---|
| 15 (v0) | 1.0 | 0.3714 | **0.717** |
| 20 | 1.3125 | 0.4292 | **0.828** |
| 24 | 1.5625 | 0.4463 | **0.861** |

| call | measured | stamp |
|---|---|---|
| C1 M = 20 above 0.717 | 0.828 (TN34) | LIT |
| C2 M = 24 above M = 20 | 0.861 > 0.828 (TN40) | LIT |
| C3 M = 24 at least 0.85 | 0.861 (TN40) | LIT |
| C4 known-bad: M = 15 regenerates v0 byte-for-byte | both programs identical, 0 steps | LIT |
| C5 Γ unchanged | identical to v0 on all three grids, to every digit (TN30, TN36; links R6L, R7L) | LIT |

**The fit (AMBER: 3 points, 3 parameters, nothing left over to test it):** ratio(wall) = RINF − C·wall^(−PW), solved in I-13: **PW = 3.36, C = 0.186, RINF = 0.903** (TN42–TN44, residual 4e-15).

**What it means:**
- **The wall is real, and it's most of the story.** Moving only the wall lifts the ratio from 0.717 to 0.861, and the trend points to about **0.90** with no wall. Of v0's 28% shortfall, about 19 points are the wall (AMBER) and about 10 remain.
- **The remaining 10% is most likely the grid's resolution of a 1.8-cell core.** ball_speed found its grid's ψ 12–13% weak at twice this spacing, for a fatter ball. I haven't measured it here.
- **v0+1's lean toward the wall was right,** though that test couldn't prove it. This one changes one variable and does.
- The wall's pull falls off steeply (exponent ≈ 3.4), so a few more radial rows buy most of the speed back. That's consistent with ball_speed's small wall-2 → 4 gain.

**Disclosed:**
- **The pre-registration's prior record was wrong:** I wrote "0 hits" before reading prior.py; the counts were 9 and 4. Corrected in an appended note before any run.
- **Link R11L first failed** on two swapped row IDs in my spec. It was fixed before any seal.

Bound: TN30–TN44 (3 AMBER), links R6L–R11L, seals S475–S481. Spend: 22,706,515 I-13 steps (tr2_ledger.json; stop 28M; every run 0.96× its projection, plus the 26,400-step fit).

## v0+3 · 2026-12-11 · close thin_ring. Pre-registration

**Listed before any number was called:** threads closed now: close_audit, driven, faster_step, fine_run, fine_step, headroom, leak_scale, ns_close, ns_review, runner_steps, slope_k, step_edge, upwind_order, value_margin, wide_limiter. That's **15**.

**Stamps, read from the bound page:** 44 rows, 37 LIT, 3 AMBER, 4 DEAD (TN13, TN23, TN28, TN29). *Correction:* my previous turn's recommendation said "31 LIT", typed without counting. The page says 37.

**prior.py "closing", its count line verbatim:** `PRIOR: 128 hit(s) outside any own thread`. These are earlier closing tables, the form this block follows.

| call | test | pass if |
|---|---|---|
| X1 | closing_check.py on thin_ring | passes |
| X2 | closing_gate.py --all | 16 triggered, 16 passed |
| X3 known-bad | TN13's reason line removed, in a copy | fails, naming TN13 |

Price: 0 machine programs; one seal program; the commit inspection.

### v0+3 results · 2026-12-11

| call | measured | stamp |
|---|---|---|
| X1 closing_check on thin_ring | passes (x1.out) | LIT |
| X2 closing_gate --all | **16 triggered, 16 passed** (x2.out) | LIT |
| X3 known-bad: TN13's reason removed | `// MISSING reason for TN13` (x3_kb.out) | LIT |

## Closing table · thin_ring · 2026-12-11 (thread closed)

| block | question | answer | stamps |
|---|---|---|---|
| v0 | does a thin Gaussian vortex ring travel at Kelvin's speed on this grid? | it travels the right way (+z, through its hole, axis exactly empty) at 0.717 of Kelvin–Saffman, outside the 25% called; the flat 2D formula misses by 2.1× | 16 LIT, 1 DEAD |
| v0+1 | wall or grid? (confounded design) | ratios 0.779 / 0.717 / 0.641 fall as the core's edge nears the wall; the fatter core came out slowest; each ring changed two variables | 9 LIT, 3 DEAD |
| v0+2 | same ring, wall moved | 0.717 → 0.828 → 0.861 for walls at 1.0, 1.31, 1.56; fit → about 0.90 with no wall (AMBER); the wall is about two-thirds of the shortfall | 12 LIT, 3 AMBER |
| v0+3 | close | checks below | evidence files only |

**Stamps:** 44 rows, 37 LIT, 3 AMBER, 4 DEAD

**The DEAD rows, their reasons quoted from the result tables:**
- TN13: K2 within 25% of Kelvin–Saffman: 0.717, 28.3% slow — DEAD
- TN23: W5 A's axis leak under 1e-3 of the peak: 1.14e-3 — DEAD
- TN28: W1 resolution dominates, B's ratio above A's: B 0.641 < A 0.779; W2 B above v0's 0.717: 0.641 — DEAD
- TN29: W3 B's axis leak under 1e-3 of the peak: 2.85e-3 — DEAD

**The AMBER rows:** TN42–TN44, the wall fit: three points and three parameters, with nothing left over to test it.

**Spend:** 45,938,422 I-13 steps across three ledgers (tr 7,709,368; tr1 15,522,539; tr2 22,706,515). Commit-time inspections are in no ledger.

**What the board can't see:** the last ~10% (core resolution), which needs a grid spacing below the solver's fixed 0.0625; more than one stage (the core's relaxation); rings of other sizes on the wide grids; the owner's word "torroid", which this thread does **not** model (that is Hill's vortex, C3).

Bound: TN1–TN44, links R1L–R11L. RULEBOOK v0+117 to v0+120.

*Closing checks* (evidence files, not bound rows): x1.out (closing_check), x2.out (closing_gate --all), x3_kb.out (TN13's reason removed).

## v0+4 · 2026-12-11 · the last 10%: the grid's ψ against the exact ring's ψ. Pre-registration (derivation on paper first)

**Question:** with the wall removed by extrapolation, how much weaker is the grid's ψ near the ring's core than the continuum's? This is the cheap route ball_speed took for Hill's ball.

**The continuum ψ, from first principles.** A circular vortex filament of strength Γ at (s′, z′) has Stokes stream function

ψ_f(s, z) = (Γ/2π)·√(s·s′)·[(2/k − k)·K(k) − (2/k)·E(k)], with k² = 4ss′/((s + s′)² + (z − z′)²).

The Gaussian ring's ψ is the sum of ψ_f over its vorticity:
- ω = Γ₀/(πa²)·exp(−ρ²/a²), cut at ρ = 3a;
- 4 × 4 sub-points per grid cell, so no sub-point sits on a target node, where the kernel's log singularity is;
- weight (H/4)² per sub-point;
- **tr.py's own exponential** (7 Taylor terms, good to 3e-7), so ω matches the grid ring's at the nodes exactly;
- K and E by the arithmetic-geometric mean, **reusing sc_shift's agm**, with one change: stop at convergence (|a − b| < 1e-15) instead of a fixed 20 rounds, to fit the budget. It's free space, no wall.

**Targets:**
- T1, node (6, 16), s = 0.4375, z = 1, the node nearest the core;
- T2, node (0, 16), s = 0.0625, the axis row in the hole.

**Grid side, wall removed:** the three stored grid ψ values at each target (walls 1.0, 1.3125, 1.5625; from tr_psi*.out, p400 and p16) are fitted to ψ(b) = PINF − C·b^(−p) in I-13, as v0+2's speed fit was. PINF is AMBER: 3 points, 3 parameters.

**prior.py, count lines verbatim:**
- "elliptic": `PRIOR: 1 hit(s) outside any own thread`. That's sc_shift L13: AGM elliptic integrals in I-13, reused here.
- "quadrature": `PRIOR: 16 hit(s) outside any own thread`. ball_speed L6 is the relevant one: it found ψ fully determined by its set-up for Hill's ball. The rest are other quadratures (helicity, circulation, junction_glass, glass_house, sc_shift).

| call | test | pass if |
|---|---|---|
| P1 | elliptic code: Legendre's relation at k² = ½, 2EK − K² = π/2 | within 1e-12 |
| P2 known-bad | the same with the AGM's 2ⁿ weighting removed | misses by > 1e-3 |
| P3 (my guess, from my recommendation) | at T1, grid PINF / continuum ψ | between 0.85 and 0.95 (the grid 5–15% weak) |
| P4 | at T2, grid PINF / continuum ψ | reported, no call (far from the core, the grid should do better) |
| P5 | the quadrature's own convergence at T2: 2 × 2 vs 4 × 4 sub-points | agree within 1e-3 relative |

**A caution, written now:** ψ near the core is dominated by the ring's large-scale field (the logarithm), which a second-order grid gets nearly right. The ring's *speed* depends on the core's fine scale. So P3 may come out much closer to 1 than the 10% speed gap, and the gap could then lie in the velocity at the core rather than in ψ. If so, P3 fails, and the honest reading is "ψ isn't where the 10% lives".

Price: calibrate T2 first (≤ 4M), then T1 (≤ 4M), Legendre and fits ≈ 0.1M. Ledger tr3_ledger.json, stop 10M, guard 0.5M.

### v0+4 results · 2026-12-11

| target | continuum ψ (4 × 4) | grid ψ, walls 1.0 / 1.3125 / 1.5625 | grid, wall removed (fit, AMBER) | grid / continuum |
|---|---|---|---|---|
| T1, near the core (6,16) | 0.125443 | 0.11980 / 0.12476 / 0.12629 | 0.12836 | **1.0233** |
| T2, axis row (0,16) | 0.0021518 | 0.001989 / 0.002085 / 0.002115 | 0.0021576 | **1.0027** |

| call | measured | stamp |
|---|---|---|
| P1 Legendre's relation within 1e-12 | 4.4e-16 (TN45, TN46). K = 1.8540746773, E = 1.3506438810 at k² = ½ | LIT |
| P2 known-bad, AGM without its 2ⁿ weights: miss > 1e-3 | **2.75e-4** (TN47): visible, 8 orders above P1's miss, but under the 1e-3 I called | DEAD |
| P3 grid ψ near the core 5–15% weak | **2.3% strong** (TN53) | DEAD |
| P4 grid ψ in the hole | 0.27% strong (TN55, AMBER via the fit) | AMBER |
| P5 quadrature converged at T2 | 2 × 2 vs 4 × 4: 9.5e-6 relative (TN49, TN50; link R12L) | LIT |
| unregistered: quadrature at T1 | 2 × 2 vs 4 × 4: 0.37% (TN57), converging from below, so the true continuum ψ is a few tenths of a percent above 0.12544. The grid's excess shrinks to about 2%, but doesn't vanish | LIT |

- TN47: P2 known-bad, AGM without its 2ⁿ weights, Legendre miss over 1e-3: 2.75e-4 — DEAD
- TN53: P3 grid ψ near the core 5–15% weaker than the continuum: 2.3% stronger — DEAD

**What it means:**
- **The grid's ψ isn't weak; it's about 2% strong near the core,** and right in the hole (0.27%). So the ring's remaining ~10% speed shortfall **does not live in ψ's size.** That's what the caution written before the run warned.
- **Where it can still live, as AMBER readings, not measured here:**
  - the *gradient* of ψ across a 1.8-cell core, which sets the self-induced velocity;
  - **the thin-core formula itself.** At a/R = 0.24, Kelvin–Saffman drops corrections of order (a/R)²·ln(8R/a), about 0.06 × 3.5 ≈ 0.2 in the bracket's units, the same order as the gap;
  - the speed measure: one Euler stage of an unrelaxed Gaussian start.
- **The fit's exponents** (3.18 at T1, 3.08 at T2) match the speed fit's 3.36: the wall's pull falls off the same way in ψ as in speed.

Bound: TN45–TN57 (2 DEAD, 3 AMBER), links R12L–R15L, seals S513–S521. Spend: 8,796,936 I-13 steps (tr3_ledger.json; stop 10M; T2 calibrated at 0.81×, every run under its projection).

## Closing table · thin_ring · 2026-12-11, refreshed after v0+4 (thread closed)

| block | question | answer | stamps |
|---|---|---|---|
| v0 | does a thin Gaussian ring travel at Kelvin's speed? | the right way, at 0.717 of Kelvin–Saffman in a 1-radius tube | 16 LIT, 1 DEAD |
| v0+1 | wall or grid (confounded) | leans to the wall; each ring changed two variables | 9 LIT, 3 DEAD |
| v0+2 | same ring, wall moved | 0.717 → 0.828 → 0.861; no-wall fit about 0.90 (AMBER) | 12 LIT, 3 AMBER |
| v0+3 | close | 16 of 16 at the gate | evidence files only |
| v0+4 | is the last 10% in the grid's ψ? | no: near the core the grid's ψ is about 2% *strong*, in the hole 0.27%; the gap must lie in the core's velocity gradient, the thin-core formula's validity at a/R = 0.24, or the unrelaxed start | 8 LIT, 3 AMBER, 2 DEAD |

**Stamps:** 57 rows, 45 LIT, 6 AMBER, 6 DEAD

**The DEAD rows, their reasons quoted from the result tables:**
- TN13: K2 within 25% of Kelvin–Saffman: 0.717, 28.3% slow — DEAD
- TN23: W5 A's axis leak under 1e-3 of the peak: 1.14e-3 — DEAD
- TN28: W1 resolution dominates, B's ratio above A's: B 0.641 < A 0.779; W2 B above v0's 0.717: 0.641 — DEAD
- TN29: W3 B's axis leak under 1e-3 of the peak: 2.85e-3 — DEAD
- TN47: P2 known-bad, AGM without its 2ⁿ weights, Legendre miss over 1e-3: 2.75e-4 — DEAD
- TN53: P3 grid ψ near the core 5–15% weaker than the continuum: 2.3% stronger — DEAD

**The AMBER rows:** TN42–TN44 (the speed's wall fit) and TN52, TN54, TN55 (the ψ wall fits): three points and three parameters each, nothing left over to test them.

**Spend:** 54,735,358 I-13 steps across four ledgers (tr 7,709,368; tr1 15,522,539; tr2 22,706,515; tr3 8,796,936). Commit-time inspections are in no ledger.

**What the board can't see:** where the last ~10% of speed lives (core velocity gradient, thin-core formula, start-up); any rings with a/R well below 0.24 (they'd need a finer grid); more than one stage.

Bound: TN1–TN57, links R1L–R15L. RULEBOOK v0+117 to v0+120, v0+124.

## v0+5 · 2026-12-11 · suspect 2, the core's steep flow: grid u_z against exact u_z. Pre-registration (before any run)

**prior.py, count lines verbatim:** "core velocity": `PRIOR: 1 hit(s) outside any own thread` (thin_ring L337, this thread's own closing table); "self-induced": `PRIOR: 1 hit(s) outside any own thread` (thin_ring L306, this thread's v0+4).

**Measure.** u_z = (1/s)·∂ψ/∂s at two nodes, T1 (6,16) near the core and T2 (0,16) in the hole:
- **exact:** central difference of v0+4's exact ψ (filament-kernel quadrature) at s ± δ, δ = H/8;
- **grid:** the solver's own stencil, (ψ(i+1) − ψ(i−1))/(2H)/s, from the stored grid ψ at walls 1.0, 1.3125, 1.5625, with the wall removed by the same 3-point fit (AMBER).

**Corrections and cautions, before running:**
- **Price.** I said the hole's sums were "cheap"; v0+4 showed a 4 × 4 sum there costs 3.2M. I use 2 × 2 at T2 (v0+4's P5: converged to 9.5e-6 there) and 4 × 4 at T1, about 3.7M each. Total about 7.4M + 1.7M, plus a step-size check at T2 (V4, 1.7M): **about 10.8M, not 8.5M.** Stop 13M.
- **T1 is inside the core** (0.0125 inside R), where u_z is mostly the core's own rotation, not the ring's travel. So V1 tests how well the grid resolves the *velocity gradient* across the core, which is exactly suspect 2. It does not measure the ring's speed directly.
- **At T1 the exact sum sits close to the kernel's log singularity.** v0+4 found 2 × 2 vs 4 × 4 differ by 0.37% there; a difference of two such sums carries that error and more. I report it, and don't call tighter than 5%.

| call | test | pass if |
|---|---|---|
| V1 (my guess) | T1: grid u_z (no wall, fit) / exact u_z | ≤ 0.95 (the grid at least 5% low) |
| V2 | T2: the same ratio | within 1% of 1 |
| V3 known-bad | exact u_z at T2 with the sign convention flipped (u_z = −(1/s)∂ψ/∂s) | its sign disagrees with the grid ring's travel (+z) |
| V4 | step-size check at T2: δ = H/8 vs δ = H/16 (2 × 2) | within 1e-3 relative |

Ledger tr4_ledger.json, stop 13M, guard 0.5M.

### v0+5 results · 2026-12-11

| node | exact u_z (step H/8) | grid u_z, walls 1.0 / 1.3125 / 1.5625 | grid, wall removed (fit, AMBER) | grid / exact |
|---|---|---|---|---|
| T1 (6,16), in the core | 0.74775 | 0.61243 / 0.66754 / 0.68415 | 0.70553 | **0.9435** (no fit, widest wall: 0.9149) |
| T2 (0,16), in the hole | 1.10985 | (per rv_cmp.out) | 1.12904 | **1.0173** |

| call | measured | stamp |
|---|---|---|
| V1 grid u_z in the core at most 0.95 of exact | **0.9435** (TN65); without the fit, 0.9149 (TN66) | LIT |
| V2 grid u_z in the hole within 1% | **1.7% high** (TN68) | DEAD |
| V3 known-bad: the flipped sign disagrees with +z travel | exact points +z (TN69), flipped does not (TN70) | LIT |
| V4 step size H/8 vs H/16 within 1e-3 | 1.7e-4 (TN61) | LIT |

- TN68: V2 grid u_z in the hole within 1% of exact: 1.7% high — DEAD

**What it means:**
- **Suspect 2 is partly guilty.** The grid's velocity inside the core is about **6% low** against the exact flow: the 1.8-cell core's velocity gradient is under-resolved. In the hole the grid runs about 2% high. A core-weak, hole-strong pattern fits a smeared core.
- **This is the velocity at one node, not the ring's speed.** It points the same way as the speed shortfall, but a ~6% core-velocity deficit doesn't by itself account for ~10% of speed. The thin-core formula (suspect 3) and the unrelaxed start (suspect 4) still stand. AMBER.
- **The exact u_z at T1 is a difference of two sums near the kernel's singularity.** Each carries about 0.4% (v0+4's T1 check); their difference may carry more. That's why V1's band was 5%, not tighter.
- **Disclosed:** the first rv.py runs failed in Python before launching. I'd cut rq.py's text at the wrong line, so BASE wasn't defined; 0 machine steps.

Bound: TN58–TN70 (1 DEAD, 2 AMBER), links R16L–R19L, seals S522–S528. Spend: 10,853,834 I-13 steps (tr4_ledger.json; stop 13M; every run under its projection).

## Closing table · thin_ring · 2026-12-11, refreshed after v0+5 (thread closed)

| block | question | answer | stamps |
|---|---|---|---|
| v0 | does a thin Gaussian ring travel at Kelvin's speed? | the right way, at 0.717 of Kelvin–Saffman in a 1-radius tube | 16 LIT, 1 DEAD |
| v0+1 | wall or grid (confounded) | leans to the wall; each ring changed two variables | 9 LIT, 3 DEAD |
| v0+2 | same ring, wall moved | 0.717 → 0.828 → 0.861; no-wall fit about 0.90 (AMBER) | 12 LIT, 3 AMBER |
| v0+3 | close | 16 of 16 at the gate | evidence files only |
| v0+4 | is the last 10% in the grid's ψ? | no: the grid's ψ is about 2% strong near the core, 0.27% in the hole | 8 LIT, 3 AMBER, 2 DEAD |
| v0+5 | is it the core's steep flow? | partly: the grid's u_z inside the core is about 6% low (0.944 fitted, 0.915 at the widest wall), 1.7% high in the hole | 10 LIT, 2 AMBER, 1 DEAD |

**Stamps:** 70 rows, 55 LIT, 8 AMBER, 7 DEAD

**The DEAD rows, their reasons quoted from the result tables:**
- TN13: K2 within 25% of Kelvin–Saffman: 0.717, 28.3% slow — DEAD
- TN23: W5 A's axis leak under 1e-3 of the peak: 1.14e-3 — DEAD
- TN28: W1 resolution dominates, B's ratio above A's: B 0.641 < A 0.779; W2 B above v0's 0.717: 0.641 — DEAD
- TN29: W3 B's axis leak under 1e-3 of the peak: 2.85e-3 — DEAD
- TN47: P2 known-bad, AGM without its 2ⁿ weights, Legendre miss over 1e-3: 2.75e-4 — DEAD
- TN53: P3 grid ψ near the core 5–15% weaker than the continuum: 2.3% stronger — DEAD
- TN68: V2 grid u_z in the hole within 1% of exact: 1.7% high — DEAD

**The AMBER rows:** TN42–TN44, TN52, TN54, TN55, TN64, TN67: every wall fit (three points, three parameters).

**Spend:** 65,589,192 I-13 steps across five ledgers (tr 7,709,368; tr1 15,522,539; tr2 22,706,515; tr3 8,796,936; tr4 10,853,834). Commit-time inspections are in no ledger.

**What the board can't see:** how much of the ring's ~10% speed gap the core's 6% velocity deficit accounts for; the thin-core formula's error at a/R = 0.24; the unrelaxed start; any thinner ring (it needs a finer grid).

Bound: TN1–TN70, links R1L–R19L. RULEBOOK v0+117 to v0+120, v0+124, v0+125.

## v0+6 · 2026-12-11 · suspect 4, the unsettled start: does the ring's speed change after one step? Pre-registration (before any run)

**prior.py, count lines verbatim:** "relax": `PRIOR: 8 hit(s) outside any own thread` (this thread's own blocks, keep_spinning L123, peltier L24; none is a vortex relaxation); "settle": `PRIOR: 64 hit(s) outside any own thread`. The vortex ones are ball_speed v4–v6, about grid weighting of a ball's rim, not relaxation in time.

**Corrections to my recommendation (before any run):**
- **Price.** I quoted about 32M for two more full steps. A full step at M = 20 is two ψ solves (about 4.9M each) and two stage programs (about 6M each): **about 22M per step, so 44M for two**, over the 40M stop I gave. **Scope cut to fit:** one full Heun step (X0 → X2), then **stage A at X2**. That gives the same Euler-stage speed estimator at t = 0 (already measured) and at t = DT, the cleanest "does the speed change as the ring settles". About 33M. Stop 40M.
- **The comparison must allow for viscosity.** The core spreads: a² = a₀² + 4νt (a Gaussian vortex under diffusion), which lowers Kelvin–Saffman by about 0.9% per step at these values. Each speed is compared with Kelvin–Saffman at its own a(t), computed in I-13.
- **Known-bad, done in the same run:** step 1's stage A (through `Sim`, two-program ψ, ledgered) must reproduce v0+2's stored U at M = 20 (0.4291086125552114) to 1e-15. The ψ path differs (two programs, passing D through literals), so this tests that the paths agree.

**Measures (impulse centroid z̄ = Σz·ω·s²/Σω·s², as before):**
- U_A(0) = stage-A speed from X0;
- U_step = (z̄(X2) − z̄(X0))/DT, the full step;
- U_A(DT) = stage-A speed from X2.

Each is divided by Γ (computed) and by Kelvin–Saffman at a(t).

| call | test | pass if |
|---|---|---|
| S1 known-bad | step 1's stage A reproduces the stored U | within 1e-15 |
| S2 (my guess) | the start doesn't matter: \|ratio U_A(DT) − ratio U_A(0)\| | < 0.01, clearing suspect 4 |
| S3 | the full-step speed ratio sits between the two stage-A ratios, or within 0.005 of them | yes |

Ledger tr5_ledger.json, stop 40M, guard 1M; Sim's programs launched through it.

## v0+6 result · 2026-12-11 · the start doesn't matter (suspect 4 cleared)

| call | test | result | stamp |
|---|---|---|---|
| S1 known-bad | step 1's stage A through Sim's two-program ψ reproduces the stored U | 0.4291086125552114, equal to all printed digits | **LIT** |
| S2 (my guess) | \|ratio at t = DT − ratio at t = 0\| < 0.01 | 0.8267 − 0.8282 = −0.0015 | **LIT** |
| S3 | full-step ratio between the two stage-A ratios (± 0.005) | 0.8274, between them | **LIT** |

Also measured: Kelvin–Saffman U/Γ 0.5182 → 0.5158 (mid-step) → 0.5135 as the core spreads; Γ 0.99988 → 0.99988 (changes in the 8th digit).

**Reading:**
1. **The unsettled start is not the gap.** After one full step, speed over Kelvin moved by 0.15 points, not the 1+ points needed for the start to matter. It went *down*, not up: the raw speed falls (0.4291 → 0.4244) a little faster than Kelvin falls with the spreading core.
2. **The three speed estimates agree** to 0.0015 (stage-A at 0, the full step, stage-A at DT). The Euler-stage speed used in v0–v0+2 is a fair measure.
3. **What is left of the ~17% gap at M = 20:** the wall (v0+2: about 0.90 with no wall, AMBER), the core's 6% velocity deficit (v0+5), and the thin-core formula at a/R = 0.24. The start is ruled out.

**Spend:** tr5 32,746,525 steps against 33M quoted, 40M stop. One fault caught by a control: `close_thread.py` refused the chain because the spec's `rows` list hadn't been extended to TN71–TN80 (RULEBOOK v0+126).

## Closing table · thin_ring · 2026-12-11, refreshed after v0+6 (thread closed)

| block | question | answer | stamps |
|---|---|---|---|
| v0 | does a thin Gaussian ring travel at Kelvin's speed? | the right way, at 0.717 of Kelvin–Saffman in a 1-radius tube | 16 LIT, 1 DEAD |
| v0+1 | wall or grid (confounded) | leans to the wall; each ring changed two variables | 9 LIT, 3 DEAD |
| v0+2 | same ring, wall moved | 0.717 → 0.828 → 0.861; no-wall fit about 0.90 (AMBER) | 12 LIT, 3 AMBER |
| v0+3 | close | 16 of 16 at the gate | evidence files only |
| v0+4 | is the last 10% in the grid's ψ? | no: the grid's ψ is about 2% strong near the core, 0.27% in the hole | 8 LIT, 3 AMBER, 2 DEAD |
| v0+5 | is it the core's steep flow? | partly: the grid's u_z inside the core is about 6% low (0.944 fitted, 0.915 at the widest wall), 1.7% high in the hole | 10 LIT, 2 AMBER, 1 DEAD |
| v0+6 | is it the unsettled start? | no: speed over Kelvin moves 0.0015 in one step (0.8282 → 0.8267) | 10 LIT |

**Stamps:** 80 rows, 65 LIT, 8 AMBER, 7 DEAD

**The DEAD rows, their reasons quoted from the result tables:**
- TN13: K2 within 25% of Kelvin–Saffman: 0.717, 28.3% slow — DEAD
- TN23: W5 A's axis leak under 1e-3 of the peak: 1.14e-3 — DEAD
- TN28: W1 resolution dominates, B's ratio above A's: B 0.641 < A 0.779; W2 B above v0's 0.717: 0.641 — DEAD
- TN29: W3 B's axis leak under 1e-3 of the peak: 2.85e-3 — DEAD
- TN47: P2 known-bad, AGM without its 2ⁿ weights, Legendre miss over 1e-3: 2.75e-4 — DEAD
- TN53: P3 grid ψ near the core 5–15% weaker than the continuum: 2.3% stronger — DEAD
- TN68: V2 grid u_z in the hole within 1% of exact: 1.7% high — DEAD

**The AMBER rows:** TN42–TN44, TN52, TN54, TN55, TN64, TN67: every wall fit (three points, three parameters).

**Spend:** 98,335,717 I-13 steps across six ledgers (tr 7,709,368; tr1 15,522,539; tr2 22,706,515; tr3 8,796,936; tr4 10,853,834; tr5 32,746,525). Commit-time inspections are in no ledger.

**What the board can't see:** how much of the ring's gap the core's 6% velocity deficit accounts for; the thin-core formula's error at a/R = 0.24; more than one step of settling; any thinner ring (it needs a finer grid).

Bound: TN1–TN80, links R1L–R21L. RULEBOOK v0+117 to v0+120, v0+124 to v0+126.

## v0+7 · 2026-12-11 · suspect 3, the thin-core formula: the ring's speed with no grid at all. Pre-registration (before any run)

**prior.py, count lines verbatim:** "biot": `PRIOR: 0 hit(s) outside any own thread`; "continuum": `PRIOR: 45 hit(s) outside any own thread` (the first hits are ball_speed's and circulation's grid-vs-continuum counts, not a ring speed); "Kelvin": `PRIOR: 67 hit(s) outside any own thread` (keep_spinning v0+20 is Kelvin's circulation theorem, a different Kelvin result).

**Ambiguity flag, best guess (CONTINUANCE):** "the formula's error" could mean against the true steady ring or against our Gaussian start. Best guess: against our Gaussian start, measured the same way the grid measured it (the impulse centroid's speed at t = 0). Then grid/continuum is the grid's error and continuum/Kelvin is the formula's.

**First principles, derived before running:**
- **Material derivative.** η = ω/s rides with the fluid (inviscid part), so d/dt ∫ f η dV = ∫ η u·∇f dV. With f = z s² and Z the impulse centroid, dZ/dt = ∫ω (2ζ s u_s + s² u_z) ds dz / ∫ω s² ds dz, where ζ = z − z0. The z0 part is ∫ω 2 s u_s, which is dI/dt and is 0.
- **Viscosity drops out.** The viscous term contributes ∫η L*(z s²), and L*(z s²) = 4z − 4z = 0. So the centroid speed has no ν in it. This is why v0+6's step didn't move it.
- **Velocity from a filament ring** (per unit Γ, A = (s+s')² + Δz², B = (s−s')² + Δz², K and E at k² = 4ss'/A):
  - u_z = [K + (s'² − s² − Δz²)/B · E] / (2π√A);
  - u_s = Δz [−K + (s'² + s² + Δz²)/B · E] / (2π s √A).
  - Checked by hand at s = 0: u_z = s'²/(2A^{3/2}), the on-axis ring formula. It is checked in the run against central differences of rq.py's ψ.
- **Quadrature.** The core is split into equal-mass pieces: u = e^{−ρ²/a²} on [e^{−9}, 1], with n_u midpoints by n_θ angles, mass dm = du dθ/2π. That is the same Gaussian cut at 3a. The nodes scale with a, so a thin ring costs the same as a fat one.
- **Mirror symmetry** about z0 halves the targets.
- **Self pairs (i = j) are skipped.** Their 2-D part cancels by symmetry, and the log part is a quadrature error the convergence check sees.

**Measures:** U/Γ over Kelvin–Saffman at the same a, for v0's ring (R 0.45, a 0.11, a/R 0.24) and for a thin ring (a 0.0225, a/R 0.05).

| call | test | pass if |
|---|---|---|
| K1 | kernel against ψ central differences (rq.py's kf), u_z and u_s at a near and a far pair | relative error < 1e-6 |
| F0 known-good | thin ring (a/R 0.05) at (6, 12): continuum over Kelvin | within 1% of 1 |
| F1 | v0's ring: (6, 12) against (8, 16) | differ < 0.5% |
| F2 (my guess) | v0's ring continuum over Kelvin at (8, 16) | within 3% of 1; formula fine, gap is grid and wall |
| KB known-bad | drop the u_s term | ratio moves > 1% (I expect about 25%) |

**Price, repriced from 25M / stop 30M:** about 2,000 steps per kernel call.
- v0's ring: (4, 8) 512 calls ≈ 1M; (6, 12) 2,592 ≈ 5M; (8, 16) 8,192 ≈ 16M.
- Thin ring: (4, 8) ≈ 1M; (6, 12) ≈ 5M.
- Total ≈ 28M, split into programs under 4M each. **Stop 34M**, guard 1M; ledger tr6. (8, 16) runs last, and only if the ledger still has room.

**v0+7 note, after K1 and the (4, 8) runs, before any other run:**
- **Price.** A kernel call measured 2,770 (fat ring) and 3,191 (thin ring) steps, not 2,000. At that rate (8, 16) would cost about 25M on top of about 3M already spent, which is over the 34M stop. So **F1 is replaced, before it runs:** v0's ring at (6, 12) against (8, 12).
- **Why (8, 12):** it refines u, where midpoints converge slowly. θ is periodic, so the trapezoid rule there is already very accurate.
- Projected 2,592 × 2,770 ≈ 7.2M (fat ring, (6, 12)) + 2,592 × 3,191 ≈ 8.3M (thin ring, (6, 12)) + 4,560 × 2,770 ≈ 12.6M (fat ring, (8, 12)), so about 31M in total against the 34M stop. Part prices now use 3,200 per call.

## v0+7 result · 2026-12-11 · the formula is guilty too: the ring with no grid runs at 0.927 of Kelvin–Saffman

| call | test | result | stamp |
|---|---|---|---|
| K1 | kernel against ψ differences, both pairs < 1e-6 | summed error 7.9e-7 over two pairs | **LIT** |
| F0 known-good | thin ring (a/R 0.05) at (6, 12) within 1% of Kelvin–Saffman | 0.9793, 2.07% short | **DEAD** |
| F1 | v0's ring (6, 12) against (8, 12) under 0.5% | 0.44% | **LIT** |
| F2 (my guess) | v0's ring continuum within 3% of Kelvin–Saffman | 0.9272, 7.3% short | **DEAD** |
| KB known-bad | dropping u_s moves the ratio over 1% | 32% (0.6299 against 0.9272) | **LIT** |

Levels, continuum over Kelvin–Saffman:

| ring | (4, 8) | (6, 12) | (8, 12) |
|---|---|---|---|
| v0's ring, a/R 0.24 | 0.9007 | 0.9231 | 0.9272 |
| thin ring, a/R 0.05 | 0.9576 | 0.9793 | (not run) |

Extrapolated in n_u, assuming 1/n²: v0's ring 0.9324 (AMBER). The constant −1/2 + (γ − ln 2)/2 computed in I-13 is −0.55797, which matches the −0.558 used.

**Reading:**
1. **With no grid and no wall, the Gaussian ring runs at about 0.93 of Kelvin–Saffman** (0.927 at the finest pieces, 0.932 extrapolated). Kelvin–Saffman is a thin-core formula, and at a/R = 0.24 it is about 7% fast for this ring. **The formula takes the biggest share of the gap.**
2. **The calibration missed.** The thin ring reads 0.979, not within 1%. It rises with refinement (0.958 to 0.979) just as v0's ring does, so part of the shortfall is quadrature still converging. Taken against the thin ring at the same pieces, v0's ring is 0.947 of its own calibration. That says the formula's error at a/R = 0.24 is at least about 5%, AMBER until the thin ring's (8, 12) is run.
3. **The suspects re-scored:** M = 20 grid with wall 0.828; continuum 0.927 to 0.932. So the grid plus the wall cost about 11% (0.893 to 0.888 of continuum). v0+2's no-wall fit of about 0.90 (AMBER) leaves the grid itself about 3% slow. That is consistent with v0+5's 6% slow core flow being diluted across the ring.
4. **The u_s term matters at the 32% level.** The core's own swirl carries the ring forward as much as a quarter of the way. A speed taken from u_z alone would be badly wrong.

**Spend:** tr6 31,641,444 steps against the 31M repriced projection and a 34M stop. I priced the kernel call at 2,000 steps; it measured about 2,800 to 3,300. Caught by a person (me), after the first two parts and before the rest ran. Every program came in under 1.5× its projection.

## Closing table · thin_ring · 2026-12-11, refreshed after v0+7 (thread closed)

| block | question | answer | stamps |
|---|---|---|---|
| v0 | does a thin Gaussian ring travel at Kelvin's speed? | the right way, at 0.717 of Kelvin–Saffman in a 1-radius tube | 16 LIT, 1 DEAD |
| v0+1 | wall or grid (confounded) | leans to the wall; each ring changed two variables | 9 LIT, 3 DEAD |
| v0+2 | same ring, wall moved | 0.717 → 0.828 → 0.861; no-wall fit about 0.90 (AMBER) | 12 LIT, 3 AMBER |
| v0+3 | close | 16 of 16 at the gate | evidence files only |
| v0+4 | is the last 10% in the grid's ψ? | no: the grid's ψ is about 2% strong near the core, 0.27% in the hole | 8 LIT, 3 AMBER, 2 DEAD |
| v0+5 | is it the core's steep flow? | partly: the grid's u_z inside the core is about 6% low (0.944 fitted, 0.915 at the widest wall), 1.7% high in the hole | 10 LIT, 2 AMBER, 1 DEAD |
| v0+6 | is it the unsettled start? | no: speed over Kelvin moves 0.0015 in one step (0.8282 → 0.8267) | 10 LIT |
| v0+7 | is it the thin-core formula? | yes, the biggest share: with no grid the ring runs at 0.927 (0.932 extrapolated) of Kelvin–Saffman; calibration ring 0.979, not converged | 14 LIT, 2 AMBER, 2 DEAD |

**Stamps:** 98 rows, 79 LIT, 10 AMBER, 9 DEAD

**The DEAD rows, their reasons quoted from the result tables:**
- TN13: K2 within 25% of Kelvin–Saffman: 0.717, 28.3% slow — DEAD
- TN23: W5 A's axis leak under 1e-3 of the peak: 1.14e-3 — DEAD
- TN28: W1 resolution dominates, B's ratio above A's: B 0.641 < A 0.779; W2 B above v0's 0.717: 0.641 — DEAD
- TN29: W3 B's axis leak under 1e-3 of the peak: 2.85e-3 — DEAD
- TN47: P2 known-bad, AGM without its 2ⁿ weights, Legendre miss over 1e-3: 2.75e-4 — DEAD
- TN53: P3 grid ψ near the core 5–15% weaker than the continuum: 2.3% stronger — DEAD
- TN68: V2 grid u_z in the hole within 1% of exact: 1.7% high — DEAD
- TN90: F0 thin ring (a/R 0.05) at (6, 12) within 1% of Kelvin–Saffman: 0.9793, 2.07% short — DEAD
- TN93: F2 v0's ring continuum within 3% of Kelvin–Saffman: 0.9272, 7.3% short — DEAD

**The AMBER rows:** TN42–TN44, TN52, TN54, TN55, TN64, TN67: every wall fit (three points, three parameters). TN97: n_u extrapolation assuming 1/n². TN98: grid over a continuum value still converging.

**Spend:** 129,977,161 I-13 steps across seven ledgers (tr 7,709,368; tr1 15,522,539; tr2 22,706,515; tr3 8,796,936; tr4 10,853,834; tr5 32,746,525; tr6 31,641,444). Commit-time inspections are in no ledger.

**What the board can't see:** whether the thin calibration ring reaches 1 when refined (its (8, 12) was not run); the convergence order of the pieces; the formula's error as a function of a/R (two points only); thinner rings on the grid.

Bound: TN1–TN98, links R1L–R24L. RULEBOOK v0+117 to v0+120, v0+124 to v0+127.

## v0+8 · 2026-12-11 · the calibration ring at (8, 12): is the method clean, or does it have a floor? Pre-registration (before any run)

**prior.py, count lines verbatim:** "calibrat": `PRIOR: 43 hit(s) outside any own thread` (driven, faster_step and fine_run v0 pre-registrations, which calibrate other instruments); "floor": `PRIOR: 75 hit(s) outside any own thread` (fine_run's floor is a resolution floor of a different solver).

**Ambiguity flag, best guess:** "settle the calibration" could mean run until it converges or run one more level. Best guess: one more level, (8, 12), the same as v0's ring got, so the two rings are compared at equal cuts.

**First principles before running:**
- The thin ring rose 0.0217 from (4, 8) to (6, 12); v0's ring rose 0.0224 there and then 0.0041 from (6, 12) to (8, 12). The two rings rise alike in units of their own core (the pieces scale with a). So I expect the thin ring to rise about 0.004 too, to about 0.983.
- If so, the method has a floor of about 1.5 to 2% that is the same for both rings: the self pairs skipped, which hold about 1/N of the mass each. Then the formula's own error at a/R 0.24 is the ratio of the two rings, about 0.947, not 0.927.

| call | test | pass if |
|---|---|---|
| G1 | thin ring (8, 12) within 1% of Kelvin–Saffman (method clean) | \|r − 1\| < 0.01 |
| G2 (my guess) | thin ring rises like v0's ring: r(8,12) − r(6,12) | between 0.002 and 0.006 |
| G3 | the formula's share at a/R 0.24, v0's ring over the thin ring, both at (8, 12) | reported; my guess 0.93 to 0.95 |
| KB known-bad | thin ring: dropping u_s moves the ratio | over 1% |
| R | the combiner recomputes the thin ring (6, 12) from its stored parts | equal to TN89 |

**Price:** 48 targets × 95 calls = 4,560 calls × 3,300 steps ≈ 15M, in 5 programs of about 3M each. Ledger tr7, stop 18M, guard 1M.

## v0+8 result · 2026-12-11 · the method has a floor; the formula is about 6% fast at a/R 0.24

| call | test | result | stamp |
|---|---|---|---|
| G1 | thin ring (8, 12) within 1% of Kelvin–Saffman | 0.9837, 1.63% short | **DEAD** |
| G2 (my guess) | thin ring rises 0.002 to 0.006 from (6, 12) | +0.0043 (v0's ring rose +0.0041) | **LIT** |
| G3 | formula share: v0's ring over the thin ring, both at (8, 12) | 0.9426 (my guess 0.93 to 0.95) | **AMBER** (assumes the same floor in both) |
| KB known-bad | thin ring: dropping u_s moves the ratio over 1% | 22% | **LIT** |
| R | thin ring (6, 12) recomputed from stored parts | 0.9793400435597168, equal to TN89 | **LIT** |

**Reading:**
1. **The method has a floor, and it's shared.** Both rings rise by the same amount per refinement (0.0043 and 0.0041). The pieces scale with a, so the skipped self-pairs cost the same fraction in each ring. That fraction is about 1.6% at (8, 12), still shrinking by about 0.4 points per level.
2. **The formula's own error is the ratio, 0.943:** Kelvin–Saffman is about 6% fast for a Gaussian ring at a/R = 0.24. That is less than v0+7's raw 7.3%, which included the method's floor.
3. **The gap at the 20-row wall, re-split:**
   - the formula, about 6% (0.943);
   - the grid and the wall, 0.828 / 0.943 = 0.879, about 12%;
   - the start and the grid's ψ were cleared earlier.
4. **Still open:** the floor's limit (the thin ring hasn't reached 1); how the formula's error grows with a/R (two points); the wall/grid split inside the 12% (v0+2's no-wall fit, AMBER).

**Spend:** tr7 15,304,648 steps against 15M projected and an 18M stop. Every program came in under 1.5× its price.

## Closing table · thin_ring · 2026-12-11, refreshed after v0+8 (thread closed)

| block | question | answer | stamps |
|---|---|---|---|
| v0 | does a thin Gaussian ring travel at Kelvin's speed? | the right way, at 0.717 of Kelvin–Saffman in a 1-radius tube | 16 LIT, 1 DEAD |
| v0+1 | wall or grid (confounded) | leans to the wall; each ring changed two variables | 9 LIT, 3 DEAD |
| v0+2 | same ring, wall moved | 0.717 → 0.828 → 0.861; no-wall fit about 0.90 (AMBER) | 12 LIT, 3 AMBER |
| v0+3 | close | 16 of 16 at the gate | evidence files only |
| v0+4 | is the last 10% in the grid's ψ? | no: the grid's ψ is about 2% strong near the core, 0.27% in the hole | 8 LIT, 3 AMBER, 2 DEAD |
| v0+5 | is it the core's steep flow? | partly: the grid's u_z inside the core is about 6% low (0.944 fitted, 0.915 at the widest wall), 1.7% high in the hole | 10 LIT, 2 AMBER, 1 DEAD |
| v0+6 | is it the unsettled start? | no: speed over Kelvin moves 0.0015 in one step (0.8282 → 0.8267) | 10 LIT |
| v0+7 | is it the thin-core formula? | yes, the biggest share: with no grid the ring runs at 0.927 (0.932 extrapolated) of Kelvin–Saffman; calibration ring 0.979, not converged | 14 LIT, 2 AMBER, 2 DEAD |
| v0+8 | does the calibration settle? | no, it has a floor shared by both rings (thin 0.984); formula alone about 6% fast at a/R 0.24 (0.943, AMBER) | 7 LIT, 1 AMBER, 1 DEAD |

**Stamps:** 107 rows, 86 LIT, 11 AMBER, 10 DEAD

**The DEAD rows, their reasons quoted from the result tables:**
- TN13: K2 within 25% of Kelvin–Saffman: 0.717, 28.3% slow — DEAD
- TN23: W5 A's axis leak under 1e-3 of the peak: 1.14e-3 — DEAD
- TN28: W1 resolution dominates, B's ratio above A's: B 0.641 < A 0.779; W2 B above v0's 0.717: 0.641 — DEAD
- TN29: W3 B's axis leak under 1e-3 of the peak: 2.85e-3 — DEAD
- TN47: P2 known-bad, AGM without its 2ⁿ weights, Legendre miss over 1e-3: 2.75e-4 — DEAD
- TN53: P3 grid ψ near the core 5–15% weaker than the continuum: 2.3% stronger — DEAD
- TN68: V2 grid u_z in the hole within 1% of exact: 1.7% high — DEAD
- TN90: F0 thin ring (a/R 0.05) at (6, 12) within 1% of Kelvin–Saffman: 0.9793, 2.07% short — DEAD
- TN93: F2 v0's ring continuum within 3% of Kelvin–Saffman: 0.9272, 7.3% short — DEAD
- TN100: G1 thin ring (8, 12) within 1% of Kelvin–Saffman: 0.9837, 1.63% short — DEAD

**The AMBER rows:** TN42–TN44, TN52, TN54, TN55, TN64, TN67: every wall fit (three points, three parameters). TN97: n_u extrapolation assuming 1/n². TN98: grid over a continuum value still converging. TN103: the formula's share, assuming an equal method floor.

**Spend:** 145,281,809 I-13 steps across eight ledgers (tr 7,709,368; tr1 15,522,539; tr2 22,706,515; tr3 8,796,936; tr4 10,853,834; tr5 32,746,525; tr6 31,641,444; tr7 15,304,648). Commit-time inspections are in no ledger.

**What the board can't see:** the method floor's limit; the formula's error as a function of a/R (two points); the wall/grid split inside the remaining 12%; thinner rings on the grid.

Bound: TN1–TN107, links R1L–R27L. RULEBOOK v0+117 to v0+120, v0+124 to v0+128.

## v0+9 · 2026-12-11 · put each piece's own push back: remove the method's floor instead of cancelling it. Pre-registration (before any run)

**prior.py, count lines verbatim:**
- "self-induc": `PRIOR: 2 hit(s) outside any own thread`. Both hits are this thread's own v0+4 and v0+5 (prior.py counts them as outside; a labelling quirk, noted).
- "self term": `PRIOR: 0 hit(s) outside any own thread`.

**Ambiguity flag, best guess:** "the piece's own push" could mean the whole patch's self-velocity or only the curvature part. Best guess: the curvature part only. The 2-D part of a symmetric patch on itself is zero (no 2-D blob moves itself), and v0+7 already relied on that.

**First principles before running:**
- **Why a piece pushes itself.** Each piece is a thin ring of mass m (circulation m·Γ) at radius s, filling a patch of area ΔA = ½a²(ln u_hi − ln u_lo)·Δθ in the (ρ, θ) plane. A thin ring pushes itself along z at m/(4πs)·(ln(8s/r_p) − 1/4), with r_p = √(ΔA/π), treating the patch as a uniform disc of the same area. That is a model, and the patch is not a disc, so the term is AMBER until the calls pass.
- **It adds only to u_z, so only to the s² u_z part:** NUM += Σ m·m·s²·(1/(4πs))(ln(8s/r_p) − 1/4) over the same upper-half targets. No new kernel sums are needed.
- **Expected size:** in the thin ring at (8, 12), the floor is 1.6%. Each piece is about 1/96 of the ring, and its ln(8s/r_p) is about 6 against the ring's ln(8R/a) of about 5. So I expect roughly +1 to 2%, the right size to close it.

| call | test | pass if |
|---|---|---|
| H1 | thin ring corrected: (6, 12) and (8, 12) agree | relative difference < 0.5% |
| H2 (my guess) | thin ring corrected at (8, 12) within 1% of Kelvin–Saffman | \|r − 1\| < 0.01 |
| H3 | v0's ring corrected over the thin ring corrected, both (8, 12), stays within 0.005 of v0+8's 0.9426 | yes; then TN103 earns LIT |
| KB known-bad | the correction with its sign flipped | the thin ring at (8, 12) moves further from 1 than uncorrected |

**Price:** one cheap program per ring and cut (4 of them: node positions, one log each, no kernel), plus a combiner. About 0.3M. Ledger tr8, stop 1M, guard 0.1M.

**v0+9 note, after the first program, before any other run:** rs_m612 measured 470,311 steps against a 60,000 price (7.8×). Building every node's s and z arrays costs about 3,000 steps a node, and the remaining three would have gone over the 1M stop. **Fix, before the rest ran:** the program now computes s only for its own upper-half targets, with no arrays, priced 250k. **Known-bad added:** the rewritten program, run again at v0's ring (6, 12) as rs_m612b, must give rs_m612's SC exactly. Ledger repriced with that note.

**v0+9 note 2, after the stop refused:** rs_m612b came in at 240,290 steps and matched rs_m612's SC exactly (0.001195071464395604, known-bad passed). tr8 then held 710,601 steps, and its 1M stop refused the remaining three programs. **The stop worked as designed.** My price of 0.3M was wrong twice: the node build, then 240k a program, not the few thousand I assumed. **Decision (mine, recorded, not hidden):** finish on a second ledger, tr8b, with its own stop of 1.2M for the three remaining programs and the combiner (about 0.85M projected). v0+9 then costs about 1.6M in total against 0.3M priced: a 5× price miss, booked as such.

## v0+9 result · 2026-12-11 · the floor was the self-push; with it put back the thin ring hits Kelvin–Saffman, and the formula is 5.6% fast at a/R 0.24

| call | test | result | stamp |
|---|---|---|---|
| H1 | thin ring corrected, (6, 12) against (8, 12), < 0.5% | 0.020% (0.99893, 0.99874) | **LIT** |
| H2 (my guess) | thin ring corrected (8, 12) within 1% of Kelvin–Saffman | 0.13% short | **LIT** |
| H3 | the corrected share stays within 0.005 of v0+8's 0.9426 | 0.9456, moved 0.0030 | **LIT** |
| KB known-bad | sign flipped: the thin ring moves further from 1 | 0.9686, 3.1% off against 1.6% uncorrected | **LIT** |
| R known-bad | the rewritten cheap program reproduces the first | SC 0.001195071464395604 both | **LIT** |

| ring | raw (6, 12) | raw (8, 12) | corrected (6, 12) | corrected (8, 12) |
|---|---|---|---|---|
| thin, a/R 0.05 | 0.9793 | 0.9837 | 0.9989 | 0.9987 |
| v0, a/R 0.24 | 0.9231 | 0.9272 | 0.9452 | 0.9444 |

**Reading:**
1. **The floor was the skipped self-pushes.** Putting each piece's own thin-ring push back, as a disc of equal area, takes the thin ring from 1.6% short to 0.13%. Both cuts agree to 0.02%. The method is now clean, and Kelvin–Saffman holds for the thin ring, as it should.
2. **The formula's error at a/R 0.24 is 5.6%.** v0's ring with no grid and no wall runs at 0.944 of Kelvin–Saffman, converged: (6, 12) and (8, 12) agree to 0.09%. The cancelled estimate of v0+8, 0.9426 (TN103, AMBER), is confirmed within 0.003 by the corrected 0.9456 (TN117, LIT). TN103 stays AMBER by the append-only rule; TN117 is the row to cite.
3. **The gap at the 20-row wall, final split:**
   - the formula, 0.944;
   - the grid and the wall together, 0.828 / 0.944 = 0.877, about 12%;
   - the start and the grid's ψ, cleared.
   This thread's question, why v0 ran at 0.717 and then 0.828, is answered to the wall/grid split, which is still AMBER (v0+2's no-wall fit).

**Spend:** tr8 710,601 + tr8b 896,125 = 1,606,726 steps against a 0.3M price, a 5.4× miss. The tr8 stop refused correctly. Caught by a control (the stop); the fix (no node arrays) was mine.

## Closing table · thin_ring · 2026-12-11, refreshed after v0+9 (thread closed)

| block | question | answer | stamps |
|---|---|---|---|
| v0 | does a thin Gaussian ring travel at Kelvin's speed? | the right way, at 0.717 of Kelvin–Saffman in a 1-radius tube | 16 LIT, 1 DEAD |
| v0+1 | wall or grid (confounded) | leans to the wall; each ring changed two variables | 9 LIT, 3 DEAD |
| v0+2 | same ring, wall moved | 0.717 → 0.828 → 0.861; no-wall fit about 0.90 (AMBER) | 12 LIT, 3 AMBER |
| v0+3 | close | 16 of 16 at the gate | evidence files only |
| v0+4 | is the last 10% in the grid's ψ? | no: the grid's ψ is about 2% strong near the core, 0.27% in the hole | 8 LIT, 3 AMBER, 2 DEAD |
| v0+5 | is it the core's steep flow? | partly: the grid's u_z inside the core is about 6% low (0.944 fitted, 0.915 at the widest wall), 1.7% high in the hole | 10 LIT, 2 AMBER, 1 DEAD |
| v0+6 | is it the unsettled start? | no: speed over Kelvin moves 0.0015 in one step (0.8282 → 0.8267) | 10 LIT |
| v0+7 | is it the thin-core formula? | yes, the biggest share: with no grid the ring runs at 0.927 (0.932 extrapolated) of Kelvin–Saffman; calibration ring 0.979, not converged | 14 LIT, 2 AMBER, 2 DEAD |
| v0+8 | does the calibration settle? | no, it has a floor shared by both rings (thin 0.984); formula alone about 6% fast at a/R 0.24 (0.943, AMBER) | 7 LIT, 1 AMBER, 1 DEAD |
| v0+9 | can the floor be removed? | yes: the self-pushes put back; thin ring 0.9987, v0's ring 0.9444, converged; the formula is 5.6% fast at a/R 0.24 | 16 LIT |

**Stamps:** 123 rows, 102 LIT, 11 AMBER, 10 DEAD

**The DEAD rows, their reasons quoted from the result tables:**
- TN13: K2 within 25% of Kelvin–Saffman: 0.717, 28.3% slow — DEAD
- TN23: W5 A's axis leak under 1e-3 of the peak: 1.14e-3 — DEAD
- TN28: W1 resolution dominates, B's ratio above A's: B 0.641 < A 0.779; W2 B above v0's 0.717: 0.641 — DEAD
- TN29: W3 B's axis leak under 1e-3 of the peak: 2.85e-3 — DEAD
- TN47: P2 known-bad, AGM without its 2ⁿ weights, Legendre miss over 1e-3: 2.75e-4 — DEAD
- TN53: P3 grid ψ near the core 5–15% weaker than the continuum: 2.3% stronger — DEAD
- TN68: V2 grid u_z in the hole within 1% of exact: 1.7% high — DEAD
- TN90: F0 thin ring (a/R 0.05) at (6, 12) within 1% of Kelvin–Saffman: 0.9793, 2.07% short — DEAD
- TN93: F2 v0's ring continuum within 3% of Kelvin–Saffman: 0.9272, 7.3% short — DEAD
- TN100: G1 thin ring (8, 12) within 1% of Kelvin–Saffman: 0.9837, 1.63% short — DEAD

**The AMBER rows:** TN42–TN44, TN52, TN54, TN55, TN64, TN67: every wall fit (three points, three parameters). TN97: n_u extrapolation assuming 1/n². TN98: grid over a continuum value still converging. TN103: the cancelled share, since confirmed by TN117 (LIT).

**Spend:** 146,888,535 I-13 steps across ten ledgers (tr 7,709,368; tr1 15,522,539; tr2 22,706,515; tr3 8,796,936; tr4 10,853,834; tr5 32,746,525; tr6 31,641,444; tr7 15,304,648; tr8 710,601; tr8b 896,125). Commit-time inspections are in no ledger.

**What the board can't see:** the wall/grid split inside the 12% (AMBER fit only); the formula's error as a function of a/R (two points); whether the disc model of a piece's self-push holds for long thin patches (it closed the floor to 0.13%, but that is one test).

Bound: TN1–TN123, links R1L–R30L. RULEBOOK v0+117 to v0+120, v0+124 to v0+129.

## v0+10 · 2026-12-11 · how the formula's error grows with core size: a middle ring at a/R 0.12. Pre-registration (before any run)

**prior.py, count lines verbatim:** "power law": `PRIOR: 4 hit(s) outside any own thread`; "exponent": `PRIOR: 12 hit(s) outside any own thread` (four_forces, keep_spinning v0+19, and kelvin v0+1's melting-point scaling; none is a vortex-ring speed).

**Ambiguity flag, best guess:** "map the error" could mean many points or one. Best guess: one middle point, a = 0.054 (a/R = 0.12), halfway in log between the two rings already measured. That is enough to read an exponent.

**First principles before running:**
- **Where the error comes from.** Kelvin–Saffman is the first term of a thin-core expansion. The next term comes from the core's shape bending under the ring's own curvature. It has size (a/R)², with a possible ln(R/a) factor.
- **Two predictions from v0's ring's error, e(0.24) = 1 − 0.9444 = 0.0556:**
  - pure (a/R)² gives e(0.12) = 0.0139, so r = 0.986;
  - (a/R)² ln(8R/a) gives 0.25 · ln(66.7)/ln(32.7) · 0.0556 ≈ 0.0168, so r ≈ 0.983.
- **The exponent:** p = ln(e(0.24)/e(0.12))/ln 2 is 2 for the pure law, about 1.73 for the log law.
- **Method:** the same as v0+9, at (6, 12). The self-drift is added, and v0+9 showed that cut and (8, 12) agree to 0.1% once it is.

| call | test | pass if |
|---|---|---|
| J1 (my guess) | middle ring corrected, within 0.005 of 0.986 | \|r − 0.986\| < 0.005 |
| J2 | the exponent p, reported | AMBER (two error points, and a model) |
| KB known-bad | middle ring with the self-drift sign flipped | off 1 by more than 1% |
| R | the combiner reproduces v0+9's corrected v0 ring at (6, 12) from stored parts | equal to TN114 |

**Price:** 36 targets × 71 calls = 2,556 calls × about 3,000 steps ≈ 7.7M in 3 programs, plus the self-drift program at about 0.25M, plus a combiner. About 8M in total. Ledger tr9, stop 9.5M, guard 0.3M.

## v0+10 result · 2026-12-11 · the formula's error grows as the square of core size

| call | test | result | stamp |
|---|---|---|---|
| J1 (my guess) | middle ring (a/R 0.12) corrected within 0.005 of 0.986 | 0.9870, 0.0010 off | **LIT** |
| J2 | the exponent p from e(0.24) = 0.0556 and e(0.12) = 0.0130 | 2.10 (2 is the pure square law; 1.73 with the log) | **AMBER** |
| KB known-bad | self-drift sign flipped | 0.9453, 5.5% off | **LIT** |
| R | v0's ring corrected at (6, 12) recomputed from stored parts | 0.9452310935272143, equal to TN114 | **LIT** |

| a/R | 0.05 | 0.12 | 0.24 |
|---|---|---|---|
| continuum over Kelvin–Saffman (self-drift added) | 0.9987 (8, 12) | 0.9870 (6, 12) | 0.9444 (8, 12) |
| error | 0.0013 | 0.0130 | 0.0556 |
| pure-square prediction from 0.24 | — | 0.9861 | — |
| square-with-log prediction | — | 0.9833 | — |

**Reading:**
1. **The thin-core formula's error goes as (a/R)².** Halving the core cut the error by 4.3× (p = 2.10). The pure square prediction lands 0.0009 from the measurement; the log-corrected one misses by 0.0037. A rule of thumb: **Kelvin–Saffman is fast by about 0.97·(a/R)²** for a Gaussian ring, about 1% at a/R 0.1 and 5.6% at 0.24.
2. **The thin ring fits too, roughly:** 0.97 × 0.05² = 0.0024, against 0.0013 measured. At that size the error is near the method's resolution (cuts agree to 0.02%, but the self-drift model is a disc approximation), so it isn't a clean third point.
3. **Caveat on p:** e(0.24) is at (8, 12) and e(0.12) at (6, 12). v0+9 showed those cuts differ by 0.09% for v0's ring once the self-drift is added. That moves p by about 0.02.

**Spend:** tr9 7,947,052 steps against about 8M priced and a 9.5M stop. One fault caught by a person (me) before it cost anything: rs.py's old `else:` branch would have run v0+9's combiner on the cmb10 job; I changed it to `elif job=='cmb'` before running.

## Closing table · thin_ring · 2026-12-11, refreshed after v0+10 (thread closed)

| block | question | answer | stamps |
|---|---|---|---|
| v0 | does a thin Gaussian ring travel at Kelvin's speed? | the right way, at 0.717 of Kelvin–Saffman in a 1-radius tube | 16 LIT, 1 DEAD |
| v0+1 | wall or grid (confounded) | leans to the wall; each ring changed two variables | 9 LIT, 3 DEAD |
| v0+2 | same ring, wall moved | 0.717 → 0.828 → 0.861; no-wall fit about 0.90 (AMBER) | 12 LIT, 3 AMBER |
| v0+3 | close | 16 of 16 at the gate | evidence files only |
| v0+4 | is the last 10% in the grid's ψ? | no: the grid's ψ is about 2% strong near the core, 0.27% in the hole | 8 LIT, 3 AMBER, 2 DEAD |
| v0+5 | is it the core's steep flow? | partly: the grid's u_z inside the core is about 6% low (0.944 fitted, 0.915 at the widest wall), 1.7% high in the hole | 10 LIT, 2 AMBER, 1 DEAD |
| v0+6 | is it the unsettled start? | no: speed over Kelvin moves 0.0015 in one step (0.8282 → 0.8267) | 10 LIT |
| v0+7 | is it the thin-core formula? | yes, the biggest share: with no grid the ring runs at 0.927 (0.932 extrapolated) of Kelvin–Saffman; calibration ring 0.979, not converged | 14 LIT, 2 AMBER, 2 DEAD |
| v0+8 | does the calibration settle? | no, it has a floor shared by both rings (thin 0.984); formula alone about 6% fast at a/R 0.24 (0.943, AMBER) | 7 LIT, 1 AMBER, 1 DEAD |
| v0+9 | can the floor be removed? | yes: the self-pushes put back; thin ring 0.9987, v0's ring 0.9444, converged; the formula is 5.6% fast at a/R 0.24 | 16 LIT |
| v0+10 | how does the formula's error grow? | as (a/R)²: 1.3% at a/R 0.12, p = 2.10 (AMBER); the square prediction misses by 0.001 | 10 LIT, 1 AMBER |

**Stamps:** 134 rows, 112 LIT, 12 AMBER, 10 DEAD

**The DEAD rows, their reasons quoted from the result tables:**
- TN13: K2 within 25% of Kelvin–Saffman: 0.717, 28.3% slow — DEAD
- TN23: W5 A's axis leak under 1e-3 of the peak: 1.14e-3 — DEAD
- TN28: W1 resolution dominates, B's ratio above A's: B 0.641 < A 0.779; W2 B above v0's 0.717: 0.641 — DEAD
- TN29: W3 B's axis leak under 1e-3 of the peak: 2.85e-3 — DEAD
- TN47: P2 known-bad, AGM without its 2ⁿ weights, Legendre miss over 1e-3: 2.75e-4 — DEAD
- TN53: P3 grid ψ near the core 5–15% weaker than the continuum: 2.3% stronger — DEAD
- TN68: V2 grid u_z in the hole within 1% of exact: 1.7% high — DEAD
- TN90: F0 thin ring (a/R 0.05) at (6, 12) within 1% of Kelvin–Saffman: 0.9793, 2.07% short — DEAD
- TN93: F2 v0's ring continuum within 3% of Kelvin–Saffman: 0.9272, 7.3% short — DEAD
- TN100: G1 thin ring (8, 12) within 1% of Kelvin–Saffman: 0.9837, 1.63% short — DEAD

**The AMBER rows:** TN42–TN44, TN52, TN54, TN55, TN64, TN67: every wall fit (three points, three parameters). TN97: n_u extrapolation assuming 1/n². TN98: grid over a continuum value still converging. TN103: the cancelled share, since confirmed by TN117 (LIT). TN129: an exponent from two error points at slightly different cuts.

**Spend:** 154,835,587 I-13 steps across eleven ledgers (tr 7,709,368; tr1 15,522,539; tr2 22,706,515; tr3 8,796,936; tr4 10,853,834; tr5 32,746,525; tr6 31,641,444; tr7 15,304,648; tr8 710,601; tr8b 896,125; tr9 7,947,052). Commit-time inspections are in no ledger.

**What the board can't see:** the wall/grid split inside the 12% at the 20-row wall (AMBER fit only); whether the 0.97·(a/R)² coefficient holds past a/R 0.24; whether the disc model of a piece's self-drift holds for long thin patches.

Bound: TN1–TN134, links R1L–R33L. RULEBOOK v0+117 to v0+120, v0+124 to v0+130.

**v0+10 correction, after commit, caught by a person (me):** the "0.97·(a/R)²" rule of thumb above was typed, not computed. Computed: e/(a/R)² is 0.966 at a/R 0.24, 0.902 at 0.12 and 0.52 at 0.05. The coefficient isn't constant, which is the same thing as p being 2.10 rather than 2. Corrected rule of thumb: **Kelvin–Saffman is fast by about 0.9·(a/R)² for a/R between 0.12 and 0.24**, AMBER. Below 0.1 the measured error is smaller than that rule gives, and it is near the method's resolution. The table above stands; reading 1's coefficient and reading 2's "0.0024" are replaced by this note.

## v0+11 · 2026-12-11 · a fourth wall point: test the wall fit, and split the grid from the wall. Pre-registration (before any grid run)

**prior.py, count lines verbatim:** "fourth point": `PRIOR: 0 hit(s) outside any own thread`; "overdetermin": `PRIOR: 0 hit(s) outside any own thread`.

**Corrections to my recommendation (before any run):**
- **M = 28 cannot run.** Stage cost grows about 0.274M per radial row: 5.48M at M = 20 and 6.58M at M = 24 (tr2 ledger). So M = 28 is about 7.7M against the VM's hard 8M cap, too close. **M = 26 instead:** wall at 1.6875; ψ about 6.3M, stage about 7.1M. That stage is above the ledger's default 7M cap, so ledger tr10 gets cap 7.9M (still under the VM's 8M).
- **Price is lower than quoted:** about 13.4M, not 18M. Stop 16M, guard 0.5M.
- **Known-bad changed:** a step-1 run at the old wall would cost another 10M. Instead, tr.py with M = 20 must regenerate tr_psi_M20.i13 and tr_stage_M20.i13 byte for byte (0 steps), as C4 did in v0+2.

**The prediction, computed before any grid run.** tr_pred26.i13 (782 steps, ledger tr10) evaluates v0+2's fit RINF − C·wall^(−PW) at wall 1.6875, with PW, C and RINF copied by script from tr_fit.out: **0.8707625916576701**.

| call | test | pass if |
|---|---|---|
| W1 | M = 26 ratio over Kelvin–Saffman against the three-point fit's 0.87076 | within 0.5% (relative) |
| W2 | Γ unchanged by the wall | within 1e-12 of M = 20's |
| W3 (my guess) | refit on the three widest walls (1.3125, 1.5625, 1.6875); its no-wall limit over the continuum's 0.9444 is the grid's own factor | between 0.94 and 0.98 (the grid 2 to 6% slow) |
| KB known-bad | tr.py M = 20 regenerates both M = 20 programs byte for byte | identical, 0 steps |

**Price:** ψ about 6.3M + stage about 7.1M + refit about 30k ≈ 13.4M. Ledger tr10, stop 16M, guard 0.5M, cap 7.9M.

## v0+11 result · 2026-12-11 · the wall fit predicted the fourth wall to 0.02%; the gap at the 20-row wall splits three ways

| call | test | result | stamp |
|---|---|---|---|
| W1 | M = 26 against the three-point fit's 0.87076 | 0.87097, 0.024% off | **LIT** |
| W2 | Γ unchanged by the wall | identical to every digit | **LIT** |
| W3 (my guess) | grid factor between 0.94 and 0.98 | 0.959 | **LIT** (the factor itself AMBER: an extrapolation) |
| KB known-bad | tr.py M = 20 regenerates both programs | IDENTICAL, both; 0 steps | **LIT** |

| radial rows M | wall at s | speed over Kelvin–Saffman |
|---|---|---|
| 15 | 1.0 | 0.717 |
| 20 | 1.3125 | 0.828 |
| 24 | 1.5625 | 0.861 |
| 26 | 1.6875 | **0.871** (predicted 0.871) |

Refit on the three widest walls: exponent 3.20 (was 3.36), no-wall limit **0.906** (was 0.903). The refit predicts the wall-1 point at 0.721 against the measured 0.717, a 0.004 miss, so all four points fit one curve.

**Reading, the thread's answer:** v0's ring at the 20-row wall runs at 0.828 of Kelvin–Saffman. The factors multiply:
- **the formula, 0.944:** Kelvin–Saffman is 5.6% fast for a core this fat (v0+9, LIT);
- **the grid, 0.959:** with no wall, the grid's ring would run 4.1% slow (AMBER: an extrapolation, though tested out of sample by W1). That is consistent with v0+5's u_z about 6% low inside the core, diluted across the ring;
- **the wall, 0.9145:** a tube of 1.3125 ring-radii costs 8.5%.

0.944 × 0.959 × 0.9145 reproduces 0.828 by construction. The two earlier suspects, the grid's ψ and the unsettled start, were cleared.

**Spend:** tr10 13,428,413 steps against a 13.4M price and a 16M stop. Every run was under its projection (ψ 0.93×, stage 0.96×).

## Closing table · thin_ring · 2026-12-11, refreshed after v0+11 (thread closed)

| block | question | answer | stamps |
|---|---|---|---|
| v0 | does a thin Gaussian ring travel at Kelvin's speed? | the right way, at 0.717 of Kelvin–Saffman in a 1-radius tube | 16 LIT, 1 DEAD |
| v0+1 | wall or grid (confounded) | leans to the wall; each ring changed two variables | 9 LIT, 3 DEAD |
| v0+2 | same ring, wall moved | 0.717 → 0.828 → 0.861; no-wall fit about 0.90 (AMBER) | 12 LIT, 3 AMBER |
| v0+3 | close | 16 of 16 at the gate | evidence files only |
| v0+4 | is the last 10% in the grid's ψ? | no: the grid's ψ is about 2% strong near the core, 0.27% in the hole | 8 LIT, 3 AMBER, 2 DEAD |
| v0+5 | is it the core's steep flow? | partly: the grid's u_z inside the core is about 6% low (0.944 fitted, 0.915 at the widest wall), 1.7% high in the hole | 10 LIT, 2 AMBER, 1 DEAD |
| v0+6 | is it the unsettled start? | no: speed over Kelvin moves 0.0015 in one step (0.8282 → 0.8267) | 10 LIT |
| v0+7 | is it the thin-core formula? | yes, the biggest share: with no grid the ring runs at 0.927 (0.932 extrapolated) of Kelvin–Saffman; calibration ring 0.979, not converged | 14 LIT, 2 AMBER, 2 DEAD |
| v0+8 | does the calibration settle? | no, it has a floor shared by both rings (thin 0.984); formula alone about 6% fast at a/R 0.24 (0.943, AMBER) | 7 LIT, 1 AMBER, 1 DEAD |
| v0+9 | can the floor be removed? | yes: the self-pushes put back; thin ring 0.9987, v0's ring 0.9444, converged; the formula is 5.6% fast at a/R 0.24 | 16 LIT |
| v0+10 | how does the formula's error grow? | as (a/R)²: 1.3% at a/R 0.12, p = 2.10 (AMBER); the square prediction misses by 0.001 | 10 LIT, 1 AMBER |
| v0+11 | does the wall fit hold, and what is the grid's share? | yes: M = 26 predicted to 0.02%; the 0.828 at the 20-row wall = formula 0.944 × grid 0.959 (AMBER) × wall 0.9145 | 8 LIT, 3 AMBER |

**Stamps:** 145 rows, 120 LIT, 15 AMBER, 10 DEAD

**The DEAD rows, their reasons quoted from the result tables:**
- TN13: K2 within 25% of Kelvin–Saffman: 0.717, 28.3% slow — DEAD
- TN23: W5 A's axis leak under 1e-3 of the peak: 1.14e-3 — DEAD
- TN28: W1 resolution dominates, B's ratio above A's: B 0.641 < A 0.779; W2 B above v0's 0.717: 0.641 — DEAD
- TN29: W3 B's axis leak under 1e-3 of the peak: 2.85e-3 — DEAD
- TN47: P2 known-bad, AGM without its 2ⁿ weights, Legendre miss over 1e-3: 2.75e-4 — DEAD
- TN53: P3 grid ψ near the core 5–15% weaker than the continuum: 2.3% stronger — DEAD
- TN68: V2 grid u_z in the hole within 1% of exact: 1.7% high — DEAD
- TN90: F0 thin ring (a/R 0.05) at (6, 12) within 1% of Kelvin–Saffman: 0.9793, 2.07% short — DEAD
- TN93: F2 v0's ring continuum within 3% of Kelvin–Saffman: 0.9272, 7.3% short — DEAD
- TN100: G1 thin ring (8, 12) within 1% of Kelvin–Saffman: 0.9837, 1.63% short — DEAD

**The AMBER rows:** TN42–TN44, TN52, TN54, TN55, TN64, TN67: every wall fit (three points, three parameters). TN97: n_u extrapolation assuming 1/n². TN98: grid over a continuum value still converging. TN103: the cancelled share, since confirmed by TN117 (LIT). TN129: an exponent from two error points at slightly different cuts. TN140–TN142: the three-widest-walls refit and the grid factor from it (an extrapolation to no wall).

**Spend:** 168,264,000 I-13 steps across twelve ledgers (tr 7,709,368; tr1 15,522,539; tr2 22,706,515; tr3 8,796,936; tr4 10,853,834; tr5 32,746,525; tr6 31,641,444; tr7 15,304,648; tr8 710,601; tr8b 896,125; tr9 7,947,052; tr10 13,428,413). Commit-time inspections are in no ledger.

**What the board can't see:** the no-wall grid value itself (only extrapolated); the grid factor at a finer spacing; whether the 0.9·(a/R)² rule holds beyond a/R 0.24.

Bound: TN1–TN145, links R1L–R36L. RULEBOOK v0+117 to v0+120, v0+124 to v0+131.

## v0+12 · 2026-12-11 · close thin_ring again, after v0+4 to v0+11. Pre-registration

**prior.py "closing", its count line verbatim:** `PRIOR: 151 hit(s) outside any own thread` (earlier closing blocks, the form this follows).

**Disclosed before the calls:** I ran `closing_gate.py --all` once before writing this block, to see where things stand. It printed 17 triggered, 17 passed. So X2 below is a re-run, not a prediction.

| call | test | pass if |
|---|---|---|
| X1 | closing_check.py on thin_ring (the v0+11 closing table) | passes |
| X2 | closing_gate.py --all | every triggered thread passes |
| X3 known-bad | TN100's reason line removed, in a copy | fails, naming TN100 |

Price: no machine programs; one seal program; the commit inspection.

### v0+12 results · 2026-12-11

| call | measured | stamp |
|---|---|---|
| X1 closing_check on thin_ring | passes: 145 rows, 120 LIT, 15 AMBER, 10 DEAD, 10 of 10 DEAD reasons listed (x1_v12.out) | LIT |
| X2 closing_gate --all | **17 triggered, 17 passed** (x2_v12.out) | LIT |
| X3 known-bad: TN100's reason removed | `// MISSING reason for TN100`, exit 1 (x3_v12_kb.out) | LIT |

**thin_ring is closed.** Its answer: v0's ring at the 20-row wall runs at 0.828 of Kelvin–Saffman = formula 0.944 × grid 0.959 (AMBER) × wall 0.9145. The v0+11 closing table above is the thread's record.

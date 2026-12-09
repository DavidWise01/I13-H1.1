# Where does the ring's circulation go? (new thread, 2026-12-08)
Data: the saved lone-ring tape (`../keep_spinning/law.i13` carries it as `EL`: η per cell, 21 snapshots, dt = 0.04, ν = 0.01, M = 7, H = 0.125, wall at s = 1). No flow run.

## v0 call (2026-12-08), written before any run
**Flags, from the code and the data on disk:**
1. **The brief's main call is already dead.** The "Γ 1 → 0.842" (v0+31, `GAMMA_20_VS_0`) came from the lone-ring tracker summing **every cell, signed**. So the *signed total* falls 16%. "Signed total changes < 2%" is **DEAD before the run**, and the suspicion that opposite-sign vorticity hides the loss cannot be the main story.
2. **First principles, corrected.** In axisymmetric flow d/dt ∫ω ds dz has no stretching term: the stretching ω·u_r/s and the meridional divergence −u_r/s cancel. With u_r = 0 at the wall and periodic z, circulation changes only by **viscous flux through the axis and the wall**.
   - The brief said √(νt) ≈ 0.09 keeps vorticity far from the axis. But the core is **σ ≈ 0.30 at R ≈ 0.42**, so the ring's vorticity already touches the axis.
   - There it **diffuses across and annihilates with its mirror image** (ω_θ is odd across the axis). That is real physics, not a solver error.
3. **The solver's own algebra (`ring_wide/wide.py`).** The viscous term ν(1/s²)E²(s²η) is a flux difference, so Σ s·η telescopes. Advection (Arakawa Jacobian ÷ s) conserves Σ sη exactly, and Heun preserves linear invariants. So, exactly in the discrete scheme:
   - dΓ/dt = −(ν/H²) Σ_j [ q(0,j)/s(−½) + q(M−1,j)/s(M−½) ], with q = s²η, s(−½) = H/2, s(M−½) = 6.5H;
   - **axis term** = −2(ν/H) Σ_j η(0,j);
   - **wall term** = −(ν/H²)·(0.875²/0.8125) Σ_j η(6,j).
4. **Snapshot budget.** The tape holds every step, so ΔΓ is predicted by trapezoid over snapshots. Heun's true average uses the predictor state, so a small O(dt²) residual is expected.

**Calls:**

| # | call |
|---|---|
| C0 (brief) | signed total changes < 2% → **DEAD on disk** (kept for the record) |
| C1 (mine) | **budget closes:** ΔΓ predicted from the two boundary fluxes matches the measured ΔΓ within **10%** of the loss |
| C2 (mine) | **the axis term carries ≥ 60%** of the loss; the wall term the rest (continuum estimate: axis ≈ 3.7%, wall ≈ 1.3% of Γ) |
| C3 (brief) | the negative part covers ≥ 80% of the positive part's fall → **I call DEAD** (flag 1) |
| C4 (brief) | boundary-adjacent cells carry < 1% of the total → **I call DEAD**: the axis row (s = H) holds much of the core's tail |
| KB1 (brief) | Σ\|ω\| changes by ≥ 10% |
| KB2 (mine) | drop the axis term: closure must fail by at least the axis share. If it doesn't, the budget can't tell the terms apart. |

**Cost:** one pass of sums plus the flux per snapshot. Priced on a 5-step probe first; expected **~0.3M**.

## v0 result (2026-12-08)
**Runs:** probe 56,852 + `budget.i13` 435,002 = **0.49M** (estimate ~0.3M).

**Correction to my own call, flag 3:**
- I wrote the wall face as s(M−½) = 0.8125. The code's `cc(i)` puts it at (i + 1.5)H = **7.5H = 0.9375**.
- The program uses 0.9375, matching the solver. The 0.8125 in the call text was my arithmetic slip; no number below depends on it.

**Budget (Γ = Σ s·η over all cells, signed; discrete units):**

| quantity | value |
|---|---|
| Γ step 0 → step 20 | 142.467 → 119.983 (**0.84218**, reproduces v0+31 exactly: difference 0) |
| ΔΓ measured | −22.484 |
| ΔΓ predicted from the two boundary fluxes (trapezoid) | −22.406 |
| closure residual | **0.35%** of the loss |
| axis-face flux | −22.364 (**99.5%** of the loss) |
| wall-face flux | −0.042 (**0.19%**) |
| positive part | 142.47 → 120.88 |
| negative part | **0** → −0.89 |
| \|ω\| total | −14.5% |
| axis row (s = H) share of Γ | 16.9% → 16.1% |
| wall row share of Γ | 0 → 0.2% |

| # | call | result | stamp |
|---|---|---|---|
| C0 (brief) | signed total changes < 2% | −15.8% (DEAD on disk before the run; reproduced) | **DEAD** |
| C1 (mine) | budget closes within 10% | **0.35%** | **LIT** |
| C2 (mine) | axis ≥ 60% of the loss | **99.5%** | **LIT** |
| — | my continuum estimate: axis ≈ 3.7% of Γ, wall ≈ 1.3% | axis **15.7%**, wall **0.03%** | **DEAD on size** |
| C3 (brief) | negative part covers ≥ 80% of the positive fall | **4.1%** | **DEAD** (as I called) |
| C4 (brief) | boundary-adjacent cells < 1% of the total | axis row **17%** (wall row 0–0.2%) | **DEAD** (as I called) |
| KB1 | \|ω\| total changes ≥ 10% | −14.5% | **LIT** |
| KB2 | dropping the axis term breaks closure by ≥ the axis share | closure misses **99.8%** | **LIT** |

**Reading:**
1. **Where the circulation goes (LIT):** across the axis. The ring's azimuthal vorticity diffuses into the axis and annihilates with its mirror image, because ω_θ is odd across the axis. The solver does this through one flux term, and that term accounts for **99.5%** of the loss, with the budget closing to 0.35%.
   - It is not a numerical leak: advection and the time-stepper conserve Γ exactly.
   - It is not hidden opposite-sign vorticity (4%).
   - It is not the wall (0.2%).
2. **Why so fast:** this is not a thin ring. Its core (σ ≈ 0.30) is **0.7 of its radius** (R ≈ 0.42), and **17% of its circulation sits in the cells next to the axis**. A fat ring overlapping its own mirror loses circulation to it at a rate the brief's √(νt) ≈ 0.09 argument misses entirely.
3. **The magnitude is grid-bound (AMBER).** The discrete axis flux reads η at the first cell (s = H) as η at the axis. That is a first-order stand-in, and it is 4× my continuum estimate. The mechanism and the budget are LIT; the rate on a finer grid is open.
4. **Back-link:** the speed law's Γ term (v0+31) was real circulation loss. But it came from a fat ring overlapping its mirror, the regime (σ/R ≈ 0.7) where the thin-ring law does not apply. That is another reason the law stays withdrawn.

## v1 call (2026-12-08): how much of the loss rate is the grid? Axis value extrapolated from the saved tape
**Flags, written first:**
1. **What the solver's axis flux really is.** At the axis face the solver computes (q₀ − 0)/(H·H/2) with q = s²η, which is exactly **2η(H)**. The continuum flux is **2η(0)**: with ω ≈ a·s near the axis, (1/s)∂(sω)/∂s → 2a = 2η(0). So the grid's stand-in is the first cell's η, and the ratio (true / solver) = **η(0)/η(H)**.
2. **Fit in s², not s.** ω_θ is odd across the axis, so η = ω/s is **even**: η(s) = a + b·s² + c·s⁴ + … A general quadratic in s (the brief's "fit η across three cells") adds an odd term the physics forbids. Three estimates, all reported, with their spread as the honest uncertainty:
   - **E2:** a + b·s² through cells 0 and 1 (the main estimate);
   - **E3:** a + b·s² + c·s⁴ through cells 0, 1, 2;
   - **Q (the brief's):** a + b·s + c·s² through cells 0, 1, 2. Printed, not trusted.
3. **The brief's second call is not independent.** If the second-order flux is a fraction f of the first-order one, a budget built from it is off by (1 − f) by construction. "Residual > 20%" just restates "f < 0.8". It is kept as arithmetic, not as a test.
4. **The ring is not Gaussian.** It is a compact vortex with swirl (`wide.INIT_RING`), so no Gaussian shortcut. **My guess from the shape:** η grows from the axis toward the core, so η(0) < η(H). **f between 0.45 and 0.80**, i.e. a true loss of about 7–13% instead of 16%. The brief said 25–60%.

**Calls:**

| # | call |
|---|---|
| A1 (brief) | f = flux(E2)/flux(solver), summed over 20 steps, in **[0.25, 0.60]** |
| A1' (mine) | f in **[0.45, 0.80]** |
| A2 | E2 and E3 agree within 10% (the even fit is stable); Q differs from E2 by more than they differ from each other |
| A3 (brief, arithmetic) | the E2-based budget misses closure by 1 − f; printed only |
| KB-silent | planted constant η: **E2 − first cell = 0 exactly** |
| KB-noise | planted η = a + b·s² (a = 3, b = 5): E2 returns **a to 1e-9**, and first cell − E2 = **b·H² = 0.078125** exactly. The brief's 1% bar is too loose for an exact-form fit. |

**Upgrades, same issue:**
- **Budget banner:** `run_loud.py` gains a budget mode. A first line `!!! BUDGET OPEN: residual …` when |CLOSURE_RESIDUAL_FRAC| > 1%, else `BUDGET CLOSED: residual …`. Applied to `budget.out` before sealing it.
- **σ/R printed:** the new program prints SIGMA_OVER_R at steps 0 and 20 (whole-ring and core R). The σ and R values are pasted from `law.out` and the ratio is computed here.
- **Bind:** closure 0.35%, axis share 99.5%, Γ ratio 0.842 → three BOUND rows; `budget.out` sealed as S43. Guard, re-seal, hook.

**Cost:** probe on one snapshot, then ~0.15M; binding ~1.5M (guard runs dominated by re-checking BOUND.md's seal).

## v1 result (2026-12-08)
**Runs:** probe 18,975 + `axis.i13` 693,971 = **0.71M** (estimate ~0.15M: three fits × 32 z-rows × 21 snapshots × trapezoid, more than I priced).

**Known-bads (planted single snapshots), all exact:**
- constant η: E2 − first cell = **0**;
- η = 3 + 5s²: E2 returns **3** (error 0), and first cell − E2 = **0.078125 = b·H²** (error 0).

**Axis flux over 20 steps, true estimate ÷ solver's first-cell stand-in:**

| fit | f | vs E2 |
|---|---|---|
| E2 (a + b·s², cells 0–1) | **1.0518** | — |
| E3 (a + b·s² + c·s⁴, cells 0–2) | **1.0537** | +0.17% |
| Q, the brief's (a + b·s + c·s²) | 1.0700 | +1.7% |

By snapshot: f = 1.041 (step 0), 1.054 (step 10), 1.056 (step 20).

| # | call | result | stamp |
|---|---|---|---|
| A1 (brief) | f in [0.25, 0.60] | **1.052** | **DEAD** |
| A1' (mine) | f in [0.45, 0.80] | **1.052** | **DEAD** |
| A2 | E2 and E3 agree within 10%; Q further from E2 than they are from each other | 0.17% vs 1.7% | **LIT** |
| A3 (brief, arithmetic) | the E2 budget misses by > 20% | misses by **−5.2%** (over-predicts) | **DEAD** |
| KB-silent / KB-noise | exact | exact | **LIT** |

**Reading:**
1. **The grid is not inflating the loss; it slightly under-reads it.** η is highest **at** the axis and falls off toward the first cells, so the first-cell stand-in is ~5% low. On this field the axis loss rate is ≈ **16.5%** over 20 steps (solver: 15.7%).
2. **Why both calls were wrong:** we pictured a thin ring whose vorticity peaks at R and fades toward the axis. `INIT_RING` builds a compact vortex in which η is near-uniform inside, flattest at the axis: closer to a **vortex blob straddling the axis** than to a ring with a hole. Measured regime: **σ/R = 0.74 → 0.61** (whole-ring R), **0.72 → 0.71** (core R).
3. **Scope (AMBER):** this compares the solver's axis stand-in with a smooth extrapolation **of the same field**. Whether a finer grid would evolve a different field near the axis is not tested. "The 16% is physics for this vortex shape" is LIT within this grid, AMBER beyond it.

**Upgrades done:**
- `run_loud.py` budget mode: `budget.out` now opens with `BUDGET CLOSED: residual 0.35%`; a planted 20% budget shouts `!!! BUDGET OPEN`.
- σ/R printed in `axis.out`.
- Binding: next block.

## v1 addendum (2026-12-08): what the "ring" actually is (concept correction)
`ring_wide/wide.py` `INIT_RING(K=3, a=0.6)` sets vorticity only where √(s² + (z − z0)²) < a, i.e. inside a **sphere of radius 0.6 centred on the axis**.
- With K = 3 (spherical Bessel j₁) it is a **swirling Hill's spherical vortex** (Hill's vortex with swirl), not a ring with a hole.
- Every "ring" in keep_spinning and here is this object. "R" there is the **impulse-weighted mean radius** of the ball's vorticity, not a ring radius.
- σ/R ≈ 0.7 is not "a fat ring": it is what a ball looks like when measured as a ring.

**This explains v1's surprise from first principles.**
- Plain Hill's vortex has ω = A·s inside, so η = ω/s is **constant**: flattest exactly at the axis. The axis therefore carries the full interior η along the whole diameter 2a.
- Γ = ∫∫ s·η ds dz over the half-disc = η·(2/3)a³, and the axis flux is 2ν·η·2a.
- So **dΓ/dt ÷ Γ = −6ν/a² = −0.167 per unit time**, about **13% over t = 0.8** (no swirl, no decay).
- Measured: 15.7% (solver), 16.5% (extrapolated). The swirl term and the evolving field account for the rest. **AMBER until computed.**

The keep_spinning results stand as measurements of this object. Their *words* ("ring", "core", "radius R", "thin-ring law") applied ring language to a ball. The thin-ring law's withdrawal stands, now with a sharper reason: it was a law for a different object.

## v2 call (2026-12-08): the ball's exact loss rate at t = 0, against the grid's step 0
**Flags, from the formula first:**
1. **The quadrature is one-dimensional.** From `INIT_RING`, η = (K²g(r) + C)/a², which depends on r only. For K = 3 it is **(C/a²)·φ(r)/φ(1)**, with φ(x) = j₁(3x)/(3x). In polar coordinates about the ball's centre (s = a·r·sinθ, z − z0 = a·r·cosθ, θ ∈ [0, π]):
   - Γ₀ = 2a³ ∫₀¹ r²·η dr;
   - axis flux = 2ν ∫η(0,z) dz = 4νa ∫₀¹ η dr;
   - **rate = (2ν/a²) · ∫φ dr / ∫r²φ dr.** C and φ(1) cancel.

   No 2-D sub-grid is needed; Simpson on smooth 1-D integrands converges fast.
2. **The brief's known-bad can't fail.** Plain Hill (K = 0) has η constant, so the ratio is exactly 3 and 6ν/a² falls out of the algebra, to round-off. It stays, but it can't make noise. **Added known-bads that must make noise:**
   - (a) drop the r² weight from Γ: the rate must change by ≥ 2×;
   - (b) a coarse Simpson (4 intervals) must differ from the fine one (200) by more than the fine one's own error.
3. **"Grid's step-0 rate."** It is (axis flux)/(Γ) on the tape at step 0, in matching units (continuum Γ = H²·Σsη; axis flux = 2ν·H·Ση(0,j)). Reported as **flux ratio, Γ ratio and rate ratio separately**, because the grid can miss both the axis value (v1: 4% low at step 0) and Γ itself (cells start at s = H/2; the ball's edge is a jump in η).
4. **My hand estimate (Simpson, 2 intervals):**
   - ∫φ ≈ 0.251 and ∫r²φ ≈ 0.0632, so **rate ≈ 0.22 per unit time** (plain Hill 0.167; the swirl raises it, since φ falls from the centre);
   - Γ₀ ≈ 2.35 continuum against the grid's H²·142.47 = 2.226, so the grid Γ is ≈ 5% low.

**Calls:**

| # | call |
|---|---|
| T1 (brief) | grid t = 0 rate within 10% of the continuum rate |
| T2 (brief) | the swirling ball's rate > plain Hill's 0.1667 |
| T3 (brief) | grid rate 3–6% below the continuum's |
| **mine** | continuum rate **0.21–0.23**; grid Γ **3–8% low**; grid axis flux also low (v1: 4%); **the two lows partly cancel**, so grid rate within **±5%** of the continuum (T3's 3–6% below **at risk**) |
| KB0 (brief) | K = 0 gives 6ν/a² = 0.16667 to 0.1% (cannot fail; kept) |
| KBa / KBb | flag 2 |

**Cost:** coarse probe first. Counting loops: 2 integrands × 201 Simpson points × a ~20-term sine/cosine series, plus one 32-term sum from the tape ≈ **0.1M**.

## v2 result (2026-12-08)
**Runs:** probe 77,417 + `exact.i13` 4,516,541 = **4.6M** (call: ~0.1M, **45× under**).
- The miss: every η(r) call recomputed the constants φ(1) and C, each through j₁(3), i.e. 25-term sine and cosine series. I counted the loops (points × fields) and missed the **work repeated inside every call**. Caching three constants would have cost ~0.15M.
- **≈ 4.3M of this run was avoidable.** Logged as waste.

**Regression (that the formula is the solver's):** the K = 3 formula reproduces two tape cells at step 0 to **5·10⁻¹⁶ and 3·10⁻¹⁶** relative.

| quantity | value |
|---|---|
| ∫₀¹ φ dr / ∫₀¹ r²φ dr (Simpson, 200 intervals) | 21.534 / 5.4367 |
| **continuum t = 0 loss rate (swirling ball, K = 3)** | **0.220051** per unit time (200 vs 100 intervals: differ by 4·10⁻¹¹) |
| plain Hill (K = 0) | 0.166667, i.e. 6ν/a² to 6·10⁻¹⁷ |
| swirl ÷ plain | **1.320** |
| continuum Γ₀ / grid Γ₀ (H²Σsη) | 2.3487 / 2.2260 → grid **5.2% low** |
| continuum axis flux / grid axis flux | 0.51682 / 0.48115 → grid **6.9% low** |
| **grid t = 0 rate** | **0.216145**, i.e. **1.8% below** the continuum |

| # | call | result | stamp |
|---|---|---|---|
| T1 (brief) | grid rate within 10% of the continuum | 1.8% | **LIT** |
| T2 (brief) | swirl raises the rate above plain Hill's | ×1.32 | **LIT** |
| T3 (brief) | grid rate 3–6% below the continuum | 1.8% below | **DEAD** |
| mine | continuum 0.21–0.23; grid Γ 3–8% low; the two lows partly cancel; grid within ±5% | 0.2201; 5.2% low; flux 6.9% low; rate −1.8% | **LIT** |
| KB0 (brief, can't fail) | K = 0 gives 6ν/a² | exact | **LIT** (vacuous, as flagged) |
| KBa | dropping r² changes the rate ≥ 2× | ×3.96 | **LIT** |
| KBb | coarse (4 intervals) differs from fine by more than fine's own error | 4.6·10⁵ × | **LIT** |

**Reading:**
1. **At t = 0 the grid's loss rate is right to 1.8%.** It under-counts the ball's circulation (cells start at s = H/2, and η jumps to 0 at the ball's edge) and its axis flux (first-cell stand-in) by similar amounts, and the two cancel in the ratio.
2. **The 16% over the run is physics for this vortex.** Exact t = 0 rate 0.220 per unit time; ×0.8 = 17.6% if it stayed constant. The run's 15.7% fits a rate that eases as the ball spreads.
3. **Swirl matters:** the swirling ball's η is peaked at its centre (φ falls from 1/3 to 0.115 at the edge), which raises the axis flux per unit circulation by 32% over plain Hill's flat η.
4. **Thread status:** "where does the circulation go" is answered (axis, 99.5%), its rate is checked against the exact formula at t = 0 (1.8%), and the object is named (swirling Hill's spherical vortex). **The thread can close.**

## v3 call (2026-12-08): close the thread. Cached constants, then bind
**Flags, written first:**
1. **"To the last digit" rules out caching 1/a².** Caching a *rearranged* expression (C/a²/φ(1) as one factor) changes the order of floating-point operations and can move the last digit. To reproduce every output bit for bit, the cached program keeps **the same expression** `CC / (A * A) * phi(K, r) / P1` and only replaces the calls `cc(K)` → CC and `phi(K, 1)` → P1. The brief's 1/a² cache is dropped for that reason.
2. **≤ 0.2M is dead by arithmetic.** Caching removes 2 of the 3 j₁ evaluations per η call, but φ(r) itself still needs j₁(3r): two 25-term series, ~450 steps per call. K = 3 makes ~614 calls (Simpson 200 × 2 integrands, 100 × 2, 4 × 2), so ≈ 0.28M, plus K = 0 and the tape (EL is parsed every run, ~0.05M). **My call: 0.3–0.4M** (still ~12× cheaper than 4.5M). Truncating the series would change digits, so flag 1 forbids it.
3. **The tape check can't be `eq 0`.** `CELL_A_REL` is 5.4·10⁻¹⁶, not 0: round-off between the solver's evaluation order and mine. It is bound as **`dg` 0.000000000000** (12 decimals: |x| ≤ 5·10⁻¹³). That still fails loudly under the known-bad, which moves it by percent.
4. **The known-bad's rate is "unchanged", not bit-identical.** With P1 = φ(0.99), the 1/P1 factor cancels in I0/I2 algebraically, but the rounding of the two sums can differ in the last place. Call: rate unchanged to **≤ 10⁻¹⁴ relative**; Γ and the axis flux shift by **φ(1)/φ(0.99)** (a few %); the tape check fails by the same factor.

**Calls:**

| # | call |
|---|---|
| X1 | cached program reproduces every numeric output of `exact.i13` **bit for bit** |
| X2 (brief) | ≤ 0.2M → **DEAD by arithmetic**; mine: 0.3–0.4M |
| X3 | after binding 3 rows the page is **104/104**; the guard forges only those 3 |
| KB | wrong P1 = φ(0.99): RATE_CONT moves ≤ 10⁻¹⁴ relative; GAMMA_CONT and AXFLUX_CONT move by φ(1)/φ(0.99); CELL_A_REL and CELL_B_REL ≫ 10⁻¹³ (the tape check fails) |

## v3 result (2026-12-08): thread closed and bound
**Runs:** `exact_cached.i13` 1,480,905 + `exact_kb.i13` 1,480,905 = **2.96M**.

| # | call | result | stamp |
|---|---|---|---|
| X1 | cached reproduces every output of v2 bit for bit | **32 of 32 identical** | **LIT** |
| X2 (brief) | ≤ 0.2M | 1.48M | **DEAD** |
| X2' (mine) | 0.3–0.4M | 1.48M (**3.05× cheaper** than v2's 4.52M, not the ~12× I priced) | **DEAD** |
| KB | wrong φ(1): rate ≤ 10⁻¹⁴ rel; Γ and flux move by φ(1)/φ(0.99); tape check fails | rate moved **5·10⁻¹⁷** rel; Γ and flux **−2.53%**; CELL_A/B_REL **0.02598** | **LIT** |

**Why my price was wrong (rethink):** I priced φ(r) at ~450 steps per call (two 25-term series). Measured: ~2,000. Each series term is a recursive call carrying a division and four multiplications, plus the call's own overhead. Caching removed 2 of 3 j₁ evaluations, as designed. The third is the integrand itself and can't be cached.
**Rule:** price a unit call by running it once, not by counting terms.

**Bound** (BOUND.md v0+37, from `exact_cached.out`, sealed S45):

| row | quantity | value |
|---|---|---|
| XR1 | exact t = 0 rate | 0.2201 |
| XR2 | grid ÷ exact | 0.9823 |
| XR3 | formula reproduces tape, as `dg` to 12 decimals | 0.000000000000 |

**Thread summary (circulation, v0–v3):**
- **Where:** the axis, **99.5%** of the loss; budget closes to **0.35%**.
- **How fast:** the exact t = 0 rate **0.2201**; the grid is right to **1.8%** through two cancelling under-counts (Γ −5.2%, flux −6.9%).
- **What:** a **swirling Hill's spherical vortex**, not a ring. Swirl raises the leak rate ×1.32 over plain Hill.
- **Open (AMBER):** how a finer grid would evolve the field near the axis.

## v0+1 note, 2026-12-09, from casimir v1 (append-only; the text above stands as written)
- **DEAD:** "It is not a numerical leak: advection and the time-stepper conserve Γ exactly." With fields zero outside the grid, Arakawa's Jacobian does not keep Σ J. It leaks Γ through the axis ghost row.
- On this tape the leak integrates to −0.0766: 0.34% of the loss, and 0.982 of this thread's own 0.35% closure residual. With the leak included, the budget closes to 2e-5 (casimir v1, BOUND_t_casimir CS1–CS4).
- **Unchanged:** the axis viscous flux is 99.47% of the loss, so the mechanism reading (C2, LIT) stands.

## v0+2 note, 2026-12-09, from visc_mms v0 and v1 (append-only; the text above stands as written)
- **Order correction to v0's flag 3:** "a first-order stand-in" → **second order** when η is even at the axis, as here.
- visc_mms v0 (VS2) measured the axis face error as exactly 2∫[η(h) − η(0)]dz = O(h²), order 2.000, on manufactured fields. This thread's v1 f = 1.0518 at H = 0.125 is that O(h²) term.
- The magnitude reading (16.5% against 15.7%) stands. The open global-error item stands, priced at ≈ 260–520M (visc_mms v1).

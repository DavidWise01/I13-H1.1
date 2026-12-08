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

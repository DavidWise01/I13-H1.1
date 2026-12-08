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

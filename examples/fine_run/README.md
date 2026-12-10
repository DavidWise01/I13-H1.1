# fine_run: the limiter's floor over several fine-grid steps (steps 2 to 5 after fine_step's step 1)

## v0 · 2026-12-10 · pre-registration (before any run; frozen, later material appended as v0+n)

**Question.** fine_step showed one full Heun step at time step 0.0166 on the fine grid (15 × 64), with the limiter on, keeps G ≥ 0, with both stage margins positive. Does that hold over several steps as the flow moves on, and does the energy keep following viscosity?

**First-principles corrections to last turn's recommendation, made before running.**
1. **Step 1 is already measured** (fine_step FS1–FS15), including the fresh ψ at its end state (`fine_step/p2_inv.out`). Steps 2 to 5 start from `fine_step/stB.json` X2 and that ψ. That is 4 new steps, not 5.
2. **The central known-bad is already on disk** (FS20: 12 negatives at stage 1). Re-running it would cost 15M and tell nothing new. The new known-bad tests the *gauge*, not the scheme: at the end of step 5, the margin computed at the unsafe time step 0.02 from the final ψ must be **negative**. That shows the gauge still makes noise on a later state.
3. **The energy call uses the residual, not the loss.** Per step, residual = ΔE% + viscous loss% (trapezoid of the solver's own DIS at the step's two ends), as in fine_step diag3. The call is |residual| ≤ 0.1 percentage points each step, around fine_step's −0.058.

**Method.** `fine_run.py` is fine_step.py's stage, ψ and go, unchanged, run through launch.py. For each step n = 2..5:
- stage A from (X, ψ), with energy E and MARG;
- ψ(X1);
- stage B, with MARG;
- ψ(X2), which is reused as the next step's stage-A ψ.

Then `diag.i13`, one program for all four steps: DIS at the five states, the per-step ΔE%, viscous% and residual. Then the known-bad: MARG at time step 0.02 from the final ψ.

**Calls.**
- R1: all 8 new stage margins ≥ 0. Predicted between +0.002 and +0.02: step 1's were +0.0029 and +0.0053, and the flow eases.
- R2: 0 negatives after every stage, 8 of 8.
- R3: each step's non-viscous residual within ±0.1 percentage points, 4 of 4.
- R4 (known-bad): MARG at time step 0.02 from step 5's final ψ < 0.

**prior.py "five steps":** 0 hits.

**Price** (from fine_step's measured runs on the same grid and programs):
- per step: stage A 4.30M + ψ 3.63M + stage B 4.30M + ψ 3.63M = 15.9M, so 4 steps = 63.5M;
- diagnosis about 1.0M (5 dsm loops at about 0.2M each); known-bad 0.33M;
- total ≈ **64.9M**; stop 72M, guard 1M.
- Calibrate on step 2's stage A. Reprice on the record if it lands outside 0.67× to 1.5×.

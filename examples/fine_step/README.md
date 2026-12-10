# fine_step: one full Heun step of the swirl solver on the fine grid with the minmod limiter, at time step 0.0166, with the margin gauge watching

## v0 · 2026-12-10 · pre-registration (before any run; frozen, later material appended as v0+n)

**Question.** wide_limiter showed that time step 0.0166 restores the positivity guarantee on the fine grid (15 × 64, H 0.0625) for **one stage**, using a stored pressure solve. Does it hold for a full two-stage Heun step, with a fresh pressure solve between the stages, as a real run does?

**First principles (written before running).**
- Heun's method is X1 = X0 + dt·F(X0), then X2 = ½·X0 + ½·(X1 + dt·F(X1)). That is two forward-Euler steps and an average. If each Euler step keeps G ≥ 0, the average does too, so the step is **strong-stability-preserving**.
- The gauge's margin is the sufficient condition for one Euler step: 1 − 1.5·(|u_s| + |u_z|)·dt/H − ν·dt·(diffusion coefficients).
- So, **stage-1 margin ≥ 0 and stage-2 margin ≥ 0 together guarantee no new negatives** for the whole step. Stage 2's margin uses the velocity from the fresh solve at X1. That is the part not yet measured.

**Method.** This is `fine_step.py`: the swirl3.py pattern on wide.lib(15, 64, ν 0.01, dt, lim='minmod'), with every program run through launch.py.
- Stage A:
  - start from leak_scale's stored fine start state (`fine_init.json`, 1,920 values) and its stored stream function (`fine_inv.json`, the solve of that same state);
  - compute R1 = F(X0) and X1 = X0 + dt·R1, plus energy E0, negatives, min G, and MARG.
- Stage B:
  - a fresh solve ψ(X1) (fwd, then inv);
  - X2 = X0 + dt/2·(R1 + F(X1)), plus negatives, min G, and MARG at X1's velocity.
- Final: a fresh solve ψ(X2), then energy E2.
- Known-bad: MARG from the stored ψ at time step 0.02 in a small program.

**Calls.**
- S1: stage-1 MARG = +0.0029215912925596443, the same to every printed digit as wide_limiter M2 (same ψ, same dt).
- S2: stage-2 MARG ≥ 0. Predicted small and positive (+0.0 to +0.01): velocities barely change in one step, so the margin should stay near stage 1's.
- S3: 0 negatives in X1 and in X2; min G ≥ 0 in both.
- S4: energy change |E2 − E0|/E0 < 0.5%. The coarse grid lost 0.41% in one step at dt 0.04 with central; the fine step is shorter, so less is expected.
- S5 (known-bad): MARG at time step 0.02 from the stored ψ = −0.20129928759932567 (WL20), exactly.

**Price, from the matching runs** (last turn's lesson):
- ψ solve: 3.63M (leak_scale fine_fwd 1,477,174 + fine_inv 2,154,413, the same grid).
- A full stage program: about 3.0M (fine_tend 1,524,547 for the central right-hand side; about +0.8M for minmod's G advection, by the wide_limiter stage; about +0.4M to print 3,840 values; about +0.3M for marg, nneg and esum). Stage B adds about 0.08M of literals.
- Total ≈ 3.0 + 3.63 + 3.1 + 3.63 + 0.1 + 0.3 (known-bad) ≈ **13.8M**; stop 16M, guard 0.5M.
- Calibration: stage A runs first and is priced at 3.0M. If it lands outside 0.67× to 1.5×, I reprice the rest on the record.

**prior.py "full fine step":** 0 hits. A full step on the fine grid has never been run.

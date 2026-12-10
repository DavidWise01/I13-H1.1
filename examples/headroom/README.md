# headroom · how many times faster before the first real negative

Opened 2026-12-10 from value_margin v0, which found the swirl's next value never below 0.776 of its current value. This thread asks how far that is from a real negative, in units of flow speed.

## v0 · 2026-12-10 · pre-registration (derivation on paper first; before any run)

**The derivation.** Hold one stored stage input fixed and scale the streamfunction ψ by λ > 0, so every velocity scales by λ. The swirl's Euler stage is E = G + DT·(madv + ν·e2) (value_margin v0).
- e2 doesn't depend on velocity.
- madv = −(u_s·gxs + u_z·gxz). The face values gxs and gxz depend on u only through its sign, which λ > 0 keeps, and the minmod slopes don't depend on u at all.
- So madv scales exactly by λ, and per node **E(λ) = (G + DT·ν·e2) + λ·DT·madv**: a straight line in λ.
- A node can go negative only if madv < 0. It does so first at λ_node = (G + DT·ν·e2) / (−DT·madv). This formula needs no division by G, so it also covers active cells where G = 0.
- **Headroom λ\* = the minimum of λ_node over active nodes with madv < 0.** It is exact for the frozen state: the velocity multiple at which the first value would go negative, if this stage input were stepped at that speed.
- For comparison, the solver's coefficient margin 1 − 1.5·λ·C − V reaches zero at λ_c = min over all nodes of (1 − V)/(1.5·(|u_s| + |u_z|)·DT/H), all nodes as in `marg`.

**Ambiguity, with my best guess:** "how far from a negative" could mean a time-step multiple or a speed multiple. I take speed (ψ × λ). With DT fixed, viscosity doesn't scale, which is the physical question: a faster flow, not a coarser step. I record this as a frozen-state headroom: stage B's input is not recomputed at the new speed.

**First-principles correction to my recommendation (before any run).** "λ = 1 reproduces the value margins to 1e-12" can't be checked by recomputing VM from a, b alone: the linear form is the same arithmetic grouped differently, so agreement is near-definitional. It is still a useful check on the code, because the line form is computed from separate pieces (`e2` and `madv` at λ = 1). I keep it and tie it to value_margin's bound VM rows by links, not by copying numbers. I also add a call on λ\*'s size before running, since I owe a guess.

**prior.py "headroom"** (read before writing): 1 hit, fine_run L60, about a byte budget for seal programs. Unrelated.

| call | test | pass if |
|---|---|---|
| H1 | λ\* > 1 at every stage | 14 of 14 |
| H2 | the line form at λ = 1 gives back value_margin's VM | 14 links to VM1–VM14, within 1e-12 |
| H3 | λ\* ≥ 3·λ_c at 8B | yes |
| H4 known-bad | at 8B, scan E directly with ψ × 1.01·λ\* and ψ × 0.99·λ\*, in the same program as λ\* (no number copied) | ≥ 1 negative above, 0 below |
| H5 (best guess) | λ\* between 1.5 and 10 at every stage | 14 of 14 |

Price: value_margin's scans measured 0.82–1.39M steps per stage. I project 1.5M per stage, 7 programs of 2 stages (3M each), plus the 8B bracket program (headroom plus 2 direct scans) at 4.5M. Total about 25.5M; ledger stop 30M, guard 1M. The first program calibrates.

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

### v0 results · 2026-12-10

| stage | 2A | 2B | 3A | 3B | 4A | 4B | 5A | 5B | 6A | 6B | 7A | 7B | 8A | 8B |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| headroom λ\* | 4.29 | 5.09 | 4.80 | 5.62 | 5.37 | 6.13 | 5.93 | 6.65 | 6.48 | 7.16 | 7.03 | 7.69 | 7.58 | **8.22** |
| coefficient zero λ_c | 1.007 | 1.003 | 1.003 | 1.000 | 1.000 | 0.997 | 0.997 | 0.995 | 0.995 | 0.994 | 0.994 | 0.990 | 0.991 | 0.987 |
| λ\* / λ_c | 4.26 | 5.08 | 4.79 | 5.62 | 5.37 | 6.15 | 5.94 | 6.68 | 6.51 | 7.21 | 7.08 | 7.76 | 7.65 | 8.32 |
| λ\* node (i, j) | (5,9) at every stage |

| call | measured | stamp |
|---|---|---|
| H1 λ\* > 1 at every stage | 14 of 14, **4.29 → 8.22** (HD1–HD14) | LIT |
| H2 the line form at λ = 1 gives back VM | 14 of 14 links within 1e-12 (H1L–H14L; largest gap 1e-16 at 3B and 4B, grouping) | LIT |
| H3 λ\* ≥ 3·λ_c at 8B | **8.32** (HD57) | LIT |
| H4 known-bad bracket at 8B | ψ × 1.01·λ\*: **1** negative, at λ\*'s own node (HD58, link H16L); ψ × 0.99·λ\*: **0** (HD59) | LIT |
| H5 λ\* between 1.5 and 10 | 14 of 14 | LIT |

**What it means:**
- **The run is 4 to 8 times slower than the speed at which a real negative would first appear,** and the margin widens as it goes. The old gauge puts the limit at about 1×: it reaches zero at roughly the run's own speed (λ_c drops below 1 from 3B on, which is exactly where it went negative).
- **The first node to fail is fixed:** (5, 9), mid-radius at the bottom of the ring, at all 14 stages. It is neither the coefficient's worst node (0, 17/18) nor the value margin's worst (1–3, 8–9). The value margin measures how far a node is from zero at today's speed; λ\* measures how fast its margin is being eaten as speed rises. The two can point at different nodes.
- **The bracket is sharp:** 1% either side of λ\* flips the count from 0 to 1, at the predicted node. The line is exact, not an estimate.
- Frozen state only: stage B's input was not recomputed at the faster speed, and a faster flow would also steepen its own profile. λ\* is the headroom of these states, not of a faster run.

Bound: HD1–HD61 (0 DEAD), links H1L–H16L, seals S422–S431. Spend: 23,649,674 I-13 steps (hr_ledger.json; stop 30M; calibration 1.09×, every run under 1.5×).

*Disclosed before commit:* the first inspection (run by hand) refused the rows as HR1–HR61, because those IDs already exist on BOUND.md. They were renamed HD1–HD61 throughout, and the two chain seals were dropped and recomputed (S430–S431). The second inspection passed: 61 rows forged, all caught. No commit was refused.

## Closing table · headroom · 2026-12-10 (thread closed)

| block | question | answer | stamps |
|---|---|---|---|
| v0 | how many times faster before the first real negative? | for a frozen state the minmod Euler stage is exactly linear in the speed scale. λ\* = 4.29 → 8.22 over the 14 stages, rising, against the coefficient margin's ≈ 1; a 1% bracket at 8B flips 0 → 1 negative at the predicted node (5,9) | 61 LIT |

**Stamps:** 61 rows, 61 LIT, 0 AMBER, 0 DEAD

**Spend:** 23,649,674 I-13 steps (hr_ledger.json; stop 30M). Commit-time inspections are in no ledger.

**What the board can't see:** what a truly faster flow does to its own state (faster_step showed the second stage can spill while the step doesn't); the step's real edge (step_edge: above 11.4× from 8A).

Bound: HD1–HD61, links H1L–H16L. RULEBOOK v0+112.

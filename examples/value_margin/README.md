# value_margin · a positivity margin that can see flatness

Opened 2026-12-10 from slope_k's closing line: *"What the board can't see: a positivity bound that uses flatness (a value bound, not a coefficient bound)."*

## v0 · 2026-12-10 · pre-registration (derivation on paper first; before any run)

**The derivation.** In the driven run the swirl G (the second half of X) has no forcing: AF·X[k] is added to ω only. Each Heun stage is a forward-Euler update of G:

E(Xs) = G + DT·(madv(Xs, P) + ν·e2(Xs)) &nbsp;&nbsp; (the solver's own rhs for G)

- Stage A: X1 = X + DT·R(X), so E(X) is exactly the stored X1.
- Stage B: X_next = X + DT/2·(R1 + R(X1)) = ½·X + ½·E(X1), so E(X1) = 2·X_next − X.
- **Positivity of the whole step follows from both Euler stages:** if E(X) ≥ 0 and E(X1) ≥ 0, then X_next, a half-and-half mix of two non-negative values, is non-negative. This is the strong-stability-preserving property of Heun's method.

**Value margin**, per stage: VM = min over active nodes with G > 0 of E/G, computed in I-13 from the stage's input *before* stepping. By slope_k's k-derivation, E/G = SC + (c_s·k_s·G_s,up + c_z·k_z·G_z,up + viscous neighbour terms)/G, a self-coefficient plus a **flatness credit** FC = E/G − SC.

**First-principles correction to my recommendation (before any run).** I called "the value margin's minimum sits at the axis-row node under the jet". That's wrong on the derivation's own terms. At that node the upwind neighbour is within about 1% of G, so the flatness credit nearly cancels the negative coefficient and E/G sits near 1, not near the minimum. The smallest E/G should be where the upwind neighbour is much smaller than G: the **edge of the support**, where swirl is being carried into empty cells. I replace the call with V3 and V4 below.

**Ambiguity, with my best guess:** "active node" is slope_k's set (G > 0 on the radius-2 cross). The ratio E/G is taken only where G > 0. Negatives of E are counted over the whole active set, including cells where G = 0.

**prior.py** (read before writing this): "value margin" 0 hits; "flatness" 2 hits, both in slope_k (L56, L122), the thread this one continues.

**Workspace note:** between turns the workspace lost its working folders and the runner build. I restored the thread worktree from the branch and rebuilt the runner from main. Two stored programs, sk_kb.i13 (68,385 steps) and sk_id_scaled.i13 (15 steps), re-ran with the same step counts and identical output. The ad and picture build scripts were lost and are rebuilt this turn.

| call | test | pass if |
|---|---|---|
| V1 | the predicted E reproduces the stored stage value (A: X1; B: 2·X_next − X) at every active node | max abs difference < 1e-12 at all 14 stages |
| V2 | value margin VM > 0 at all 14 stages | 14 of 14, while the coefficient margin is negative from 3B on |
| V3 | E/G at slope_k's coefficient-minimum node | between 0.95 and 1.05 at all 14 stages |
| V4 | VM's minimum node is at the edge of the support: its axial or radial upwind neighbour has G under 10% of its own | at least 10 of 14 stages |
| V5 known-bad | the 8B stage-B input with velocities doubled (ψ × 2) and the axial upwind neighbour of the coefficient-minimum node zeroed | E < 0 there, so VM < 0 |

Price: 7 programs of 2 stages (sk scans used about 1.1M steps per stage; adding the full E per node, I project 2.5M per stage, 5M per program). Plus 1 known-bad at 2.5M. Ledger stop 40M, guard 1M. The first program calibrates; if it runs over 1.5×, the price is reset on the record.

### v0 results · 2026-12-10

| stage | 2A | 2B | 3A | 3B | 4A | 4B | 5A | 5B | 6A | 6B | 7A | 7B | 8A | 8B |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| value margin VM (min E/G) | 0.776 | 0.819 | 0.809 | 0.839 | 0.833 | 0.856 | 0.851 | 0.869 | 0.867 | 0.878 | 0.878 | 0.885 | 0.885 | 0.892 |
| its node (i, j) | (3,8) | (2,8) | (3,8) | (2,8) | (2,8) | (2,8) | (2,8) | (1,8) | (2,8) | (3,9) | (3,9) | (3,9) | (3,9) | (3,9) |
| upwind axial / radial neighbour over G there | 0.04 / 0.45 | 0.17 / 1.07 | 0.08 / 0.51 | 0.19 / 1.08 | 0.18 / 1.08 | 0.21 / 1.09 | 0.20 / 1.09 | 0.28 / 1.55 | 0.22 / 1.10 | 0.35 / 0.93 | 0.35 / 0.94 | 0.36 / 0.94 | 0.36 / 0.94 | 0.36 / 0.95 |
| coefficient margin, solver (×10⁻³) | +5.47 | +2.28 | +2.48 | −0.30 | −0.08 | −2.40 | −2.16 | −4.01 | −3.76 | −5.16 | −4.92 | −7.71 | −7.46 | −10.63 |
| E/G at the coefficient-min node | 0.995 | 0.993 | 0.994 | 0.994 | 0.994 | 0.994 | 0.994 | 0.994 | 0.994 | 0.996 | 0.996 | 0.996 | 0.996 | 0.996 |
| active nodes with E < 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |

| call | measured | stamp |
|---|---|---|
| V1 predicted E reproduces the stored stage value, < 1e-12 | 14 of 14. Stage A matches exactly (0); stage B to at most 1.1e-16, the rounding of 2·X_next − X (VM15–VM28, VM74) | LIT |
| V2 VM > 0 at all 14 stages | 14 of 14, **0.776 to 0.892**, while the coefficient margin falls from +0.0055 to −0.0106 (VM1–VM14; 0 negatives, VM43–VM56) | LIT |
| V3 E/G at the coefficient-min node within 0.95–1.05 | 14 of 14, **0.993 to 0.996** (VM29–VM42). The flatness credit at 8B is 1.0067 against a coefficient of −0.0106 (VM76, VM77) | LIT |
| V4 VM's minimum at the support edge (upwind neighbour < 10% of G) at ≥ 10 of 14 | **2 of 14** (2A, 3A; tally VM71, tied to the 14 flags by link V1L) | DEAD |
| V5 known-bad: 8B, ψ × 2, axial upwind cell zeroed → VM < 0 | **VM = −0.137** at node (0,18), the only negative (VM72, VM73) | LIT |

- VM71: V4 VM minimum at the support edge at ≥ 10 of 14 stages: 2 of 14. The minimum sits in the lower part of the ring (j = 8–9, i = 1–3), where the axial upwind neighbour holds 17–36% of G. That's steep but not empty, so the edge reading was wrong — DEAD

**What it means:**
- **The value margin sees what the coefficient margin can't.** Over the same 14 stages, the coefficient margin goes negative and keeps falling, while the value margin stays between 0.78 and 0.89 **and rises**. The two margins move in opposite directions.
- **The worst value is no longer under the jet.** At the coefficient's worst node, E/G is about 0.995: flatness hands back almost all of the negative coefficient. The value's worst node is at the bottom of the ring (j = 8–9), where swirl is steep along the flow (upwind 17–36% of G) but the flow there is slow.
- **The margin has a real floor, shown by the known-bad.** Doubling the velocities and emptying one upwind cell sends E/G to −0.137 at exactly the node slope_k singled out.
- **My recommendation's call was wrong twice over:** first about the minimum node (fixed on paper before running), then about the replacement (V4). The minimum is where the flow is slow and the swirl steep, not where it's empty.

**Disclosed:** the workspace loss and rebuild (see the pre-registration). The solver's literal formatter `gen.lit` was also lost from the workspace. I re-linked it to the repo's examples/inference/gen.py, and two stored programs (sk_kb.i13 and sk_7.i13's 8A array) regenerated byte-for-byte before any run.

Bound: VM1–VM80 (1 DEAD), links V1L–V3L, seals S411–S421. Spend: 17,023,060 I-13 steps (vm_ledger.json; stop 40M; calibration ran at 0.55×, every program under its projection).

*Appended after the first commit was refused:* the full inspection refused 77 rows. Their programs (vm_1..7.i13) pass the stored stage values inline in the scan call, which the hand-copy rule reads as typed decimals. A meta seal was also stale, because I edited DERIVED.md after resealing. The programs are now listed by name in DERIVED.md (copied by script from ../driven/step*.json), the meta seals were recomputed, and the inspection passes with 80 rows forged, all caught.

## Closing table · value_margin · 2026-12-10 (thread closed)

| block | question | answer | stamps |
|---|---|---|---|
| v0 | is there a positivity margin that sees flatness? | yes: E/G of each Euler stage, predicted before stepping. It stays 0.776–0.892 and rises over the 14 stages while the coefficient margin falls to −0.0106; it reproduces stored stages to 1.1e-16; known-bad −0.137. Its worst node is low in the ring (j = 8–9), not at the support edge | 79 LIT, 1 DEAD |

**Stamps:** 80 rows, 79 LIT, 0 AMBER, 1 DEAD

**The DEAD row, its reason quoted from the v0 results:**
- VM71: V4 VM minimum at the support edge at ≥ 10 of 14 stages: 2 of 14. The minimum sits in the lower part of the ring (j = 8–9, i = 1–3), where the axial upwind neighbour holds 17–36% of G. That's steep but not empty, so the edge reading was wrong — DEAD

**Spend:** 17,023,060 I-13 steps (vm_ledger.json; stop 40M). Commit-time inspections are in no ledger.

**What the board can't see:** how far the value margin is from a real negative in speed (answered in headroom); a full step rather than a single Euler stage (answered in faster_step and step_edge); other forcings and grids.

Bound: VM1–VM80, links V1L–V3L. RULEBOOK v0+111.

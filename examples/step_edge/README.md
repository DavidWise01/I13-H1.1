# step_edge · where does the real step's final answer first go negative?

Opened 2026-12-10 from faster_step v0: at c = 0.95 and 1.05 of λ\*(8A) the second Euler stage spilled, but Heun's averaged final value had 0 negatives. The per-stage headroom is a floor. This thread looks for the step's own edge.

## v0 · 2026-12-10 · pre-registration (before any run)

**Set-up:** faster_step's pipeline. From the 8A input, ω and ψ are scaled by λ = c·λ\*(8A), computed in-program; then stage A, ψ(X1), stage B. The count that matters is negatives in the **final** X_next.

**Corrections to my recommendation (before any run):**
- **Price.** I said "drop the scans, about 12.3M per step". Stage A has to keep its hscan, because that's how λ is computed without copying a number. Only stage B's scan goes. That's about 13.7M per step (A 5.7M, ψ 3.7M, B 4.3M), not 12.3M.
- **Known-bad.** I said "reproduce the c = 1.05 final values to 1e-12", but faster_step's stage B printed only counts, not the values. I replace it with the new stage-B code (no scan) run on faster_step's c = 1.05 stage-A output and ψ. It must reproduce that run's NNEG (0), NMIN (0) and MARG (−5.9441940480518065) exactly: the same arithmetic, minus the scan.

**Bisection rule, fixed now:** if c = 1.25 is clean and c = 1.5 spills, run one more at c = 1.375, and stop there, giving an edge bracket of width 0.125·λ\* ≈ 0.95. If 1.25 already spills, run 1.15 instead. If 1.5 is clean, report "edge above 11.4×" and stop.

**prior.py:** "step edge" 0 hits; "bisect" 1 hit (sc_warm L8, a bisection on an unrelated gap function).

| call | test | pass if |
|---|---|---|
| E1 (my guess) | final X_next at c = 1.25 | 0 negatives |
| E2 (my guess) | final X_next at c = 1.5 | ≥ 1 negative |
| E3 | the bracket from the rule above | width ≤ 0.25·λ\* |
| E4 known-bad | the new stage-B path on faster_step's c = 1.05 inputs | NNEG 0, NMIN 0, MARG −5.9441940480518065, exactly |

Price: 2 steps × 13.7M + known-bad 4.3M + 1 bisection step 13.7M ≈ 45.4M. Ledger stop 48M, guard 1M.

### v0 results · 2026-12-10

| c (λ = c·7.5787) | 0.95 (7.20) | 1.05 (7.96) | 1.25 (9.47) | 1.5 (11.37) |
|---|---|---|---|---|
| stage A: negatives in X1 | 0 | 3 | **18** | **30** |
| stage A: most negative G | 0 | −0.00062 | −0.0037 | **−0.0115** |
| **final X_next: negatives** | 0 | 0 | **0** | **0** |

(0.95 and 1.05 are faster_step v0's; 1.25 and 1.5 are new.)

| call | measured | stamp |
|---|---|---|
| E1 final at c = 1.25: 0 negatives | 0 (SE3), while stage A had 18 (SE2) | LIT |
| E2 final at c = 1.5: ≥ 1 negative | **0** (SE7), while stage A had 30, down to −0.0115 (SE5, SE6) | DEAD |
| E3 bracket width ≤ 0.25·λ\* | no bracket: 1.5 is clean, so the rule's third branch applies, "edge above 11.4×", and I stopped (SE7) | DEAD |
| E4 known-bad: scan-free stage B on faster_step's 1.05 inputs | NNEG 0, NMIN 0, MARG −5.9441940480518065, exactly (SE8–SE10, link E1L) | LIT |

- SE7: E2 final X_next at c = 1.5 has ≥ 1 negative: 0. The averaged step stayed clean although stage A had 30 negatives; so E3 has no bracket either — DEAD

**What it means:**
- **The real step's edge is above 11.4 times the run's speed,** 1.5 times the frozen per-stage headroom. I stopped there by the rule fixed before running, with 16M of the 48M budget unspent.
- **Stage A's damage grows fast** (0 → 3 → 18 → 30 negatives; the minimum −0.0006 → −0.0115), **and the average still clears all of it.** Where stage A dips, the clean old state X plus the second Euler stage brings the final value back above zero.
- I called the spill at 1.5 by extrapolating from stage B's falling headroom (0.90 → 0.65). The averaging was stronger than that suggested. Two calls DEAD.
- Frozen-state caveat still applies to the starting point: one step from the 8A state, not a sustained faster run.

Bound: SE1–SE14 (1 DEAD), links E1L–E5L, seals S440–S450 (both halves of each ψ solve sealed this time). Spend: 31,628,856 I-13 steps (se_ledger.json; stop 48M; every run 0.98–1.00× its projection).

## v0+1 · 2026-12-10 · close the four positivity threads. Pre-registration

**Listed before any number was called:** threads closed now (a README with a line-start `## Closing table` and a bound page): close_audit, driven, fine_run, fine_step, leak_scale, ns_close, ns_review, runner_steps, slope_k, upwind_order, wide_limiter. That's **11**.

**Stamp counts, read from each bound page:**

| thread | rows | LIT | AMBER | DEAD (IDs) |
|---|---|---|---|---|
| value_margin | 80 | 79 | 0 | 1 (VM71) |
| headroom | 61 | 61 | 0 | 0 |
| faster_step | 15 | 14 | 0 | 1 (FT8) |
| step_edge | 14 | 13 | 0 | 1 (SE7) |

**prior.py "closing":** 111 hits; the ones shown are earlier closing tables (wide_limiter L114, L116), the standard form these blocks follow.

| call | test | pass if |
|---|---|---|
| Z1 | closing_check.py on each of the four | 4 of 4 pass |
| Z2 | closing_gate.py --all | 15 triggered, 15 passed |
| Z3 known-bad | step_edge's closing block with SE7's reason line removed, in a copy | fails and names SE7 |
| Z4 known-bad | value_margin's stamps line claiming 80 LIT, in a copy | fails on counts |

Price: 0 machine programs; one seal program for the evidence; the commit inspection.

### v0+1 results · 2026-12-10

| call | measured | stamp |
|---|---|---|
| Z1 closing_check on each of the four | 4 of 4 pass (z1_*.out) | LIT |
| Z2 closing_gate --all | **15 triggered, 15 passed** (z2.out), the 11 listed plus these 4 | LIT |
| Z3 known-bad: SE7's reason removed | fails, `// MISSING reason for SE7` (z3_kb.out) | LIT |
| Z4 known-bad: stamps line claims 80 LIT | fails, COUNTS_MATCH = 0 (z4_kb.out) | LIT |

## Closing table · step_edge · 2026-12-10 (thread closed)

| block | question | answer | stamps |
|---|---|---|---|
| v0 | where does the real step's final answer first go negative? | not by 11.37× the run's speed: final negatives 0 at 9.47× and 11.37× while stage A's grow to 18 and 30; stopped by the pre-registered rule with the edge above 11.4×; known-bad exact | 13 LIT, 1 DEAD |
| v0+1 | close the four positivity threads | closing blocks for value_margin, headroom, faster_step and step_edge; checks in the files below | evidence files only |

**Stamps:** 14 rows, 13 LIT, 0 AMBER, 1 DEAD

**The DEAD row, its reason quoted from the v0 results:**
- SE7: E2 final X_next at c = 1.5 has ≥ 1 negative: 0. The averaged step stayed clean although stage A had 30 negatives; so E3 has no bracket either — DEAD

**Spend:** 31,628,856 I-13 steps (se_ledger.json; stop 48M, stopped by rule). v0+1 spent 0 machine steps on its checks. Commit-time inspections are in no ledger.

**What the board can't see:** the edge itself (above 11.4×; about 27M for two more speeds would bound it); a sustained faster run over many steps; any start other than 8A.

Bound: SE1–SE14, links E1L–E5L. RULEBOOK v0+114.

*Closing checks* (evidence files, not bound rows):
- `z1_<thread>.out`: closing_check.py on each of the four threads;
- `z2.out`: closing_gate.py --all;
- `z3_kb.out`: step_edge's block with SE7's reason removed, in a copy;
- `z4_kb.out`: value_margin's stamps line claiming 80 LIT, in a copy.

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

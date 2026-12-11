# axiswin — a ring where the axis wins?

## v0 · 2026-12-11 · pre-registration (before any run; frozen, later material appended as v0+n)

**prior.py, count lines verbatim:**
- "swirl strength": `PRIOR: 0 hit(s) outside any own thread`;
- "axis wins": `PRIOR: 0 hit(s) outside any own thread`.

**The brief arrived cut off after its calls.** The known-bad, the Lean target, the prior.py words and the price are taken from toolfix v0+1's recommendation.

**Level 0, before running.** INIT_RING(K): g(r) = (C/K²)·((j₁(Kr)/(Kr)) / (j₁(K)/K) − 1), with C = 0.75·K² / (K/(3·j₁(K)) − 1). As x → 0, j₁(x)/x → 1/3, so **g(0) = (C/K²)·(K/(3j₁(K)) − 1) = 0.75 for every K.** On the axis, ω_z(0) = 2K·g(0)/RA = 2K·0.75/0.6 = **2.5·K**, exactly: 7.5, 10, 12.5, 15 for K = 3, 4, 5, 6. The axis value grows linearly in K by construction. **Whether the axis wins is all about the off-axis peak**, which depends on K through C (and C changes sign past the first zero of j₁, K ≈ 4.49).

**Ambiguity flags, best guesses (CONTINUANCE):**
1. **K = 5 and 6 lie past j₁'s first zero (about 4.493).** There C < 0 and the swirl profile changes character (it can change sign inside the ball): a multi-cell ring. INIT_RING accepts any K, so these are valid **initial fields for the monitor**, labelled as such, not claimed as physical vortex rings.
2. **"Uncorrected vs corrected":** uncorrected W = the fine grid's ‖ω‖∞ over nodes (bkm v0's formula); corrected Wc = max(W, two-node axis estimate maximised over z). The call "uncorrected reads more than 5% below corrected" is (Wc − W)/Wc > 0.05 at a K where the axis wins.
3. **The axis estimate on the grid** is (16·G₁ − G₂)/(6H²) at each j, which for INIT_RING(K) should track 2.5K at z = z₀ (bkm v0+10: 0.02% at K = 3).

| call | pass if |
|---|---|
| A1 | the ratio (axis estimate)/W rises with K across K = 3, 4, 5, 6 |
| A2 | at some K the axis wins (axis estimate > W), and there (Wc − W)/Wc > 0.05 |
| A3 | the axis estimate is within 1% of 2.5·K at each K (the level-0 identity, measured) |
| KB | at K = 3, Wc = W exactly (the axis didn't win there in bkm v0+15's family; here, the same ring) |
| Lean | `AxisLinear.lean`: with g(0) = 3/4 and RA = 3/5, 2·axis(K) = 5·K for every K (integer-scaled identity); known-bad 2·axis(K) = 6·K must fail. And the C identity behind g(0) = 3/4: for D ≠ 0, if C·D = (3/4)·K² then (C/K²)·D = 3/4 (integer-scaled form) |

**Price:** four fine-grid ring builds with one sweep and an axis pass each, about 0.85M each, so **about 3.4M**, plus guard 3.2M, **about 6.6M** (the brief said 7.6M). Ledger `aw_ledger.json`, stop 4.0M. Rows KW. Handcopies listed before closing; ad and picture through the pipefail wrapper.

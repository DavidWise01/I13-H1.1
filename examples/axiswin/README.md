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

## v0+1 · 2026-12-11 · results (appended)

| K | C | grid peak W (uncorrected) | axis, two-node | 2.5·K | axis/W (per mille) | gain of the corrected monitor (per mille) |
|---|---|---|---|---|---|---|
| 3 | 3.5660 | 7.6671 | 7.4985 | 7.5 | 978 | **0** |
| 4 | 1.1447 | 9.5257 | 9.9954 | 10 | 1049 | 46 |
| 5 | −1.0120 | 11.6574 | 12.4879 | 12.5 | 1071 | **66** |
| 6 | −2.0898 | 13.6058 | 14.9709 | 15 | 1100 | 91 |

| call | result | stamp |
|---|---|---|
| A1 axis/W rises with K | 978 → 1049 → 1071 → 1100 per mille | LIT |
| A2 the axis wins somewhere, and the uncorrected monitor reads > 5% low there | **the axis wins from K = 4**; the uncorrected reading is 4.7% low at K = 4, **6.6% at K = 5**, 9.1% at K = 6 | LIT (at K = 5 and 6) |
| A3 axis estimate within 1% of 2.5·K | 206, 464, 969, 1939 per million (0.02% to 0.19%) | LIT: the level-0 identity g(0) = 0.75, measured |
| KB at K = 3 corrected = uncorrected exactly | SAME = 1, gain 0 | LIT |
| Lean `AxisLinear.lean` | `axis_linear` (2·axis = 5K), `axis_values` (no axioms), `g0_identity`; known-bad (6K) exit 1, refuted | LIT, with a caveat: `g0_identity` is close to its own hypothesis restated. The content of g(0) = 0.75 is the limit j₁(x)/x → 1/3, which core Lean can't express without real analysis. The level-0 derivation and A3 carry it |

**What it shows:** the corrected monitor earns its keep. For stronger swirl (K ≥ 4) the fastest spin of the field sits on the axis, where no grid node stands, and a grid-only ‖ω‖∞ under-reads it: by 6.6% at K = 5 and 9.1% at K = 6. The level-0 prediction of the axis value (2.5·K, from g(0) = 0.75 for every K) was right to within 0.2% before any grid was built, and the measured C values (3.566, 1.145, −1.012, −2.090) cross zero past j₁'s first zero as expected. **For BKM purposes:** an alarm reading 9% low on the quantity whose time integral decides blow-up is a real gap in a grid-only monitor; it's now closed for axisymmetric grids staggered off the axis.

**Binding:** 24 rows, KW1–KW24. 7 of the 16 raw C, W and AX values failed the bind-time resolution test (17 significant digits) and stay unbound but sealed in aw_k3–aw_k6.out; their per-mille and per-million forms are bound. **This is toolfix's bind check in its first live use: 24 checked, 0 refused** (the unguardable ones never reached it).

**Price:** aw ledger 3,181,608 (four ring builds, 0.93–0.94× projection; per-mille 197); guard 3.01M; close and reseals. **About 6.3M**, against the pre-registered 6.6M.

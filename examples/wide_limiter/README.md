# wide_limiter: the minmod limiter as an off-by-default switch in the shared solver (ring_wide/wide.py)

## v0 · 2026-12-10 · pre-registration (before any change or run)

**Why:** the limiter (upwind_order, closed) lives only in that thread's copies of the solver. `ring_wide/wide.py` is imported by 57 scripts in this repo, so the change must leave every one of them untouched unless asked.

**Change:**
- `lib(..., lim='central')` and `Sim(..., lim='central')` gain one argument.
- `'central'` (the default) produces **byte-identical program text** to today's.
- `'minmod'` swaps G's advection term for upwind_order's minmod MUSCL term (same text as `upwind_order/swirl1.py`).
- Any other value raises `ValueError`. So does `lim='minmod'` together with `bad=True`: that combination has no meaning.

**Price correction before running:** my recommendation said about 2.1M for two stages. A stage through `Sim` includes its ψ solve (fwd 0.21M + inv 0.30M, measured in upwind_order v0+8), so each half-step is about 1.52M. **Price ≈ 3.1M**, stop 3.6M, guard 0.3M. Every program goes through launch.py v0+2 (`wide.run` routed through the ledger).

| call | statement |
|---|---|
| W1 | the default `lib()` text is byte-identical to the pre-change `lib()` text for the four argument sets this repo uses most, checked by hash; no VM |
| W2 | flag off: `Sim(7,32,0.01,0.04)` stage A from q_pair_L snapshot 0 reproduces upwind_order's `swC_stA.out` R and N arrays exactly (max \|Δ\| = 0, compared in I-13) |
| W3 | flag on: `Sim(..., lim='minmod')` stage A reproduces `swM_stA.out` exactly |
| W4 known-bad | `lim='minmode'` (misspelled) raises ValueError before any program runs; `lim='minmod', bad=True` raises too |

### v0 results · 2026-12-10

| call | result | stamp |
|---|---|---|
| W1 | default `lib()` text byte-identical for 4 of 4 argument sets (sha256 before vs after) (WL1, link L1) | LIT |
| W2 | flag off: stage A R and N equal `swC_stA.out` exactly, max \|Δ\| = 0 (WL3, WL4) | LIT |
| W3 | flag on (`lim='minmod'`): stage A R and N equal `swM_stA.out` exactly (WL5, WL6) | LIT |
| W4 known-bad | `lim='minmode'` and `lim='minmod', bad=True` both raise ValueError before any program runs (WL2) | LIT |

**Use:** `wide.Sim(M, NZ, nu, dt, lim='minmod')` or `wide.lib(..., lim='minmod')`. The 57 importing scripts are unchanged unless they pass it.
**Spend:** 3,169,039 steps (stop 3.6M), every program inside its price.
Chain 6/6 rows, 1/1 link; the tamper on DN was refused. Seals S237–S240. RULEBOOK v0+87.

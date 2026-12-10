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

## v0+1 · 2026-12-10 · the limiter on the fine grid, at the leak's birth. Pre-registration (before any run)

**Setup:** leak_scale B's fine grid (M = 15, NZ = 64, H = 0.0625, DT = 0.02, NU = 0.01), its stored start state `fine_init.json` and stored ψ `fine_inv.json`. One Euler stage of G; the ψ solve is not repeated.

One I-13 program, three schemes on the same input:
- **central:** the solver's own Arakawa term; this is the control;
- **minmod:** the same text as wide.py's `lim='minmod'`;
- **Fromm:** the limiter off, as the known-bad.

| call | statement |
|---|---|
| F1 control | central reproduces leak_scale's NNEG = 12 and MINF = −0.000429847594800615 exactly |
| F2 | minmod: 0 negatives |
| F3 | minmod's sufficient margin 1 − 1.5·Courant − viscous is > 0 at every node; best guess +0.05 (same Courant regime as the coarse grid) |
| F4 known-bad | Fromm: at least 1 negative |
| F5 | the fine grid's deepest central node was diagonal-only (only its diagonal neighbours positive; leak_scale v0+1). Report minmod's value there |

**Price:** leak_scale's central tendency program cost 1,524,547. Three schemes at about 1.45× per node for the two MUSCL ones gives ≈ **3.7M**. Stop 4.5M, guard 0.4M.

### v0+1 results · 2026-12-10

| call | result | stamp |
|---|---|---|
| F1 control | fine central: 12 negatives, min −0.000429847594800615, deepest node 457 (i 7, j 9), all equal to leak_scale (WL7, WL8, links L2–L4) | LIT |
| F2 | fine minmod: **0 negatives**, min G = 0 (WL9, WL10) | LIT |
| F3 | the sufficient margin is **−0.201**, not > 0 (WL11) | **DEAD** |
| F4 known-bad | fine Fromm: **16 negatives**, min −0.00170 (WL12) | LIT |
| F5 | minmod at central's deepest node is exactly 0 (WL13) | LIT |

**Why F3 died (first principles):**
- Halving both H and DT keeps the Courant number roughly fixed. Here it was 0.642, a bit above the coarse grid's 0.555 because the fine grid resolves faster flow.
- But the viscous number NU·DT·(…)/H² doubles: **0.239 against 0.119** (WL14, WL15).
- 1 − 1.5·0.642 − 0.239 = −0.201, and the worst Courant and worst viscous values sit at the same node (link L5).

**Reading:**
- On the fine grid the limiter still kept every node at or above zero at the leak's birth.
- The guarantee no longer holds at DT = 0.02. It returns at **DT ≤ 0.01665** (WL16, link L6), 0.83× the step.
- Today 0 negatives is an observation, not a promise.

**Spend:** 3,499,099 steps (0.95× the price).
Chain 16/16 rows, 6/6 links; the tamper on NM was refused. Seals S245–S248. RULEBOOK v0+89.

## v0+2 · 2026-12-10 · the switch reports its own margin; the corrected step on the fine grid. Pre-registration (before any change or run)

**Arithmetic correction before running.** The recommendation predicted "≈ +0.0005" at DT = 0.0166. Both the Courant and the viscous parts scale linearly with DT, so margin(DT) = 1 − 1.201299 × DT/0.02. At DT = 0.0166 that is **+0.00292**, not +0.0005. The 0.0005 compared the two step sizes instead of computing the margin.

**Change:**
- In `lim='minmod'` mode, `lib()` gains `marg(P, k, m)`, the worst-node sufficient margin 1 − 1.5·(|u_s| + |u_z|)·DT/H − NU·DT·(ca + cc + 2/H²).
- `Sim.stage` computes `I MARG <- marg(P, 0, 1000000)` in each stage program and appends it to `Sim.margins`, with no change to `stage`'s return values.
- Central mode: no change to the text.

| call | statement |
|---|---|
| M1 | central `lib()` text byte-identical for the same 4 argument sets (hashes from v0) |
| M2 | fine grid, minmod-only stage at DT = 0.0166 (stored start state and ψ): MARG in [+0.0028, +0.0030], ≥ 0 |
| M3 | 0 negatives at DT = 0.0166 |
| M4 known-bad | the same program at DT = 0.02 reports MARG = −0.20129928759932567 to 1e-12 (v0+1's value) and still 0 negatives |
| M5 | `Sim(..., lim='minmod')` on a tiny grid (3 × 8) runs a stage A and appends exactly one value to `Sim.margins`; central `Sim` has no `MARG` in its program |

**Price:** two minmod-only fine stages ≈ 1.1M each plus the tiny-grid smoke run, ≈ **2.3M**; stop 2.8M, guard 0.3M.

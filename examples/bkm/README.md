# bkm — a blow-up monitor: the running integral of peak vorticity

## v0 · 2026-12-11 · pre-registration (before any run; frozen, later material appended as v0+n)

**prior.py, count lines verbatim:**
- "Beale": `PRIOR: 0 hit(s) outside any own thread`;
- "vorticity max": `PRIOR: 0 hit(s) outside any own thread`.

**The criterion** (Beale, Kato and Majda, 1984), stated because the brief names it: a smooth 3-D Euler/Navier–Stokes solution on [0, T) can be continued past T unless ∫₀ᵀ ‖ω‖∞ dt = ∞. This thread builds the **monitor**. It cannot reach the prize question (C13).

**Step 1 of the brief, done before writing this: do the logs exist?** No thread logged ‖ω‖∞ per step. A search of every `.out` for per-step peak keys (EMAX_, WMAX…) found only single-stage diagnostics. But **driven saved its full state every step**: `driven/stepnA.json` (X at the start of step n) and `stepn.json` (X2 at its end), for n = 2..8. A text check shows each step's X2 equals the next step's X exactly, so they form **one trajectory of 8 states, DT = 0.0166 apart** (0.116 time units), on the 15 × 64 grid.

**Ambiguity flags, best guesses (CONTINUANCE):**
1. **Which flow.** driven is **forced**: driven.py adds AF·η with AF = 0.45, so the meridional vorticity grows on purpose. It is not a free decay. Best guess: run the monitor on it anyway, because it's the only saved trajectory, and label it "forced".
2. **The two-grid call can't be met from saved data.** There is one grid. **The brief's rerun price was wrong, and it was mine.** driven measured **15.9M steps per step** on this grid. A useful horizon (30 steps ≈ 0.5 time units) is about 477M on 15 × 64. A 30 × 128 grid has 4× the nodes and needs half the DT, so about 8× per unit time, roughly **3.8G**. That is 30–300× my "10–15M". Per the brief's own gate ("ask before spending"), the rerun is **not run**; the question is put to you in the reply.
3. **Peak vorticity from the stored variables.** η = ω_φ/s and G = s·u_φ. So ω_φ = s·η, ω_s = −(1/s)·∂G/∂z, ω_z = (1/s)·∂G/∂s (central differences, zero outside the tube in s, periodic in z). ‖ω‖∞ = √(max over nodes of ω_s² + ω_φ² + ω_z²): the square root taken once, of the maximum. These are floats by design, and all values are far below 2⁵³.

**The monitor** (one I-13 function, used for both the real series and the known-bad): the trapezoid running integral I_k = Σ (W_i + W_{i+1})/2 · Δt.

| call | pass if |
|---|---|
| B1 | ‖ω‖∞ computed at all 8 states |
| B2 | the peak stays within [0.9, 1.15] × its first value (forcing at 0.45 over 0.116 predicts about ×1.05), and I_7 ≤ 1.15 · W_0 · 0.116 (at most linear growth) |
| B3 | two grids agree within 5%: **not run** (gated; see flag 2) |
| KB | synthetic W = 1/(T − t) with T = 1, sampled on n uniform points t_k = k/n (k = 0..n−1), through the **same integrator**: the integral climbs by about ln 2 per doubling of n, so I(1024) − I(8) ≥ 4 (prediction ≈ ln 128 ≈ 4.85) |
| Lean | `Harmonic.lean`: the harmonic sum in integer-scaled form, 2·Σ_{k=1}^{2^m} (L/k) ≥ (2 + m)·L with L = lcm(1..2^m), by `decide` for m = 0..6. A finite check, not the general induction, said now. Known-bad: (3 + m) in place of (2 + m) at m = 6 must fail |

**Price:** the monitor is about 8 × 960 nodes × about 40 steps ≈ 0.35M including array passing; the known-bad is under 0.05M. Guard about 2.8M. **About 3.2M.** Ledger `bk_ledger.json`, stop 0.8M. Rows BK.

# casimir: does the grid keep the quantities that only the flow's shape can change? (I-13)

## v0 call, 2026-12-09, written before any run

### What last issue's brief asked, and why it changed (CONTINUANCE)
- The brief: set ν = 0 and measure energy and enstrophy drift, with a known-bad plain J++.
- First-principles problem: the energy half is **already on disk**. ring_wide's README already holds:
  - inviscid power 1.7e-17 at an asymmetric state;
  - the J++ known-bad, with a gap 3×10¹² times larger;
  - the whole-run gap shrinking ×3.84 at half dt, so the time stepping is O(dt²).
- Re-running it would buy nothing. The brief's call is DEAD as a new measurement and is kept here as a record.
- What has never been measured: the axisymmetric solver's **other** invariants, the ones that follow from the shape of the equations, not from energy.

### First principles: what must be conserved at ν = 0
Equations as built in ring_wide/wide.py, with fields zero outside the interior and z periodic:
- G_t = −(1/s) J(ψ, G)
- η_t = −(1/s) J(ψ, η) + (1/s) J(G, G/s²)

Arakawa's J has two discrete properties: Σ J(a,b) = 0 and Σ b·J(a,b) = 0. Weighting each cell by s (the volume element) gives:

| quantity | grid sum | why it must hold | holds for plain J++? |
|---|---|---|---|
| C1, angular momentum | Σ s·G | Σ s·G_t = −Σ J(ψ,G) = 0 | yes: summation by parts makes Σ J++ = 0 too. **Control: must stay silent in both.** |
| C2, swirl Casimir | Σ s·G² | Σ s·G·G_t = −Σ G·J(ψ,G) = 0 | no. **Known-bad: J++ in swirl advection must make noise.** |
| Γ, meridional circulation | Σ s·η (= Σ ω_φ) | both terms are J sums, each zero | yes |
| Z, η-enstrophy, no-swirl ring only | Σ s·η² | Σ s·η·η_t = −Σ η·J(ψ,η) = 0 | no. Second known-bad: J++ in η advection. |
| Z on the swirling ring | Σ s·η² | tilting J(G,G/s²) is a real source | must be **nonzero**. A planted real change, so the instrument isn't just reading zero everywhere. |

### Measure
- Instantaneous rates only (spatial conservation), each as a cancellation ratio: |Σ w·R| / Σ |w·R|, where w·R is the cell-by-cell contribution. A conserved quantity reads near rounding (≲1e-13); a broken one reads O(1e-3) or more.
- States: the t = 0.8 end states already on disk (ring_wide ns.json swirl, nh.json plain). Both are asymmetric, which ring_wide showed matters: the symmetric start silences every Jacobian.
- ψ comes from wide.py's own solve; all sums are in one I-13 program per state.
- Time-stepping drift of C2 is **not** measured this turn: one Heun step costs ~6.4M VM steps, so a dt-halving pair is ~19M.

### Calls (pre-registered)
- K1: C1 ratio ≤ 1e-12 with Arakawa AND with J++. Stamped LIT if both hold.
- K2: C2 ratio ≤ 1e-12 with Arakawa; ≥ 1e-6 with J++.
- K3: Γ ratio ≤ 1e-12 on both states.
- K4: no-swirl Z ratio ≤ 1e-12 with Arakawa; ≥ 1e-6 with J++.
- K5: swirling Z rate clearly nonzero (ratio ≥ 1e-3), with the tilting term's share reported.
- K6, cross-check against the record: the swirling energy power from these sums agrees with ring_wide's scale (≲1e-15 relative).

### Price
- Old price: 2.6M, built for the redundant plan.
- New price, stated before the run: ψ ≈ 1.0M per state ×2; sums ≈ 2M (swirl) + 1M (plain); guard and seals ≈ 1.5M. **≈ 6.5M total.**
- Hard stop at 9M: if reached, record what's done and stop.

## v0 result, 2026-12-09

States: ring_wide t = 0.8 end states, narrow tube 15 × 32, ν = 0 in the tendencies.
- ns: the swirling ring.
- nh: the plain ring.

All numbers are written by I-13 (casimir.json, ghost.json). The generated programs are sums_ns/nh.i13 and ghost_ns/nh.i13.

### Calls
Ratio = |Σ w·R| / Σ |w·R|.

| call | quantity | Arakawa | plain J++ | stamp |
|---|---|---|---|---|
| K1 | C1 = Σ s·G (angular momentum), ns | **7.57e-5** | 2.45e-17 | **DEAD**: Arakawa leaks, J++ keeps it. My call had them the wrong way round. |
| K2 | C2 = Σ s·G², ns | 3.48e-19 | **4.43e-4** | LIT (known-bad makes noise) |
| K3 | Γ = Σ s·η, ns / nh | **6.31e-4 / 8.35e-4** | not computed | **DEAD** |
| K4 | Z = Σ s·η², nh (no swirl) | 1.85e-17 | **1.55e-3** | LIT (known-bad makes noise) |
| K5 | Z on the swirling ring | ratio 0.0324; tilting term −613.05 against advection −7.7e-15 | n/a | LIT: all of Z's change is tilting |
| K6 | energy power, ns / nh | 1.98e-17 / 4.17e-17 | 5.77e-4 (ns) | LIT; matches ring_wide's scale (1.7e-17; known-bad 5.65e-4 there at a different state) |

### Rethink after K1 and K3 died
- The slip is in the call. Arakawa guarantees Σ a·J(a,b) = 0 and Σ b·J(a,b) = 0, because a and b vanish outside the grid. Σ J alone is the same sum weighted by the constant 1, and 1 does **not** vanish outside, so Arakawa never promised it here.
- The flux forms J+× and J×+ are nonzero on the ghost rows: i = −1 (the axis side) and i = M (the wall). Their face fluxes use the interior ψ rather than the wall's ψ = 0.
- Prediction, written before the next run: interior sum = −(ghost-row sum), exactly.

### Ghost-row test (ghost.json)

| state, field | interior Σ J_arakawa | ghost rows Σ | interior + ghost | axis : wall | J++ on ghost rows | stamp |
|---|---|---|---|---|---|---|
| ns, swirl advection J(ψ, G) | −3.6713e-4 | +3.6713e-4 | 9.4e-17 | 54% : 46% | 0 exactly | LIT |
| nh, η advection J(ψ, η) | −1.02794 | +1.02794 | −2.2e-14 (relative 2e-14) | **98.6% : 1.4%** | 0 exactly | LIT |

- LIT: the leak is exactly the flux the two flux forms push across the axis and the wall. J+× and J×+ carry equal shares, and plain J++ carries none.
- LIT: the quadratic invariants (energy, C2, plain-ring Z) hold to rounding. The linear ones (angular momentum, circulation) leak. On this grid, Arakawa's Jacobian trades exact linear conservation for exact quadratic conservation at the boundaries.
- AMBER, implication: the circulation leak sits almost entirely at the axis (98.6% for the plain ring). Earlier threads booked an axis drain of circulation as viscous (−2ν/H·η). If the ball and wake solver uses the same Arakawa Jacobian, part of that drain may be this inviscid leak. Not measured yet.
- Not measured: C2's time-stepping drift (one Heun step ≈ 6.4M).

### Spend
- ψ solves: 2 × 1.03M.
- Sums: 2 × 2.17M.
- Ghost test: 2 × 0.63M.
- **Total 7.65M**, against 6.5M priced. Over, because I hadn't priced the rethink run (1.26M).
- Hard stop is 9M, so **binding and seals are deferred.** The orchestrators didn't keep the runner's stdout, so there are no `.out` files to bind. Both now save `.out` files. A re-run to produce them costs 5.6M.

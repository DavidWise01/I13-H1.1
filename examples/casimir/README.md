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

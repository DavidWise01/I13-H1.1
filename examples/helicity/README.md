# helicity: does the solver keep the swirling ball's twist exactly? (I-13)

## v0 call, 2026-12-09, written before any run

### Prior check (machina/prior.py, run before this call)
- `helicity`: 0 hits.
- `twist`: 1 hit, toroidal_drift (magnetic field-line twist on a hot proton; unrelated).
- `u·ω`: 0 hits. A new topic.

### First principles
- **Continuum.** H = ∫u·ω dV = ∫(u_p·ω_p + u_φω_φ) dV. With u_p = ∇ψ×φ̂/s and ω_p = ∇G×φ̂/s:
  - ∫u_p·ω_p dV = ∫∇ψ·∇G/s² dV = −∫G·∇·(∇ψ/s²) dV = −∫G·E²ψ/s² dV = ∫u_φω_φ dV, using E²ψ = −sω_φ, with G = 0 or ψ = 0 on the boundary.
  - So **H = 2∫u_φω_φ dV = 4π∫G·η·s ds dz**, and the discrete Hd = Σ s·G·η.
- **The grid's exact invariant is Hd.** Hd is twice the *toroidal half*. On the grid the poloidal half equals it only to O(h²), so Hd is the scheme's invariant and H is its continuum target. Flagged, not measured: that would need ψ at every snapshot.
- **The scheme's tendencies** (wide.py rhs, read before the call):
  - G_t = −J(ψ,G)/s + ν·e2(G);
  - η_t = (−J(ψ,η) + J(G, G/s²))/s + ν·e2w/s².
- **At ν = 0:** dHd/dt = Σ s(G_t·η + G·η_t) = −Σ η·J(ψ,G) − Σ G·J(ψ,η) + Σ G·J(G, G/s²).
- **Two properties of Arakawa's J,** checked on paper:
  - antisymmetry J(a,b) = −J(b,a): J++ directly, and J+×(a,b) = −J×+(b,a) swaps the pair;
  - polarizing Σ x·J(x,b) = 0 with x = a + c gives Σ a·J(c,b) = −Σ c·J(a,b).
  - Then −Σ η·J(ψ,G) − Σ G·J(ψ,η) = Σ ψ·J(η,G) − Σ ψ·J(η,G) = 0, and Σ G·J(G, G/s²) = 0.
  - **Prediction: Hd is kept exactly by the spatial scheme**, a third quadratic invariant alongside energy and Σ s·G². The boundary caveat is the same as casimir v0: every factor is zero past the ghost rows.
- **Known-bad, as built in wide.py's `bad` flag:** swirl advection with J++. The first term becomes −Σ η·J++(ψ,G), and the cancellation fails.

### Measure (reusing what's on disk)
- **Rates:** casimir v1's snapshot program leak_10.i13 already holds X and ψ at M = 7 (snapshot 10 of the real recording, asymmetric). One I-13 pass over its 224 cells accumulates:
  - the three helicity-rate terms with Arakawa, and the J++ swap;
  - Σ|term| for the cancellation ratio.
- **Physics series** (no ψ needed): over the recording's 21 snapshots at ν = 0.01, compute Hd(t) = Σ s·G·η, Γ(t) = Σ s·η, the angular momentum L(t) = Σ s·G and C2(t) = Σ s·G². Report their relative changes over t = 0 → 0.8.

### Calls
- H1: Arakawa cancellation ratio ≤ 1e-14.
- H2, known-bad: J++ ratio ≥ 1e-5.
- H3: |Hd| decays at ν = 0.01. **Guess: faster than Γ (15.7%), 16–25%.** Reason: Hd is a product, so it pays η's axis drain *and* G's slower viscous loss.
- H4, control: L changes least of the four (G ~ s² at the axis gives no axis flux; it loses only at the wall).
- If H1 fails, the polarization argument is wrong somewhere, and I'll find where.

### Price (launch(), smallest first)
- Rate pass ≈ 224 cells × (4 Arakawa J + 1 J++) ≈ 0.9M.
- Series ≈ 21 × 224 × few ops ≈ 0.1M.
- Guard ≈ 0.8M.
- **≈ 1.8M, against 3.1M briefed** (no 15×32 pass needed). **Hard stop 3.6M**, as briefed.

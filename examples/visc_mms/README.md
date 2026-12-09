# visc_mms: is the viscous operator, and its axis term, consistent? (I-13, manufactured fields)

## v0 call, 2026-12-09, written before any run

### Cross-thread grep (run first)
`grep -il "e2w|viscous operator|axis flux" examples/*/README.md`. Hits are pasted in the result. As far as I know, nobody has tested e2w against an analytic value.

### First principles (derived before pricing; two corrections to the brief)
- **The operator.** For η = ω/s, the viscous term is ν(∇²ω − ω/s²)/s = ν·E²(sω)/s² = ν·E²(q)/s² with q = s²η. Check: E²(sω) = s(ω_ss + ω_s/s + ω_zz − ω/s²). The solver's e2w applies the discrete E²ₕ to q, with q = 0 on both ghost rows.
- **Telescoping.** E²ₕq/sᵢ = [(qᵢ₊₁ − qᵢ)/s₍ᵢ₊½₎ − (qᵢ − qᵢ₋₁)/s₍ᵢ₋½₎]/h² + a z-difference. Summed over nodes (the z part sums to 0), the discrete circulation change h²·Σ e2w/s is exactly:
  - axis face: −Σⱼ q₀ⱼ/s₋½ = **−2h·Σⱼ η(0,j)**, the threads' "−2ν/H·Σ η" in physical units;
  - wall face: **−Σⱼ q₍M−1⎞ⱼ/((M+½)h)**.
- **Continuum fluxes.** dΓ/dt = ν∫[(1/s)∂s(s²η)]₀¹dz. At the axis (1/s)∂s(s²η) → 2η(0), so the axis flux is **−2ν∫η(0,z)dz**.
- **Correction 1, axis order.** Discrete minus continuum = −2ν∫[η(h) − η(0)]dz. That is **O(h²) when η is even at the axis** (η_s(0) = 0, as physical η = ω/s is), and **O(h) only if η_s(0) ≠ 0**. The brief's "first order" guess is wrong for physical fields.
- **Correction 2, the known-bad.** The brief's η ~ s still converges, to the right value 0, just at O(h). The decisive known-bad is an η with a **nonzero axis slope**. It must drop the axis term to first order.
- **Wall.** The discrete wall flux sits on the face at s = 1 − h/2, not at the wall, so it should be **O(h)**.

### Fields (z period 2, with Z = 1.2 + 0.6·cos(2πz + 0.7))
**Smooth.** η = (1 − s²)·Z: even at the axis, zero at the wall (matches the ghost q = 0). Then q = (s² − s⁴)Z and E²q = −8s²·Z + (s² − s⁴)·Z''.
- Continuum axis flux / ν = −2∫Z dz = −4.8.
- Continuum wall flux / ν = ∫(q_s/s)|₁ dz = −2∫Z dz = −4.8.

**Known-bad.** η = (1 − s)·Z, with axis slope −Z. Then q = (s² − s³)Z and E²q = −3s·Z + (s² − s³)·Z''.
- Axis flux / ν = −4.8 (the same value). Wall flux / ν = −∫Z dz = −2.4.

### Measured in I-13, per grid
- **Interior:** max over nodes of |e2w(η) − E²q_exact|, relative to max|E²q|, plus where it sits. This uses the solver's own e2w, not a re-derivation.
- **Identity check:** h²·Σ e2w/s against AX_D + WL_D, which must agree to rounding. This ties the telescoping derivation to the real code.
- **Axis and wall flux errors** against the continuum values.

### Calls (orders on the finest pair measured)
- V1: smooth interior max error, order 2 (±0.2).
- V2: smooth axis flux error, **order 2** (±0.2). This is the brief's guess corrected.
- V3: smooth wall flux error, **order 1** (±0.2).
- V4: identity: h²·Σ e2w/s − (AX_D + WL_D) ≤ 1e-12 relative, on every grid.
- KB: known-bad axis flux error, **order 1** (±0.2), on 15 → 31. It must sit ≥ 0.7 below V2.
- If V2 holds, the threads' 99.5% axis attribution is a consistent, second-order discretization of the physical axis flux.

### Price (launch() from machina/launch.py; measured before projecting)
- Smooth: 15, 31, 63. Known-bad: 15, 31. Each grid ≈ (nodes × e2w + tables); projected from the 15×32 run ×4.1 per halving.
- Estimate: smooth 0.07 + 0.3 + 1.2 ≈ 1.6M, known-bad ≈ 0.37M, orders 0.02M, guard 0.8M.
- **≈ 2.8M in total. Hard stop 3M including the guard.** If the projection for 63 doesn't fit, smooth drops to 15 → 31 and V1–V3 go AMBER.

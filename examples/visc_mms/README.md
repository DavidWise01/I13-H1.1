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

## v0 result, 2026-12-09

Cross-thread grep hits: the casimir and circulation threads, which *use* the axis term (the budgets). Neither tests its convergence.

### Re-pricing, under the 1.5× rule (RULEBOOK v0+54 practice)
- The first grid (smooth 15×32) cost **320,632 against 100,000 guessed** (3.2×: 668 steps per node for e2w, not ~150).
- Re-projected before any further launch: 31×64 ≈ 1.32M, 63×128 ≈ 5.4M. The 63 grid can't fit the 3M stop.
- **Deviation from the call, recorded:** 63×128 dropped; a 7×16 grid added (≈ 0.09M), so smooth gets **two** pairs (7→15→31) and the known-bad one (7→15). Every later launch landed at 0.90–1.16× its projection.

### Results (visc_K_M.out, orders.out; all in I-13)

| field, quantity | 7×16 | 15×32 | 31×64 | order (finest pair) | call | stamp |
|---|---|---|---|---|---|---|
| smooth, interior max error of the real e2w | 0.292 | 0.0752 | 0.0189 | **1.992** (1.959 on 7→15) | V1: 2 | LIT |
| smooth, interior relative error | 1.9% | 0.49% | 0.12% | | | (reading) |
| smooth, axis flux error | 0.0750 | 0.01875 | 0.0046875 | **2.000** (exactly 4.8h²) | V2: 2, the brief's 1 corrected | LIT |
| smooth, wall flux error | 1.125 | 0.581 | 0.295 | **0.977** | V3: 1 | LIT |
| identity: h²·Σ e2w/s − faces | 1.3e-15 | 4.4e-15 | 1.2e-14 | | V4: ≤ 1e-12 rel | LIT |
| known-bad (axis slope ≠ 0), axis flux error | 0.600 | 0.300 | not run | **1.000** (exactly 4.8h) | KB: 1 | LIT |
| known-bad, wall flux error | 0.440 | 0.223 | | 0.983 | | (reading) |
| axis order gap, smooth − known-bad | | | | **1.000** | ≥ 0.7 | LIT |

### Reading
1. **The viscous stencil is second order** in the interior (1.99). Its worst error is mid-radius (s ≈ 0.7), not at the axis.
2. **The axis circulation term is a consistent, second-order discretization of the physical axis flux** for η even at the axis, as physical η = ω/s is. The circulation and wake threads' 99.5% attribution is therefore physical. At their 15×32 grid the axis term carries a relative error of order (h/L)², about 0.4% for a field this smooth.
3. **One honest limit on V2.** Through the identity, the axis term equals −2h·Σ η(h, z_j) exactly, so its error is 2∫[η(h) − η(0)]dz. For these manufactured fields that's exactly 4.8h², close to definitional. What the run proves about the *code* is V4: the real e2w telescopes to exactly those faces, to 1e-14. V1 then shows the stencil itself converges.
4. **The wall term is first order** (0.98), and large: a 6% error at 31×64 for a field that reaches the wall. It sits on the face at s = 1 − h/2. In the wake budget the wall carried 0.19% of the loss, so a 12% error on it at 15×32 shifts the budget by ~0.02%. It's negligible there, but any future run with a ring near the wall should expect it.
5. The brief's known-bad (η ~ s) would have converged to the right answer. The decisive one is a nonzero axis slope, and it drops the axis order by exactly 1.

### Binding
- Rows VS1–VS7 and links V1–V5. Chain: 7/7 rows, 5/5 links.
- Known-bad: one digit of the axis order breaks VS2 and V4.
- Seals S96–S102; meta row M21.

### Spend
- Grids 2,012,116; orders 17,837; guard (below). The 3M stop included the guard.

## v1 call, 2026-12-09, written before any run: the axis term's truncation error on the real tape

### Cross-thread grep
`grep -il "richardson|extrapolat" examples/*/README.md`. Hits are pasted in the result.

### First principles: three corrections to the brief
1. **What it measures.** The discrete budget closes against the discrete axis face *exactly*: the scheme's Γ changes by exactly that flux. Replacing η(row 0) with η extrapolated to the axis measures the **local truncation error of the axis face**: the booked flux minus the physical axis flux of the *same computed field*.
   - It is **not** the global grid error of the 15.78% loss. That also carries the ψ, Jacobian and viscous O(h²) errors, accumulated over the run, and needs a second full time-stepped grid (~128M at 15×32 for this tape).
   - The result is reported as *one stated component* of the error bar, not as the error bar.
2. **The calibration.** For the brief's field η = (1 − s²)Z, the extrapolation (4η(h) − η(2h))/3 is **exact** (no s⁴ term), so the error is 0 on every grid and "×16" can't be seen. The calibration uses η = (1 − s²)(1 + ½s²)Z = (1 − ½s² − ½s⁴)Z instead. Its extrapolation error is exactly **2h⁴·Z**: ∫ = 2h⁴·2.4 = 4.8h⁴, so ×16 per halving. The kinked field η = (1 − s)Z gives (1 − ⅔h)Z: still first order, ⅔ of the raw error.
   - Both are pure arithmetic on two point values, so the calibration is **DEFINITIONAL**. It checks the I-13 code, not the physics.
3. **The assumption must be tested on the data.** Fit η = c₀ + c₁s + c₂s² through rows 0, 1, 2 at every snapshot. For an even field, |c₁·h| is small next to |η(row 0)|: it comes only from the s⁴ term aliasing in, O(h³). This is the real known-bad check: a large c₁ means the extrapolation isn't valid on this flow.

### Measure (I-13, lone-ring tape q_pair_L.json: M = 7, H = 0.125, ν = 0.01, 21 snapshots, dt = 0.04)
- Per snapshot:
  - booked axis term V_AX = −2ν/H·Σⱼ η(0,j);
  - extrapolated V_X = −2ν/H·Σⱼ (4η(0,j) − η(1,j))/3;
  - evenness ratio Σⱼ|c₁ⱼh| / Σⱼ|η(0,j)|.
- Trapezoid over the 21 snapshots, matching the circulation thread. Compare ∫V_AX with that thread's DG_AXIS, read by program; then report ∫(V_X − V_AX) as a share of the loss.

### Calls
- R0: ∫V_AX reproduces the circulation thread's DG_AXIS to ≤ 1e-9 relative (same tape, same formula).
- R1: calibration, smooth: error ratio per halving = 16 (exact arithmetic), DEFINITIONAL. Kinked: ratio 2.
- R2: the evenness ratio stays ≤ 0.05 at every snapshot after the first. If not, the extrapolation is invalid and the correction is AMBER at best.
- R3, my guess: |∫(V_X − V_AX)| is 0.1–1% of the loss, signed so the booked axis term *under*-states the drain. Reason: η increases toward the axis near a ring core, so η(0) > η(h)… or the reverse. That is a guess, and the sign is what the data decides.
- If R2 holds: the axis face's truncation share is the stated component, and the 99.47% becomes 99.47% ± that share.

### Price
- Tape program ≈ 0.1M; calibration ≈ 0.02M; guard ≈ 0.8M.
- **≈ 0.95M in total. Hard stop 1.5M** (launch()).

## v1 result, 2026-12-09: DEAD as new work (a repeat), nothing computed

### The cross-thread grep, read before any run, found the measurement already made
- **circulation v1 (2026-12-08)**, "how much of the loss rate is the grid? Axis value extrapolated from the saved tape", already did this on the same tape:
  - the even fit a + b·s² through cells 0–1 (E2) gives **f = 1.0518**, the booked axis term over the extrapolated one, so the booked term is **5% low**;
  - E3 (with s⁴) agrees to 0.17%, and the general quadratic differs by 1.7%;
  - planted known-bads were exact.
- Its loss estimate is ≈ **16.5%** against the solver's 15.7%.
- It also established the object: a **swirling Hill's spherical vortex**, with η flattest at the axis. That is why the correction runs *upward*.
- So my R3 sign guess is already answered: the booked axis term under-states the drain, by ~5% of itself.

### Stamps
- v1's calls R0–R3: **not run**, DEAD as new work. A repeat of circulation v1 (LIT there).
- My brief's framing ("a direct, measured estimate of the grid error in the flagship number") was **wrong twice**:
  - it is a local truncation error of one face, not the global error (corrected in the v1 call);
  - and it was already measured.
- circulation v3 left exactly one open item: how a finer grid would evolve the field near the axis. That is the **global** error. It needs a time-stepped run at 15×64: ≈ 13M per step × 20–40 steps, **≈ 260–520M**. **Not bought.** For a question whose answer moves 15.7–16.5% by about a percent, it isn't worth the money.

### What this record contributes instead (free)
1. **A correction appended to circulation v0** (append-only note there). It called the axis term "a first-order stand-in". visc_mms VS2 measured it at **second order** for η even at the axis: error 2∫[η(h) − η(0)]dz = O(h²). Circulation v1's 5% at H = 0.125 is that O(h²) term (b·h²/a ≈ 5% with b/a ≈ −3.3 for this ball).
2. **machina/prior.py**: run before writing any recommendation. It greps every thread's README for the brief's keywords and prints each hit under its section heading. It exits 1 if anything outside the own thread matches.
   - Known-bad: this turn's brief ("extrapolat", "axis value", "first-cell") **is caught**: circulation v1's heading, exit 1.
   - Silent case: a nonsense keyword gives 0 hits, exit 0.

### Spend
- I-13 compute: **0**. No guard-bound pages changed, so no guard run beyond the commit hook.

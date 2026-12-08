# A ball built to travel at speed 1 travels at about 0.5. Why? (new thread, 2026-12-08)
The object is the **swirling Hill's spherical vortex** `INIT_RING(K=3, a=0.6, z0=1.0)` on the M = 7, NZ = 32 grid (H = 0.125, wall at s = 1, z-period 4). Data: step 0 of `../keep_spinning/q_pair_L.json`. No flow run.

## v0 call (2026-12-08), written before any run
**Flags, first principles:**
1. **U = 1 needs no quadrature.** Inside, the code sets ψ = U·a²·(s/a)²·g(r) with g(1) = 0, so ψ = 0 on the ball's surface. Outside, the flow is a sphere in a uniform stream, ψ = −(U/2)s²(1 − a³/r³), whose radial slope at r = a is −(3U/2)sin²θ. Matching slopes at the surface gives **U = 1 ⇔ g′(1) = −3/2**.
   - Plain Hill: g = 0.75(1 − r²), so g′(1) = −1.5 ✓.
   - For K = 3, g′(1) is checked in the house language: a central difference and the analytic j₁ derivative, both.
2. **Zero net flux is true by construction.** Flux through any cross-section is 2π[ψ(wall) − ψ(axis)], and the solver pins ψ = 0 at both. The check can't fail by itself. Only its known-bad means anything: a planted uniform stream ψ += (W/2)s² must give flux 2π·(W/2)·1² = πW.
3. **"Ground speed = 1 − mean backflow" is a model, not a law.** I test it, AMBER either way.
   - The measurable pieces, at the ball's mid-plane (z = 1.0, cell row j = 8), from the solver's own ψ:
     - the forward flux 2π·ψ_max (where u_z changes sign, at s*);
     - the mean gap backflow w = 2ψ_max/(1 − s*²);
     - the on-axis velocity 2ψ(H)/H².
   - "Measured speed" is not one number: whole-cloud 0.489, heart (ruler 4) 0.515, both first half; the brightest-cell whole run is 0.587. Compared against all three.
4. **The brief's wall-at-2 known-bad is arithmetic if done "on paper":** the same flux over a 4.6× larger gap must drop w by more than half. So it is done **for real**: a second Poisson solve of the same η with the wall at s = 2 (M = 15). w must fall by ≥ ½, and the interior flow must move toward the free-space Hill flow.

**Calls:**

| # | call |
|---|---|
| S1 (brief) | K = 3 ball's free-space speed is 1 within 1% (g′(1) = −1.5 ± 0.015) |
| S2 (brief) | net flux zero to round-off (cannot fail; recorded) |
| S3 (brief) | 1 − w lands in **0.45–0.60** |
| **mine** | w ≈ **0.4–0.55**, s* ≈ 0.55–0.7 (the old "backflow outside s ≈ 0.56" agrees). 1 − w comes **within 0.1 of the heart speed 0.515**. The model is AMBER: it ignores how the wall reshapes the ball's own flow. |
| S4 (brief) | the wall's backflow outweighs viscosity's effect over 20 steps. Viscosity's speed loss on the heart ruler was ~3% (keep_spinning v0+32); I call the backflow ≥ 10× that. |
| KB1 | planted stream W = 0.3: flux = π·0.3 = 0.942 (must not be 0) |
| KB2 | wall at s = 2: w drops by ≥ ½ |

**Cost:** price one ψ solve first (M = 7). The M = 15 solve costs about 2× that or more; both are printed before the full run.

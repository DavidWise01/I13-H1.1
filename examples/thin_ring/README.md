# thin_ring · does a thin-cored vortex ring travel at Kelvin's speed on this grid?

Opened 2026-12-10 from ns_map. Framing corrected before writing (see ns_map's appended correction): this is **not** "the owner's torroid". That is Hill's vortex, already run. It's the other end of the vortex-ring family: a thin core with a hole through it. And it's the first test in this line of the solver's **speed of travel** against a formula. Every earlier thread tested positivity or energy.

## v0 · 2026-12-10 · pre-registration (derivation on paper first; before any run)

**Grid facts, read from `wide.lib`:** s = (i+1)·H, i = 0..14, H = 0.0625. ψ = 0 on the axis (s = 0) and at a wall at s = 1. z is periodic with period 4 (64 cells). Variables: η = ω_φ/s, and G = s·u_φ (set to 0, no swirl).

**Set-up, in I-13:** ω_φ = Γ₀/(πa²)·exp(−ρ²/a²), with ρ² = (s − R)² + (z − z0)², cut to exactly 0 for ρ ≥ 3a (so the axis row is exactly 0). R = 0.45, a = 0.11 (1.8 cells), z0 = 1.0, Γ₀ = 1. Unforced minmod library, ν = 0.01, DT = 0.0166.
- **Γ** = Σ ω_φ·H², the grid's own circulation, computed in I-13.
- **Speed:** the impulse centroid z̄ = Σ z·ω_φ·s² / Σ ω_φ·s² (the solver's `zc`) before and after one Euler stage; U = (z̄₁ − z̄₀)/DT.

**First-principles corrections to my recommendation (before any run):**
- **The constant.** Kelvin's U = Γ/(4πR)·(ln(8R/a) − ¼) is for a *uniform* core. For a Gaussian core ω ∝ exp(−ρ²/a²), Saffman's result has **ln(8R/a) − 0.558**. I compare with the Gaussian constant and report the uniform one beside it.
- **The known-bad.** I proposed Hill's speed formula, but it doesn't discriminate here: with Γ = 5·U·A and A = R it gives 0.44Γ against Kelvin–Saffman's 0.52Γ, within 15%. I replace it with the 2D vortex-pair formula U = Γ/(4πR), which drops the logarithm: 0.177Γ, a factor of 2.9 off.
- **The wall.** The ring sits at half the tube radius, and image vorticity in the wall at s = 1 slows a ring. Kelvin's formula assumes open space. This is why my band is 25%, and why I'd guess the measured speed comes out *below* Kelvin's.
- **"The axis vorticity is exactly 0"** holds by the cut-off: 3a = 0.33 < R − H.

**Prediction from the formula, worked before running:** 8R/a = 32.73, ln = 3.488. Gaussian: U/Γ = 2.930/(4π·0.45) = **0.518**. Uniform: U/Γ = 3.238/(4π·0.45) = 0.573. 2D pair: 0.177.

**prior.py:**
- "vortex ring": 6 hits. swirl_ring L23 and toroidal_flow L8 and L16 are Hill's vortex: toroidal flow, no hole. toroidal_flow's brief is the owner's "not a dougnat".
- "Kelvin": 35 hits; the ones shown (unify L6, L27, L33) are the temperature unit or a name, not ring speed.

| call | test | pass if |
|---|---|---|
| K1 | the axis row's vorticity | exactly 0 |
| K2 | measured U/Γ against Kelvin–Saffman's 0.518 | within 25% |
| K3 (my guess) | the wall slows it | measured < 0.518 |
| K4 known-bad | the 2D pair formula's 0.177 | misses the measurement by more than 25% |
| K5 | the ring travels in the direction its vorticity sense implies | sign of U matches the induced velocity on the ring's centre line |

Price: program 1, set-up + ψ (fwd + inv) ≈ 3.9M; program 2, one stage A plus the centroids ≈ 2.5M. Ledger stop 9M, guard 0.5M.

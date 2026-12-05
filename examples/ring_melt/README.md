# ring_melt: the swirling ring melts (axisymmetric Navier–Stokes with swirl, in I-13)

`melt.py` builds and runs I-13 programs for viscous, axisymmetric flow with swirl in a tube: 0 ≤ s ≤ 1 with a wall at s = 1, z periodic with period 2. The grid is 16 × 32 (h = 1/16), ν = 0.01, dt = 0.02, Heun, 40 steps (t = 0.8). State is carried between programs as shortest round-trip decimals, one Heun step per program (about 5.8M VM steps each).

Fields: azimuthal vorticity w, circulation G = s·u_φ, Stokes stream function ψ with E²ψ = −s·w.
- dw/dt = −u·∇w + u_s·w/s + ∂(G²)/∂z / s³ + ν(w_ss + w_s/s − w/s² + w_zz)
- dG/dt = −u·∇G + ν(G_ss − G_s/s + G_zz)

Walls: ψ = w = G = 0 at the axis and at s = 1. With these conditions u×ω·n = 0 at the wall, so the energy budget is dE/dt = −ν∫|ω|² dV with no boundary term.

## The fast solver
The solve is a DFT in z (direct, 32 points), then one tridiagonal (Thomas) solve in s per mode, using the modified wavenumber (2 − 2cos kh)/h². It is neither a Fourier–Bessel nor a multigrid solve; this choice was flagged and committed to.

| check | result | stamp |
|---|---|---|
| E²ψ = F, re-applied with the 5-point operator | max residual 2.7e-15 (F max 0.20) | LIT |
| known-bad: the −(1/s)∂s term dropped from the solve | residual 0.237 | LIT (noise) |
| cost of one solve plus setup | ~1.7M VM steps | — |

## Runs (all mirrored by an independent numpy/FFT/dense-solve implementation: largest relative energy difference 2.2e-15, LIT)

| run | E(0.8)/E(0) | ΔE vs ∫ε dt | notes |
|---|---|---|---|
| exact melting ring (Beltrami: ψ = ½·s·J1(3.8317 s)·cos πz, G = λψ, w = λ²ψ/s) | 0.6766 (exact e^(−2νλ²t): 0.6751) | 2.8% | amplitude 0.8201 vs exact 0.8217; measured λ² 24.42 vs 24.55; shape held to 1.7% |
| known-bad: same ring, swirl-tilting term with the wrong sign | 531.7 (energy climbs) | 117% | shape lost (99.97%) — makes noise |
| plain Hill ring (a = 0.6, U = 1) | 0.6649 | 1.1% | travels, then stalls near t ≈ 0.7 |
| swirling Hill ring (K = 3, from issue 197) | 0.6371 | 2.4% | travels more slowly and steadily |

Ring position (vorticity-weighted z centroid, every 0.1 time units):
- plain: 1.000 1.078 1.151 1.220 1.285 1.344 1.389 1.407 1.394 (speed 0.78 → 0.59 → stalls, reverses slightly)
- swirling: 1.000 1.053 1.104 1.152 1.197 1.240 1.281 1.318 1.350 (speed 0.53 → 0.32, still moving)

## Stamps
- LIT: the solver; the exact melting ring decays at the exact rate (0.2%) and its nonlinear terms cancel to truncation (shape 1.7%); the energy budget closes to within 3% on every good run; the known-bad tilting sign breaks both shape and budget; the I-13 and numpy mirrors agree to 2e-15.
- LIT: the swirling ring loses energy faster (0.637 vs 0.665 of its start) but travels more steadily than the plain ring.
- AMBER: the plain ring's stall. The tube is narrow (ring 0.6 wide, tube 1 wide, period 2), so walls and periodic images are the suspects; not separated here.
- AMBER: the 1–3% budget gap. Central differences don't keep the energy identity exactly; the scheme loses slightly more than the friction does. That's a truncation effect, not physics.
- Cost: 4 runs × ~233M VM steps ≈ 934M, plus a 3.4M Poisson check.

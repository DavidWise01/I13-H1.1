# ring_wide: an energy-conserving ring melt, in a narrow tube and a wide one (I-13)

`wide.py` contains the axisymmetric Navier–Stokes equations with swirl, rebuilt so that the energy budget holds exactly on the grid.
- Variables: η = ω_φ/s and G = s·u_φ, with E²ψ = −s²η.
- Equations:
  - η_t = −(1/s)·J(ψ, η) + (1/s)·J(G, G/s²) + ν(1/s²)·E²(s²η)
  - G_t = −(1/s)·J(ψ, G) + ν·E²G
- J is Arakawa's Jacobian built from central differences. E² is written in conservative form, s·∂s((1/s)∂s) with s taken at half-points, so (1/s)E² is a symmetric matrix.
- The swirl-tilting term is written as J(G, G/s²), which is exactly the adjoint of the swirl advection. With these choices dE/dt = −D holds to rounding on the grid, where
  D = 2πνh²[Σ s³η² + Σ_faces (ΔG)²/(s_face·h²) + Σ (Δ_z G)²/(s·h²)].
- The solve is a real DFT in z (modes 0…NZ/2) plus one tridiagonal (Thomas) solve in s per mode.
- Each right-hand-side evaluation is split into a forward-transform program, a solve-and-inverse program, and 1 (narrow) or 5 (wide) slice programs. The largest single program ran 4.39M VM steps, under the 8M ceiling.

Setup:
- Narrow tube: radius 1, period 2, 16 × 32 points. Wide tube: radius 2, period 4, 32 × 64 points. Grid spacing h = 1/16 in both.
- ν = 0.01, Heun time stepping with dt = 0.02, 40 steps (t = 0.8).
- Rings: Hill's vortex with a = 0.6 and U = 1 ("plain"), and the swirling Hill vortex with K = 3 from issue 197.

## Checks
| check | result | stamp |
|---|---|---|
| solve, E² re-applied | 2.2e-15 (narrow), 7.6e-14 (wide) | LIT |
| instantaneous budget: power + dissipation, worst over all 40 steps of all runs | ≤ 1.6e-15 (old scheme: percent level) | LIT |
| inviscid power (ν = 0), at an asymmetric late state | 1.7e-17 | LIT |
| known-bad: swirl advection with plain central J++ | power gap 5.65e-4, 3×10¹² times the good one | LIT (noise) |
| known-bad on the symmetric starting state | silent: every Jacobian gives zero exchange on a z-symmetric ring. Controls must be run on asymmetric states. | noted |
| budget over the whole run (ΔE vs ∫D dt), dt = 0.02 | 6.0e-4 plain, 3.0e-4 swirl (narrow); 9.8e-4, 5.0e-4 (wide); was 1.1–2.8% | LIT |
| the same, dt = 0.01 | 7.8e-5 (×3.84 smaller): the leftover gap is time-stepping error, O(dt²) | LIT |

## The stall
| run | energy kept | speed every 0.1 time units |
|---|---|---|
| narrow plain | 0.667 | 0.78 0.74 0.70 0.66 0.59 0.44 0.19 −0.12 (stalls) |
| narrow swirl | 0.637 | 0.54 0.51 0.49 0.46 0.44 0.41 0.37 0.32 |
| wide plain | 0.701 | 0.96 0.92 0.88 0.84 0.81 0.78 0.76 0.73 (no stall) |
| wide swirl | 0.666 | 0.66 0.64 0.61 0.58 0.56 0.54 0.52 0.50 |

- LIT: the narrow-tube stall was the tube, not the ring. With the energy-conserving scheme the narrow plain ring stalls the same way, so it isn't the old scheme either. In the wide tube it travels smoothly throughout.
- LIT: the narrow tube held every ring back by about 20–30% in speed and made it lose more energy.
- DEAD (retracting ad 198): "the swirling ring travels more steadily than the plain ring." In the wide tube both are steady, and the plain ring is faster from start to finish. Swirl slows a ring (0.66 vs 0.96 at the start) and drains it faster (keeps 0.666 vs 0.701).
- AMBER: the wide tube (4.4 ring radii to the wall) may still not be open water. A tube twice as wide again would show whether the speeds have converged.
- Cost: narrow runs 256M VM steps each, the dt = 0.01 run 508M, wide runs 1.36G each; about 3.25G in total.

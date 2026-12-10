# upwind_order: what the upwind fix costs in accuracy (I-13, manufactured solution, 1-D)

## v0 · 2026-12-10 · pre-registration, written before any run

### Why
ns_review v0+5 bound that one-sided (upwind) advection of G removes the swirl floor leak, with positivity margin +0.325. On paper, upwind is first order in h and central is second order. So the fix may trade accuracy for positivity. Nobody has measured it (`prior.py "convergence order"`: leak_scale found a stencil-class crossover, not an order; psi_mms measured the ψ solve, not advection).

### Ambiguity flagged, best guess committed
The swirl advects G = s·u_φ in 2-D, with u from ψ and the Arakawa Jacobian as its central scheme. **Committed reading:** measure the *stencils* in 1-D first, where Arakawa reduces to the plain central difference. The 1-D model keeps the three things that matter here:
- the same one-sided rule as `ns_review/upwind.py` (backward difference where u > 0, forward where u < 0);
- the same Heun two-stage time step;
- a velocity that **changes sign**, like the lab-frame inflow and outflow edges where the leak was born.

What it leaves out: 2-D, the s-weighting and viscosity. A 1-D order is a statement about the stencils, not yet about the swirl solver.

### The test (first principles)
- Periodic x in [0,1), grid h = 1/N, N = 16, 32, 64; u(x) = 0.3 + sin 2πx (max |u| = 1.3, changes sign twice).
- Equation G_t + u·G_x = S. Manufactured G_e = sin(2πx)·cos(2πt) + 0.3·cos(4πx + 1), and S = ∂t G_e + u·∂x G_e is evaluated in I-13 from the exact derivatives.
- Heun to T = 0.25 with N steps (dt = h/4, Courant max 0.325), so the time error O(dt²) = O(h²) can't mask a first-order space error.
- Truncation: central −u·(G_{i+1} − G_{i−1})/2h is O(h²); upwind is O(h), with leading term (|u|h/2)·G_xx.
- Error at T: max |G − G_e| and RMS over the grid. Ratio = E(N)/E(2N); order 1 means ratio 2, order 2 means ratio 4.

| call | statement |
|---|---|
| U1 | upwind max-error ratio 32→64 in [1.80, 2.22] (order 1.0 ± 0.15) |
| U2 | central max-error ratio 32→64 in [3.61, 4.44] (order 2.0 ± 0.15) |
| U3 | at N = 64, upwind max error ≥ 5× central |
| U4 known-bad | "central" plus a hidden first-order term, 0.25·h·u·G_xx, gives a ratio 32→64 in [1.80, 2.22]: the label can't hide the order |
| U5 control | at N = 64 the source is consistent: the error of a run with the exact G_e put back at each step is tiny next to E (one-step defect check, reported, not a pass/fail) |

### Price
About 40 VM steps per cell per stage, so ≈ 80·N² per run: N = 16 → 20k, 32 → 82k, 64 → 330k. For three schemes ≈ 1.3M in total.
- **Calibration:** the first run (central, N = 16) calibrates the price; the later ones are projected from it by N².
- **Ledger:** stop 2.5M, guard 0.3M.
- **Gate:** the launch.py gate refuses the rest if a run comes in over 1.5× its projection.

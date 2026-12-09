# psi_mms: does the ψ solve converge at the order it should? (I-13, manufactured solutions)

## v0 call, 2026-12-09, written before any run

### Cross-thread grep (run first)
`grep -il "manufactured|psi solve|ψ solve|stream.function|poisson" examples/*/README.md`:
- **Nobody has measured the solve's convergence order.**
- ring_tilt checked a *pressure* Laplacian's residual (2.9e-12). A residual says the discrete equation was solved, not that it is the right equation.
- swirl_ring checked a steady-Euler residual at one grid.
- ball_speed compared Hill-vortex solves at one grid per wall.

### What the solve is (read from ring_wide/wide.py before pricing)
- It solves the discrete Stokes equation E²ψ = −s²η on nodes s_i = (i+1)h, i = 0…M−1, with ψ = 0 on the axis node s = 0 and the wall node s = (M+1)h.
- s-part: s·∂s((1/s)∂s ψ), conservative three-point form with face radii (i+½)h and (i+1½)h.
- z-part: **the three-point stencil** (2 − 2cos(2πm/NZ))/h², inverted exactly by the DFT.
- **Correction to the brief: the z-direction is not spectral.** The DFT diagonalizes the discrete operator; it doesn't replace it. The z error is O(h²) like the s error. The prediction stays second order, for a different reason.
- The cost splits over two programs (forward DFT, then tridiagonal plus inverse DFT), each ~½ of the total. At 31×64 that's ~4M each, under the 8M cap.

### Manufactured solution
z period 2 (NZ·h = 2 with h = 1/(M+1)); grids M × NZ = 7×16, 15×32, 31×64.

**Smooth.** ψ_e = f(s)·Z(z), with f = s²(1−s) (regular at the axis: ~s²; zero at the wall) and Z = 0.6 + cos(πz + 0.3) + 0.5·sin(2πz + 1.1). The three modes are m = 0, 1, 2, so real and imaginary parts and the KT[0] = 0 mode are all exercised.
- E²ψ = (f'' − f'/s)·Z + f·Z'' = −3s·Z + f·Z''
- Z'' = −π²cos(πz + 0.3) − 2π²·sin(2πz + 1.1)
- The source η_e = −E²ψ_e/s² is computed in I-13 at the nodes from this formula. The solver then gets exactly the right-hand side it would get from η.

**Known-bad.** ψ_kb = s(1−s)·Z, which goes like s at the axis (irregular).
- E²ψ = (−2 − (1−2s)/s)·Z + f·Z'' = −(1/s)·Z + f·Z''
- So the source s²η ~ 1/s is singular at the axis.

**Error.** e = ψ_h − ψ_e at every node. Report max|e| and RMS (√(mean e²)) per grid.

### First principles
Both stencils are second-order consistent for smooth ψ, and the discrete operator is a stable M-matrix (diagonally dominant tridiagonal, symmetric under the s-weighting), so the error should fall ×4 per halving.
- Near the axis, f'' − f'/s for f = s² is exactly 0 in the continuum. The discrete s-operator applied to s² isn't exactly 0, but the error there is O(h²).
- For the known-bad, a 1/s source puts an O(1) truncation error on the first few nodes, times h² of area. Expect order between 1 and 2 at best.

### Calls
- Q1: smooth max error order on 15 → 31 is in [1.8, 2.2]. **DEAD if below 1.8**: a flaw under every thread.
- Q2: smooth RMS order is in [1.8, 2.2].
- Q3: smooth order on 7 → 15 is within 0.3 of the order on 15 → 31 (in the asymptotic range).
- KB: known-bad max error order on 7 → 15 ≤ 1.5, clearly below the smooth fields' order on the same pair. If it is ≥ 1.8, the test can't see the axis condition.
- Q4: the error peaks somewhere in the interior, not at the first node off the axis (for smooth). Best guess: near the peak of f'''', i.e. mid-radius.

### Price (guard counted inside the stop, RULEBOOK v0+52 fix)
- ψ solve: 0.13M / 1.03M / ~8.2M (×8 per refinement: M·NH·NZ).
- Smooth on 3 grids: 9.4M.
- Known-bad on 2 grids: 1.16M.
- Field and error programs: ~0.2M.
- Guard: ~1.0M.
- **≈ 11.8M in total. Hard stop 12.5M including the guard**, so compute stops at 11.4M.
- If the 31×64 forward program alone costs more than 5M (prices off by >20%), the known-bad runs on 7 only, its order goes AMBER, and the reason is recorded.

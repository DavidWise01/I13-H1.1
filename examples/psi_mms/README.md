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

## v0 result, 2026-12-09

### What ran (runner outputs kept: mmsA_K_M.out, mmsB_K_M.out; orders.out)

| field | grid | max error | where (s) | mean square error | ψ max | steps (A + B) |
|---|---|---|---|---|---|---|
| smooth | 7×16 | 4.3607e-3 | 0.625 (interior) | 2.8198e-6 | 0.2931 | 588,114 |
| smooth | 15×32 | 1.1301e-3 | 0.625 (interior) | 1.6013e-7 | 0.2955 | 2,840,759 |
| known-bad | 7×16 | 3.6717e-2 | **0.125 (first node off the axis)** | 2.1103e-4 | 0.5002 | 586,467 |
| known-bad | 15×32 | 2.2413e-2 | **0.0625 (first node off the axis)** | 6.3505e-5 | 0.5002 | 2,833,662 |
| smooth | 31×64 | **not obtained**: forward program 6,676,890; the second program hit the 8M cap | | | | 6,676,890 + 8,000,000 (failed) |

### Orders, 7 → 15 (computed in I-13, orders.out)

| call | measured | stamp |
|---|---|---|
| Q1: smooth max order on 15 → 31 in [1.8, 2.2] | **not measured** (31 failed). On 7 → 15: **1.948** | AMBER: one pair only |
| Q2: smooth RMS order | 7 → 15: **2.069** | AMBER: one pair only |
| Q3: asymptotic check (two pairs agree within 0.3) | not measurable | not run |
| KB: known-bad order ≤ 1.5, clearly below smooth | max **0.712**, RMS 0.866; gap to smooth **1.24 orders**; the error sits at the first node off the axis on both grids | LIT |
| Q4: smooth error peaks in the interior, not at the axis | s = 0.625 on both grids | LIT |

- **Reading.** On the one pair measured, the ψ solve converges at second order on a regular field, and it can see the axis condition: an irregular field drops 1.24 orders, with its error pinned at the first node off the axis.
- Order 2 against order 0 is unmistakable even on one pair, so the solve is **not** flawed in the "doesn't converge" sense. The [1.8, 2.2] band on the finer pair, which the call needed, is still open.

### Failure: the hard stop was broken. Spend 21.53M against a 12.5M stop (72% over)

**What happened.**
- The 7×16 run cost 0.59M against 0.13M priced, and 15×32 cost 2.84M against 1.03M.
- I launched 31×64 without projecting it from those measured numbers.
- Its forward program cost 6.68M, and the second program exceeded the 8M-per-program cap. That burned 8M and returned nothing.
- The stop check ran only *after* each second program, so it never got the chance to fire.

**Rethink, from scratch.**
1. **The price basis was wrong.** I priced the bare ψ solve. This test also evaluates the manufactured field and its error at every node through series trig: five calls per node at ~150–300 steps each, scaling with M·NZ. At 15×32 that overhead was as large as the solve itself (1.8M); at 31×64 it pushed the second program past the cap. My claim "~4M each, under the cap" was true only of the bare solve.
2. **The stop was in the wrong place.** A stop must project the *next* launch from the last measured cost: 2.84M × 8 ≈ 23M, which crosses the ceiling, so don't launch. A tally checked after the fact can only report the damage.
3. **The cap is a second wall.** Any program projected above ~7M must be split or slimmed **before** launch, not discovered by failure.
4. **The 31×64 grid was feasible if built right.** Z(z) is separable, so tabulate it once per j (NZ values) and f(s) once per i (M values). The field and error then cost O(M·NZ) multiplications with no trig. Projection: the bare solve's ~4.1M + 4.1M per program, plus about 0.05M. Both programs fit under the cap.

**Recorded, not bound.**
- These rows are not bound this turn: the guard's ~1M would deepen an overrun the stop was meant to prevent.
- The orders are in orders.out, the runner outputs are kept, and binding goes with the 31×64 rerun.

## v1 call, 2026-12-09, written before any run: finish the finer pair, rebuilt to fit

### Corrections to the brief, before pricing
1. **The scaling is ×65, not ×8.** "×8 on the solve part" is per halving. 7×16 → 31×64 is two halvings, and the DFT loops scale with M·NH·NZ: 7·9·16 = 1,008 → 31·33·64 = 65,472. Per-node work (field, source, error) scales with M·NZ, ×17.7. A projection from 7×16 must split the cost into these two parts.
2. **What the digit check proves.** The tabulated field computes the same floating-point operations in the same order: F[i] = s·s − s·s·s and Z[j] = fz(j·h), multiplied per node. So the max error **must** be bitwise identical to v0's 4.3607067013344825e-3. That validates the rewrite, not the physics, and it is DEFINITIONAL as a physics check.

### Admission control (RULEBOOK v0+53, now in code: `launch()` in mms2.py)
- Every program is launched with a projected cost. `launch()` refuses if spent + projected + guard (1.1M) > 11M, or if projected > 7M.
- Projections come from measurements:
  - **A at 31×64 (field + forward DFT):** v0's measured A_31 = 6,676,890 minus its trig overhead. The overhead is measured at 7×16 as A_old − A_new and scaled ×17.7 to 31×64.
  - **B at 31×64 (tridiagonal + inverse + error):** measure the per-node part at 7×16 with a no-solve program (tables + error only). Then solve part = B_new(7) − per-node part; project as solve × 65 + per-node × 17.7 + library setup.
- If projected B > 7M, B is **split** before launch: B1 (tridiagonal, output the transformed solution) and B2 (inverse + error).

### Calls
- C0: tabulated 7×16 reproduces v0's EMAX bitwise. DEFINITIONAL; it gates the rest.
- Q1: smooth max-error order on 15 → 31 in [1.8, 2.2]. DEAD below 1.8.
- Q2: smooth mean-square order on 15 → 31 in [1.8, 2.2].
- Q3: orders on 7 → 15 (1.948) and 15 → 31 agree within 0.3.
- Q5: each projection lands within ±25% of the measured cost (tests the admission control itself).

### Price
- Check run ≈ 0.25M; no-solve probe ≈ 0.02M.
- 31×64: A ≈ 4.1M, B ≈ 4–8M (possibly split).
- Guard and seals ≈ 1.1M.
- **Hard stop 11M, guard included. Compute is refused past 9.9M.**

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

## v0 result (2026-12-08)
**Runs:** ψ solve at M = 7 (wall s = 1) 512,023 + ψ solve at M = 15 (wall s = 2, same η) 1,026,663 + analysis 12,233 = **1.55M** (call: 1–2M). Both solves use the solver's own `wide.Sim.psi`.

| quantity | value |
|---|---|
| g′(1), K = 3: analytic (j₂) / central difference | **−1.026916** / −1.026916 (agree to 10⁻¹⁰); g(1) = 0 exactly |
| free-space speed implied by slope matching, U = g′(1)/(−3/2) | **0.685** (plain Hill K = 0: g′(1) = −1.5, so U = 1) |
| mid-plane ψ, cells i = 0..6 (wall s = 1) | 0.0155, 0.0541, 0.0944, **0.1107**, 0.0814, 0.0545, 0.0280 |
| dividing radius s* (u_z changes sign) | 0.50 (cell resolution) |
| mean gap backflow w = 2ψ_max/(1 − s*²) | **0.295** |
| on-axis lab velocity at the centre | 1.99 (wall 1) / 2.08 (wall 2) |
| wall at s = 2: ψ_max, w | 0.123, **0.0657** |

| # | call | result | stamp |
|---|---|---|---|
| S1 (brief) | free-space speed 1 within 1% | **0.685** | **DEAD**: the K = 3 ball is not built for speed 1 |
| S2 (brief) | net flux zero | 4·10⁻¹⁷ (true by construction, as flagged) | **LIT** (vacuous) |
| KB1 | planted stream W = 0.3 gives flux πW = 0.94248 | **0.94248**, exact | **LIT** |
| S3 (brief) | 1 − w in [0.45, 0.60] | 0.705 | **DEAD** |
| mine | w 0.4–0.55; s* 0.55–0.7; 1 − w within 0.1 of the heart's 0.515 | 0.295; 0.50; off by 0.19 | **DEAD** (all three) |
| S4 (brief) | backflow outweighs viscosity's effect | w = 0.295 vs ~0.03 | **LIT** |
| S4' (mine) | ≥ 10× | **9.8×** | **DEAD** (by 2%) |
| KB2 | wall at s = 2 cuts w by ≥ ½ | **× 0.22** | **LIT** |

**Reading:**
1. **"Built for speed 1" was true only for plain Hill.** The code's C makes the K = 3 interior meet a unit outer stream with the wrong slope (g′(1) = −1.03, not −1.5). A ball with this interior matches an outer stream of **0.685**. The exact K = 3 field therefore has a **tangential-velocity jump (a vortex sheet) on the sphere** that the grid cannot hold: the ball starts slightly out of balance. That fits the brightest-cell tape's fast start (0.757) settling down (keep_spinning v0+31). **LIT** on g′(1); **AMBER** on the sheet's consequences.
2. **The speed budget, as far as it goes:**
   - construction: 1 → **0.685**;
   - pipe plus viscosity: 0.685 → **0.49–0.59**, depending on the ruler.

   The confinement step is real (w = 0.295 at the mid-plane, falling to 0.066 when the wall moves out), but **"speed = U − w" over-subtracts**: 0.685 − 0.295 = 0.39, below every measured speed. A single mid-plane backflow is not the right correction. **AMBER: the confinement step is measured, not explained.**
3. **New question this opens:** what does a ball built to match its outer stream (C chosen so g′(1) = −3/2) do on this grid? That's a clean test of whether the 0.685 start explains the fast early transient.

**Retraction (v0, same day):** reading 1's "vortex sheet the grid cannot hold, the ball starts slightly out of balance" is **DEAD**.
- The interior equation E²ψ + K²ψ = −C·s², the swirl Γ = K·ψ and the boundary value ψ = 0 are all **linear in C**. So the code's ball is a **self-consistent steady swirling Hill vortex moving at U = 0.685**: its interior slope matches a 0.685 outer stream with no jump.
- Nothing imposes a unit stream, so there is no sheet.
- A U = 1 ball of the same shape exists: scale C by 1.5/1.0269 = 1.4607, i.e. C = 5.209.
- The brightest-cell tape's fast start (0.757) is **not** explained by this. That item returns to open.

## v1 call (2026-12-08): the speed the shape implies. Fit the frame in which the ball's surface is a streamline
**Flags, first principles:**
1. **The streamline constant is fixed at 0.** The axis is a streamline (ψ = 0 there in any frame, since a uniform stream adds (V/2)s², which is 0 on the axis), and the sphere touches the axis at its poles. So the surface streamline is ψ_frame = 0, i.e. **ψ_lab = (V/2)·s² on the surface**, a one-parameter least-squares fit: **V = 2·Σψs² / Σs⁴**.
   - A free-constant fit (ψ_lab = (V/2)s² + k) is run alongside. Its k should be ≈ 0.
2. **ψ on the sphere is interpolated, not read from cells.** Bilinear interpolation in (s, z), with the axis ghost ψ(s = 0) = 0, at 60 points θ ∈ (0, π) on s = a·sinθ, z = z0 + a·cosθ (a = 0.6, z0 = 1.0).
3. **A free-space ball dropped into a pipe need not be steady there.** The fit finds the frame that comes closest; its residual measures how unsteady the confined start is.
4. **The known-bad's band:** with the wall at 2 a plain Hill ball still feels a 9% area blockage ((a/R)² = 0.09), so V slightly under 1 is expected. Mine: **0.90–1.0** (brief: 0.95–1.0).
5. **A cross-check that cancels the wall:** at the same wall, V(K = 3)/V(K = 0) should sit near the free-space ratio 0.685/1 if confinement acts on both alike.

**Calls:**

| # | call |
|---|---|
| F1 (brief) | wall 2, K = 3: V in 0.62–0.69. Mine: **0.60–0.69** |
| F2 (brief) | wall 1, K = 3: V in 0.48–0.60. Mine: **0.45–0.55** (blockage 36%) |
| F3 (brief) | residual < 5% of ψ's range, both walls. Mine: wall 2 **< 5%**, wall 1 **5–15%** (F3 DEAD at wall 1) |
| F4 | free-constant fit: \|k\| < 2% of ψ's range |
| F5 | V(K = 3)/V(K = 0) at wall 2 within 5% of 0.685 |
| KB (brief) | plain Hill (K = 0), wall 2: V in 0.95–1.0. Mine 0.90–1.0. If it fails, the fit can't read speeds. |

**Cost:** the plain-Hill ψ solve at M = 15 costs what the K = 3 one did (**1.03M**, already priced last issue: that is the probe), plus fits ≈ 0.05M. **≈ 1.1M.**

### v1 interim (2026-12-08), written before the wall-4 solve
The known-bad **failed**: plain Hill at wall 2 reads **V = 0.845**, outside both bands (brief 0.95–1.0, mine 0.90–1.0). By the call's own rule, the fit's absolute speeds are not validated yet.

**Rethink:** in free space the plain-Hill field gives ψ_lab = (U/2)s² *exactly* on its surface, so the fit has no bias there. The shortfall is either (a) wall-2 confinement stronger than my 9%-area guess, or (b) grid error in the solve.
- **Separating test:** the same plain-Hill field with the wall at s = 4 (M = 31).
- **Call:** if (a), V rises to **≥ 0.95**; if V stays near 0.85, it's (b) and the fit is grid-biased.
- **Cost:** ~2.1M (M = 31 doubles the M = 15 solve). Total issue ≈ 3.5M against the 1.1M budget; overrun flagged before running.

## v1 result (2026-12-08)
**Runs:**

| run | VM steps |
|---|---|
| plain-Hill ψ, wall 2 | 1,026,659 |
| frame fits | 358,617 |
| plain-Hill ψ, wall 4 (the rethink) | 2,055,939 |
| wall-4 fit | 247,576 |
| **total** | **3.69M** (budget 1.1M; overrun flagged before the wall-4 solve) |

| field | wall | V (constant 0) | residual / ψ range | V (free constant), k/range |
|---|---|---|---|---|
| K = 3 | s = 1 | **0.512** | 2.5% | 0.493, 2.4% |
| K = 3 | s = 2 | **0.609** | 1.8% | 0.594, 1.6% |
| plain Hill (K = 0, U = 1) | s = 2 | **0.845** | 2.4% | 0.822, 1.9% |
| plain Hill | s = 4 | **0.865** | 2.3% | — |

| # | call | result | stamp |
|---|---|---|---|
| F1 (brief) | wall 2: 0.62–0.69 | 0.609 | **DEAD** |
| F1 (mine) | wall 2: 0.60–0.69 | 0.609 | **LIT** |
| F2 (brief / mine) | wall 1: 0.48–0.60 / 0.45–0.55 | **0.512** | **LIT / LIT** |
| F3 (brief) | residual < 5%, both walls | 2.5%, 1.8% | **LIT** |
| F3 (mine) | wall 1 5–15% | 2.5% | **DEAD** |
| F4 | \|k\| < 2% of range | 2.4% (wall 1), 1.6%, 1.9% | **DEAD at wall 1**, LIT elsewhere |
| F5 | V(K3)/V(K0) at wall 2 within 5% of 0.685 | 0.7205 (+5.2%) | **DEAD** (by 0.2%) |
| KB (brief / mine) | plain Hill wall 2: 0.95–1.0 / 0.90–1.0 | **0.845** | **DEAD / DEAD** |
| rethink | wall 4 ≥ 0.95 ⇒ confinement; ≈ 0.85 ⇒ grid | **0.865** (area-blockage model: 0.978) | **grid bias LIT** |

**Reading:**
1. **The known-bad failed because of the grid, not the fit.** In free space the fit reads plain Hill at exactly U by construction. Moving the wall from 2 to 4 adds only 0.020, so confinement is not the shortfall. **The M = 7/15/31 grids (H = 0.125) give a ψ about 12–13% weaker than the continuum Hill vortex**: the sphere is a staircase of cell centres, and η jumps at its edge.
2. **So the fit reads the grid's speed, not the continuum's.** The simulated ball moves through that same weak ψ. That is why the fit at wall 1 (**0.512**) lands on the grid-measured heart speed (**0.515**, keep_spinning v0+32). The brief's rule ("if KB fails, the fit can't read speeds") is narrowed: **it can't read continuum speeds on this grid; it does read the grid simulation's speed.** AMBER until a finer grid confirms.
3. **The speed budget for the grid run, assembled (AMBER):**
   - built 0.685;
   - × ~0.87 for grid weakness (the plain-Hill test);
   - × 0.84 for wall-1 confinement relative to wall 2 (K = 3 fits 0.512/0.609);
   - × ~0.98 for wall 2 relative to free space (plain Hill, wall 2 → 4);
   - → **≈ 0.49**, against the measured 0.49–0.52.
4. **The area-blockage model V = U(1 − (a/R)²) is DEAD:** it predicts 0.438 at wall 1 (fit 0.512) and a 7% wall-2 → wall-4 gain (measured 2%).
5. **Scope:** the plain-Hill field is built from a cell-centre inside test in Python; the solve and every fit run in I-13.

## v2 call (2026-12-08): count the staircase ball's spin. Counting only, no solve.
**Question:** is the grid's ~13% weak ψ already in the field (the staircase sphere carries too little spin), or is it made later by the solve?

**What is counted, in I-13, on the solver's own cell centres** (s_i = (i+1)H, z_j = jH, ball centre z0 = 1.0 on row 8, a = 0.6, H = 0.125):
- the field: η = (C/a²)·φ(r)/φ(1) inside r < a, 0 outside (plain Hill: η = 7.5/a²). Built in I-13 this time, by the same inside test the solver uses.
- **circulation** Γ = H²·Σ η s (ω = η s);
- **impulse** P = π H²·Σ η s³ (P = π∫ω s² ds dz).
- **exact** values from 1-D integrals in r (Simpson): Γ = 2(C/a²φ(1))∫φ(r/a) r² dr, P = (4π/3)(C/a²φ(1))∫φ(r/a) r⁴ dr. Plain Hill closed form: Γ = 2Ca/3 = 3.0, P = 2πa³·(C/7.5) = 2πa³.

**Flags (written before running):**
1. **The swirling ball's vorticity does not fade to zero at its edge.** φ(1)/φ(0) = 3·j₁(3)/3 ÷ (1/3) ≈ 0.35, so η jumps to ~35% of its centre value and then to 0. The brief's "fades toward the edge" holds only partly: its edge jump is smaller relative to its mean than plain Hill's, not absent.
2. **Counting cell centres inside a circle is lattice-point counting.** First principles: with a radius of 4.8 cells, the miscount is set by which centres happen to fall just inside or outside the rim. Its size is about (perimeter × H)/area ≈ a few %, and **its sign is not fixed**. I don't expect it to grow to 13%, and I don't expect it to shrink smoothly when H halves.
3. **Impulse is not speed.** For Hill's vortex P = 2πa³U, so a P shortfall maps 1:1 to a U shortfall *only if the shape is kept*. A staircase with the right P but the wrong shape could still move at a different speed. The count can confirm the 13%; it can't fully rule it out.

**Calls:**

| # | call |
|---|---|
| C1 (brief) | staircase plain Hill: P **10–16% below** exact. Mine: **\|shortfall\| < 6%**, so the count does **not** explain the 13% and the solve does. |
| C2 (brief) | swirling ball's \|P shortfall\| smaller than plain Hill's. Mine: same (LIT expected; smaller relative edge jump). |
| C3 (brief) | at H/2 = 0.0625 the shortfall **halves** (ratio 0.4–0.6). Mine: \|error\| falls, but the ratio lands **outside 0.4–0.6** (lattice counting isn't smooth). |
| C4 (mine) | Γ shortfalls follow the same signs as P's, at smaller size (weight r² vs r⁴: the rim matters less). |
| KB (brief) | sphere of radius a + H/2 counted: P must come out **above** exact. Mirror (mine): radius a − H/2 must come out **below** exact. If either fails, the count can't see the edge. |

**Cost:** counting only, ~4 × 32·M cells + two 1-D Simpson integrals. Probe one count first; budget **0.05M**.

## v2 result (2026-12-08)
**Runs (I-13):** `count_run.i13` → `count_run.out` (**1,144,353** steps); diagnostic `count_shift.i13` → `count_shift.out` (**24,367**). Probe (plain Hill, one count at H): 24,280. **Total 1.19M** against the 0.05M brief and my 0.35M re-price. **Pricing miss:** I probed the cheap count (plain Hill, φ = 1) and not the costly one (the swirling ball evaluates φ, a sine series, in every cell); H/2 counts and the K = 3 Simpson integral did the rest. Rule restated: **probe the most expensive unit, not the first one.**

Exact checks: Simpson Γ(plain) = 3.0000000 (closed form 3), P(plain) = 1.35716803 (closed 2πa³ = 1.35716803). Swirling: Γ = 2.348657, P = 0.929132.

| field, grid | Γ vs exact | **P vs exact** | cells |
|---|---|---|---|
| plain Hill, H = 0.125 | −7.77% | **−13.17%** | 30 |
| swirling (K = 3), H | −5.22% | **−8.72%** | 30 |
| plain Hill, H/2 = 0.0625 | +1.56% | **+2.70%** | — |
| swirling, H/2 | +0.82% | **+2.04%** | — |
| **D1:** plain Hill, H, centre moved half a cell (z0 = 1.0625) | +0.37% | **−0.81%** | 32 |
| KB out: rim a + H/2 | — | **+69.1%** (above exact) | — |
| KB in: rim a − H/2 | — | **−34.4%** (below exact) | — |

| # | call | result | stamp |
|---|---|---|---|
| C1 (brief) | plain P 10–16% below exact | −13.17% | **LIT** |
| C1 (mine) | \|shortfall\| < 6%; count does not explain the 13% | −13.17% | **DEAD** |
| C2 (both) | swirling \|P shortfall\| smaller | 8.72% < 13.17% | **LIT** |
| C3 (brief) | H/2 halves the shortfall (ratio 0.4–0.6) | ratio **−0.21** (sign flips, +2.7%) | **DEAD** |
| C3 (mine) | ratio outside 0.4–0.6 | −0.21 | **LIT** |
| C4 (mine) | Γ same signs, smaller size | all four rows | **LIT** |
| KB out / in | above / below exact | +69.1% / −34.4% | **LIT / LIT** (the count sees the edge) |

**Reading:**
1. **The grid's 13% is in the field before any solve.** The staircase plain ball carries 13.17% too little impulse; the solved plain ball read 13.5% slow at wall 4 (0.865). For Hill's vortex P = 2πa³U, so a same-shape ball short of impulse is short of speed by the same fraction. The two numbers agree to 0.3 points. **LIT** for the count, **AMBER** for "count = cause" until a solve on a different alignment confirms (see 4).
2. **F5's +5.2% is explained.** Grid speed ratio swirling/plain was 0.7205 vs built 0.685 (+5.2%). The impulse counts predict (1 − 0.0872)/(1 − 0.1317) = **1.0513 (+5.1%)**. The swirling ball's smaller rim jump (flag 1) is why.
3. **Rethink of my DEAD C1:** I treated the rim miscount as random lattice-point noise. It isn't, here. The ball's centre sits exactly on row 8 and a/H = 4.8, so on the equatorial rows (which carry most of the s³ weight) the rim at 4.8 cells falls back to a cell edge at 4.5: every heavy row loses 0.3H. **The error is alignment-locked**, not random. D1 proves it: shift the centre half a cell and the shortfall drops from −13.2% to −0.8%. At H/2, a/h = 9.6 and the heavy rows gain instead (+2.7%). That's why the brief's "halves" died: the error doesn't shrink smoothly; it swings with the rim's fractional cell.
4. **Prediction this sets up (not run):** the same plain-Hill solve with the centre at z0 = 1.0625 should read V ≈ 0.845 × (0.9919/0.8683) ≈ **0.965 at wall 2**, up from 0.845. That is the decisive test of "count = cause".
5. Γ and swept volume share the Σs weight for plain Hill, so dΓ = dV exactly (−7.77% both): an identity, not a finding.

## v3 call (2026-12-08): the decisive solve. Plain Hill moved half a cell (z0 = 1.0625), wall 2.
**Question:** v2's count says the plain ball's 13% shortfall comes from where its edge falls between cells. If so, the same ball centred between rows 8 and 9 should travel nearly at full speed on the same grid.

**Run:**
- field built by the solver's own I-13 init, `INIT_RING(0, a = 0.6, z0 = 1.0625)` (no Python field this time);
- ψ from the solver's Poisson routine at M = 15 (wall s = 2), H = 0.125, NZ = 32;
- frame fit exactly as v1: V = 2Σψs²/Σs⁴ on 60 bilinear points of the sphere about the new centre; the free-constant fit too.

**Flags (written before running):**
1. **The fit's sphere must move with the ball.** The 60 points sit on r = a about z0 = 1.0625, so they now fall between cell rows differently. The bilinear interpolation error changes with them. A small part of any speed change could come from the ruler, not the ball.
2. **The count predicts the impulse, not the shape.** The shifted staircase has 32 cells, not 30, and a different outline. If the shape changes, speed needn't follow impulse 1:1 (v2 flag 3).
3. **One prior to state:** the half-cell shift also moves the ball relative to the solver's z-Fourier modes. Those are periodic and exact in z, so I expect no effect from that. Stated so a surprise can be traced.

**Calls:**

| # | call |
|---|---|
| S1 (brief) | V = **0.94–0.99** (count predicts 0.845 × 0.9919/0.8683 = **0.965**) |
| S2 (brief) | outline residual **< 3%** of ψ's range |
| S3 (brief) | speed gain V/0.845 matches impulse gain 1.1424 within 2 points: V/0.845 in **1.122–1.162** |
| S4 (mine) | free-constant fit V′ within 0.03 of V, as in v1 (0.845 → 0.822) |
| KB1 (brief) | count at z0 = 1.125 (a full cell from the original) repeats **−13.17% to the digit** |
| KB2 (brief) | if V comes back near 0.845 (≤ 0.88), the count doesn't set the speed and the weakness is in the solve |

**Cost:** I-13 init ~0.03M, ψ solve **1.03M** (the expensive unit, priced in v1), fit ~0.12M, KB1 count ~0.025M. **≈ 1.2M.**

## v3 result (2026-12-08)
**Runs:** I-13 init of the shifted field (180,547 steps; 32 cells inside, η = 20.833 = 7.5/a², swirl 0), ψ solve (1,026,655), fit `frame5.i13` (346,520), KB1 count `count_fullcell.i13` (23,628), rethink `rows.i13` (3,087). **Total 1.58M** (priced 1.2M; the init cost 0.18M, not 0.03M, and the fit carried a regression field and a wrong-centre check).

| quantity | value |
|---|---|
| regression: v1 field (z0 = 1.0) re-fit | **0.8452** (v1: 0.845) |
| **V, shifted ball (z0 = 1.0625), wall 2** | **0.9529** |
| outline residual / ψ range | 4.99% |
| free-constant V′, k / range | 0.9074, 3.50% |
| speed gain V/0.8452 | **1.1275** |
| impulse gain from the v2 counts | 1.1424 (predicted V 0.9655) |
| gap | **−1.49 points** |
| shifted field read on a sphere at the old centre | 0.9435 |
| KB1: count at z0 = 1.125 | −13.1685422% (v2: −13.1685422%; differs at the 10th digit, float rounding of z − z0) |

| # | call | result | stamp |
|---|---|---|---|
| S1 | V in 0.94–0.99 | 0.953 | **LIT** |
| S2 | residual < 3% | 4.99% | **DEAD** |
| S3 | speed gain within 2 points of impulse gain | −1.49 points | **LIT** |
| S4 (mine) | free-constant V′ within 0.03 of V | 0.046 apart | **DEAD** |
| KB1 | full-cell count repeats −13.17% "to the digit" | equal to 9 significant digits; bit-equality test failed on rounding | **LIT** (9 digits) |
| KB2 | V ≤ 0.88 would put the weakness in the solve | 0.953: silent, as it should be | **LIT** (didn't fire) |

**"Count = cause": AMBER → LIT.** Moving the ball half a cell raised its impulse by 14.2% and its speed by 12.7%. The solve adds no weakness of its own beyond 1.5 points.

**Rethink (S2/S4 DEAD) and a correction to v2 reading 3.** `rows.i13` counts cells per row:
- aligned (z0 = 1.0): rows 2, 3, 4, 4, 4, 4, 4, 3, 2: **9 rows, 30 cells**, span z0 ± 0.5625;
- shifted (z0 = 1.0625): rows 1, 3, 4, 4, 4, 4, 4, 4, 3, 1: **10 rows, 32 cells**, span z0 ± 0.625.
- **Every row's rim stops at 4 cells (edge 0.5625 < a = 0.6) in both alignments.** So the thin rim, which v2 credited for the shortfall, is the same in both. What the shift changes is **length**: the aligned staircase is 6% short of the sphere along the axis; the shifted one is 4% long. Both are 6% thin.
- So the shifted ball isn't the right ball either. It's a long, thin ball whose extra length restores the impulse. Its outline matches a sphere worse, which is why S2 and S4 died: the fit's sphere no longer traces a streamline as cleanly.
- **Corrected reading:** the 13% shortfall is the staircase being both thin (radius rounds down to 4.5H) and short (length rounds down to 9 rows). The half-cell shift fixes the length, not the thinness. v2's "the equatorial rows lose 0.3H" is true in both alignments and is not what the shift changes. **v2 reading 3: DEAD as written, replaced by this.**

## v4 call (2026-12-08): a grid ball that carries the true impulse on purpose
**Brief:** (a) scale the plain field by 1/0.8683 (arithmetic only); (b) keep the strength and choose the rim radius whose staircase carries 2πa³; solve and fit (b).

**Flag 1, first principles, before running: (b) has no solution on this grid.** Impulse on the grid is P = πηH⁵·Σk³ over cell centres (s = kH) inside the rim, so it changes only when a cell centre crosses the rim. Distances² of cell centres from the ball's centre, in units of H², are (i+1)² + j². Between R = 0.6 (23.04 H²) and 0.66 (27.88 H²) the only values are 25 and 26:
- at 25 (R just above 0.625) five cells enter together: (5,0), (4,±3), (3,±4), adding Σk³ = 125 + 128 + 54 = 307;
- the aligned ball has Σk³ = 590 (P = 1.1784); the target 2πa³ needs ≈ 679.5.
- So the staircase jumps from **−13.2% straight to about +32%**, with nothing in between. The brief's "radius lands at 0.62–0.66" is DEAD before running. The scan runs anyway, as the known-bad: it must show exactly these steps.

**Flag 2:** "speed follows impulse" was measured at a nearly fixed size (v3). A bigger rim makes a bigger ball, and a Hill ball of radius R with the same η moves at U = ηR²/7.5. So even a matching radius would test size and impulse together, not impulse alone.

**Replacement (CONTINUANCE): (c) a fraction-weighted rim.** Keep R = a = 0.6, z0 = 1.0, and give each cell η = (C/a²)·f, where f is the fraction of the cell (8 × 8 sub-points) inside the sphere. That is the cut-cell (volume-fraction) initialisation: the outline stays the true sphere, and the impulse comes out near exact without moving the rim. Built in I-13, solved with the solver's own Poisson routine (M = 15, wall 2), fit on the sphere r = a about z0 = 1.0, as in v1/v3.

**(a), arithmetic only:** the problem is linear in C, so the staircase scaled by 1/0.8683 reads 0.8452/0.8683 = **0.9734** at wall 2. Not a measurement.

**Calls:**

| # | call |
|---|---|
| R1 | radius scan R = 0.6 … 0.66 in H/16: P takes **exactly two values**, −13.17% and ≈ +32%, the jump between 0.625 and 0.6328 |
| C1 | fraction-weighted ball: P within **±2%** of 2πa³; Γ within ±2% of 3 |
| C2 | its frame speed at wall 2: **0.95–0.99** (≈ 0.98 × speed-follows-impulse) |
| C3 | outline residual **< 3%** (the outline is the true sphere again; v1 aligned was 2.4%) |
| C4 | speed within 2 points of (P_c/P_exact) × 0.976 (0.976 = wall-2 factor, v1: 0.845/0.8683) |
| KB | the same build with 1 × 1 sub-points (centre only) must reproduce the staircase: P −13.17% at 4 digits (`dg`) |

**Cost:** scan 8 × ~24k ≈ 0.2M; I-13 fraction build + counts ~0.3M (priced on a probe of the costly unit: the rim cells); solve 1.03M; fit ~0.2M. **≈ 1.7M.**

## v4 result (2026-12-08)
**Runs (I-13):** `scan.i13` (200,873), probe of the costly unit (131k-step fraction count), `frac_run.i13` (174,604), I-13 field build M = 15 (164,351; 39 cells nonzero, 15 partial), ψ solve (1,026,701), `frame6.i13` (143,506). **Total 1.84M** (priced 1.7M).

**R1, the radius scan (staircase, η fixed):**

| R | 0.6 – 0.6234 | 0.6313 | 0.6391 – 0.6547 |
|---|---|---|---|
| cells | 30 | 35 | 39 |
| P vs exact | −13.17% | **+32.01%** | +69.10% |

**R1 DEAD as written** ("exactly two values"): there are three, because both 25H² and 26H² fall inside 0.66². The written flag missed the 26. The point stands and is now measured: **no rim radius gives this staircase the true impulse.** The brief's (b) and its radius call (0.62–0.66) are DEAD.

**(c) the fraction-weighted rim:**

| quantity | value |
|---|---|
| P vs exact (8 × 8 sub-points) | **+1.98%** |
| Γ vs exact | −0.69% |
| partial rim cells | 15 |
| KB: same build, centre-only sampling | P −13.1685% (staircase −13.1685%), 0 partial cells |
| **frame speed, wall 2** | **0.9695** |
| outline residual / ψ range | **1.19%** (v1 aligned staircase: 2.4%; v3 shifted: 4.99%) |
| free-constant V′, k / range | 0.9510, 1.35% |
| V / 0.976 (the wall-2 factor) | 0.9933 |
| (a), arithmetic: 0.8452 / 0.8683 | 0.9734 (not a measurement) |

| # | call | result | stamp |
|---|---|---|---|
| R1 | P takes two values | three values | **DEAD** (point stands) |
| C1 | P and Γ within ±2% | +1.98%, −0.69% | **LIT** (P by 0.02) |
| C2 | V in 0.95–0.99 | 0.9695 | **LIT** |
| C3 | residual < 3% | 1.19% | **LIT** |
| C4 | V within 2 points of (1 + dP) × 0.9734 = 0.9926 | −2.32 points | **DEAD** |
| KB | centre-only reproduces −13.17% at 4 digits | −13.17% | **LIT** |

**Reading:**
1. **The grid's 13% is gone when the rim is weighted by cell fraction.** The ball reads 0.9695 at wall 2. That is 99.3% of the plain ball's speed after the wall-2 factor, with the best outline residual in the thread. A grid ball with a known speed now exists: **fraction-weighted plain Hill, 0.9695 at wall 2, H = 0.125.** It's a reference for the swirling ball.
2. **C4 rethink (AMBER):** the +1.98% impulse is counted with each partial cell's *centre* s³. A rim cell's inside part sits nearer the axis than its centre (the rim curves inward), so the centre weighting overstates it. With the impulse near exact, C4's prediction drops to ~0.973 and the gap to ~−0.4 points. Not computed this issue; a sub-point-weighted impulse count (each sub-point at its own s) would settle it for ~0.13M.
3. **Speed follows impulse holds across three builds** (staircase 0.845, shifted 0.953, fraction 0.9695), but the fraction build shows the count's own weighting matters at the 2% level.

## v5 call (2026-12-08): the swirling ball with a part-filled rim, narrow pipe; plus the tape check
**Run A (brief):** K = 3 ball, a = 0.6, z0 = 1.0, M = 7 (wall s = 1), H = 0.125. Interior cells keep η at the centre; rim cells (partly inside) get η averaged over 8 × 8 sub-points, with 0 outside. Swirl half kept as built. Impulse counted with each sub-point at its own s (rim cells) and at the centre (interior). Solve ψ with the solver's own Poisson routine; frame fit as v1.

**Flags (written before running):**
1. **The swirl half can't change the fit.** The Poisson source is −s²η, built from the η half only, so a t = 0 frame fit never sees the swirl. "Keep the swirl as built" is harmless here, but it also means this run can't test anything about the swirl's rim.
2. **The prediction 0.512/0.9128 = 0.561 assumes speed rises 1:1 with impulse.** The plain ball didn't do that: from staircase to fraction rim its impulse rose ×1.1745 (centre-weighted) and its speed ×1.1471, 2.3% less. Applied here, the swirling ball's impulse ratio (≈ 1/0.9128 = 1.0955) gives V ≈ 0.512 × 1.07 ≈ **0.548**. My call sits lower than the brief's centre.
3. **This predicts a new ball's speed, not the measured one.** The measured 0.49–0.52 belongs to the staircase ball as it moved. This run gives the grid factor for the ball as it *should* have been built; it doesn't re-measure the old run.
4. **The M = 7 solve is unpriced.** The run is its own probe; flagged so an overrun isn't a surprise.

| # | call |
|---|---|
| W1 (brief) | swirling impulse (sub-point s) within **±1%** of exact 0.929132 |
| W2 (brief) | V at wall 1 in **0.54–0.58**. Mine: **0.54–0.56** |
| W3 (brief) | outline residual < 2.5% |
| W4 (mine) | plain ball recounted with sub-point s: its +1.98% falls **below +1%** (settles v4 C4's AMBER) |
| KB (brief) | centre-only sampling rebuilds −8.72% at 4 digits (`dg`) |
| REG | v0's stored ψ at wall 1 re-fits to 0.512 |

**Run B (upgrade: the sawtooth check).** The lone ball's tape (`keep_spinning/q_pair_L.json`, 21 snapshots, M = 7) is counted in I-13: impulse P = πH²Σηs³ and the axial centroid of s³η, per snapshot.
- **Call (mine):** P falls smoothly. After removing a quadratic trend, no wiggle bigger than **0.3%**, and none that follows the centroid's position between rows. Reason: the moving ball's vorticity is carried and smoothed by the flow, not rebuilt as a staircase each step.
- **Known-bad:** the same count on the step-0 snapshot must equal v2's staircase count for K = 3 (−8.72%) to 4 digits.

**Cost:** probe one rim cell first; build + counts ~0.5M; M = 7 solve ~0.5M (unpriced); fit ~0.15M; tape ~0.1M; binding v4 ~0.8M. **≈ 2.1M.**

## v5 result (2026-12-08)
**Runs (I-13):**

| run | VM steps |
|---|---|
| probe of one rim cell, before caching constants | 51,815 |
| probe after caching | 25,812 |
| counts `frac3_run.i13` | 1,189,772 |
| field build (`frac3.i13` via driver) | 819,935 |
| ψ solve, M = 7 | 512,073 |
| fit `frame7.i13` | 224,383 |
| tape `tape.i13` | 571,835 |
| **total** | **3.40M** (priced ~1.3M without binding) |

**Pricing miss:** each rim cell costs 26k steps after caching. With 19 rim cells, interior cells evaluating a sine series, and two passes (count and build), the build-and-count side ran 2.0M against 0.5M priced.

**Run A, the swirling ball with a part-filled rim:**

| quantity | value |
|---|---|
| impulse vs exact (sub-point s on rim) | **−0.79%** (staircase −8.72%) |
| circulation vs exact | −1.21% |
| rim cells | 19 (15 changed η) |
| KB: centre-only | −8.7175% (v2: −8.7175%) |
| plain ball recounted with sub-point s | −2.21% (centre-weighted: +1.98%) |
| swirl half vs the tape's step 0 | equal to 3 × 10⁻¹⁵ |
| regression: v0 staircase ψ re-fit | 0.5124 |
| **V, part-filled, wall 1** | **0.5650** |
| outline residual | **1.79%** (staircase 2.51%) |
| free-constant V′ | 0.5469 |
| speed gain / impulse gain (sub-point) | 1.1026 / 1.0869 → speed ÷ impulse = 1.0145 |

| # | call | result | stamp |
|---|---|---|---|
| W1 | impulse within ±1% | −0.79% | **LIT** |
| W2 (brief) | V in 0.54–0.58 | 0.565 | **LIT** |
| W2 (mine) | V in 0.54–0.56 | 0.565 | **DEAD** (by 0.005) |
| W3 | residual < 2.5% | 1.79% | **LIT** |
| W4 (mine) | plain ball's +1.98% falls below +1% with sub-point s | −2.21% (below, but overshot) | **LIT as written**; its intent DEAD |
| KB | centre-only rebuilds −8.72% at 4 digits | −8.7175% | **LIT** |
| REG | v0 re-fits 0.512 | 0.5124 | **LIT** |

**Rethink, flag 2 and W4.** My lower call was built on the plain ball's *centre-weighted* impulse gain (1.1745 against a speed gain of 1.1471). Counted with each rim sub-point at its own s, the plain ball's impulse gain is (1 − 0.0221)/(1 − 0.1317) = 1.1262, against the same speed gain of 1.1471.
- Speed gains *more* than impulse in both balls: ×1.019 (plain) and ×1.0145 (swirling). The sign agrees across the two balls.
- My call took the wrong impulse count as its basis. v4 C4's AMBER is settled: **the centre weighting was the problem**, but the "gap ≈ −0.4 points" guess was wrong. With sub-point weighting the gap is **+1.8 points**.
- The −2.2% left in the sub-point count is very probably the *interior* cells. Their ∫s³ is taken at the centre, which undercounts by H²/(4s²) per cell, about −2.5% summed over the rows from first principles. Not computed: AMBER.

**The speed budget, rebuilt (LIT on its arithmetic, run in `tape.i13`):**
- built 0.6846 × wall 1 vs 2 (0.84) × wall 2 vs open (0.98) = **0.5636**;
- part-filled fit **0.5650** (0.25% apart): with the rim fixed, what remains is confinement alone;
- **grid factor for the swirling ball = 0.5124/0.5650 = 0.907**, not v1's 0.87 (that was the plain ball's);
- 0.5636 × 0.907 = **0.511**, against the staircase fit 0.512 and the measured heart 0.515. The budget now closes to about 1%, where v1's closed to about 5%.

**Run B, the tape check (lone ball, 21 snapshots, centroid moving z = 1.000 → 1.353, 2.83 rows):**

| quantity | value |
|---|---|
| P, step 0 → 20 | 0.84813 → 0.84458 (−0.42%) |
| max residual after quadratic trend | **0.0094%** |
| correlation of residual with cos(2π · row phase) | 0.35 (on a residual 30× below the threshold) |
| KB: step-0 count vs v2 staircase | −8.7175% (v2 −8.7175%) |

| # | call | result | stamp |
|---|---|---|---|
| B1 (mine) | no wiggle > 0.3%, none following the row phase | 0.0094% | **LIT** |
| KB | step 0 = v2 at 4 digits | equal | **LIT** |

**Reading B:** the moving ball's impulse doesn't step as it crosses rows; it decays smoothly by viscosity. Its staircase is carried, not rebuilt. **The v0+27 sawtooth is not this alignment effect.** That answers the AMBER question with NO. The ball also keeps its built (staircase) impulse as it moves: it never "regains" the 8.7%, which is why the grid factor shows up in its measured speed.

## v6 call (2026-12-08): settle the last AMBER (interior counting), bind the budget, close
**Question:** the plain part-filled ball's impulse, counted with rim sub-points at their own s, sits at −2.21%. Is the remainder the interior cells, counted at their centres?

**First principles (written before running).** For a cell of width H centred at s, the mean of s³ over the cell is s³ + 3s·Var, with Var = H²/12 for the continuum. The odd moments vanish, and z doesn't enter because η is constant inside the plain ball. On NS × NS sub-points, Var = (H²/12)(1 − 1/NS²). So the centre count misses exactly πηH²·Σ 3s·Var over interior cells, and an 8 × 8 count recovers all but 1/64 of that. **For interior cells of the plain ball this is exact algebra, not an approximation.** That makes the check sharp.

**Run (I-13):** recount the plain part-filled ball with 8 × 8 sub-points in every cell (interior included). Compute the analytic interior term πηH²·Σ_interior 3s·(H²/12)(63/64) separately.

| # | call |
|---|---|
| A1 | full sub-point impulse within **±0.3%** of exact 2πa³ |
| A2 | (full − rim-only) equals the analytic interior term to **3 digits** (`dg`) |
| A3 (mine) | the analytic term is about **+2.0%** of 2πa³ (estimate: Σk over interior ≈ 54 cells' worth, × ¼ × 63/64, over Σk³ ≈ 680) |
| KB | full count at 1 × 1 rebuilds the staircase's −13.17% (4 digits) |

**Not done here, flagged:** the swirling ball's interior term isn't exact algebra, because its η varies inside each cell. A full 8 × 8 count of it costs ~0.8M (sine series per sub-point). Left out; the plain-ball check settles whether the counting method is right.

**Upgrade: the speed budget as bound rows, one per factor.** Factors and their source keys:
- built 0.6846;
- wall 1 vs wall 2: `frame.out` V_K3_WALL1 / V_K3_WALL2;
- wall 2 vs open: `frame4.out` V_K0_WALL2 / V_K0_WALL4;
- product without grid: `tape.out` BUDGET_NO_GRID;
- part-filled measured: BS17;
- grid factor: BS18.

Bound as rows so "closed" can be re-checked.

**Cost:** probe one interior cell first. Full count ~0.25M; analytic term ~0.01M; seals + guard ~1.0M. **≈ 1.3M.**

## v6 result (2026-12-08)
**Runs (I-13):**

| run | VM steps |
|---|---|
| probe of one interior cell (before the fast path) | 29,163 |
| probe (after) | 8,890 |
| `full_run.i13` | 606,891 |
| rethink `full_conv.i13` | 764,346 |
| **total** | **1.41M** (priced 0.26M for the counts) |

**Pricing miss:** the first probe found the plain ball spending a square root per sub-point for an η that is constant. The fix cut a cell from 27k to 7k steps, but the full count still sampled all 39 cells, and the convergence rethink added 0.76M.

| quantity | value |
|---|---|
| full 8 × 8 impulse vs exact | **−0.398%** |
| rim-only 8 × 8 (v5) | −2.208% |
| full − rim-only | +1.81091% |
| **analytic interior term** πηH²Σ3s·(H²/12)(63/64) | **+1.81091%** (gap 1.4 × 10⁻¹⁶) |
| wholly-inside cells | 24 |
| KB: full count at 1 × 1 | −13.1685% |
| convergence: impulse at NS = 4 / 8 / 12 | +0.179% / −0.398% / +0.065% |
| circulation at NS = 4 / 8 / 12 | −1.24% / −1.67% / −1.53% |
| uncovered axis strip (s < H/2) share of Γ / of P | 1.63% / 0.022% |

| # | call | result | stamp |
|---|---|---|---|
| A1 | full 8 × 8 impulse within ±0.3% | −0.398% | **DEAD** (by 0.1) |
| A2 | full − rim-only = analytic interior term to 3 digits | equal to 1.4 × 10⁻¹⁶ | **LIT** |
| A3 (mine) | analytic term "about +2.0%" | +1.81% | **AMBER** (no band was written; 10% off the estimate) |
| KB | 1 × 1 rebuilds −13.17% | exact | **LIT** |

**Rethink (A1 DEAD):**
1. The interior was the whole story of v5's −2.2% → −0.4%: A2 is exact.
2. The remaining −0.4% is the **8 × 8 sampling of the curved rim**. Refining the sub-grid swings it +0.18%, −0.40%, +0.07%: the same lattice effect as the cells, one level down. Its sign isn't fixed, it shrinks overall, and NS = 8 happens to be the worst of the three.
3. **Circulation's −1.5% is a different, fixed cause:** the strip next to the axis (s < H/2) belongs to no cell. It holds 1.63% of Γ and only 0.022% of P. Γ + strip = +0.39%, −0.04%, +0.10%.
4. **Trust level for this thread's counts:** impulse ±0.4% at 8 × 8 rim sampling (±0.1% at 12 × 12). Circulation needs the axis strip added (−1.6%) before comparing with exact.
5. AMBER from v5 (interior centre counting) is now **LIT**.

**Thread closing.**
- **Cause:** the staircase rim. Cells are all-or-nothing, so the plain ball is 6% thin and 6% short, and carries 13.17% too little impulse.
- **Cure:** cut-cell rims.
- **Closed budget for the swirling ball in the narrow pipe:** built 0.6846 × 0.84 (wall 1 vs 2) × 0.98 (wall 2 vs open) = 0.5636 against 0.5650 measured on the part-filled ball. × 0.907 (grid) = 0.511 against 0.512 (shape fit) and 0.515 (moving ball, heart ruler).
- **What it can't see:**
  - every speed here is a t = 0 frame fit plus one moving-ball measurement on the staircase build; the part-filled ball was never run forward;
  - the wall factors come from fits, not runs;
  - the swirl half was never tested;
  - the swirling ball's interior count was not done exactly.

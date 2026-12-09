# ball_line: the closing page for the ball-and-wake line (ball_speed → sawtooth → wake, with the circulation record)

## v0 call (2026-12-09)
**Brief:** one closing page that walks the chain with links to its bound rows, plus a line on what it can't see. A small I-13 program re-reads ~10 headline values from their files and must reproduce every bound value at its stated digits. Known-bad: one evidence file with one digit changed must be refused.

**Flag: re-reading the rows alone duplicates the guard.** The guard already re-checks every bound row on every commit. What no row checks yet are the **links between rows**, the arithmetic that turns separate measurements into one story. So the program does both:
- (a) re-reads each source value and compares it with its bound row at the row's digits (the brief's known-good);
- (b) computes each link in I-13 from the full-precision source values and compares it with the claim the chain makes.

The links (b), each with its rows:

| link | computed | claim |
|---|---|---|
| L1 wall 1 → 2 factor | BS20 / BS21 | ≈ 0.84 |
| L2 wall 2 → open factor | BS22 / BS23 | ≈ 0.98 |
| L3 budget with no grid factor | U_FREE_SPACE × L1 × L2 | = BS24 to 4 digits; within 0.5% of BS17 (part-filled, measured) |
| L4 budget with the grid factor | L3 × BS18 | within 0.5% of BS20 (staircase, measured) |
| L5 shift speed gain vs impulse gain | (BS5/BS22) − (1 + BS3)/(1 + BS1) | within 2 points (v3 said −1.49) |
| L6 swirling/plain impulse prediction (F5) | (1 + BS2)/(1 + BS1) − 1 | 0.051 |
| L7 breathing meter's margin | SW2 / SW1 | ≥ 10 |
| L8 circulation: wake vs circulation thread, same tape | 1 + SW6 − GAMMA_20_VS_0 | 0 to 10⁻⁹ |
| L9 tail books | SHIFT_T + FLUX_T − TAIL_GROWTH | 0 to 10⁻⁹ |
| L10 ball-frame shares | VIS_T, SHIFT_T + CARRIED_T, SWL_T over TAIL_GROWTH | sum to 1 to 10⁻⁹ |

**Calls:** every (a) value reproduces its bound row; every (b) link meets its claim. My own risk call: **L5** is the likeliest miss, because its two halves come from different rulers (a frame fit and a staircase count).

**Known-bad:** the same program pointed at a copy of `ball_speed/frame.out` with one digit of V_K3_WALL1 changed must refuse (a) for BS20 and break L1 and L4, and nothing else.

**What the line can't see (the honest line, written now):**
- one tape;
- one grid (H = 0.125);
- the flow field ψ stored at t = 0 only;
- the part-filled ball never run forward;
- the swirl never tested in its own right;
- every speed after step 0 measured on the staircase build.

**Cost:** reading values and a few divisions in I-13, ~0.05M; known-bad rerun ~0.05M; binding the links on `BOUND_t_ball_line.md` with guard v3 ~0.3M. **≈ 0.4M.**

## v0 result (2026-12-09)
`chain.py` → `chain.i13` / `chain.out` (851 steps); known-bad `chain_kb.i13` / `chain_kb.out` (851 steps) with `kb_frame_tampered.out` (V_K3_WALL1 0.512**4**… → 0.513**4**…, the only changed line).

| # | check | result | stamp |
|---|---|---|---|
| (a) | 16 source values reproduce their bound rows at stated digits | 16 of 16 | **LIT** |
| KB | tampered frame.out: (a) refuses exactly BS20 | only BS20 refused; L1 0.8415 → 0.8432 | **LIT** |
| KB | the tamper also breaks L4 | L4 unchanged | **DEAD**, see L4 |
| L1 / L2 | wall factors | 0.84151 / 0.97735 | (values) |
| **L3** | U × L1 × L2 = BS24 to 4 digits | **0.56306 vs bound 0.5636** | **DEAD**: BS24 was computed from rounded factors |
| L3 | within 0.5% of the part-filled measurement 0.565 | −0.35% | **LIT** |
| **L4** | budget × grid factor within 0.5% of the staircase 0.512 | −0.35%, identical to L3 | **DEAD as a check**: circular |
| L5 | shift speed gain vs impulse gain within 2 points (my risk call) | −1.49 | **LIT** (my risk call was wrong about where the miss would be) |
| L6 | F5 prediction 0.051 | 0.05126 | **LIT** |
| L7 | breathing meter margin ≥ 10 | 195.3 | **LIT** |
| L8 | wake's Γ drop = circulation thread's, same tape | 0 exactly | **LIT** |
| L9 | tail books close | 9 × 10⁻¹⁶ | **LIT** |
| L10 | ball-frame shares sum to 1 | 2 × 10⁻¹⁶ (0.588 + 0.264 + 0.148) | **LIT** |

**Two corrections to the record (appended, not edited):**
1. **BS24 (0.5636) is the product with rounded wall factors (0.84, 0.98).** The full-precision budget is **0.56306**, −0.35% from the part-filled measurement (ball_speed v5 said −0.25%). The budget still closes. New row BL1 binds the full-precision value; BS24 stays in the archive as written, superseded by BL1.
2. **The "budget with the grid factor lands on 0.511 vs 0.512" claim (v5, v6, ad 322/324) was circular.** The grid factor BS18 is defined as BS20/BS17, so that comparison can only reproduce L3. **The only independent check of the grid-corrected budget is the moving ball's heart speed, 0.515: 0.5107 is −0.84% from it.** The closure claim stands at about 1%, on that comparison alone.

## The chain (closed)

```
GRID  ~~> the staircase rim carries 13.17% too little impulse ............ BS1 (-0.1317)
      ~~> plain ball reads 0.845 / 0.865 at walls 2 / 4 ................. BS22, BS23
      ~~> half a cell's shift: impulse -0.81%, speed 0.953 ................ BS3, BS5
      ~~> speed follows impulse within 1.5 points ......................... L5 (-1.49)
CURE  ~~> part-filled rim: plain 0.9695, swirling 0.565 ................... BS13, BS17
BUDGET~~> 0.6846 x 0.8415 x 0.9774 = 0.5631, vs 0.565 measured (-0.35%) ... BL1, L3
      ~~> x grid factor 0.907 = 0.5107, vs moving ball 0.515 (-0.84%) ..... BS18, L4 is circular
RULER ~~> peak ruler wobbles 6.1x the centroid ruler ...................... SW3
      ~~> the core doesn't breathe; planted breathing found 195x .......... SW1, SW2, L7
LEAN  ~~> skew 0 -> -0.162: a tail behind; mirror flips to 1e-16 .......... SW4, SW5
      ~~> share behind the centroid 0.474 (a tail moves the middle) ...... SW7, SW8
SPIN  ~~> circulation drains 15.78% through the axis (same tape twice) .... SW6, L8
TAIL  ~~> growth 2.087 = border shift 5.460 + fixed-volume -3.373 ......... WB2, WB3, L9
      ~~> ball frame: viscosity 0.588, flow 0.264, swirl 0.148 ........... WB5, L10
```

**What the line can't see:**
- one tape and one grid (H = 0.125);
- ψ stored at t = 0 only;
- the part-filled ball was never run forward;
- the swirl was never tested in its own right;
- every speed after step 0 was measured on the staircase build;
- the grid-corrected budget has one independent check, not two.

**Closed.**

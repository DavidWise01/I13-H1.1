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

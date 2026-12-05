# ring_tilt: can anything in the flow tell b from c? (I-13)

The quads, as in issue 197 (cut plane y = 0, the ring centred in it):
- a = (+x, top)
- b = (−x, top)
- c = (−x, bottom)
- d = (+x, bottom)

The map under test puts a and d in sector 1, b in sector 2, and c in sector 3.

`tilt.py` tilts the exact swirling Hill vortex (K = 3) by θ about y (the axis leans inside the cut) and takes 24 × 24 quad averages at 11 tilts from 0° to 90°. `melted.py` does the same for the melted, lopsided ring from issue 200 (narrow tube, t = 0.8), whose velocities come from the I-13 solver with bilinear interpolation. It also has an option to slide the cut disc sideways by an offset. Finally it re-runs the energy-books control on a two-ring start.

## Two symmetries tie b to c
| finding | measured | stamp |
|---|---|---|
| Any tilt of the steady ring: c = a and b = d with the swirl reversed (the ring is fore–aft symmetric) | difference 0.0 at all 11 tilts | LIT |
| Untilted melted ring: b = mirror(a) and c = mirror(d) (axisymmetry) | difference 0.0 | LIT |
| The melt breaks fore–aft symmetry | a vs c differ by 0.051 | LIT |
| Check: the 90° tilt equals the 0° picture turned a quarter-turn | 3.9e-15 | LIT |
| Known-bad: velocities left unrotated | 0.54 | LIT (noise) |

So with either symmetry intact, whatever separates b from c also separates a from d. A tilt alone can't settle b against c, and neither can a melt (or a second coaxial ring) alone.

Past 45° of tilt the swirl pairing swaps from sides (a–d, b–c) to top/bottom (a–b, c–d). In the steady ring both swaps happen at exactly 45°. In the melted ring they still coincide at 45°, because the mirror of the cut maps θ onto 90° − θ.

## Break every symmetry
Take the melted ring, tilt it 40–50°, and slide the cut disc 0.15 to the +x side. The swirl signs become a +, b −, c +, d +:
- a and d stay together,
- b and c are separated (LIT),
- but c lands with a and d. The flow gives two groups, {a, c, d} and {b}, not three sectors (AMBER: the three-sector map is not a reading of the swirl alone).
- Sliding the disc to the −x side instead gives a −, b −, c −, d +.

## The control on a lopsided start
Two rings (plain, a = 0.45 at z = 0.55; swirling, a = 0.40 at z = 1.45) in the narrow tube at t = 0:
- the energy-books gap is 4.4e-16 with the good scheme;
- the J++ known-bad gives 1.4e-4 and fires at once.

On a lopsided start the control needs no run-in.

Cost: about 208M VM steps for the tilt scans and the melted ring, plus about 12M for the two-ring check.

## v0+1 (2026-12-05): a second quantity, pressure and flux (`second.py`, `scan.py`)
**Pressure.** Solved in I-13 from ∇²p = −tr((∇u)²) on the melted ring (DFT in z, Thomas in s, finite-volume form).
- The Laplacian residual is 2.9e-12 against a source of 12.6 (LIT).
- Known-bad: solving with the stream-function operator E² instead gives a residual of 20.9 (LIT, noise).
- The boundary conditions are approximations: zero flux at the wall face and at the first face off the axis (first-order regularity) (AMBER).

**Poloidal flux out of each quad**, computed two ways:
- the area integral of the in-cut divergence (−u_s/s);
- the boundary integral of u·n.

These agree to about 2–3%, the pixelation of a 40 × 40 midpoint grid (LIT). Known-bad: leaving out the arc changes the answer by a factor of 2–3 (LIT, noise).

**Untilted**, both readings pair top with bottom: a = b and c = d, exactly. Pressure is lower on the top (light) half (−0.195) than on the bottom (dark) half (−0.099).

**The map {a, d}, {b}, {c}** is tested by asking whether a–d is the closest pair among the four quad values.

| reading | where the map holds |
|---|---|
| pressure | tilt 45–55° at every cut offset tried (−0.1, −0.15, −0.2), and tilt 40° at −0.1 and −0.15: 11 of the 15 scanned settings. Not at 35°, not with the cut slid to +x (+0.15), not untilted. |
| flux | never: its closest pair is b–d or c–d |

Example, tilt 45° with the cut slid −0.15: pressure a −0.237, d −0.205, b −0.142, c +0.043. a and d sit together, b is in the middle, and c sits high on its own.

**Stamps**
- LIT: pressure reproduces the three-sector map in a contiguous window of tilt and offset.
- AMBER: that window (the −x side) was found after looking at the first results, and the pressure boundary conditions are first order. The reading is real but it isn't unique: flux gives a different three-way split ({a}, {c}, {b, d}).

Cost: 49.7M VM steps (second.py) plus the scan below.

## v0+2 (2026-12-05): the window, predicted first (`PREDICTION.md` in commit cf25e23, before any scan; `window.py`)
The scan covers tilt 30–60° in steps of 5° and cut slide −0.25 to +0.05 in steps of 0.025: 91 cells. Each was run twice: scan A with the issue-204 pressure, and scan B with second-order edges (central differences, ghost values from one-sided second-order formulas, axis regularity, and the wall condition p′(1) = 0, which is exact here).

The scan B solve has residual 1.1e-6 against a source of 12.5. Precision is lost to the mode-0 pin, but that is still about 1e-7 relative.

Map per tilt (`#` = a–d is the closest pair; columns are slides −0.250 → +0.050):
```
tilt   scan A          scan B          predicted
30     .......###...   .......####..   .............
35     .............   .............   .............
40     ....###......   ....###......   ....#####....
45     ..#####......   ..#####......   ..#######....
50     #######......   #######......   ..#######....
55     ########.....   ########.....   ..#######....
60     ########.....   ########.....   ..#######....
```
- Score: 74 of 91 (81%). On the 76 cells not measured in issue 204: 59 of 76 (78%).
- Misses:
  - Right edge (9 cells): the window ends at slide −0.10, not −0.05. I put it too far right.
  - Left edge (6 cells): at tilt ≥ 50° the window runs past −0.20, all the way to −0.25, the end of the grid.
  - Island (3 cells): at 30°, from −0.075 to −0.025, with margins of 0.004–0.012. 35° is empty because there b–d is the closest pair, so the island is cut off.
- Scan B vs scan A: one cell differs out of 91 (30°, slide 0.0, a near-tie: 0.0405 vs 0.0410). The window doesn't move, as predicted (at most one grid step). The 45°/−0.15 call is unchanged, as predicted.

Stamps:
- LIT: the prediction scored 78% on new cells.
- LIT: second-order edges leave the window in place.
- LIT: the map is a property of the pressure on a wedge of tilt ≥ 40° with slide ≤ −0.10, which widens with tilt.
- AMBER: the 30° island (small margins, cut off from the main window).
- AMBER: the left edge beyond −0.25 is unscanned.

Cost: 619M VM steps for both scans.

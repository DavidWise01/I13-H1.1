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


## v0+3 (2026-12-05): the second pre-registered test (`PREDICTION2.md` in commit 892712e, before the scan; `scan2.py`)
This uses the scan-B pressure on a fresh grid that doesn't touch the first scan.
- Wedge grid: tilt 37.5–77.5° (9 values) × slide −0.3875 to +0.0125 (17 values) = 153 cells.
- Island grid: tilt 26–34° by 1° × slide −0.12 to +0.02 by 0.01 = 135 cells.

Near the wall the sampler now reads the pressure's ghost wall value instead of 0. The fresh grid reaches s ≈ 0.99, while the first scan never went past 0.85.

Wedge (measured, then rule W; columns run from slide −0.3875 to +0.0125):
```
37.5  ...........##....   .................
42.5  .........####....   .........###.....
47.5  ......#######....   .......#####.....
52.5  ....#########....   .....########....
57.5  ...##########....   ...##########....
62.5  ...###########...   .############....
67.5  ...###########...   #############....
72.5  ...############..   #############....
77.5  ...#############.   #############....
```
**Rule W: 129 / 153 = 84.3%.** The pass mark, stated in advance, was ≥ 90% for a law and < 80% for DEAD. This falls between: AMBER.

The misses:
- Left edge (12): it stops moving out at about −0.31 from 57.5° up, instead of continuing at −0.01 per degree. All 12 misses lie at slide ≤ −0.3375. That is exactly where the cut first reaches the last half-cell before the wall (|slide| + 0.6 > 15/16). This is a strong hint the plateau is the tube wall, not the ring (AMBER).
- Right edge (8): it creeps right above 60°, to −0.0375 at 72.5° and −0.0125 at 77.5°.
- Near-ties (4): at 37.5–47.5° (margins 0.001–0.017), plus one at 52.5°.

Island (measured, then rule I; columns run from slide −0.12 to +0.02):
```
26    .....##########   ...............
27    .....##########   ...............
28    .....##########   ....#######....
29    .....##########   ....#######....
30    .....########..   ....#######....
31    ....######.....   ....#######....
32    ....####.......   ....#######....
33    ....###........   ...............
34    ....#..........   ...............
```
**Rule I: 94 / 135 = 69.6%. DEAD as an island.** It isn't an island at all. It's the narrow tip of a second lobe that widens as the tilt falls below 30° and runs off the right side of this grid. It pinches shut toward 35°, which is why the first scan saw nothing at 35°.

Stamps:
- LIT: the wedge's shape survived a fresh test (tilt ≥ about 40°, slide ≤ about −0.10, widening with tilt).
- AMBER: the wedge as a law (84%, short of the stated 90%).
- AMBER: the left-edge plateau may be the wall.
- DEAD: rule I.
- New: a second lobe at low tilt.

Cost: 970M VM steps.

## v0+4 (2026-12-05): wall or ring? (`PREDICTION3.md` in commit b715d00, before the scan; `wallscan.py`)
These are the same 25 left-edge cells (tilt 57.5–77.5°, slide −0.3875 to −0.2875), read on issue 200's wide-tube swirling ring (32 × 64, wall at s = 2). The pressure is in scan-B form; its residual is 2.4e-8 against a source of 13.4.

Validity controls: the map holds at 45°/−0.15 (margin 0.071) and at 57.5°/−0.2375 (margin 0.078), so the wedge exists on the wide ring and the test is valid.

```
tilt   narrow  wide     (slides −0.3875 −0.3625 −0.3375 −0.3125 −0.2875)
57.5   ...##   ..###
62.5   ...##   ..###
67.5   ...##   ..###
72.5   ...##   ..###
77.5   ...##   ..###
```
- Count error in the call: PREDICTION3 said 12 narrow-miss cells, but 11 of the 25 are. Rule W's left edge passes inside this block only from 62.5° up.
- 4 of the 11 flip to holds on the wide ring. By the rule fixed in advance (WALL ≥ 10, RING ≤ 2), the verdict is **MIXED**. My call of WALL is **DEAD**.
- What happened: the edge moved out by exactly one grid step (0.025) at every tilt. It is still a vertical line, the same at every tilt. Beyond it, the closest pair is b–c, and the margins on the edge cells are 0.000–0.002.
- Reading: the plateau belongs to the ring. At a slide of about −0.34 the b–c pair overtakes a–d whatever the tilt. The wall (or the wide ring's different shape) moves it by at most one step. Rule W's outward-moving left edge is wrong in either tube.

Cost: 94M VM steps.


## v0+5 (2026-12-05): the fourth call (`PREDICTION4.md` in commit 1f085ad, before the scan; `scan4.py`)
Rule W2 was tested on a fresh offset grid: 16 tilts (38.75–76.25°) × 16 slides (−0.38125 to +0.00625) = 256 cells, none of them measured before. The ring is the narrow-tube one, with scan-B pressure.
```
tilt   measured          W2
38.75  ..........##....  ................
41.25  .........###....  .........###....
43.75  ........####....  ........####....
46.25  .......######...  ......######....
48.75  ......#######...  .....#######....
51.25  ....#########...  ...#########....
53.75  ...##########...  ...#########....
56.25  ...##########...  ...#########....
58.75  ...##########...  ...##########...
61.25  ...##########...  ...##########...
63.75  ...###########..  ...##########...
66.25  ...###########..  ...##########...
68.75  ...###########..  ...###########..
71.25  ...############.  ...###########..
73.75  ...############.  ...############.
76.25  ...############.  ...############.
```
**Score: 243 / 256 = 94.9%.** That clears the 90% mark set in advance, so **LIT: the wedge is a law of this ring**, as stated in PREDICTION4.

The 13 misses fall into three groups:
- **Right edge (8):** it sits about a quarter-step further right than drawn. Every miss there is a "holds" at a slide 0.006 past R, with margins of 0.003–0.030.
- **Bottom edge (2):** it lies a little below 40°. Both 38.75° cells hold, with margins 0.004 and 0.015.
- **Sloped left edge (3, at 46.25–51.25°):** it lies a little inside the drawn line. Margins are 0.002–0.014, and b–d is the closest pair there.

6 cells lie within 0.005 of a drawn edge. Cost: 864M VM steps.

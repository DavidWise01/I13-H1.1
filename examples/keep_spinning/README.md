# keep_spinning: one full toroid (11), held against friction, with ten arrows per quad (I-13)

**Setup**
- Solver: the energy-conserving axisymmetric solver from `ring_wide/wide.py`, in the narrow tube (16 × 32 grid).
- Ring: the swirling ring, K = 3, a = 0.6.
- Drive: a push/pull toward the ring's own starting state, η_t += κ(η₀ − η) and G_t += κ(G₀ − G). It pushes where the ring has run down and pulls where it has overshot.
- Energy books: dE/dt = P_in − D.
- Run length: t = 1.6 (80 Heun steps).

## Does it keep spinning?
| drive κ | energy kept | dE/dt at the end | friction D at the end | drive power P_in at the end | peak swirl, start → end | books over the run |
|---|---|---|---|---|---|---|
| 0 (off) | 43% | −0.111 | 0.111 | 0 | 0.771 → 0.195 | 2.7e-4 |
| 1 | 53% | −0.042 | 0.140 | 0.098 | — | 4.5e-4 |
| **5** | **85%** | **−2.4e-5** | **0.2773** | **0.2773** | **0.771 → 0.674** | 6.2e-5 |
| −1 (known-bad: pushes the wrong way) | 260%, runs away | +2.49 | 1.05 | 3.53 | — | 3.4e-4 |

- LIT: with κ = 5 the toroid settles into a steady spin at 85% of its starting energy. The drive puts in exactly what friction takes out: 0.2773 against 0.2773, a mismatch of 1e-4 of D. The ring also stays near home (centre 1.10, against 1.27 with the drive off).
- LIT: κ = 1 is too weak. The toroid still drains, just more slowly.
- LIT, known-bad: driving the wrong way pumps the toroid up without limit (noise).
- The run books close to within 6e-5 to 4.5e-4 relative, which is time-step error as before.

## The ten arrows of each quad (held toroid, κ = 5, t = 1.6)
The quads are the cut through the axis: right half x = s, left half x = −s, split top and bottom at the ring's centre. Each quad has ten arrows:
- Six are gross flow through the quad, each way: +x, −x, +y, −y, +z, −z. The y arrows are the swirl carrying liquid through the cut plane.
- Four are net flow out across its edges: n, s, e, w (outward positive).

| quad | sector | side | +x | −x | +y | −y | +z | −z | n | s | e | w |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| a | 1 | light | .113 | 0 | **.087** | 0 | .262 | .061 | +.047 | **−.392** | 0 | 0 |
| b | 2 | light | 0 | .113 | 0 | .087 | .262 | .061 | +.047 | **−.392** | 0 | 0 |
| c | 3 | dark | .113 | 0 | 0 | .088 | .260 | .062 | **+.392** | −.047 | 0 | 0 |
| d | 1 | dark | 0 | .113 | **.088** | 0 | .260 | .062 | **+.392** | −.047 | 0 | 0 |

Readings (LIT):
- **Sector 1 overlap, a and d.** Both carry +y (the same swirl direction, which is why they share sector 1), with the same z arrows. They differ in x, and in which edge carries the big exchange (0.392). **Light (a) receives the core flow through its s edge; dark (d) sends it through its n edge.** Light and dark are the intake and outlet of the toroid's roll, and that is where a and d differ.
- **b and c** are the same pair on the other side: light b receives from dark c.
- **e and w are zero** because no liquid crosses the axis or the wall in the cut. Left and right halves connect only through the y arrows: the swirl carries liquid around the full toroid, a half-turn from a to b and from d to c. It is one toroid, seen twice in the cut.
- Held vs start: every arrow keeps 86–92% of its starting size (for example, a's +y goes from 0.101 to 0.087).

AMBER: n and s are flows per unit length in the cut, not volume flows, so they don't sum to zero around a quad. A volume budget would weight each by 2πs.

Cost: about 2.04G VM steps: four runs at about 510M each, plus readings.

## v0+1 (2026-12-06): drive only the light side (`onequad.py`)
**Grid:** coarse, 8 × 16 (h = 1/8), with dt = 0.04 and 40 steps (t = 1.6), to keep the cost down.

**Flag:** the solver is axisymmetric, so quads a and b are one field seen twice. Driving "only a" drives a and b together: the light (top) half, above the ring's centre. Driving a without b needs a 3D solver.

| drive (κ = 5 unless noted) | energy kept | drive power vs friction at the end | light half (start 0.317) | dark half (start 0.202) |
|---|---|---|---|---|
| both halves (coarse twin of v0's run) | **85.3%** | 0.2692 vs 0.2692, steady | 0.327 | 0.116 |
| **light half only** | **42.5%** | 0.155 vs 0.171, draining | 0.219 | **0.002** |
| **dark half only** | **117%** | 0.244 vs 0.294, coming down from an overshoot | **0.477** | 0.134 |
| off | 42.2% | 0 vs 0.103 | 0.189 | 0.030 |
| known-bad: light half driven the wrong way (κ = −5) | runs away (×2×10⁶) | — | — | — |

- LIT: the coarse "both halves" run matches the fine grid (85.3% against 85%). The coarse grid is good enough for this question.
- **DEAD: "the light side is the place to drive."** Driving the intake alone does almost nothing: 42.5% against 42.2% with no drive. The dark half empties almost completely (0.002).
- **LIT: drive the dark side.** Driving the outlet alone keeps the whole toroid spinning, and overfills the light half to 150% of its start.
- My reading (AMBER): the roll carries fluid from dark to light up the core, and the ring drifts upward. Energy put into the dark half is carried into the light half. Energy put into the light half is carried up and out of the driven zone, while the dark half starves behind it.
- AMBER: the dark-only run hasn't settled. It overshot to 117% and is still coming down, so its steady level is not yet known.

Cost: about 250M VM steps.

## v0+2 criterion (written before the scan, 2026-12-06)
Dark-half drive at strengths 0.5, 1, 2 and 3, on the coarse grid, t = 2.4 (60 steps).
The toroid counts as **held** if, at the end, |dE/dt| < 2% of the friction D and the energy kept is ≥ 80% of the start. That is the level the full drive held in v0.
The **weakest held strength** is the answer. If none is held, the answer is "above 3".

## v0+2 result (2026-12-06)
| dark-half drive | energy kept at t = 2.4 | dE/dt as a share of friction D | ring centre z (start 1.0, peak → end) | held? |
|---|---|---|---|---|
| 0.5 | 39% | −92% | 1.35 → 1.13 | no |
| 1 | 50% | −65% | 1.33 → 1.18 | no |
| 2 | 71% | −35% | 1.31 → 1.24 | no |
| 3 | 87% | −22% | 1.30 → 1.28 | no (energy high, still draining) |

- **By the criterion written first: none of 0.5–3 holds the toroid. The answer is "above 3"** (LIT).
- The κ = 5 dark-only run from v0+1 had not settled either (117% and falling, ring centre drifting to 1.30).
- **Why (LIT, from the ring centre):** a drive in one half cannot pin the ring's position. The ring drifts up about 0.3 into the light half, and the drive, pulling toward the ring's starting shape at z = 1, loses its grip and partly fights the flow.
- The both-halves drive pins the ring (centre steady at 1.095) and holds 85% (v0+1).
- AMBER: the stronger dark-only drives may still settle at a lower level after t = 2.4. That wasn't run.
- Reading: a one-sided push gives the toroid a strong boost, but it cannot by itself keep the toroid both spinning and in place. Holding it steady needs a drive that reaches both halves.

Cost: about 325M VM steps (4 runs × ~81M).

## v0+3 criterion (written before the scan, 2026-12-06)
Both-halves drive at strengths 1, 2 and 3, on the coarse grid, t = 2.4 (60 steps). The test is the same as v0+2: **held** if, at the end, |dE/dt| < 2% of the friction D and the energy kept is ≥ 80%. The weakest held strength is the answer. If none is held, the answer is "between 3 and 5", because strength 5 held at 85.3% in v0+1.

## v0+3 result (2026-12-06)
| both-halves drive | energy kept at t = 2.4 | dE/dt as a share of friction D | ring centre z (end) | held? |
|---|---|---|---|---|
| 1 | 50.3% | −4.5% (still draining) | 1.21 | no |
| 2 | 67.3% | −0.02% (steady) | 1.18 | no: steady but below 80% |
| 3 | 76.4% | +0.01% (steady) | 1.14 | no: steady but below 80% |
| 5 (v0+1) | 85.3% | steady | 1.095 | **yes** |

- **By the criterion written first: none of 1–3 holds. The answer is "between 3 and 5"** (LIT).
- From strength 2 up the toroid **is** steady: it spins forever, but at a lower energy. The 80% bar is what fails.
- The steady energy kept fits f(κ) ≈ κ/(κ + c) with c ≈ 0.86–0.97, the toroid's own run-down rate. A drive at strength κ against a natural decay rate c settles at the fraction κ/(κ + c). On that fit, 80% needs κ ≈ 4c ≈ 3.6–3.9 (AMBER, fitted from three points).
- Reading: a weak both-halves drive is enough to keep it spinning at all (from strength 2), but holding 80% of its starting spin costs about strength 4.

Cost: about 245M VM steps (3 runs × ~81M).

## v0+4 call (written before the run, 2026-12-06)
- Law under test: the steady energy fraction is κ/(κ + c), with c = 0.9.
- Call: strength 4 (both halves, coarse grid, t = 2.4) settles steady at 4/4.9 = **81.6%**, above the 80% bar.
- Earned if: the run is steady (|dE/dt| < 2% of D) and lands within ±2 points, i.e. 79.6–83.6%. Otherwise the law missed.

## v0+4 result (2026-12-06)
- Strength 4 settles at **81.77%**, steady (|dE/dt| = 0.0015% of D), with the ring centre at 1.114.
- Called 81.6%, landed 81.77%: a miss of 0.17 points, inside the ±2 band. **LIT: the law κ/(κ + c), c = 0.9, is earned on this ring.**
- It also passes the 80% bar, so the weakest both-halves strength that holds 80% is now pinned between 3 and 4.

Cost: about 81M VM steps.

## v0+5 call (written before the analysis, 2026-12-06): is the law's constant a real property of the toroid?
**Test A (as asked):** with the push off, the free toroid's energy should run down at the law's rate, c = 0.9 (±10%).
- Not blind: the drive-off energies were already printed during v0+1.
- What is blind is the comparison. The rate is computed here for the first time, and the 0.9 was fitted only from driven runs.

**Test B (blind, new):** a law of this shape can come from relaxing the fields themselves. A fitted to the amplitude, (κ/(κ + a))², the four driven runs give a = 0.414–0.438 (mean 0.43). That spread is tighter than the energy form's, whose c ran 0.86–0.97.
- Call: in a fresh drive-off run (coarse, t = 1.6), the ring's overlap with its starting shape, A(t) = ⟨X(t), X₀⟩_E / ⟨X₀, X₀⟩_E in the energy inner product, falls to e^(−1.6 × 0.43) = **0.50 ± 0.05**.
- If B holds and A fails, the law's constant is a decay of the ring's shape relative to its fixed starting position, including its drift, not a decay of energy alone.

## v0+5 result (2026-12-06)
Fresh drive-off run (coarse, t = 1.6, 55M VM steps), with every rate and overlap computed in I-13.

| check | measured | called | stamp |
|---|---|---|---|
| A: free energy run-down rate (D/E) | 0.67 at the start → 0.47 at the end; mean 0.54 | 0.9 ± 10% | **DEAD** |
| B: overlap with the starting shape at t = 1.6 | **0.303** (decay rate 0.75) | 0.50 ± 0.05 | **DEAD** |
| control: the overlap is symmetric, ⟨X, X₀⟩ = ⟨X₀, X⟩ | agrees to 2e-16 | — | LIT |

**Both calls missed. The law's constant is not a property of the free toroid.**

Ladder of rates, all in amplitude units (energy rates halved):
- friction alone: 0.24–0.33;
- the driven law's fitted a: 0.43;
- the free ring's loss of shape-at-its-starting-place: 0.75 (it drifts 0.31 and spreads).

The driven value sits between the friction-only rate and the free shape-loss rate (LIT, measured).

Reading (AMBER): under the drive, the ring is held near home (centre 1.11, against 1.31 free), so only part of the drift-and-spread loss happens. The law's constant is an **effective** rate of the driven state: friction plus the share of shape the flow still carries away against the push.

The law stays earned as a predictive rule (v0+4). Its constant is now known not to be an intrinsic rate, so it can't be read off a free run.

Cost: about 55M VM steps.

## v0+6 call (written before the run, 2026-12-06): splitting the pushed loss
**Flag:** "friction from the books, and the drift share is whatever is left of 0.43" adds up by construction, so it would test nothing. Both parts are therefore computed **independently**, from the steady pushed state, as projections onto the starting shape X₀ in the energy inner product:
- r_fric = −⟨viscous tendency, X₀⟩ / ⟨X_s, X₀⟩
- r_flow = −⟨advection + tilting tendency, X₀⟩ / ⟨X_s, X₀⟩

A rerun of strength 4 (coarse grid, t = 2.4) saves the fields. The strength-4 run on disk did not save them.

**Call 1 (blind):** the steady overlap A_s = ⟨X_s, X₀⟩ / ⟨X₀, X₀⟩ equals the amplitude law's 4/(4 + 0.43) = **0.903 ± 0.02**.

**Call 2:** r_fric + r_flow = κ(1/A_s − 1), the steady balance, to within 2%. Each side is computed separately. The share split itself is reported, not called.

## v0+6 result (2026-12-06)
Rerun of strength 4 (identical to v0+4: 81.77%), with each projection computed in I-13.

| check | measured | called | stamp |
|---|---|---|---|
| Call 1: steady overlap A_s | **0.879** | 0.903 ± 0.02 | **DEAD** (by 0.004 past the band) |
| Call 2: r_fric + r_flow vs κ(1/A_s − 1) | 0.55243 vs 0.55244 (mismatch 1.3e-5) | within 2% | **LIT** |
| control: viscous + flow tendencies = total tendency | to 3e-16 | — | LIT |
| friction projection vs energy-books friction D/(2E) | 0.312 vs 0.298 (5%) | — | LIT |

**The split, in overlap units:** pushed loss = **0.552** = friction **0.312 (56%)** + drift-and-spread **0.241 (44%)**.

- LIT: the reading "the law's rate is friction plus the share of shape the flow carries away" is earned. Two independently computed parts balance the steady state to 1e-5.
- DEAD: the number is not 0.43 in this form. 0.43 came from fitting energy fractions as squares of an amplitude, and the overlap isn't the square root of the energy fraction, because the ring changes shape as well as size. In overlap form the pushed loss rate is 0.55.
- Against the free toroid (v0+5): free shape loss 0.75 ≈ friction 0.3 + flow about 0.45. Under the push, the flow share drops to 0.24, about half, because the push holds the ring near home. AMBER: the free figures mix measures (energy-books friction against an overlap rate), so the halving is approximate. The push costs friction at the same rate, but it suppresses about half of the drift-and-spread loss.

Cost: about 83M VM steps.

## v0+7 call (written before the run, 2026-12-06): a push that rides with the ring
Strength 4 on both halves, coarse grid, t = 2.4. The target is the starting ring shifted along z (whole rows, h = 1/8) so that it sits at the ring's current centre, measured each step. The fixed-target strength-4 run is the comparison (v0+4/v0+6: 81.77% kept; friction 0.312, flow 0.241).

**Calls:**
1. The flow (drift-and-spread) share falls below half its fixed-push value: r_flow < 0.12.
2. More energy is kept than under the fixed push: > 81.8%.

The split is measured as in v0+6, against the shifted target.

## v0+7 result (2026-12-06)
| | fixed push (v0+6) | push riding with the ring |
|---|---|---|
| energy kept | 81.77% | 81.81% |
| ring centre at the end | 1.11 (held home) | 1.41 (travels; target shifted 3 rows) |
| friction r_fric | 0.312 | 0.312 |
| flow r_flow | 0.241 | **0.241** |
| balance vs κ(1/A_s − 1) | 1.3e-5 | 0.2% (not quite steady, because the target keeps moving) |

- **Call 1 DEAD:** the flow share did not fall. It is 0.241 either way.
- **Call 2 passes trivially:** 81.81% against 81.8% is a difference of 0.04 points, within the run-to-run noise. Nothing was gained.

**Rethink (LIT, from the two runs):** the 44% "drift and spread" share is not drift. Letting the target follow the ring removes the translation and leaves the flow share untouched. What it measures is the flow reshaping the ring: spreading and distorting it relative to its starting shape.
- Translation itself costs nothing. With a riding push the ring travels 0.41 at no extra cost in energy or friction.
- This retracts part of v0+6's AMBER line "the push halves the drift". The free run's extra shape loss is translation, which costs no energy, plus reshaping, which is the part that costs.

Cost: about 85M VM steps.

## v0+8 (2026-12-06): where the flow eats the ring (`map.py`, `trmap.py`, `resid.py`)
Per-cell contributions to the flow and friction losses in the steady strength-4 state (coarse grid, 7 × 16).
- **Control (LIT):** the cell maps sum exactly to the v0+6 totals: flow 0.240818 and friction 0.311610, to every digit.

**The flow map is a dipole.**
- It eats shape below the ring's centre, on the dark side: +0.598, peaking at s = 0.5, z = 0.875.
- It rebuilds shape above, on the light side: −0.357, peaking at s = 0.375, z = 1.375.
- Net: 0.241.

**The dipole is mostly the ring trying to move.**
- Correlation with a pure upward shift of the starting shape: 0.80, at a fitted speed of 0.26.
- A pure shift sums to zero in this projection (−1.4e-16), so the dipole costs nothing net (LIT).
- This confirms v0+7, "travel is free", and explains the picture: the bulk of the map is the ring's self-propulsion, which the push holds back at zero net cost.

**The real leak is the residual** after removing the shift pattern (LIT):

| | inner (s ≤ 0.375) | outer |
|---|---|---|
| dark side (below centre) | **+0.181** | **+0.113** |
| light side (above centre) | −0.041 | −0.012 |

- The whole net loss is on the dark side: 0.294, with the light side regaining 0.053.
- Inner beats outer, 0.18 against 0.11.
- The flow reshapes the ring by eating its dark, inner part, the outlet near the core. This is the same side that driving alone worked on in v0+1 (LIT, consistent).
- Friction, by comparison, is 76% inner and split about evenly between the two sides.

Cost: about 1.4M VM steps.

## v0+9 call (written before the run, 2026-12-06): push only the dark inner corner
The push is confined to s ≤ 0.375 (the inner three rows) and the dark half (z < 1 or z ≥ 2 on the period-2 tube, the same convention as v0+1). It runs at strength 4 on the coarse grid to t = 2.4. The comparison is both halves at strength 4: 81.77%, steady.

**My call:** it does **not** hold.
- Every one-sided push so far has let the ring ride out of its reach (v0+2), and this one covers even less.
- Expected outcome: not steady by the v0+2 test, and less kept than 81.77%.
- Also reported: the drive power per unit of energy kept, compared with the both-halves push.

## v0+9 result (2026-12-06)
| push (strength 4) | energy kept, t = 2.4 | dE/dt as a share of D | drive power at the end | ring centre, peak → end | held? |
|---|---|---|---|---|---|
| both halves (v0+4) | 81.8% | 0 (steady) | 0.253 | 1.11 | yes |
| **dark inner corner only** | **65.6%**, still falling | −31% | 0.120 | 1.33 → 1.19 | **no** |
| dark half only, strength 3 (v0+2), for scale | 86.8% | −22% | — | 1.30 → 1.28 | no |

- **Call LIT:** the corner push does not hold. It drains at 31% of friction, ends below the both-halves level, and lets the ring ride up to 1.33 before the drift partly reverses.
- The corner does more per unit of power while it lasts: 5.5 parts kept per unit of drive power, against 3.2 for both halves. But it isn't steady, so that efficiency is a passing state, not a working point (AMBER).
- **Reading (LIT, three runs now):** the leak sits in the dark inner corner, but pushing only where the leak is doesn't hold the toroid, because the ring moves away from a fixed local push. Being local isn't enough; the push has to hold the ring's position as well. That still takes a push across both halves, or a corner push that rides with the ring.

Cost: about 81M VM steps.

## v0+10 call (written before the runs, 2026-12-06): the corner push rides with the ring, and the push is cut into shells around the core
**Reading of the brief (flagged):** "outerouter outerinner innerouter innerinner core core core core" is read as nested shells around the ring's vortex core (s ≈ 0.4, z = the ring centre), from the outside in, with the four quads meeting at the core. Each shell is pushed alone, at strength 4, riding with the ring: the target and the mask are shifted together, by whole rows, to follow the ring's centre (the v0+7 method).

The shells, by distance r from the core on the coarse grid (cells):
- core: r < 0.1 (2 cells)
- inner-inner: 0.1–0.2 (7)
- inner-outer: 0.2–0.3 (10)
- outer-inner: 0.3–0.45 (19)
- outer-outer: everything beyond (74, mostly still water where the target is zero)

All five together make up the whole riding push of v0+7: 81.8%, steady.

**Calls:**
1. The riding dark-inner corner **holds** (|dE/dt| < 2% of friction), keeps between 70% and 82%, and uses less drive power than 0.253.
2. **No single shell holds on its own.** The best is a middle shell (inner-inner or inner-outer), not the core, because the core is only 2 cells.
3. Outer-outer keeps the least of the five. It holds almost no energy, so it puts almost none back.

**Controls that must make noise:**
- If the riding corner matches the static corner's 65.6%, the riding code did nothing.
- Outer-outer must come last; if it doesn't, the shell masks are wrong.

## v0+10 result (2026-12-06)
All runs use strength 4 and ride with the ring. Coarse grid, t = 2.4, about 87M VM steps each.

| push | cells | energy kept | dE/dt as a share of D | drive power at end | ring centre: peak → end | held? |
|---|---|---|---|---|---|---|
| dark inner corner, riding | 24 | 70.3% | −40% | 0.111 | 1.39 → 1.08 | no |
| outer-outer shell | 74 | 18.4% | −159% (it takes energy out) | −0.029 | 1.46 → 1.46 | no |
| outer-inner shell | 19 | 30.1% | +10% | 0.092 | 1.39 → 1.00 | no |
| inner-outer shell | 10 | 86.2%, rising | +89% | 0.364 | 1.40 → 1.01 | no (overpumps) |
| **inner-inner shell** | **7** | **129.4%, rising** | **+71%** | **0.501** | 1.41 → 1.00 | **no (overpumps)** |
| core | 2 | 66.5% | −12% | 0.140 | 1.40 → 1.07 | no |
| all five together (v0+7) | 112 | 81.8% | 0 | 0.252 | — | yes |

Energy kept every 10 steps:
- corner: 1.00, 0.85, 0.77, 0.73, 0.75, 0.76, 0.70
- outer-outer: 1.00, 0.77, 0.59, 0.45, 0.33, 0.25, 0.18
- outer-inner: 1.00, 0.76, 0.58, 0.45, 0.36, 0.31, 0.30
- inner-outer: 1.00, 0.82, 0.72, 0.66, 0.65, 0.76, 0.86
- inner-inner: 1.00, 0.86, 0.85, 0.88, 0.95, 1.14, 1.29
- core: 1.00, 0.82, 0.73, 0.67, 0.64, 0.66, 0.67

**Calls:**
- **Call 1 DEAD.** The riding corner does not hold: 70.3%, still draining at 40% of friction.
  - Control: the riding corner differs from the static corner (70.3% against 65.6%), so the riding code acted. It acted only a little, shifting by at most a few rows.
- **Call 2 LIT.** No shell holds alone. The best is a middle shell (inner-inner), not the core. But "best" here means it overshoots: the 7-cell inner-inner shell at strength 4 pumps in 0.50, twice the whole push, and the energy climbs past where it started.
- **Call 3 LIT.** Outer-outer comes last at 18.4% (the known-bad made noise). It is the only push that takes energy out, and the only one where the ring never comes back.

**Finding (LIT on these runs):** the kept fraction by shell, from the outside in, is 18 → 30 → 86 → 129 → 67%. The lever is the shell just around the core, not the core itself.

**Retraction to AMBER:** v0+9 read the corner's ring rising to 1.33 as "the ring swims away from a push that stays put". Here the ring rises to about 1.4 and comes back to about 1.0 under every mask except outer-outer. It is a rise-and-return of the driven ring, not an escape. So t = 2.4 is one moment in a swing, and steadiness at t = 2.4 is a weaker test than it looked.

Cost: about 522M VM steps across six runs (the brief named 81M; the five shell runs were added to answer the shells question).

## v0+11 call (written before the runs, 2026-12-06): the inner-inner shell, gently, run past the swing
- **Setup:** the inner-inner shell only (7 cells, 0.1 ≤ r < 0.2 from the core), riding with the ring, at strengths 1, 2 and 3. Coarse grid, run to t = 4.8 (120 steps).
- **Held test, fixed before the runs:** over the second half (t = 2.4 to 4.8), the mean dE/dt divided by the mean friction D must satisfy |mean dE/dt| / mean D < 2%. Energy kept is read at t = 4.8.

**Calls:**
1. One of the three strengths holds, keeps at least 80%, and draws less mean drive power over the second half than the whole push's 0.252.
2. Strength 1 falls short: it drains, and keeps less than 80%.
3. Strength 3 overshoots: dE/dt > 0 over the second half.

**Known-bad control:** the same shell at strength −1 (pushing the wrong way), 60 steps. It must drain faster than every positive strength.

## v0+11 result (2026-12-06)
Inner-inner shell only, riding, coarse grid, t = 4.8. The second half is t = 2.4 to 4.8.

| strength | energy kept at t = 2.4 | lowest | at t = 4.8 | mean dE/dt ÷ mean D, second half | mean drive power, second half | held? |
|---|---|---|---|---|---|---|
| 1 | 59.0% | 57.8% | 63.3%, rising | +7.9% | 0.128 | no |
| 2 | 85.7% | 75% (near t = 1.2) | 106.8%, rising | +23.4% | 0.243 | no |
| 3 | 109.2% | 81% | 142.7%, rising | +28.1% | 0.335 | no |
| −1 (known-bad), 60 steps | 11.1% | — | — | — | — | no |

Energy kept every 0.4 time units:
- strength 1: 1.00, 0.81, 0.70, 0.65, 0.62, 0.60, 0.59, 0.58, 0.58, 0.59, 0.61, 0.62, 0.63
- strength 2: 1.00, 0.83, 0.76, 0.75, 0.76, 0.81, 0.86, 0.90, 0.93, 0.96, 1.00, 1.03, 1.07
- strength 3: 1.00, 0.84, 0.81, 0.82, 0.87, 0.99, 1.09, 1.17, 1.22, 1.27, 1.32, 1.37, 1.43

Ring centre (all three are alike): 1.00 → 1.40 (t ≈ 1.2) → 0.93 (t ≈ 3.6) → 1.00 (t = 4.8). One full swing, damping.

**Calls:**
- **Call 1 DEAD.** None of the three holds. All three are still gaining energy over the second half.
- **Call 2, split.** Strength 1 falls short (63%, under 80%): LIT. It does not drain, though: after bottoming out at 58% it climbs back. "Drains" is DEAD.
- **Call 3 LIT.** Strength 3 overshoots. So do strengths 2 and 1: every positive strength gains energy in the second half.
- **Control LIT.** Strength −1 drains fastest: 11% by t = 2.4, against 59%, 86% and 109%.

**Reading (LIT on these runs):** the inner-inner shell is not a clamp but a **source**. It keeps feeding energy into the water around it, which piles up because friction is slow. In 4.8 time units, none of the three has levelled off.

**DEAD, free (on disk):** a fit of dE/dt against E over the second half to predict where each strength levels off gives no usable answer. Strength 1 has no level, and strength 2 comes out above strength 3, so the swing contaminates the fit.

Cost: about 606M VM steps (3 × 173M + 87M for the control).

## v0+12 call (written before the runs, 2026-12-06): a governor on the inner-inner shell
- **Setup:** inner-inner shell (7 cells), riding. The strength is reset every step from the energy measured at the previous step: K = 3 × (1 − E/E*), floored at 0, with E* = 0.82 E₀. Coarse grid, to t = 4.8.
- **Expected behaviour:** the ring starts above E*, so K starts at 0 and the ring decays freely until it falls below 82%; then the push switches on.

**Call:**
- It holds: |mean dE/dt| / mean D < 2% over t = 2.4–4.8.
- It ends within 79–85%.
- It uses less mean drive power over the second half than 0.252.

**Known-bad control:** the sign flipped, K = −3 × (1 − E/E*) with no floor, 60 steps. Above 82% this pushes forward (the shell is a source, so energy climbs and K grows); below 82% it pushes the wrong way and drains. It must run away from 82%.

## v0+12 result (2026-12-06)
Every 0.4 time units:

| t | 0 | 0.4 | 0.8 | 1.2 | 1.6 | 2.0 | 2.4 | 2.8 | 3.2 | 3.6 | 4.0 | 4.4 | 4.8 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| energy kept, governor | 1.00 | 0.78 | 0.65 | 0.59 | 0.56 | 0.55 | 0.55 | 0.54 | 0.55 | 0.55 | 0.56 | 0.57 | **0.58** |
| strength K, governor | 0 | 0.07 | 0.59 | 0.84 | 0.94 | 0.97 | 1.00 | 1.01 | 1.00 | 0.98 | 0.95 | 0.92 | 0.90 |
| energy kept, flipped (known-bad) | 1.00 | 0.79 | 0.61 | 0.40 | **0.17** | 0.27 | 0.50 (still climbing, dE/dt = 2.6 D) | | | | | | |
| K, flipped | 0 | −0.05 | −0.71 | −1.46 | −2.33 | −2.08 | −1.33 | | | | | | |

- Governor, second half: mean dE/dt ÷ mean D = **+5.5%**, mean drive power 0.118, lowest point 54.3%.
- The push first switches on at step 9 (t = 0.36), when E drops below E*.

**Calls:**
- **DEAD:** "it holds". 5.5% is closer than fixed strength 1 (7.9%), but above 2%.
- **DEAD:** "it ends at 79–85%". It ends at 57.6%.
- **AMBER:** "less power than 0.252". 0.118 is true but empty: a push that doesn't hold has nothing to compare.
- **Control LIT:** the flipped governor runs away from 82%. It dives to 17%, then its large negative K turns the shell into an amplifier and the energy shoots back up at 2.6 D.

**Reading (LIT):**
- The proportional governor sits far below its setpoint (**droop**). The ring falls while K is still small. K only reaches about 1, which needs E ≈ 0.55 (3 × (1 − 0.55/0.82) ≈ 1). That is about what holding the ring at 55–58% costs.
- To hold near 82% with this gain law, the gain would have to be huge: E/E* = 1 − K/g, so g ≈ 60 for K ≈ 1.5. The cure is an integral term, which raises K for as long as E is short of target.

Cost: about 260M VM steps (173M governor + 87M control).

## v0+13 call (written before the runs, 2026-12-06): first principles, a pinned core grown by Fibonacci
**The brief, as written:** `{{ pinned x;0 , y;0 , x;{} }} x 360 / 4 / 3 / 2 /[ 1 / 1 ] <-- start fib --> 2 3 5 8 13 ]] emergence 21 34 ]] emergence + resource`

**Reading (flagged, best guess):**
- **Pinned at (0, 0):** the push does not ride. It clamps toward the starting ring, in place, at strength 4. This is the push that held when it covered everything: a clamp, not a source.
- **360 / 4 / 3 / 2:** an angular ruler around the core in the cut, in sectors of 90° → 30° → 15°. It is used to order cells that sit at the same distance from the core.
- **[1 / 1]:** the unit. It is the core cell alone, run once in full and once again for 10 steps, which must match exactly (a determinism check).
- **Fibonacci:** the clamp covers the N cells nearest the core (s = 0.4, z = 1), for N = 1, 2, 3, 5, 8, 13, 21, 34. The farthest cell reached is r = 0.025, 0.100, 0.127, 0.150, 0.195, 0.257, 0.302 and 0.404. At N = 34 the footprint covers the ring's body.
- **"emergence"** = holds (energy kept ≥ 80% at t = 2.4, and |dE/dt| < 2% of D). **"emergence + resource"** = keeps more than 100%: a surplus.

**Calls:**
- **His:** emergence at 13, surplus at 21 and 34.
- **Mine:**
  - kept rises with N;
  - it crosses 80% earlier, by N = 8;
  - it is over 100% by N = 13. Clamping the core and the inner-inner shell feeds the ring, as the v0+10/11 shell did;
  - **no N passes the 2% steadiness test at t = 2.4**, because t = 2.4 sits mid-swing.

**Known-bad control:** the 34 cells farthest from the core (r ≥ 0.76, all still water). It must keep the least and must not hold.

## v0+13 result (2026-12-06)
Pinned clamp at strength 4, coarse grid, t = 2.4. Energy kept every 0.4 time units:

| N cells nearest the core | t = 0 → 2.4 | kept at t = 2.4 | dE/dt ÷ D at end | drive power |
|---|---|---|---|---|
| 1 | 1.00 0.80 0.68 0.59 0.52 0.46 0.42 | 41.6% | −52% | 0.051 |
| 2 | 1.00 0.83 0.76 0.71 0.66 0.63 0.60 | 60.1% | −20% | 0.119 |
| 3 | 1.00 0.83 0.79 0.77 0.75 0.74 0.72 | 72.5% | **−5.5%** | 0.172 |
| 5 | 1.00 0.86 0.87 0.91 0.93 0.96 0.98 | 98.4% | **+14%** | 0.284 |
| 8 | 1.00 0.91 1.01 1.15 1.27 1.39 1.50 | 150% | +43% | 0.501 |
| 13 | 1.00 0.91 1.04 1.22 1.39 1.55 1.70 | 170% | +50% | 0.593 |
| 21 | 1.00 0.95 1.14 1.40 1.67 1.94 2.19 | **219%** | +67% | 0.794 |
| 34 | 1.00 0.91 1.00 1.16 1.34 1.51 1.68 | 168% | +51% | 0.598 |
| 34 farthest (known-bad) | 1.00 0.78 0.61 0.45 0.30 0.20 0.13 | 12.9% | −198% | −0.034 |

- **Determinism [1 / 1]:** the 10-step repeat of N = 1 matches the full run's first 11 rows exactly (largest difference 0). LIT.
- **Balance:** dE/dt crosses zero between N = 3 and N = 5. Interpolating linearly gives N ≈ 3.6 (AMBER: two points).

**Calls:**
- **His:**
  - "Emergence at 13" is **DEAD**: 13 is deep in surplus (170%). The balance point is 3–5 cells.
  - "Surplus at 21 and 34" is **LIT**, but surplus starts at 8.
  - "21 is the top" is **AMBER**: 21 is the peak of the ladder, at 219%. He didn't call a peak, but his bracket puts "+ resource" at 21.
- **Mine:**
  - "Kept rises with N" is DEAD: it rises up to 21, then 34 drops.
  - "Crosses 80% by 8" is LIT: it crosses by 5.
  - "Over 100% by 13" is LIT: already by 8.
  - "None steady at t = 2.4" is LIT: the closest is N = 3, at −5.5%.
- **Control LIT:** the 34 far cells keep 12.9%, below free decay. They are a brake.

**Finding (LIT on these runs, first principles):**
- A clamp on the ring's body is a **source**.
- A clamp on the still water around it is a **brake**: it pins the outflow to zero.
- Clamping everything (112 cells) holds at 81.8% only because the two cancel.
- Why 34 is less than 21: the 34-cell footprint reaches the ring's edge, where the target is small, and clamping there brakes.

Cost: about 742M VM steps (9 × 81M + 14M for the repeat).

## v0+14 call (written before the runs, 2026-12-06): four cells, pinned, past the swing
- **Setup:** the 4 cells nearest the core, the same ordering as v0+13 (fib.py), pinned clamp at strength 4. Coarse grid, to t = 4.8 (120 steps).

**Call:**
- It holds: |mean dE/dt| / mean D < 2% over t = 2.4–4.8.
- It keeps 80–100% at t = 4.8.
- It uses less mean drive power over the second half than 0.252.

**Known-bad control:** the 4 cells farthest from the core, 60 steps. It must drain.

## v0+14 result (2026-12-06)
Energy kept every 0.4 time units:

| t | 0 | 0.4 | 0.8 | 1.2 | 1.6 | 2.0 | 2.4 | 2.8 | 3.2 | 3.6 | 4.0 | 4.4 | 4.8 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 4 core cells | 1.000 | 0.857 | 0.845 | 0.855 | 0.863 | 0.870 | 0.879 | 0.895 | 0.919 | 0.949 | 0.984 | 1.021 | **1.059** |
| ring centre | 1.00 | 1.19 | 1.32 | 1.35 | 1.27 | 1.15 | 1.06 | 1.01 | 0.99 | 0.99 | 1.00 | 1.01 | 1.02 |
| 4 farthest cells (known-bad) | 1.000 | 0.782 | 0.628 | 0.511 | 0.416 | 0.338 | 0.273 | | | | | | |

Second half: mean dE/dt ÷ mean D = **+18.3%**, mean drive power 0.251, mean D 0.212.

**Calls:**
- **DEAD:** "it holds". It climbs steadily, at 18% of friction.
- **DEAD:** "it keeps 80–100%". It ends at 105.9% and is still rising. It did sit inside the band from t = 0.4 to about 4.2.
- **AMBER:** "it uses less than 0.252". 0.251 is a hair under, but a push that doesn't hold has nothing to compare.
- **Control LIT:** the 4 far cells drain, to 27% by t = 2.4.

**Retraction to AMBER (v0+13):** "the balance sits between 3 and 5 cells" was read mid-swing, at t = 2.4. At t = 2.4, N = 4 was gaining slowly (88%). Past the swing it gains faster, so the t = 2.4 crossing was a phase reading, not a balance.

**Reading (LIT on all long runs so far, v0+11/12/14):** every clamp confined to the ring's body is still gaining energy at t = 4.8. A source alone has no balance point within the runs made; whether it levels off later is unknown.

Cost: about 242M VM steps (161M + 81M).

## v0+15 call (written before the runs, 2026-12-06): start at x0 y0 z0
**The brief, as written:** `{{ x , y : z }}^2 + n/s/e/w , start at x0y0z0`

**Reading (flagged, best guess):**
- **{x, y : z}²:** the energy, the squared size of the flow. The two components in the cut (s, z) plus the swirl.
- **n/s/e/w:** the four directions around the core: up, down, out, in.
- **Start at x0 y0 z0:** start from still water (zero everywhere) and let the plain whole push, pinned at strength 4 toward the ring, build it up. That is the push that held at 81.8% when started from the full ring.

**Calls:**
1. From rest, the energy climbs to the **same level, 81.8% ± 2 points** of the ring's starting energy, by t = 4.8. The level belongs to the push, not to where it started (one attractor).
2. It approaches from below, never above 85%.
3. n/s/e/w at t = 4.8: the energy splits like the held ring of v0+4. Most is in the "in" side (inner, near the axis), because friction is 76% inner there.

**Known-bad control:** rest with the push off (strength 0), 5 steps. It must stay exactly zero; anything else means the solver makes something from nothing.

## v0+15 result (2026-12-06)
**Run:** from rest (zero everywhere), whole pinned push at strength 4, coarse grid, to t = 4.8. Energy is reported as a share of the starting ring's energy E₀.

| t | 0 | 0.4 | 0.8 | 1.2 | 1.6 | 2.0 … 4.8 |
|---|---|---|---|---|---|---|
| E / E₀ | 0.000 | 0.575 | 0.785 | 0.815 | 0.818 | 0.818 (flat) |

- **Maximum:** 81.78%. No overshoot and no swing.
- **Second half:** mean dE/dt ÷ mean D = −4.5 × 10⁻⁶. Drive power at the end 0.25324, D 0.25324, ring centre 1.114.
- **Compared with the hold that started from the full ring (bk4f, t = 2.4):**
  - energy: 81.77% both times;
  - final state: largest difference 2.4 × 10⁻⁴, relative difference 9.5 × 10⁻⁶.
  - It is the same state, reached from opposite ends.

**n/s/e/w split** of the energy around the core (s = 0.4, z = 1), in 90° quadrants (N up, S down, E out, W in toward the axis):

| state | N | S | E | W |
|---|---|---|---|---|
| starting ring | 34% | 34% | 8% | 24% |
| from rest, t = 0.4 | 41% | 26% | 9% | 23% |
| from rest, t = 1.2 and t = 4.8 | **50%** | 21% | 8% | 21% |

The quadrant sum matches E to 3 digits.

**Calls:**
1. **LIT.** The same level: 81.77% from rest and 81.77% from the full ring. One attractor.
2. **LIT.** It comes up from below and never goes above 85%. It is monotone and reaches 81.5% by t = 1.2.
3. **DEAD.** "Most of the energy sits in W (in)." Most sits in **N (up)**, at 50%. The held ring leans forward into the direction it travels, and its centre rides at 1.11.

**Control LIT:** rest with the push off stays exactly 0 (largest |X| = 0) for 5 steps.

**Reading:** the simplest start is the cleanest test. The hold is a property of the push alone, not of the starting state. And starting from rest it reaches the level with no swing.

**Cost:** about 168M VM steps (161M + 7.5M for the control). The quadrant split cost 0.7M.

## v0+16 call (written before the runs, 2026-12-06): primitives as a state, then make it a space
**The brief:** "start and continue a toroidal flow, primitives first, as a state, then make it a space".

**Reading (flagged, best guess):**
- **The state:** the two primitives per cell of the held flow built from rest (v0+15): η = ω_φ / s and G = s·u_φ, 224 numbers in all. It starts (from nothing) and continues (steady at 81.77%).
- **The space:** turn those numbers into the velocity everywhere around the axis:
  - u_s = −(1/s) ∂ψ/∂z
  - u_z = (1/s) ∂ψ/∂s
  - u_φ = G/s
- **The test of the space:** follow fluid particles through it. A toroidal flow must carry a particle round the core in the cut (a **poloidal** turn) while it also goes round the axis (a **toroidal** turn).
- (If "space" meant state space, the set of all states, then v0+15's single attractor is the first fact about it. That reading is kept for later.)

**Method, all in the house language:** ψ from the state; nodal velocities by centred differences, with ψ = 0 on the axis and on the wall; bilinear interpolation; RK2 particle tracing with dt = 0.01 to t = 30. The core is the extreme of ψ. Particles start at 0.05, 0.10 and 0.15 out from the core, level with it. A poloidal turn is counted each time the particle crosses the core's level on the outer side.

**Calls:**
1. The particle starting 0.10 out completes at least 2 poloidal turns and at least 1 toroidal turn by t = 30. It is a toroidal flow.
2. The winding q (toroidal turns per poloidal turn) lies between 0.3 and 1.0, with an estimate of about 0.6.
3. q differs between the three starting radii by more than 10% (shear).
4. The steady flow gives closed loops in the cut: each crossing lands within 0.02 of the previous one.

**Known-bad control:** the same trace with the swirl zeroed (G = 0). The toroidal angle must stay exactly 0.

## v0+16 result (2026-12-06)
- **The core** (extreme of ψ) sits at node s = 0.500, z = 1.125.
- **Trace:** to t = 30, dt = 0.01.
- **Counting:** a poloidal turn is counted between successive outer-side crossings of z = 1.125. q is toroidal turns divided by poloidal turns between the first and last crossing.

| start, out from the core | poloidal turns | toroidal turns | q | largest gap between successive crossings |
|---|---|---|---|---|
| 0.05 | 9 | 2.98 | **0.332** | 0.0026 |
| 0.10 | 8 | 2.57 | **0.321** | 0.0005 |
| 0.15 | 8 | 2.51 | **0.314** | 0.0039 |
| 0.10, swirl zeroed (known-bad) | 8 | **0 exactly** | 0 | 0.0005 |

**Calls:**
1. **LIT.** It is a toroidal flow. Every particle goes round the core in the cut and round the axis at the same time.
2. **LIT.** q lies between 0.3 and 1.0, at 0.31–0.33. My estimate of 0.6 was about twice too high: about 3 poloidal turns for every toroidal turn.
3. **DEAD.** "Shear over 10%." q changes by only 5.6% across the three starting radii, falling outward.
4. **LIT.** The loops in the cut close: successive crossings land within 0.004.

**Control LIT:** with the swirl zeroed, the toroidal angle stays exactly 0, and the poloidal loops are unchanged. The two motions are independent here: ψ sets the loop in the cut, and G sets the turn round the axis.

**Cost:** about 14.5M VM steps (4 traces, each including its ψ solve; the path was resampled every 10 steps on a second pass of the same traces).

## v0+17 call (written before the runs, 2026-12-06): three bodies through the toroid
**The brief:** "3 bodies through space in a toroid, so curvature and gravity".

**Reading (flagged, best guess):**
- **The space** is v0+16's held flow, the velocity everywhere from the 224-number state.
- **Three point bodies** of equal mass start in a small triangle (side ≈ 0.05) at s = 0.6, z = 1.125, each moving with the local water.
- **Each body feels two things:**
  - the flow, as drag toward the local water velocity: (u − v)/τ, with τ = 0.05;
  - the other two bodies, through Newtonian gravity: G m / (r² + ε²)^{3/2}, with softening ε = 0.01.
- **Curvature** is the measured bending of each body's path, κ = |v × a| / |v|³.
- **Gravity at level 0** is Newton's pull between the bodies. Gravity as curved spacetime is a later level and is held back. The ring's own pull on the bodies is not included this time.
- **Run:** RK2, dt = 0.01, t = 30, all in the house language.

**Calls:**
1. With gravity off (G m = 0), the bodies ride like the specks did: about 8 poloidal turns each, q between 0.30 and 0.34.
2. The mean path curvature is between 5 and 20, set by the poloidal loop (radius about 0.1 gives about 10).
3. With gravity off, the trio drifts apart only slowly (weak shear): the largest pair distance at the end is under 3 times its start.
4. With gravity on (G m = 0.01), the trio stays bound: the largest pair distance never goes above 1.5 times its start, while the bodies still ride the ring (q within 10% of the gravity-off value).

**Controls that must make noise:**
- **Known-bad:** repulsive gravity (G m = −0.003). The trio must end further apart than with gravity off.
- **No flow and no gravity:** the bodies coast in straight lines, so the curvature must be exactly 0.

## v0+17 result (2026-12-06)
All runs: τ = 0.05, dt = 0.01, t = 30. The pair distance at the start is 0.050.

| run | largest pair distance | at the end | toroidal laps (body 1/2/3) | poloidal turns | q from crossings | mean curvature | trio's distance from the core, t = 0.1 / 10 / 20 / 30 |
|---|---|---|---|---|---|---|---|
| gravity off (G m = 0) | 0.978 | 0.226 | 1.58 / 1.58 / 1.58 | 4 / 4 / 3 | 0.317 / 0.317 / 0.314 | 2.99 / 3.01 / 2.97 | 0.10 / 0.25 / 0.33 / 0.44 |
| **gravity on (G m = 0.01)** | **0.0495** | **0.0077** | 1.57 / 1.59 / 1.59 | 8 / 4 / 7 (unreliable) | — | **228 / 238 / 247** | 0.10 / 0.24 / 0.33 / 0.42 |
| repulsive (G m = −0.003), known-bad | **1.783** | 1.764 | 1.62 / 1.58 / 1.23 | 4 / 4 / 3 | 0.33 / 0.32 / 0.31 | 3.00 / 2.99 / 2.76 | 0.10 / 0.38 / 0.37 / 0.22 |
| no flow, no gravity (control) | 1.338 | 1.338 | — | 0 | — | **0 exactly** | 0.10 / 2.54 / 5.13 / 7.74 (straight out) |

**Calls:**
1. **Split.**
   - "About 8 poloidal turns, like the specks" is **DEAD**: only 3–4. The bodies drift outward from the core, from 0.10 to 0.44, onto wider and slower loops.
   - "q within 0.30–0.34" is **LIT**: 0.314–0.317.
2. **DEAD.** "Mean curvature 5–20." It is 3.0, because the loops widened as the bodies moved out.
3. **DEAD.** "With gravity off, the trio stays within 3× its starting size." It spread to 0.98 (20×) mid-run and ended at 0.23. The flow pulls them apart, then shuffles them partly back together.
4. **LIT.** "With gravity on, the trio stays bound." Its largest size never went above the start (0.0495), and it fell together to 0.008. It still rides the ring exactly like the free trio: 1.57–1.59 laps against 1.58, and 0.42 from the core against 0.44.
   - The poloidal crossing count breaks down for a tight trio, because bodies orbiting each other cross the level several times. q is not reported there.
   - The curvature of about 230 is the bodies circling each other at radius ≈ 0.005, not the ring's loop.

**Controls:**
- **LIT:** the repulsive trio ends furthest apart (1.76).
- **LIT:** with no flow and no gravity, the curvature is exactly 0 and the bodies coast straight out.

**Reading:**
- **AMBER:** bodies with even slight inertia are flung out of the core. This is consistent with an estimate (drift ≈ τ v²/r ≈ 0.014 per unit time), but no τ-scan has isolated it.
- **LIT:** gravity holds the trio together, but the trio as a whole is still flung out, the same as the unbound one. The ring sets where the trio goes; gravity sets only its shape.

**Cost:** about 373M VM steps (103M + 115M + 96M + 59M). Runs are split into 15 programs each to stay under the 8M ceiling.

## v0+18 call (written before the runs, 2026-12-06): nine bodies in three sectors, cardinal kicks, and a singlet
**The brief, as written:** "9 bodies 3 x 3 x 3, starting at 0-119.50 119.50-239.5 239.5-360 + directions {{x,y:z}}^2 + cardinal u/d l/r, 16 foundational particles and 1 singlet"

**Reading (flagged, best guess):**
- **9 bodies** = three trios, one in each sector of the toroidal angle φ: 0–119.5°, 119.5–239.5° and 239.5–360°.
  - Sector centres: 59.75°, 179.5° and 299.75°. The sectors are unequal by half a degree, kept as written.
  - "3 × 3 × 3" is read as 3 sectors × 3 bodies × 3 coordinates.
  - Each trio is the v0+17 triangle (side 0.05, s = 0.6, z = core level).
- **Directions:** each body starts with the local flow velocity plus a cardinal kick of 0.1. The kick is up (+z), down (−z), left (in, −s) or right (out, +s), cycling u, d, l, r over the 9 bodies.
- **Gravity:** softened Newtonian gravity between all 9 bodies (G m = 0.01), plus flow drag with τ = 0.05, as in v0+17.
- **"16 foundational particles and 1 singlet":** this is the count of the standard particle table (12 matter particles + 4 force carriers + 1 scalar).
  - The build has 9 bodies, so I can't map 16 onto it. The 16 is recorded, not modelled.
  - The **singlet** is modelled as **one field that every body couples to the same way**: the ring's own pull toward its core circle (s = 0.5, z = 1.125), F = −K r̂ / r with K = 0.03. That strength matches the outward fling at r = 0.1. This is an analogy in role only (AMBER), not a claim about that particle.
- **Run:** t = 15 (half of v0+17), to keep the spend down.

**Calls:**
1. Every trio stays bound: its largest size never goes above 1.5× its start.
2. The trios stay separate: the smallest distance between bodies of different trios stays above 0.5.
3. The kicks wash out: the three trios' laps round the axis agree within 5% by t = 15.
4. Without the singlet, the bodies drift out to about 0.3 from the core by t = 15, as in v0+17. With the singlet, they stay within 0.15.

**Known-bad control:** the singlet reversed (K = −0.03). The bodies must end further out than without it.

## v0+18 result (2026-12-06)
Three runs, t = 15, about 342M VM steps each. The trios' starting size is 0.050.

| run | largest trio size (trio 1/2/3) | closest bodies of different trios | laps round the axis (9 bodies) | distance from the core at t = 15 (9 bodies) |
|---|---|---|---|---|
| no singlet | 0.050 / 0.050 / 0.050 | 0.459 | 0.948–0.965 | 0.419–0.448 |
| **singlet K = 0.03** | 0.050 / 0.050 / 0.050 | 0.542 | **1.277–1.299** | **0.188–0.216** |
| singlet reversed, K = −0.03 (known-bad) | 0.050 / 0.050 / 0.050 | 0.393 | 0.949–0.969 | **0.454–0.498** |

The 9 bodies' mean distance from the core every 3 time units is printed with the run log.

**Calls:**
1. **LIT.** Every trio stays bound: no trio ever grew beyond its starting size, in any run.
2. **Split.**
   - "Trios stay more than 0.5 apart" is **DEAD** without the singlet: they came within 0.459.
   - It is **LIT** with the singlet: 0.542.
3. **LIT.** The kicks wash out: all 9 bodies agree on their laps within 2% (0.948–0.965 without the singlet, 1.277–1.299 with it).
4. **DEAD on both numbers.**
   - Without the singlet, the bodies drifted to 0.42–0.45, not 0.3. The kicks speed up the fling.
   - With the singlet, they reached 0.19–0.22, not within 0.15.
   - The singlet does halve the drift.

**Control LIT:** the reversed singlet ends furthest out (0.45–0.50).

**Unexpected (LIT on these runs):** held nearer the core, the bodies lap the axis about 35% faster (1.29 against 0.96). The swirl is stronger near the core.

**Cost:** about 1.37B VM steps. That is 4 runs of about 342M each; one was an exact repeat made while cutting the I/O, and it reproduced every printed digit.

## v0+19 call (written before the runs, 2026-12-06): 27 bodies, one full lap, then one arcsecond over
**The brief, as written:** "{{ 1 body strong , 1 body medium , 1 body weak {{ x 3 }} ^ 3 = 27 , one full hamilton then move one arcsecond and repeat"

**Reading (flagged, best guess):**
- **27 bodies** = 3 sectors × 3 trios per sector × 3 bodies per trio.
  - Sectors: centres 59.75°, 179.5° and 299.75°, as in v0+18.
  - Trios sit at 0.05, 0.10 and 0.15 out from the core.
  - Each trio has one **strong**, one **medium** and one **weak** body, with gravitational strengths G m = 0.01, 0.001 and 0.0001.
- **Forces:** each body feels softened gravity from all 26 others, flow drag (τ = 0.05) and the singlet pull (K = 0.03).
- **"One full hamilton"** is read as one full lap round the axis: t = 12, from v0+18's 1.29 laps per 15.
- **"Move one arcsecond and repeat":** the whole start is turned one arcsecond (π/648000 rad) about the axis and run again.
- **Sweeping all 1,296,000 arcseconds would cost about 10¹⁵ VM steps.** Before buying it, the first-principles point is this: the flow, gravity and singlet are all unchanged by turning about the axis, so every arcsecond run should be the first run turned. One repeat tests that. If it holds, the other 1,295,999 add nothing.

**Calls:**
1. **Symmetry:** the turned run, turned back, matches the first to better than 10⁻⁹ at every snapshot. Rounding is not amplified within one lap.
2. Each trio pulls in around its strong body: every trio ends smaller than its starting size.
3. The singlet holds the bodies at a mean distance of 0.15–0.25 from the core at the end.
4. All 27 bodies' laps agree within 5%.

**Control that must make noise:** the same comparison without turning back must show the arcsecond itself, ≈ s × 4.85 × 10⁻⁶ ≈ 3 × 10⁻⁶. That is at least 1000× above the symmetry residue, which proves the comparison can see one arcsecond.

## v0+19 result (2026-12-07)
- **Runs:** two, one at 0 and one turned one arcsecond, each about 518M VM steps, to t = 12.
- **Comparison:** done in the house language (q_27_compare.json). It gives the largest body-to-body distance between the two runs, first with the turned run turned back, then raw.

| t | turned back | raw (control: the arcsecond itself) |
|---|---|---|
| 0 | 4.4 × 10⁻¹⁶ | 3.15 × 10⁻⁶ |
| 1.5 | 4.1 × 10⁻¹⁴ | 2.09 × 10⁻⁶ |
| 3.0 | **1.4 × 10⁻¹¹** | 2.87 × 10⁻⁶ |
| 6.0 | **9.6 × 10⁻⁵** | 9.5 × 10⁻⁵ |
| 9.0 | **1.37 × 10⁻²** | 1.37 × 10⁻² |
| 12.0 | 1.34 × 10⁻² (saturated) | 1.34 × 10⁻² |

**Calls:**
1. **DEAD.** "Symmetry holds to 10⁻⁹ for a lap."
   - The rounding seed (4 × 10⁻¹⁶) grows about 1000× every 1.5 time units: a Lyapunov exponent λ ≈ 4.6–5.2 per unit time.
   - The difference passes the size of the arcsecond itself by t ≈ 5.5, and saturates at the trio scale (≈ 0.013) by t ≈ 9.
   - The physics is exactly symmetric under the turn; the computed outcome is not, because the 27-body system is **chaotic**.
2. **LIT.** Every trio pulls in around its strong body: all 9 trios end at 0.008–0.015 (start 0.03), in both runs.
3. **LIT.** The singlet holds the bodies 0.266–0.283 from the core: mean 0.274 at 0, 0.272 turned. That is just above the band's 0.25, so stamped AMBER on the edge.
4. **LIT.** All 27 laps agree within 1.1% (1.014–1.025). The two runs' laps agree to 10⁻⁴.

**Control LIT:** the raw comparison shows the arcsecond (2–3 × 10⁻⁶) from the start. It sits 10¹⁰× above the turned-back residue at t = 0, so the comparison can see one arcsecond.

**Reading:**
- **Bulk (lap rate, distance from the core, trio size):** repeats to 3–4 digits.
- **Who sits where inside each trio:** forgotten after t ≈ 6. This is the true answer to "move one arcsecond and repeat":
  - every arcsecond gives a different trajectory in detail, but the same statistics;
  - the full sweep of 1,296,000 repeats would sample the chaos, not reveal any new physics.

**Cost:** about 1.04B VM steps (2 × 518M) plus 2.4M for the test chunk and 0.5M for the comparison.

## v0+20 call (written before the runs, 2026-12-07): how a toroidal fluid spins in space, through Navier–Stokes, Casimir and Kelvin
**The brief:** "how a torroid fluid in space spins … navier stokes via cassimer + cmd + kelvin".

**Reading (flagged, best guess):**
- **Kelvin:** the circulation theorem. Take a material circle around the symmetry axis. Its circulation is 2πG, with G = s·u_φ. Kelvin says G rides with the fluid unchanged when there is no friction.
- **Casimir:** because G rides with the fluid, every integral ∫F(G) dV is conserved, for any F. These are the **Casimir invariants** of the spinning ring. They hold whatever the flow does, and they are what fence the ring in.
- **CMD:** read as the ring's centre-of-mass drift, i.e. how the free ring travels through space.
- **Navier–Stokes:** the existing axisymmetric solver, run free (no push), on the coarse grid, from the swirling ring start (K = 3), for 60 steps (t = 2.4).

**Runs:**
- **A:** no friction (ν = 0).
- **B:** ν = 0.01, as in all earlier runs.
- **C, known-bad:** ν = 0, with the swirl carried by the plain central Jacobian instead of Arakawa's.

The invariants are computed in the house language from every step's state. They are ∫G dV, ∫G² dV and ∫G⁴ dV, with dV = 2π s h², plus the energy.

**Calls:**
1. In A, ∫G dV is conserved to better than 10⁻⁹ relative, because every step conserves linear integrals exactly. ∫G² dV is conserved to better than 10⁻³: Arakawa's Jacobian conserves it in space, and only the time step leaks. ∫G⁴ dV drifts by more than ∫G² does: the grid keeps only the first two members of the Casimir family.
2. In A, the energy is conserved to better than 10⁻³.
3. In B, friction makes ∫G² dV fall by at least 10× more than A's drift.
4. **Control C:** ∫G² dV drifts by at least 10× more than in A. Breaking Kelvin breaks the Casimir.
5. **CMD:** the free ring travels along the axis. Its speed over the first 0.4 time units comes within a factor of 2 of Kelvin's thin-ring formula, U = Γ/(4πR) (ln(8R/a) − 1/4), using the measured Γ, R and a. This is AMBER at best: the ring is fat, not thin.

## v0+20 result (2026-12-07)
Free ring, coarse grid, 60 steps (t = 2.4). Each run cost about 71–82M VM steps; the Kelvin speed check cost 0.15M.

**Largest relative drift from the start, over 60 steps:**

| run | ∫G dV | ∫G² dV | ∫G⁴ dV | energy | ring circulation Γ = ∫ω dA |
|---|---|---|---|---|---|
| A, ν = 0, Arakawa swirl | 7.7 × 10⁻³ | **1.35 × 10⁻³** | 7.3 × 10⁻² | 1.47 × 10⁻³ | 2.226 → 2.174 |
| B, ν = 0.01 | 2.1 × 10⁻² | **0.744** | 0.975 | 0.704 | 2.226 → 1.383 |
| C, ν = 0, plain central swirl (known-bad) | **8 × 10⁻¹⁶** | **1.99 × 10⁻²** | 0.203 | 1.06 × 10⁻² | 2.226 → 2.173 |

**Kelvin's ring speed** (house language, q_cas_kelvin.json):
- Measured at the start: Γ = 2.226, ring radius R = 0.324, core size a = 0.394.
- Kelvin thin-ring speed: U_K = **0.893**. Measured speed over the first 0.4 time units: U = **0.542**. Ratio 0.61.

**Calls:**
1. **Split.**
   - "∫G dV exact to 10⁻⁹" is **DEAD**: it drifts 7.7 × 10⁻³ with the Arakawa swirl. The plain central form keeps it to round-off (8 × 10⁻¹⁶). So the energy-conserving Arakawa variant leaks the linear Casimir, most likely through the wall and axis rows (AMBER, not isolated).
   - "∫G² dV within 10⁻³" is **DEAD, narrowly**: 1.35 × 10⁻³.
   - "∫G⁴ drifts more than ∫G²" is **LIT**: 54× more. The grid holds the low members of the Casimir family far better than the high ones.
2. **DEAD, narrowly.** "Energy within 10⁻³": 1.47 × 10⁻³ over 60 steps.
3. **LIT.** Friction drains ∫G² dV by 0.744, 550× the frictionless drift.
4. **Control LIT.** The plain central swirl drifts ∫G² dV 15× more than Arakawa, and the energy 7× more. But it keeps ∫G dV exactly. Each form keeps a different member of the family.
5. **CMD, LIT within a factor of 2, stamped AMBER.** The ring travels at 0.61 of Kelvin's thin-ring speed. This ring is not thin (a/R = 1.2), so the formula is outside its range, and the agreement is rough.

**Flag on earlier results:** the ring-centre measure (ZC = SZA/SZB) is a plain average over a z-range that is periodic with period 2. The free frictionless ring travels upward at about 0.54 and crosses z = 2. Its "centre" then reads 1.50 → 1.22 → 0.88 → 0.38 as the ring wraps round. So the "rise to 1.4 and return to 1.0" read as a swing in v0+10–v0+14 may be partly this wrap artifact. Those readings move to **AMBER until re-measured with a periodic (circular) centre**.

## v0+21 call (written before reading any series, 2026-12-08): the runners' laws, back on the ring
**The brief:** carry L6 (Σv² only falls) and L7 (the total is conserved) from the runners to the fluid ring. Port the coarse ring, run 200 steps from the full ring, and expect three things: energy falls every step, J++ holds ∫G, and the held state is 81.77%. Known-bad: Arakawa leaks ∫G.

**Flags, worked from first principles and from this folder:**
1. **No port needed.** `ring_wide/wide.py` already generates the solver in our house language and runs it stage by stage.
2. **Cost:** v0+20's 60-step runs took **71–82M VM steps each**, so 200 steps would be about 250M per scheme, not 2M. Everything below is answerable from the runs already saved (`q_cas_A/B/C`, `q_zero_4`). **200 steps is not run.** A longer free decay only goes further toward zero, which is not worth about 500M steps.
3. **The 81.77% hold is a forced state.** It needs the push toward the target at strength κ = 4 and settles at κ/(κ + 0.9). A free ring has no push and decays: run B lost 70% of its energy in 60 steps. "Energy falls every step" and "holds at 81.77%" belong to two different runs.
4. **∫G is not a physical invariant once friction acts at the walls.** Viscosity carries G out through the boundary (G is zero outside the interior). The L7 analogue is tested only at ν = 0.
5. **The ∫G results are already measured** (v0+20: J++ 8 × 10⁻¹⁶, Arakawa 7.7 × 10⁻³). They are carried forward as a fact, **not** re-called as a prediction.

**New calls, counted in the house language from the saved series:**
- **C1, the L6 analogue:** free viscous ring (B: Arakawa, ν = 0.01, 60 steps). Energy falls on **every one of the 60 steps**.
- **C1, known-bad (must make noise):** frictionless ring (A: ν = 0). With nothing to dissipate there is no Lyapunov function, so energy **rises on at least 1 step**.
- **C2, the forced attractor:** strength 4 from rest (`q_zero_4`, 120 steps to t = 4.8).
  - Energy **never falls** on the way up.
  - It **never overshoots** its final level by more than 0.1%.
  - It ends within ±0.2 points of 81.77% of E₀.
  - **AMBER:** the earlier "no swing" was a reading, not a count.

## v0+21 result (2026-12-08)
`laws.i13`: **21,239 VM steps**, counting in the house language over the saved series. No solver steps were run. A Python recount agreed on every count.

| call | result | stamp |
|---|---|---|
| **C1:** the viscous ring (B) falls on every step | **60 of 60 falls**, keeping 29.6% at t = 2.4 | **LIT** |
| **C1 known-bad:** the frictionless ring (A) rises on ≥ 1 step | rises on **60 of 60** | **LIT (noise)** |
| **C2:** strength 4 from rest, energy never falls | **30 falls**, the largest **3.4 × 10⁻⁴ %** of E₀ | **DEAD as written** |
| **C2:** no overshoot above 0.1% | peak 81.778% against end 81.774%: overshoot **0.0047%** | **LIT** |
| **C2:** ends at 81.77 ± 0.2 | **81.774%** | **LIT** |
| ∫G at ν = 0: J++ holds, Arakawa leaks | carried from v0+20 (8 × 10⁻¹⁶ vs 7.7 × 10⁻³) | not re-called |

**Where C2's falls are:** the first fall is at **step 47**, when the ring is already at 81.777%.
- Steps 1–46 are a strictly rising climb (78.45% at step 20, 81.50% at step 30, 0 falls before step 30).
- All 30 falls are jitter on the plateau, each under 0.00034% of E₀.
- "Never falls" was too strict. **"Rises strictly until it reaches the plateau, then holds within 0.005%"** is what the count shows.

**What the known-bad showed beyond its call:** the frictionless ring's energy rises on **every** step, not just some. The time stepper (Heun) adds a little energy each step: the 1.47 × 10⁻³ drift of v0+20 is a steady creep, not noise.
- **On the runners' side:** the runners' exchange was exact, so Σv² could only fall.
- **On the fluid side:** without friction, the integrator itself breaks the Lyapunov property, upward. With friction (ν = 0.01), dissipation outweighs that creep on every step.

**The runners' laws on the ring:**
- **L6 holds where friction acts:** energy is the falling quantity, every step.
- **L7 (the total is conserved) holds for the linear Casimir ∫G only with the J++ swirl at ν = 0.** Arakawa trades ∫G for energy. With friction, ∫G leaves through the walls.
- **The forced ring has its own attractor and climbs to it without overshoot.** That is the fluid's version of "the speeds settle".

## v0+22 call (written before the runs, 2026-12-08): fix the ruler, using implicit midpoint
**Stepper:** X_{n+1} = X_n + dt · F((X_n + X_{n+1}) / 2), solved by fixed-point passes.
- The first pass is Y = X_n + dt · F(X_n), which is the solver's own stage A. It also gives E(X_n).
- Each later pass is Y ← X_n + dt · F((X_n + Y) / 2).
- Passes stop when max |ΔY| < 10⁻¹², or after 10 passes. F is `wide.py`'s right-hand side, unchanged (Arakawa swirl).
- **Grid and start:** coarse grid, K = 3 ring, dt = 0.04, the same as v0+20.

**Why it should hold energy:** the energy E is quadratic in the state, and the spatial scheme is built so that dE/dt = 0 when ν = 0. Implicit midpoint conserves every quadratic invariant that the continuous-time scheme conserves, up to how well the fixed point converges, plus round-off.

**Runs:**
- **M0:** ν = 0, 20 steps.
- **M1:** ν = 0.01, 20 steps.

**Flags:**
1. **Cost:** a stage costs about 0.67M VM steps (v0+20: 82M ÷ 122 stages). With about 4–5 passes per step, 20 steps cost about **55–70M per run**, not the 25M I estimated.
2. **The Heun known-bad is already on disk:** same start, same grid, same dt (`q_cas_A`, 60 of 60 rises). Its first 20 steps are read instead of re-run, saving about 27M.

**Calls:**
- **C1:** M0 energy drift over 20 steps **< 10⁻⁹ relative**, against Heun's first 20 steps (expected about 5 × 10⁻⁴).
  - **AMBER:** this depends on the passes converging. I also record how many passes each step needs.
- **C2:** M1 energy **falls on all 20 steps**.
- **C3:** M0's energy change has **no fixed sign**. Round-off-sized changes should be about evenly up and down, unlike Heun's 20 of 20 rises.
- **Known-bad, read from disk:** Heun at ν = 0 rises on **20 of 20** of its first steps.

### v0+22 addendum (before the real runs, after a 1-step trial)
**Trial** (`mid.py trial 0.0 1`, 7.2M VM steps): after the cap of 10 passes, max |ΔY| = **4.5 × 10⁻⁷**.
- The fixed point shrinks the change only about 4× per pass, so 10⁻¹² needs about 19 passes, about 13M VM steps per step.
- At that rate 20 steps would cost about 260M. **Not worth it.**

**Revised plan:**
- **M0:** ν = 0, **5 steps**, passes capped at **22**, stopping at max |ΔY| < 10⁻¹². About 65M VM steps.
  - Change to C1: the comparison is now Heun's first **5** steps (from disk).
  - C1 itself stands: drift < 10⁻⁹ relative.
- **M1 dropped, C2 recorded as a theorem, not run.**
  - With the midpoint solved exactly, E_{n+1} − E_n = dt · (dE/dt at X_m) = −dt · D(X_m) ≤ 0, because E is quadratic and the space scheme gives dE/dt = −D.
  - So with friction the energy cannot rise on any step. It is stamped **LIT by proof, unmeasured**. Its caveat is the convergence error, which M0 measures.
- **Recorded per step:** the passes used and the final max |ΔY|.

## v0+22 result (2026-12-08)
**M0 run** (implicit midpoint, ν = 0, 5 steps): `mid.py`, **69.2M** VM steps, plus the trial's 7.2M.
- Passes per step: **19, 19, 19, 19, 20**, each stopping below max |ΔY| = 10⁻¹².
- The comparison was counted in `mid_compare.i13` (771 steps). A Python recount agreed.

| | implicit midpoint | Heun (from disk, first 5 steps) |
|---|---|---|
| largest energy drift, relative | **6.4 × 10⁻¹⁶** | 2.6 × 10⁻⁵ |
| steps where energy rose / fell | **2 / 3** | 5 / 0 |

| call | result | stamp |
|---|---|---|
| C1: drift < 10⁻⁹ | 6.4 × 10⁻¹⁶, **4 × 10¹⁰ times smaller than Heun's** | **LIT** |
| C3: no fixed sign | 2 up, 3 down, at round-off size | **LIT** |
| Known-bad (disk): Heun rises every step | 5 of 5 | **LIT (noise)** |
| C2: with friction, energy cannot rise | not run; follows from E being quadratic plus the exact midpoint | **LIT by proof, unmeasured** |

**Reading:**
- **The creep belonged to the stepper.** With a stepper that respects the energy's form, the frictionless ring keeps its energy to round-off. So the space scheme's claim, dE/dt = 0 at ν = 0, is true on the grid. Heun's 60-of-60 rise was all the time-stepping.
- **The price:** about 19 fixed-point passes per step, about 13.7M VM steps per step against Heun's about 1.35M. That is roughly 10× the cost for exactness.

**AMBER, next:** a Newton or preconditioned solve would cut the passes. Smaller dt cuts them too (the contraction factor is ∝ dt), at more steps.

**The runners' laws on the ring, settled:**
- **The "only falls" law:** energy falls every step with friction, and by proof with the midpoint.
- **The "never changes" law:** energy is exactly conserved without friction under the midpoint (this issue), and ∫G under the J++ swirl.
- **The fluid's settling law:** the pushed ring settles at κ/(κ + c).

## v0+23 call (written before any run, 2026-12-08): two rings on one axis (leapfrog onset)
**Brief:** two coaxial rings, one behind the other, run for 20 steps with the old stepper (Heun). The back ring should speed up and the front ring slow down, relative to a lone ring. Known-bad: a lone ring keeps a steady speed.

**Flags, worked from first principles:**
1. **The rings do not fit on the coarse grid.** The start vortex fills a sphere of radius RA = 0.6 about z₀, so it spans 1.2 of the 2.0-long periodic z-range. Two need ≥ 2.4. **Fit check** (`fit.i13`, before any long run): count the z-rows with nonzero vorticity for one ring.
   - Expected: **10 of 16 rows**. That makes two rings impossible, so the grid lengthens to **NZ = 32** (z-length 4).
2. **z is periodic, so two rings are an infinite train.** At equal spacing (2.0 of 4.0), each ring is pushed equally from ahead and behind, and by symmetry there is **no relative motion**. The spacing must be unequal.
   - Chosen: centres at **z = 1.0 and z = 2.4**, so the gaps are 1.4 and 2.6.
   - Rings travel in **+z** (v0+20). The **back** ring is the one at z = 1.0.
3. **Cost:** NZ = 32 doubles the cells, and the Poisson solve's direct DFT sums grow as cells × NZ, so a step may cost **3–4× the coarse step** (≈ 1.35M). One trial step is timed and the estimate committed before the 2 × 20-step runs. The 30–60M brief is likely exceeded.
4. **20 steps is t = 0.8.** At ≈ 0.54 per unit time, a ring moves ≈ 0.4. This can only show the **onset** of leapfrogging (speeds start to differ), not a pass-through.

**Runs (`pair.py`, NZ = 32, ν = 0.01, dt = 0.04):**
- **P:** two rings, at z = 1.0 and 2.4.
- **L:** one ring at z = 1.0 (control).

**Ring centres:** each ring's centre is the circular (periodic) centroid of the weight s³η, restricted to the half of the domain nearer that ring's previous centre. Computed in the house language from saved snapshots.

**Calls:**
- **C1:** mean speed over steps 0–20: **back ring > lone ring > front ring**.
- **C2:** the back ring's radius shrinks and the front ring's grows, relative to the lone ring's change. Radius is the s³η-weighted mean s over each ring's half.
  - **AMBER:** the radial grid is only 7 cells, with a wall at s = 0.875.
- **Known-bad L:** the lone ring's speed changes by **< 10%** between the first and second halves of the run.

### v0+23 fit check and cost (committed before the long runs)
**Fit check** (`fit.out`, 104,136 VM steps): one ring puts vorticity in **9 of 16** z-rows. I wrote 10; 9 is the count for |z − 1| < 0.6 on h = 1/8.
- Two rings need ≥ 18 rows, so **NZ = 16 cannot hold them. Confirmed.** NZ = 32 it is.

**Trial** (`pair.py Ptrial 1`): 3.28M VM steps for start-up + 1 full step + 1 extra stage. That is about **2.2M per step**, against 1.35M on NZ = 16.
- So **20 steps ≈ 45M per run, ≈ 90M for P + L.** This is over the 30–60M brief; it is stated now and run anyway, since the comparison needs both.

## v0+23 result (2026-12-08)
**Runs:**
- `pair.py P 20`: 62,157,897 VM steps.
- `pair.py L 20`: 62,042,867 VM steps.
- Tracking (`pair_anal.i13`): 1,414,537 VM steps.
- Total about **125.7M**, including the fit check and the trial. **Over the 90M estimate**: about 3.0M per step, not 2.2M.

An independent Python recompute of the three speeds agreed to 6 digits.

| | back ring (z = 1.0) | front ring (z ≈ 2.38) | lone ring |
|---|---|---|---|
| mean speed, t = 0–0.8 | **0.426** | **0.433** | **0.442** |
| radius change, t = 0–0.8 | +0.0465 | +0.0639 | +0.0574 |
| radius change relative to the lone ring | **−0.011** | **+0.0065** | — |

- The gap between the rings goes 1.3825 → 1.3882: the front ring edges away.
- The front ring's starting centre reads 2.382, not 2.4, because z = 2.4 is between grid rows (row 19.2).

| call | result | stamp |
|---|---|---|
| C1: back > lone > front | **lone > front > back**: both rings slower than the lone ring, the back one slowest | **DEAD** |
| C2: back shrinks and front grows, relative to the lone ring | −0.011 and +0.0065 | **LIT** (AMBER grid, 7 radial cells) |
| Known-bad: the lone ring changes speed < 10% between halves | **19%** (0.489 → 0.394) | **DEAD**: no steady baseline |

**Rethink (house rule):**
1. **This is a ring in a pipe, not in space.** The solver's wall sits at s = 0.875, about 2× the ring radius (0.41), and z is periodic. In a closed periodic pipe the net axial flux through every cross-section is zero, so each ring's forward push near the axis is paid back by a **backflow near the wall**, and that is where the other ring's core (s ≈ 0.41–0.47) sits.
   - Adding a second ring adds backflow, so both rings slow. The back ring, sitting in the front ring's near field, slows most.
   - This is AMBER: a reading, not measured.
2. **The radii moved the leapfrog way** (back contracts, front expands) even though the speeds did not. In open space, contraction is what speeds the back ring up. Here confinement outweighs it within t = 0.8.
3. **The lone ring is not steady:** friction (ν = 0.01) and core spreading slow it 19% over the run. A "steady" control needs ν = 0, which costs the same.

**What this means for "a toroidal fluid spinning in space":** the coarse solver models a ring in a **tube**. To test open-space behaviour, the radial wall must be much farther away: at least 4–5× the ring radius, so M ≈ 15–20 cells. On a 7-cell radius, confinement dominates.

## v0+24 call (written before any run, 2026-12-08): measure the pipe's backflow
**Quantities**, from the saved P (pair) and L (lone) snapshots, on NZ = 32:
- The stream function ψ is solved per snapshot with the solver's own Poisson routine, E²ψ = −s²η.
- Velocity uses the Stokes form, u_z = (1/s) ∂ψ/∂s, on **cell faces**: u_face = (ψ_{i+1} − ψ_i) / (H · s_face).
- ψ = 0 on the axis (s = 0) and at the **wall, s = (M + 1) H = 1.0**.
- **Wall flow:** the z-mean u_z on the outermost face (s = 0.9375). **Axis flow:** the z-mean u_z on the innermost face (s = 0.0625).
- **Snapshots:** steps 0, 5, 10, 15, 20 of each run, so 10 Poisson solves. One solve is timed first.

**Flags:**
1. **Correction to v0+23:** the wall is at s = 1.0, not 0.875. 0.875 is the last interior row; ψ is pinned one cell further out. So the pipe radius is about **2.4** ring radii (ring radius ≈ 0.41), not 2.1.
2. **"Net flow through each section is zero" cannot fail.** Summed face by face, the flux telescopes to 2π(ψ_wall − ψ_axis) = 0. That is a check of the analysis code, **not** of the physics, and it is stamped as a code check.

**Calls:**
- **C1:** wall flow < 0 (backward) at all 5 snapshots, in both runs.
- **C2:** |wall flow| is larger for the pair than for the lone ring at every snapshot, with the ratio between **1.5 and 2.5** (two rings, roughly double the forward push to pay back).
- **C3 (code check):** the net face flux at every z-section is 0 to rounding, |Q| < 10⁻¹² of the axis-face flux scale.
- **Known-bad:** axis flow > 0 (forward, the way the rings travel) at all snapshots.
  - If it comes out negative, the sign convention is wrong and C1 is void.

## v0+24 result (2026-12-08)
**Runs** (no physics runs):
- `backflow.py`: 10 ψ solves, **5.12M** VM steps (0.51M each).
- `backflow.i13`: 312,212 steps.
- After the call: `backflow_profile.i13` (78,871) and `induced.i13` (7,006).
- **Total about 5.5M, over the 2M brief** (one ψ solve is 0.51M on NZ = 32).

| snapshot (step) | 0 | 5 | 10 | 15 | 20 |
|---|---|---|---|---|---|
| wall flow, pair | −0.1349 | −0.1348 | −0.1347 | −0.1346 | −0.1345 |
| wall flow, lone | −0.0675 | −0.0675 | −0.0674 | −0.0673 | −0.0672 |
| pair ÷ lone | 1.998 | 1.999 | 1.999 | 2.000 | 2.001 |
| axis flow, pair / lone | +0.977 / +0.489 | +0.930 / +0.465 | +0.886 / +0.443 | +0.844 / +0.421 | +0.805 / +0.401 |
| net flux, relative | ≤ 1.5 × 10⁻¹⁵ in all 10 | | | | |

| call | result | stamp |
|---|---|---|
| C1: wall flow backward at all snapshots, both runs | 10 / 10 negative | **LIT** |
| C2: pair backflow > lone, ratio 1.5–2.5 | **2.00** at every snapshot | **LIT** |
| C3 (code check): zero net flux per section | ≤ 1.5 × 10⁻¹⁵ | **LIT, by construction** |
| Known-bad: axis flow forward | 10 / 10 positive | **LIT** (sign convention confirmed) |

**After the call (AMBER as findings, LIT as numbers):**
- **Profile at step 0** (z-mean u_z by face; pair, lone, pair − lone):

| face s | pair | lone | pair − lone |
|---|---|---|---|
| 0.0625 | +0.977 | +0.489 | +0.488 |
| 0.3125 | +0.460 | +0.230 | +0.230 |
| 0.4375 | +0.119 | +0.059 | **+0.059** |
| 0.5625 – 0.9375 | **−0.135** | −0.0675 | −0.0674 (flat) |

  - The backflow is a **uniform return flow outside the vortex region** (s ≥ 0.56, beyond the start sphere's radius 0.6).
  - At the rings' radius (s ≈ 0.44), the z-averaged extra flow is **forward**.
- **Local induction at step 0:**
  - The field is linear in the rings there, so front-only = pair − lone and back-only = lone.
  - The front ring induces **+0.0068** at the back ring's core (s = 0.4375, z = 1.0).
  - The back ring induces **+0.0070** at the front ring's core (z = 2.375).
  - Both are forward and both are ≈ 2% of a ring's own flow at its core (+0.298).

**Verdict on v0+23's reading:** "the pipe's backflow at the other ring's core slows both rings" is **DEAD as stated**.
- The backflow is real, doubles with two rings, and is unchanged over the run.
- But at the cores each ring pushes the other **forward**.
- **Why both rings ran 0.01–0.016 slower is now UNRESOLVED.**
- **Next suspect:** the speed measure itself. The s³η-weighted centroid with a Voronoi split may count the other ring's vorticity tails (the tails meet near z ≈ 1.6–1.8).

**Consequence:** a wider pipe was the proposed cure for a backflow at the cores that is not there. **Not buying it yet.**

## v0+25 call (written before any run, 2026-12-08): check the measuring tape
**Second tape:** for each saved snapshot (21 per run, P and L, NZ = 32), find the cell of largest vorticity ω = s·η inside each ring's half.
- The halves are split against the previous peak positions, as before.
- The peak is refined below one cell in z with the 3-point parabola through (j − 1, j, j + 1) on that cell's s-row: z* = z_j + H · (ω₋ − ω₊) / (2(ω₋ − 2ω₀ + ω₊)).
- Each ring's speed is the **least-squares slope** of z* over the 21 snapshots (t = 0 … 0.8). Everything is computed in the house language.

**Flag (first principles):** whole-cell peaks move in steps of H = 0.125. Over t = 0.8 that means a speed error of up to ≈ ±0.16, against speed differences of ≈ 0.01, so whole-cell tracking cannot decide the question. The sub-cell parabola is required.
- The whole-cell slope is reported as a **noise check**: its scatter should be ≫ 0.01.

**Calls:**
- **K (calibration, the pasted known-bad):** on the lone ring, the peak-method speed is within **5%** of the centroid method's 0.442.
- **Outcome A ("the slowdown is real"):** peak method gives back < lone and front < lone, as the centroid did.
- **Outcome B ("it was the tape"):** peak method gives back > lone.
- **My bet: A, AMBER.** The local push at the cores is +0.007 forward, which argues for B. But the radius changes (back contracting, front expanding) were measured by the same centroid weights, so the tape cannot be cleared in advance.
- **N (noise check):** the whole-cell peak speeds differ from the sub-cell ones by more than 0.01 on at least one ring.

## v0+25 result (2026-12-08)
**Runs** (no physics runs):
- `peak.i13`: **1,736,063 VM steps**.
- After the call: `induced_peakrow.i13`, 7,394 steps.
- An independent Python peak tracker gave identical speeds to 6 digits.

**Speeds** (least-squares slope over 21 snapshots):

| tape | back | front | lone | back − lone | front − lone |
|---|---|---|---|---|---|
| centroid (v0+23, end points) | 0.426 | 0.433 | 0.442 | −0.016 | −0.008 |
| **peak, sub-cell** | **0.560** | **0.570** | **0.587** | **−0.027** | **−0.017** |
| peak, whole cell (noise check) | 0.597 | 0.593 | 0.637 | −0.041 | −0.045 |

| call | result | stamp |
|---|---|---|
| K: on the lone ring, peak within 5% of centroid | **+33%** (0.587 vs 0.442) | **DEAD**: the two tapes measure different things |
| Outcome A: back < lone and front < lone on the peak tape | −0.027 and −0.017 | **LIT** |
| Outcome B: back > lone | no | — |
| My bet, A | yes | **LIT** |
| N: whole-cell differs from sub-cell by more than 0.01 | up to 0.050, and it **reverses back vs front** | **LIT** |

**Reading:**
1. **Why K failed:** the peak is the core and moves at its own speed. The s³η centroid also weighs the diffused vorticity the ring leaves behind (its wake under ν = 0.01), so it **lags by a third**. "Ring speed" depends on the definition, and the K premise, that no partner tail means the same speed, ignored the ring's own wake. K is a premise that was wrong, not a tape fault.
2. **The ordering is tape-independent:** lone > front > back on both tapes, with larger gaps on the peak tape. **The slowdown is real; it was not the tape.**
3. **The whole-cell trap:** whole-cell peaks would have shown the back ring faster than the front, a false "leapfrog onset". This is exactly the ±0.16 quantisation the call flagged.

**After the call:** is the peak sitting where the partner pushes backward?
- At step 0 the back ring's peak is at **s = 0.375** (row 2), z = 1.0.
- At step 0 the partner's push is **+0.0068 forward at s = 0.4375**. Averaged over the faces bounding row 4 (s = 0.625), it is ≈ 0 (−0.0001).
- So the peak sits where the push is forward. **DEAD:** "the partner pushes the core backward at the start".

**Still unresolved:** what slows both rings.
- **Remaining candidate (AMBER, from first principles):** a collective effect of the periodic train. Two rings per period of 4 is twice the train density of the lone run. The effect builds up over time, not at t = 0, through the cores' shapes in the confined pipe.

## v0+26 call (written before any run, 2026-12-08): is it crowding?
**Brief:** two identical rings exactly halfway apart (z = 1.0, 3.0 on the 4-long track, NZ = 32), 20 steps. Any slowdown against the lone ring (period 4) is pure crowding. Known-bad: the two rings must match each other within 0.002.

**Flag (first principles, halves the cost):**
- **Equivalence:** an evenly spaced pair on period 4 **is** a single ring on period 2, exactly.
  - The solver separates the field into Fourier modes along the axis and solves each mode on its own; a period-2 state has only the even modes.
  - The start is the same K = 3 ring at z₀ = 1.0, on whole grid rows (8 and 24).
  - So the NZ = 32 even pair equals the **NZ = 16 single ring** to rounding: the setup of v0+20's run B (ν = 0.01, dt = 0.04).
- **Run instead:** `even.py` reruns NZ = 16 for 20 steps, saving snapshots. Cost ≈ 20 × 1.35M ≈ **27M**, against 62M.
- **The symmetry known-bad becomes automatic.** Two rings that are one ring cannot differ. It is **replaced** by:
  - **Determinism check:** the rerun's 21 energies must equal the saved `q_cas_B` energies to rounding (relative ≤ 10⁻¹²).
  - **Equivalence check:** the centroid speed from my tracker must equal the slope of the saved B's own centre measure, ZC, over steps 0–20, to within 10⁻³. ZC is the same s³η weighting, with one ring per period, so no split is needed.

**Calls:**
- **C1, crowding (pasted):** the even ring runs slower than the lone ring on **both** tapes, by about the average of the uneven pair's slowdowns:
  - **≈ −0.022 on the peak tape** (uneven pair: −0.027, −0.017);
  - **≈ −0.012 on the centroid tape** (−0.016, −0.008).
  - Called within ±50% of those values.
- **My read:** C1 holds in sign, AMBER on size. The even train has the **closest** spacing (2.0, against 1.4 and 2.6), so it may slow more than the average.

## v0+26 result (2026-12-08)
**Runs:**
- `even.py` (NZ = 16, 20 steps, snapshots): **27.3M** VM steps.
- `even_anal.i13`: 1.17M.
- **Total about 28.5M**, against the brief's 64M, thanks to the equivalence.
- A Python recompute agreed with every speed.

| tape | even pair (one ring per period 2) | lone ring (period 4) | difference = crowding |
|---|---|---|---|
| centroid, least squares | 0.43987 | 0.44055 | **−0.0007** |
| peak, sub-cell, least squares | 0.58657 | 0.58707 | **−0.0005** |

| call / check | result | stamp |
|---|---|---|
| Determinism: rerun energies = saved B | max relative difference **0** (bit-identical) | **LIT** |
| Equivalence check as written (my centroid vs saved ZC, within 10⁻³) | 0.4399 vs 0.4283: off by 0.012 | **DEAD as designed** |
| The equivalence itself, measured the same way | ZC-style non-periodic centroid on the rerun snapshots: **0.428282 = saved ZC slope 0.428282** | **LIT** |
| **C1, crowding:** even ring slower than lone, ≈ −0.022 (peak) / −0.012 (centroid) | −0.0005 / −0.0007, about **2–4% of the called size** and inside tape noise | **DEAD** |
| My read, "even train slows more than average" | no | **DEAD** |

**Why the equivalence check failed:** ZC is a **non-periodic** average over z ∈ [0, 2). Its upper tail wraps past z = 2 and drags it down; I flagged this in v0+20 and still compared it against a periodic tracker. The check was mis-designed, not the run. Measured the same way, the two agree to 6 digits.

**Reading:**
- **Crowding is not it.** Doubling the train density at **equal** spacing leaves the speed unchanged to about 0.1%.
- **The slowdown seen in v0+23 needs the spacing to be unequal** (1.4 ahead, 2.6 behind): back −0.027 and front −0.017 on the peak tape.
- **What is left:** an **asymmetry** effect. Each uneven ring has its nearer neighbour on one side, so it has a pair-interaction partner, which is the leapfrog setting. In this pipe, at this early stage, that interaction slows both rings instead of speeding the back one. The mechanism is still open; the core push at t = 0 is forward (v0+24).

## v0+27 call (written before any run, 2026-12-08): does the slowdown grow with unevenness?
**Brief:** a pair at z = 1.0 and 2.7 (gaps 1.7 and 2.3), NZ = 32, 20 steps. Unevenness u = |gap₁ − gap₂|: here 0.6, against 1.2 for the v0+23 pair. Call: the average slowdown about halves (linear), ≈ −0.011 ± 50% on the peak tape, with the back ring again slower.

**Flags, worked from first principles:**
1. **Grid:** z = 2.7 is between grid rows (row 21.6), so the front ring would be sampled differently from the back ring and the lone ring. The v0+23 pair had the same confound (z = 2.4 is row 19.2; its centroid read 2.382).
   - **Run instead: z = 2.75 (row 22, exact),** so the gaps are 1.75 and 2.25 and **u = 0.5**.
   - The v0+23 point at u = 1.2 keeps its off-grid confound. It is AMBER as a point on the curve.
2. **Symmetry:** in a two-ring periodic train, each ring has one gap ahead and one behind. Swapping the gaps (u → −u) only swaps which ring we call back and which front.
   - So the **pair-average** slowdown A(u) is **even in u**. If it is smooth, A ∝ u² for small u, **not** u.
   - Only the back-minus-front difference D(u) is odd, ∝ u.

**Calls** (peak tape, sub-cell, least squares, against the lone ring's 0.58707; the v0+23 values at u = 1.2 were A = −0.0220 and D = −0.0099):

| hypothesis | prediction for A(0.5) | ratio r = A(0.5) / A(1.2) |
|---|---|---|
| linear (pasted, rescaled from u = 0.6 to 0.5) | −0.022 × 0.5/1.2 = **−0.0092**, band [−0.0046, −0.0138] | 0.42 |
| **quadratic (mine)** | −0.022 × (0.5/1.2)² = **−0.0038**, band [−0.0025, −0.0051] | **0.17** |

- **Deciding rule:** whichever predicted ratio, 0.42 or 0.17, the measured r is nearer to.
- **D, both hypotheses:** linear, D(0.5) ≈ **−0.0041**, so the back ring is again slower than the front.

**Known-good anchors, re-read from disk (must not move):** u = 0 (even pair, v0+26): A = −0.0005. u = 1.2 (v0+23): A = −0.022.

**Cost:** about 62M for the run plus about 2M for tracking.

## v0+27 result (2026-12-08)
**Runs:**
- `pair75.py P75 20`: **62.16M** VM steps.
- `peak75.i13`: 1.74M.
- **Total about 63.9M.**
- An independent Python tracker agreed on both speeds to 6 digits.

**Peak tape (sub-cell, least squares)**, against the lone ring's 0.58707:

| u (unevenness) | back | front | A = average − lone | D = back − front | gap ahead of the back ring |
|---|---|---|---|---|---|
| 0 (even, v0+26) | — | — | −0.0005 | 0 | 2.0 (fixed by symmetry) |
| **0.5 (this run, on-grid)** | **0.58239** (−0.0047) | **0.59015 (+0.0031)** | **−0.0008** | **−0.0078** | 1.7500 → **1.7557** |
| 1.2 (v0+23, off-grid) | 0.56030 | 0.57019 | −0.0218 | −0.0099 | 1.3825 → 1.3882 (centroid) |

| call | result | stamp |
|---|---|---|
| Linear (pasted): A(0.5) ≈ −0.0092 in [−0.0046, −0.0138] | −0.0008 | **DEAD** |
| Quadratic (mine): A(0.5) ≈ −0.0038 in [−0.0025, −0.0051] | −0.0008 | **DEAD on size** |
| Deciding rule: is the ratio nearer 0.17 or 0.42? | r = **0.037**, nearer 0.17 (distance 0.019 vs 0.145) | **quadratic over linear: LIT**, but the fall is **steeper than u²** |
| D(0.5) ≈ −0.0041, back slower | −0.0078: sign right, size ≈ 2× the call | **LIT on sign, DEAD on size** |
| Anchors re-read: A(0) = −0.0005, A(1.2) = −0.022 | unchanged | **LIT** |

**Reading (AMBER: three points, one of them off-grid):**
1. **The pair's average speed barely moves until the spacing is quite uneven.** A ≈ 0 at u = 0 and 0.5, and −0.022 at u = 1.2. That is an onset, steeper than quadratic. The u = 1.2 point carries the off-grid confound, so part of its slowdown may be the mis-sampled front ring.
2. **The split is the steady signal.** At u = 0.5 the front ring runs **faster** than a lone ring and the back ring slower, nearly symmetric about it.
   - **The gap ahead grows** at both u = 0.5 and 1.2, so in this pipe **two rings drift apart toward even spacing**.
   - That is the **opposite of leapfrogging**, where the back ring catches up.
   - The even spacing looks like an **attractor** for the pair inside the pipe.
3. **So the question for "a toroid in space" changes.** In a tube 2.4 ring-radii wide, coaxial rings repel toward even spacing; whether they leapfrog in open space can only be answered with the wall moved out.

## v0+28 call (2026-12-08): is the push real or a release transient? Re-read saved tapes only
**Data:** saved tapes only, no new flow run.
- `q_pair_P75` (u = 0.5, rings at 1.0 / 2.75);
- `q_pair_P` (u = 1.2, rings at 1.0 / 2.4, off-grid);
- the lone ring tape embedded in each tracker.

**Flags, written first:**
1. The tape holds 21 snapshots (steps 0..20), so the halves are steps **0–10 and 10–20**: 11 points each, sharing step 10.
2. **The brief's known-bad is vacuous.** The even pair is stored as one ring on period 2, so its D is 0 *by construction*. It cannot make noise. It is kept as a sanity line only.
   - **Replacement noise meter:** the least-squares standard error (SE) of every half-window slope.
   - **Replacement known-bad, which must make noise:** the same split applied to the **whole-cell tape**, which moves in 0.125 jumps. Its slope SE must be at least 10× the peak tape's. If not, the SE meter is blind and the result is void.
3. **The rings lose strength as they run** (pair energy falls ~37% over 20 steps, so circulation falls ~20%). A steady repulsion carried by the circulation should therefore *shrink a little* between halves, not hold exactly.

**Call (mine):**
- **u = 0.5: steady, not transient.**
  - D(10–20)/D(0–10) in **[0.7, 1.0]**, central about 0.85, from strength decay alone.
  - D keeps its negative sign in both halves.
  - The gap grows in both halves.
  - Basis: an off-centre ring in a periodic pipe feels a net induced velocity from the geometry. That push is there at every step, not only at release.
- **Brief's bands, kept:** steady if the ratio is in [0.7, 1.3]; transient if below 0.5; in between, AMBER.
- **u = 1.2 (off-grid):** less sure. Same sign in both halves; I make no ratio call.
- **Lone ring:** its second-half speed is *lower* than its first half (the ring decays), by 2–10%.

**Cost estimate:** 2 trackers × ~1.8M steps, about 4M total.

### v0+28 call addendum (2026-12-08), written after the first meter failed and before the centroid run
**What failed:**
- **Per-ring half slopes.** The whole-cell known-bad's SE was only 4.7× the peak tape's (bar: 10×), so by my rule that method is **void**.
- **Gap-series fits on the peak tape.** They pass at u = 1.2 (cell/peak SE ratio 17.8×). At u = 0.5 the cell gap never moves (SE = 0), so the known-bad there is silent.
- **The cause (Python cross-check, `gapseries.py`).** The peak-tape gap is a **sawtooth**: it rises smoothly, then drops at grid-cell crossings (steps 10→11 and 18→19). The sub-cell parabola has a position bias that resets when the peak changes cell. The sawtooth (~0.002–0.003 at u = 0.5) is the same size as the whole 20-step drift (+0.0057).

**Rethink:** measure the gap on the **centroid tape** (weight η·s³ summed over the whole core, split between the rings by nearest centre), which has no cell-locking.

**Call:**
- The centroid gap grows in both halves at u = 0.5, with growth-rate ratio (2nd/1st) in **[0.7, 1.0]**, the same steady call as above.
- Each half's gap slope is at least 3 SE from zero.
- **Known-bad (must make noise):** the peak-tape gap SE must be **≥ 3×** the centroid-tape gap SE on the same pair. If it isn't, the centroid tape is not smoother and the rethink buys nothing.

## v0+28 result (2026-12-08)
**Runs:**
- `split75.i13` + `split12.i13`: per-ring half slopes, then gap fits. 1.77M each.
- `cen75.i13` + `cen12.i13`: centroid gap. 1.42M each.
- `gapseries.py`: Python cross-check; it reproduced the I-13 gaps (1.7533, 1.7557, 1.4116, 1.4179).
- **Total ≈ 6.4M VM steps.**

**Meters:**

| meter | known-bad | result | stamp |
|---|---|---|---|
| per-ring half slopes, peak tape | cell SE ≥ 10× peak SE | 4.7× | **DEAD (void)**: the peak tape's own slowdown inflates every slope SE to ~0.02 |
| gap fit, peak tape | cell gap SE ≥ 10× | 17.8× at u = 1.2; **0 at u = 0.5** (the cell gap never moves) | **AMBER**: the tape has a cell-crossing sawtooth the size of the signal |
| **gap fit, centroid tape** | peak-gap SE ≥ 3× centroid-gap SE | **21×, 44× (u = 0.5); 20×, 106× (u = 1.2)** | **LIT** |

**Centroid gap growth rate** (gap units per unit time):

| pair | steps 0–10 | steps 10–20 | ratio | significance | gap 0 → 10 → 20 |
|---|---|---|---|---|---|
| u = 0.5 | 0.000610 | 0.000778 | **1.28** | 11σ, 13σ | 1.75000 → 1.75024 → 1.75058 |
| u = 1.2 | 0.00496 | 0.00957 | **1.93** | 11σ, 49σ | 1.38246 → 1.38442 → 1.38825 |

**Lone ring (centroid):** 0.489 → 0.394 per unit time, **−19%**. The peak tape said −45%; most of that was its sawtooth.

| call | result | stamp |
|---|---|---|
| Brief: steady if ratio in [0.7, 1.3], transient if < 0.5 | 1.28 and 1.93: the push **grows**, it does not fade | **transient DEAD; push real, LIT** |
| Mine: ratio in [0.7, 1.0] (strength decay shrinks it) | it grew | **DEAD** |
| Gap grows in both halves, ≥ 3σ | 11–49σ | **LIT** |
| Lone ring slows 2–10% | 19% | **DEAD on size** (sign LIT) |
| Brief's even-pair known-bad | vacuous (D ≡ 0 by construction), flagged before the run | **replaced** |

**Retraction (v0+27):** the peak-tape gap growth at u = 0.5 (1.7500 → 1.7557) was mostly sawtooth. The centroid tape gives **1.7500 → 1.7506, 10× smaller**. The sign stands; the size does not. At u = 1.2 the centroid tape already agreed with v0+23 (1.3825 → 1.3882).

**First-principles reading (AMBER):**
1. **On-axis induction can't make the split.** A ring's axial velocity field is **even** in z (the same at distance d ahead as behind). So the two rings plus their periodic images give both rings the *same* axial push, whatever the spacing.
2. **Radial induction is odd in z**, and it predicts the *leapfrog* sense. Behind a ring the flow converges, so the back ring should shrink and **speed up**. We see the back ring **slower**. Something else dominates.
3. **The push grows with time while the rings weaken.** That points at something that grows as the run goes on: the **wake** each ring leaves (fore-aft asymmetric) or the **wall's** reaction. It is not the release.

## v0+29 call (2026-12-08): why do they drift? Ring sizes (and strengths) from the saved tapes
**Flags, written first:**
1. **Part of the brief's call is already on disk.**
   - `pair_anal.out` (v0+23, u = 1.2) has the radii. From 0.409 the rings ended at back 0.4557, front 0.4730, lone 0.4666.
   - Back vs lone: **−0.0109**. Front vs lone: **+0.0065**.
   - That is the **leapfrog sense** (the back ring shrinks relative to the front), *opposite* to the brief's call "back grows, front shrinks".
   - So at u = 1.2 the brief's call is **DEAD before the run**. It is kept here for the record.
2. **Size can't explain the speeds there either.** For a thin ring, v ∝ (Γ/R)(ln(8R/a) − ¼). With a core a ≈ 0.2 and R ≈ 0.42, d ln v / d ln R ≈ **−0.6**.
   - Back 3.7% smaller than front → predicted ~2.3% **faster**.
   - Observed: 1.7% **slower** (0.4261 vs 0.4333).
   - So **radius is not the mechanism** at u = 1.2. The next suspect, read from the same tapes: **circulation Γ** (Σ ηs) and **impulse** (Σ ηs³) per ring. If the back ring has lost circulation to the front (wake handed forward), that would slow it.
3. **The brightest-cell tape has no sub-cell radius** (s is whole-cell, 0.125 steps), so it would read flat, not saw. To make the known-bad able to ring, I give it the same sub-cell parabola in s that it already has in z.

**Calls:**

| # | quantity | call |
|---|---|---|
| C1 | size split S = R_back − R_front at u = 0.5 | **negative** (leapfrog sense, like u = 1.2); end value in [−0.0035, −0.014] (half of u = 1.2's −0.0173, ×/÷ 2) |
| C2 | S grows with time | **\|S\| second-half slope > first-half slope**, at both u |
| C3 | size explains speed | **NO** at both u: the size split predicts the back ring faster, but it is slower |
| C4 | circulation | **back ring's Γ < front ring's Γ**, the gap opening with time; Γ_back/Γ_front at step 20 below 1 by more than at step 0 |
| KB1 | brightest-cell (sub-cell s) S noise | ≥ 3× the centroid S noise, else the centroid radius is no calmer |
| KB2 | boundary moved one cell toward the back ring | the centroid drift moves by **less than its own SE**, else P1 goes back to the bench |

**Cost:** two programs (centroid at the midpoint, centroid with the shifted boundary, lone, brightest-cell pair), about **6–7M**. That is above the brief's 3–6M because of the Γ/impulse readout and the shifted-boundary run.

## v0+29 result (2026-12-08)
**Runs:** `rad75.i13` 3.66M + `rad12.i13` 3.66M = **7.3M VM steps**.
- Each program tracks four tapes: the centroid pair at the midpoint, the centroid pair with the boundary moved, the lone ring, and the brightest-cell pair with sub-cell z and s.
- The u = 1.2 midpoint radii reproduce v0+23 (back 0.4557, front 0.4730).

| # | call | u = 0.5 | u = 1.2 | stamp |
|---|---|---|---|---|
| brief | back ring grows, front shrinks | back −0.0023, front +0.0013 vs lone | back −0.0109, front +0.0065 | **DEAD** (both pairs; leapfrog sense) |
| C1 | S_20 in [−0.0035, −0.014] | **−0.0036** | −0.0173 | **LIT** (just inside) |
| C2 | \|S\| grows faster in 2nd half | slope 0.0052 → 0.0036 | 0.0205 → 0.0207 | **DEAD**: the size split grows steadily or slows; it does not accelerate like the drift |
| C3 | size can't explain speed | size predicts back +0.26% faster; observed −0.19% | +1.16% predicted; −1.79% observed | **LIT** (the call was "no") |
| C4 | back ring's Γ falls behind the front's | Γ_b/Γ_f 1 → 0.9988 → **0.991** | 1.0014 → 0.976 → **0.958** | **LIT** |
| KB1 | brightest-cell S noise ≥ 3× centroid | 4.5×, **2.8×** | 86×, 26× | **LIT** at u = 1.2; **AMBER** at u = 0.5 (2nd half just under the bar) |
| KB2 | moving the boundary one cell changes the drift by < 1 SE | **−2.7σ, +13σ** | **−4.6σ, +9.4σ** | **FAILED → P1 back on the bench** |

**Size + strength together (AMBER, crude: three-sample means, thin-ring law with a = 0.2):**
- v ∝ Γ, so the circulation deficit alone gives about −0.34% at u = 0.5 and −2.15% at u = 1.2. The size effect adds +0.26% and +1.16%.
- Net: about **−0.08%** (observed −0.19%) and **−1.0%** (observed −1.8%).
- So the two together get **the sign right and about half the size.**

**What the failed confound check means:**
- Moving where the field is cut into "back ring" and "front ring" changes the second-half drift by **2×** (0.00078 → 0.00159 at u = 0.5).
- It also moves the circulation split: Γ_b/Γ_f at step 20 goes 0.958 → 0.934 at u = 1.2.
- So there is **vorticity lying between the rings** (wake), and how it is assigned sets much of the drift's **size and growth**.
- **The sign survives the cut:** the gap grows in every half, with either boundary.
- **v0+28's "it grows, so it's not a transient" rested on the midpoint cut. That is downgraded to AMBER, unresolved.**

**Bookkeeping error (mine, ornament line):** `G_PAIR_20_VS_0` divides by 2 once too often. It reads 0.42; the true value is 0.84, the same as the lone ring's 0.842. Not used in any stamp.

## v0+30 call (2026-12-08): rings without the wake. Dense-core tracker on the saved tapes
**Definitions, flagged:**
1. **"Half the ring's own peak"** means a cell counts for ring X only if it is nearest X (with the boundary shift) **and** its ω = s·η ≥ ½ × X's peak ω in that snapshot. The peak is found among X's cells, and the peak cell sits far from any boundary.
2. **Core thickness from a cut core.** Cutting at half max truncates the second moment. For a Gaussian core ω ∝ exp(−r²/2σ²), the half-max-truncated mean ⟨r²⟩ = 2σ²·[1 − ½(1 + ln 2)]/½ = **0.614 σ²**, so **σ = √(⟨r²⟩ / 0.614)**. Here ⟨r²⟩ = var_s + var_z, weighted by ω.
3. **Speed law (thin Gaussian-core ring):** v ∝ (Γ/R)(ln(8R/σ) − 0.558), with k = 1/(ln(8R/σ) − 0.558). So δv/v = δΓ/Γ + (k − 1)·δR/R − k·δσ/σ, averaged over all 21 steps. The logarithm is computed in the house language.
4. **"Both ways":** the boundary moved one cell toward the back ring and one cell toward the front (dl = ±0.25).
5. **The brief's known-bad** (threshold 0 reproduces v0+29's boundary sensitivity) is a **regression check**. Same field, same cut, so it must give +9.4σ at u = 1.2 in the 2nd half. It can make noise, so it stands.
6. **NEW guard against a hollow pass:** the cut lets whole cells blink in and out of the core, which brings back cell-hop jumps. If the core-drift SE is **> 3×** the full-centroid SE (5.6e-5, 6.1e-5 at u = 0.5; 4.4e-4, 2.0e-4 at u = 1.2), then a "boundary changes it < 1 SE" pass is hollow and is stamped AMBER, not LIT.

**Calls:**

| # | call |
|---|---|
| D1 | core gap grows in both halves at both u; each ±1-cell shift changes each half's drift by < 1 SE |
| D2 | core-only \|1 − Γ_b/Γ_f\| at step 20 < full-split value (0.009, 0.042) |
| D3 | predicted / measured speed split ≥ 0.75 at both u |
| KB | threshold 0, shift +1 cell, u = 1.2, 2nd half: ≥ 5σ (expect 9.4σ) |
| G6 | core-drift SE ≤ 3× full-centroid SE |
| mine | **I expect G6 to fail at u = 0.5** (the drift there is tiny and the core is ~3×3 cells), making D1 there hollow. At u = 1.2 I expect D1 to hold. |

**Cost (re-estimated, flagged):**
- Per pair: core tracks at 3 boundary positions (~1.4M each, since peaks are found every step); full tracks at the midpoint and +1 cell (~0.7M each); the lone ring in both modes.
- **About 13M in total, over the brief's 8–10M.** The overrun is the per-step peak search.

## v0+30 result (2026-12-08)
**Runs:**

| program | VM steps | notes |
|---|---|---|
| `core75` | 6.06M | |
| `core12` | 5.14M | |
| `reg12` | 3.00M | regression known-bad |
| cost probes | 3.18M | |
| two first attempts | **16M, waste** | hit the 8M VM cap with no output: my 16-accumulator sums cost 1.5–1.7M per track, not the ~0.7M I'd assumed |
| **total** | **≈ 33.4M** | **3× the brief's 8–10M** |

| # | call | u = 0.5 | u = 1.2 | stamp |
|---|---|---|---|---|
| KB | threshold 0 reproduces v0+29 (≥ 5σ) | — | **+9.43σ; drift and SE identical to v0+28 (difference 0)** | **LIT** |
| D1a | ±1-cell boundary shift moves the core drift < 1 SE | **0.000 both ways, both halves** | **0.000** | **LIT**: no core cell is ever near a boundary, so v0+29's boundary sensitivity was **entirely wake cells** |
| G6 | core-drift SE ≤ 3× full-centroid SE | **79×, 210×** | **48×, 203×** | **FAILED** at both u (I called u = 0.5 only), so D1a is LIT on the boundary but **hollow on size** |
| D1b | core gap grows in both halves | 0.0022 ± 0.0044, 0.0045 ± 0.0127 (0.5σ, 0.4σ) | 0.046 ± 0.021, 0.057 ± 0.040 (2.2σ, 1.4σ) | **AMBER**: sign not resolved at u = 0.5, weak at u = 1.2 |
| D2 | core \|1 − Γ_b/Γ_f\| < full split | 0.0091 vs 0.0090 (×1.01) | **1.0326**, sign flipped, vs 0.958 (×0.78) | **DEAD at u = 0.5; at u = 1.2 the core says the back ring is STRONGER** |
| D3 | size + Γ + σ predicts ≥ 75% of the core speed split | −0.35% / −0.96% = **0.37** | −0.20% / −5.0% = **0.04** | **DEAD** (the core speeds themselves carry the blink noise) |

**Core sizes (u = 0.5):**
- Gaussian core σ = 0.304 → 0.286 over the run (back and front differ by < 0.001). The lone ring is the same.
- Core R ≈ 0.40 (full centroid: 0.46).
- k = 1/(ln(8R/σ) − 0.558) ≈ 0.54.
- Check: lnf(e) = 1.

**Reading:**
1. **The boundary problem is solved and a noise problem replaces it.** A half-peak core about 2.4 cells wide on this grid gains and loses whole cells from step to step. Its centroid jumps by fractions of a cell, which is 50–200× the drift we're trying to size.
2. **P2 (back ring weaker) is retracted at u = 1.2.** The full split's 4% Γ deficit was wake assigned to the back ring. Inside the cores the back ring holds 3% *more* circulation. At u = 0.5 core and full agree (−0.9%), but it's small.
3. **The decision rule's two branches both half-apply:** the core is boundary-proof, but it can't size the drift. By the CONTINUANCE rule I take the honest branch: **on this grid the rings cannot be separated from their wake finely enough to size the drift. The two-ring thread closes as "direction only".**
   - **Direction:** the full-centroid gap grows in every half, under the midpoint cut and with the line moved either way (v0+29).
   - **Size, growth, mechanism:** unresolved on this grid.
4. **What would resolve it** is a finer grid (M = 14 rather than 7), not a wider pipe. That means 4× the cells and half the time step: about **8× the cost, ~500M per pair run**. Not recommended unless the question becomes worth that.

## v0+31 call (2026-12-08): does the thin-ring speed law predict ONE lone ring's slowdown? Saved tapes only
**Flags, written first:**
1. **The brief's "core thickening adds the rest" is contradicted on disk.** The lone ring's core σ goes **0.3035 → 0.2859** (v0+30): it **thins**. In v ∝ (Γ/R)(ln(8R/σ) − 0.558), a thinner core makes the ring *faster*. So σ works **against** the slowdown here.
2. **Compare like with like.** The measured −19% is a **half-window ratio** of fitted speeds (steps 0–10: 0.4888; steps 10–20: 0.3942; ratio 0.806), not v(20)/v(0). The law is averaged the same way: mean of law(t) over steps 10–20 ÷ mean over steps 0–10.
3. **The law is for a ring in open space.** Our ring is in a periodic pipe with its wall at 2.4 ring radii. The wall's image vorticity slows a ring more as it grows toward the wall (R: 0.409 → 0.467). That is outside the law, so **I expect the law to under-predict the slowdown.**
4. **Which R and Γ?** Two variants, both reported:
   - **V1 (whole ring):** Γ = Σω, R = impulse-weighted mean radius, σ from the core;
   - **V2 (dense core):** Γ, R and σ all from the half-peak core.

**My arithmetic before the run** (half-means from the saved end-points, linear in t):
- Γ ratio ≈ 0.917; 1/R ≈ 0.938 (whole-ring R); ln-term ratio ≈ +1.058 (R up, σ down).
- **V1 ≈ 0.91, i.e. −9%** against −19% measured.

| # | call |
|---|---|
| L1 (brief) | law within ±25% of the measured slowdown → **I call DEAD** |
| L2 (mine) | law captures **35–55%** of the slowdown (V1); V2 less, about 30–45% |
| L3 (brief) | if the law captures < 50%, split explanations built on it are withdrawn. **I expect this to trigger, at the margin.** |
| L4 | of the slowdown the law does predict, the Γ loss is the largest share; R growth second; σ thinning **opposes** both |
| KB1 (brief's, re-aimed) | σ frozen at its start value: the prediction must move by the σ term itself, **≥ 0.5 points, toward more slowdown** (because thinning was speeding it up). If it moves < 0.5 points, σ is invisible to this test. |
| KB2 (added) | Γ frozen: the prediction must lose **≥ 5 points** of slowdown; Γ is the term the whole call rests on |

**Cost:** price one lone track first; expect ~1.5M per track × 2 (core and whole), so **about 3M**. That's above the brief's 2M, because my track sums cost more than its estimate assumed.

## v0+31 result (2026-12-08)
**Runs:**

| run | VM steps |
|---|---|
| probe (one lone core track) | 0.93M |
| `law.i13` (core + whole tracks, law, known-bads, decomposition) | 2.34M |
| `law_core_se.i13` (core-speed noise) | 0.94M |
| **total** | **4.2M** (call: ~3M; the noise run was added after the core result came in) |

The whole-ring speeds reproduce v0+28 exactly (difference 0, 0).

| # | call | result | stamp |
|---|---|---|---|
| L1 (brief) | law within ±25% of the measured slowdown | law −8.3% vs measured −19.4% | **DEAD** |
| L2 (mine) | V1 captures 35–55% | **42.7%** | **LIT** |
| — | V2 30–45% | V2 (core Γ, core R) predicts −18.9%, which is **97%** of the *whole-ring* measurement. That pairs core-law with whole-measure; like-for-like (core-measured) it is far off (next row). | **DEAD** as called |
| L3 (brief) | if < 50%: withdraw split explanations built on the law | 43% | **TRIGGERED** |
| L4 | Γ loss largest; R growth second; σ thinning opposes | log shares: Γ **−0.086**, 1/R **−0.066**, ln-term **+0.065** (opposes); total law −0.086 vs measured −0.215 | **LIT** |
| KB1 | σ frozen moves the prediction ≥ 0.5 points toward more slowdown | **2.8 points** | **LIT** |
| KB2 | Γ frozen loses ≥ 5 points | **8.2 points** | **LIT** |

**The surprise (AMBER):**
- Measured by its **dense core**, the lone ring **barely slows**: half-speeds 0.466 → 0.464, ratio **0.996 ± 0.094**.
- The whole-ring ratio 0.806 is **2.0σ** from that.
- Possible reading: part of the whole ring's 19% "slowdown" is **trailing wake pulling its centroid back**, not the ring slowing.
- The core tape's blink noise (v0+30) keeps this at 2σ: unresolved.

**What is withdrawn (L3):**
- v0+29's "size + circulation explains about half the speed split";
- v0+30's D3 percentages (37%, 4%).

Both rested on a law that explains only **43%** of one ring's own slowdown on this grid, and whose slowdown is itself in question. The numbers stay as measurements; **their reading as explanations is withdrawn.** The thin-ring law is not a usable instrument on this grid (M = 7, core ≈ 2.4 cells) until something checks it at finer resolution.

## v0+32 call (2026-12-08): does the ring slow, or only its wake? Soft-weighted centroids on the saved lone-ring tape
**Flags, written first:**
1. **Even powers count the wrong-signed swirl as heart.** The lone-ring tape has **832 of 4,704 cell values negative** (down to η = −1.08). ω² and ω⁴ would turn them positive and weight them. So for p > 1 the weight is **max(ω, 0)^p**.
2. **Keep the whole-ring weight's s² factor.** The whole-ring centroid weights cells by ω·s² (impulse). The soft weights are **w = s²·max(ω,0)^p**, so the ladder differs from the whole ring only in p.
   - **p = 1 is run signed** (w = s²·ω), so it must reproduce the whole-ring ratio 0.806 **exactly**. The brief's "within 0.05" becomes an exact regression.
3. **Half-window SEs include curvature.** A decelerating ring is not a straight line inside each half, so the slope SE counts curvature as noise. That makes "SE ≤ 3× whole SE" a comparison between two curvature-inflated SEs. Both are printed; the call stands as written.
4. **One rung added, p = 8,** to see whether the ratio levels off. If the rise with p keeps going, there is no clean "ring" value; if it plateaus, the plateau is the ring.

**Calls:**

| # | call |
|---|---|
| W1 (brief) | p = 4 ratio in [0.93, 1.00], with SE ≤ 3× the whole-ring SE |
| W2 | p = 1 (signed) reproduces 0.806414966 exactly (regression) |
| W3 (brief) | ratio rises steadily with p (1 < 2 < 4) |
| W4 (mine) | p = 4 and p = 8 agree within their SEs (a plateau = the ring's own speed ratio), and the plateau is **≥ 0.93** |
| KB | p = 1 and p = 4 differ by more than their SEs combined; if not, the weighting can't see the wake |
| grave | p = 4 below 0.90: the ring really slows, and "the shadow" (v0+31 AMBER) goes to the graveyard |

**Cost:** price one track first; expect four tracks at ~0.8M each, **about 3.2M**.

## v0+32 result (2026-12-08)
**Runs:** probe 0.72M + `soft.i13` 2.79M = **3.5M** (call: ~3.2M).

| p | half-window speed ratio | SE | first-half speed |
|---|---|---|---|
| 1 (signed = whole ring) | **0.8064** (regression: difference **0**) | 0.0114 | 0.489 |
| 2 | **0.9737** | 0.0078 | — |
| 4 | **0.9655** | 0.0071 | 0.515 |
| 8 | 0.8693 | 0.0101 | **0.589** (brightest-cell tape, v0+25: 0.587) |

| # | call | result | stamp |
|---|---|---|---|
| W1 (brief) | p = 4 in [0.93, 1.00], SE ≤ 3× whole | 0.966; SE **0.62×** whole | **LIT** |
| W2 | p = 1 reproduces whole-ring exactly | difference 0 | **LIT** |
| W3 (brief) | ratio rises steadily with p | rises 1→2, then **falls**: 0.974, 0.966, 0.869 | **DEAD** |
| W4 (mine) | p = 4 and p = 8 plateau ≥ 0.93 | p8 − p4 = **−7.8σ** | **DEAD** |
| KB | p = 4 vs p = 1 > combined SE | **11.9σ** | **LIT** |
| grave | p = 4 below 0.90 buries the shadow | 0.966 | **not buried** |

**Reading:**
1. **The shadow is real (LIT).** Weighted toward its heart (p = 2 and p = 4, which agree to 0.8σ), the lone ring slows **about 3%** between halves. The whole-ring centroid slows **19%**, so **~85% of the "slowdown" is the trailing wake dragging the impulse-weighted centroid back.** By step 20 that centroid sits **0.087 behind** the heart, about 0.7 of a cell. This resolves v0+31's 2σ AMBER: the hard core's 0.996 ± 0.094 was right, only noisy.
2. **There is a window, not a plateau (AMBER on the cause).** Low p counts the wake (bias); high p collapses onto the brightest cell and inherits the cell-hop bias (v0+28). At p = 8 the first-half speed, 0.589, is the brightest-cell tape's 0.587. The usable weights sit at **p ≈ 2–4**: the bias–variance rule of v0+30, now with a sweet spot.
3. **The speed law fails in both directions.** v0+31 found it explains 43% of a slowdown that is mostly wake. Against the ring's own slowdown (~3%), its −8.3% **over**-predicts about 2.5×. Neither comparison is like-for-like, because the law's Γ and R also carry wake. The law stays withdrawn.
4. **Instrument rule:** for "where is the ring", use the soft centroid s²·max(ω,0)^p with **p = 2–4**. Report both p = 2 and p = 4: their agreement is the check that the window exists for that run.

**Correction (v0+32, same day):** the brightest-cell figure 0.587 is that tape's **whole-run** speed (`peak75.out` V_LONE_PEAK). It was set beside p = 8's **first-half** speed (0.589), which is not like-for-like. p = 8's whole-run speed was not printed. "p = 8 collapses onto the brightest cell" is therefore **AMBER (suggestive)**, not shown. The p = 2–4 window and the shadow do not depend on it.

**Correction 2 (v0+32, same day):** "by step 20 that centroid sits 0.087 behind the heart" measured the lag against the **p = 8** centroid (`LAG_P1_BEHIND_P8_AT_20`), which is the AMBER rung, not against p = 2–4. The p = 2–4 lag was not printed. The 0.087 figure is the lag behind the p = 8 point only.

## v0+33 call (2026-12-08): the two-ring drift, re-measured with the heart ruler (p = 2/4)
**Flags, written first:**
1. **"Vanishes" needs a number.** It means: at p = 4, |drift| < 1 SE in **both halves at both spacings**. Anything in between is AMBER, not a burial.
2. **The regressions are exact, not approximate.** The pair ruler at p = 1 uses the same weight (s²·ω, signed) and the same nearest-centre split as v0+28/29. So:
   - p = 1 at the midpoint must reproduce v0+28's drifts **to the digit** (u = 0.5: 0.0006098, 0.0007782; u = 1.2: 0.004961, 0.009570);
   - p = 1 with the line moved +1 cell must reproduce v0+29's **+9.43σ** (u = 1.2, 2nd half). That is the known-bad.
3. **Built-in window check (upgrade):** every program prints `AGREE_P2_P4`. It is 1 if |p2 − p4| ≤ 2·√(SE₂² + SE₄²) for each quantity, else 0, plus a `WINDOW_REFUSED` count. A refused window means the p = 2/4 answer is not reported as the ring's.
4. **Lone-ring upgrades, in a separate program (`soft2.i13`):**
   - lag of the whole-ring centroid behind the **p = 2 and p = 4** points;
   - p = 8's **whole-run** speed against the brightest-cell tape's 0.5871 (like-for-like at last);
   - the same agreement check.

**Calls:**

| # | call |
|---|---|
| R1 | p = 1 midpoint reproduces v0+28 drifts exactly (both pairs, both halves) |
| KB | p = 1, +1 cell, u = 1.2 2nd half: **+9.43σ** reproduced |
| D1 (brief) | p = 2 and p = 4: gap grows in both halves at both spacings; p2/p4 agree |
| D2 (brief) | ±1-cell shift moves the p = 4 drift < 1 SE |
| D3 (brief) | p = 4 drift < p = 1 drift |
| grave | p = 4 drift < 1 SE everywhere → P1's direction goes to the graveyard |
| **mine** | D2 **LIT** (wake carries little weight at p = 4). D1 **direction survives at u = 1.2, unresolved at u = 0.5** (its p = 1 drift is only 0.0006–0.0008, and the heart ruler's noise on a pair will likely be ≥ that) |
| lone: lag | p = 2 and p = 4 lags at step 20 agree within 20% of each other; both ≥ 0.05 |
| lone: p8 | whole-run speed within 0.01 of 0.5871 (if not, "p = 8 copies the brightest cell" goes DEAD) |

**Cost:** price one pair track first. Expected:
- u = 0.5: 5 tracks (~4M);
- u = 1.2: 6 tracks (~4.8M);
- lone: 4 tracks (~2.8M).
- **About 11.6M**, ~3.6M above the brief's 8M because of the lone upgrades. Flagged.

## v0+33 result (2026-12-08)
**Runs:**

| run | VM steps |
|---|---|
| probe | 1.16M |
| heart75a / 75b | 1.96M / 3.47M |
| heart12a / 12b | 2.85M / 3.46M |
| combine | 0.02M |
| soft2 (lone) | 2.78M |
| **total** | **15.7M** (call: 11.6M; a pair track costs 1.16M, not 0.8M; flagged when priced) |

**Gap growth rate (front − back) per half, by ruler:**

| pair, half | p = 1 (whole) | p = 2 | p = 4 | p2/p4 agree? |
|---|---|---|---|---|
| u = 0.5, 1st | 0.00061 ± 0.00006 | 0.00192 ± 0.00013 | 0.00197 ± 0.00022 | **yes** (0.2σ) |
| u = 0.5, 2nd | 0.00078 ± 0.00006 | 0.00368 ± 0.00005 | 0.00586 ± 0.00012 | **no** (17σ) |
| u = 1.2, 1st | 0.00496 ± 0.00044 | 0.00693 ± 0.00123 | **−0.00217 ± 0.00183** | **no** (4.1σ) |
| u = 1.2, 2nd | 0.00957 ± 0.00020 | 0.02462 ± 0.00052 | 0.03150 ± 0.00117 | **no** (5.4σ) |

| # | call | result | stamp |
|---|---|---|---|
| R1 | p = 1 reproduces v0+28 exactly | differences **0, 0, 0, 0** | **LIT** |
| KB | p = 1, +1 cell, reproduces +9.43σ | **9.427159…, difference 0** | **LIT** |
| D1 (brief) | p2 and p4: gap grows everywhere; p2/p4 agree | grows in **7 of 8** (the 8th, p4 u = 1.2 1st half, is −1.2σ: no sign either way); **window refused 3 of 4** | **direction LIT, agreement DEAD** |
| D2 (brief) | ±1-cell shift moves the p4 drift < 1 SE | largest move **0.35σ** | **LIT** |
| D3 (brief) | p4 drift < p1 drift | p4 is **larger** by 6–39σ in 3 halves (smaller by 3.8σ in u = 1.2 1st) | **DEAD** |
| grave | p4 < 1 SE everywhere | 9–50σ at u = 0.5 | **not buried** |
| mine | D2 LIT; direction survives at u = 1.2, unresolved at u = 0.5 | u = 0.5 resolved strongly (9–67σ); u = 1.2 1st half at p4 unresolved | **half right** |
| lone: lag | p2 and p4 lags within 20%, both ≥ 0.05 | 0.017 vs 0.053 (68% apart) | **DEAD** |
| lone: p8 | whole-run speed within 0.01 of the brightest-cell 0.5871 | **0.5420** (−0.045) | **DEAD: "p = 8 copies the brightest cell" goes to the graveyard** |
| lone: window | p2/p4 speed ratios agree | agree (built-in check = 1) | **LIT** |

**Reading:**
1. **P1's direction is now LIT.** Across three rulers (p = 1, 2, 4), two spacings, both halves and three boundary positions, the gap grows wherever the sign is resolved (11 of 12 ruler–half cells; the 12th is −1.2σ). The heart rulers don't care where the line is (≤ 0.35σ).
2. **The wake was hiding the drift, not making it.** Wake-free rulers give drifts **2–6× larger** than the whole-cloud centroid.
3. **P1's size has no ruler-free value on this grid.** A lone ring's position depends on p: the heart points sit 0.017 (p = 2), 0.053 (p = 4) and 0.087 (p = 8) ahead of the whole-ring centroid. The core's vorticity is **skewed fore–aft**, so "where the ring is" depends on how you weight it. Speeds survive this (the lone p2/p4 speed ratios agree); for the pair, the skew evolves differently for the two rings, and p2/p4 drifts disagree in 3 of 4 halves.
4. **Rule:** speeds can be read with p = 2/4 if the built-in window check passes. **Gaps and positions must name their ruler.** No single number is "the" gap drift here.

**Glossary (v0+35, appended):** from here on, READMEs say **"ruler p"** for the centroid weight s²·max(ω,0)^p (ruler 1 = the whole-ring centroid, signed). Ads say **"weight power p"**. Earlier blocks keep their wording (freeze rule).
**Loud refusal (v0+35):** `run_loud.py` puts a `!!! WINDOW REFUSED` / `!!! WINDOW OK` banner as the first line of any .out whose program prints WINDOW_REFUSED or AGREE_*. Applied to `heart_combine.out` (re-run, 18k steps) and `soft2.out` (wrapped, not re-run). **Skew helper** `skew(T2, T4, n, ring)` added to `pair_head75/12.i13`; not yet run (needs pair tracks, ~4.6M).

**Concept correction (2026-12-08, from circulation v1 addendum):** the vortex in every run here is `INIT_RING(K=3, a=0.6)`, a **swirling Hill's spherical vortex** (a ball of vorticity centred on the axis), not a ring with a hole. "R" in these blocks is the impulse-weighted mean radius of its vorticity. The two-vortex runs are two such balls on one axis. Measurements stand; ring vocabulary is retained in earlier blocks under the freeze rule.

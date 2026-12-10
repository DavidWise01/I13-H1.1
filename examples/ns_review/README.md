# ns_review — everything Navier–Stokes in the owner's history

## v0 · 2026-12-09 · the review (frozen at v0; later material is appended as v0+n)

Scope as asked: the full DavidWise01 Git history and 0root.ai, for anything Navier–Stokes. Method:

- GitHub code search, repository search and commit search for `navier` and `stokes` under `user:DavidWise01`.
- The file list of every hit commit, and a read of each file that makes a claim.
- 0root.ai home page and `/llms.txt`, plus THE INDEX (`ud0/the-index.html`, all four 100k-character parts).
- This repo's own threads, through `machina/prior.py`.

### Ambiguity, flagged and decided (CONTINUANCE)

"Everything Navier–Stokes" could mean pages that name the equation, or every fluid-flow computation. I take the wide reading.
The axisymmetric solver threads in this repo are Navier–Stokes work even where they never say the name, so they are listed.

### Inventory

| # | when | where | what it is | what it claims | review stamp |
|---|---|---|---|---|---|
| 1 | 2026-08-11 | ud0 `world2/the-navier-stokes.html` (+9 sister spheres: Bernoulli, continuity, Reynolds, Poiseuille, Stokes drag, vorticity, drag equation, Kutta–Joukowski, terminal velocity) | OCHO red/blue sphere. The engine checks plane Poiseuille, the Euler and Stokes limits, and that convection is quadratic. | Residual G + μv″ "vanishes to 1e-9 at every y". The WALL panel says plainly that this verifies one known solution, not NS in general. | **LIT, one fault.** Measured in Node: the self-check point gives 1.69e-10, so it passes. Over the sliders, 6 of 20,280 settings show a correct solution as **UNBALANCED** (e.g. μ = 0.15, G = 3.4, H = 1.4 → 1.12e-9). Cause: a fixed 1e-9 tolerance against rounding that grows as ε·v_max/h². A false alarm, not a false pass. |
| 2 | 2026-08-22 → now | this repo, `navier_stokes/` | 2D periodic NS in vorticity–streamfunction form, all in I-13. Arakawa Jacobian, a spectral Poisson solve in I-13, Heun stepping. | Taylor–Green hits its own discrete closed form to 1e-15. Error ratio 3.95 from 8 to 16 points. dE/dt = −2νZ to 8.8e-5. | **LIT** (its own tables). |
| 3 | 2026-08 → 12 | this repo: `swirl_ring`, `ring_wide`, `keep_spinning`, `wake`, `circulation`, `casimir`, `psi_mms`, `visc_mms`, `helicity`, `ring_tilt`, `ring_melt` | Axisymmetric NS with swirl (η = ω_φ/s, G = s·u_φ). An exact energy budget on the grid, measured orders, exact quadratic invariants. | See each thread. | **LIT** (bound). swirl_ring's "Not done here: Hill's vortex decaying under viscosity" was later done by ring_wide and keep_spinning, so that note is stale (reported here, not edited). |
| 4 | 2026-10-08 | oasis `audits/` (3 files) | Audits of the OpenAI forced-blowup release: the core/annulus figures, a test of a proposed six-hop "relay", and a cross-reference of the time-distillation clocks. | "AXIAL OUTFLOW CONFIRMED / GEOMETRIC-FAILURE CLAIM UNPROVEN". Relay: 3 of 6 surfaces found, 0 of 5 edges proven. "OpenAI use of DavidWise01 design: NOT ESTABLISHED." | **LIT as audits.** They keep observed and unproven apart. One physics note in them is right and worth keeping: a uniform conservative body force can be absorbed into the pressure gradient. |
| 5 | 2026-10-16 | mayhem `spheres/stokes/` (24 pages + index) | Everything named Stokes: Kelvin–Stokes and generalized Stokes theorems, Stokes drag, Stokes flow, Stokes shift and parameters, Millikan, the Millennium Prize page, the Navier–Stokes page. | "numeric identities proved on load". | **AMBER**: inventoried; I did not open the pages. Most are not fluid mechanics, which is a name collision, not a fault. |
| 6 | 2026-10-27 | toph-cortex `research/navier-stokes-scientificamerican-20261027.json` | A provenance record for news coverage. | Four claims kept apart: a public report, an attributed allegation, an attributed denial, and NOT_ESTABLISHED for "a hash or commit proves priority". `content_sha256: null`, by design. | **LIT as a record.** It refuses to fake a digest. |
| 7 | 2026-11-20 | convergence `evidence/candidates/` (2 files + INDEX) | Records of the Alpöge–Buckmaster unforced-blowup claim and the same-day cluster. | The repository was observed. The mathematics is UNKNOWN. A full reproduction is NOT_ESTABLISHED (certificate absent, Lean patch not rebuilt). | **LIT as a record.** |
| 8 | 2026-12-05 | mayhem `spheres/navier-stokes/` (14 sheets, "braces, boxes, rings") | Live JS solvers with self-checks. Opened: Taylor–Green. Its checks include Poiseuille flux Gh³/12μ, the impulsive plate (erfc, thickness ∝ √t), a projection to zero divergence, d'Alembert drag 0 (top speed 2U), Taylor–Green e^(−2νt), and dE/dt = −2νZ. | Taylor–Green at t = 2, ν = 0.1, N = 32: amplitude 0.670320 against e^(−0.4) = 0.670320. Claiming e^(−νt) is caught. | **LIT on first principles.** The vorticity is 2 sin x sin y, an eigenfunction of −Δ with eigenvalue 2, so it decays as e^(−2νt), and e^(−0.4) = 0.670320. The other 13 are inventoried, not opened (AMBER). |
| 9 | 2026-12-06 | ud0 `world5/` (13 pictures + `outside-stokes.html` critic, 14 jpgs, 14 seals) | "World V: navier stokes, six terms, the water ring, six rooms, critic outside." The six terms appear as plain-word pictures: time change, carrying, pressure, smear, shove, quiet room. | The critic page says the set is "not a census and not a solution", that "nothing here was measured in a fluid", and keeps the same four report categories as #6. | **LIT as honest labelling.** The water ring's check is a walk on 8 marks, and the page says so. Hidden fail banners read as "FAILED" in a text-only fetch; the script passes. |
| 10 | 0root.ai | home page, `/llms.txt` | — | No line mentions Navier, Stokes or fluid. | Recorded. |
| 11 | THE INDEX | `ud0/the-index.html` (331,585 characters) | — | It lists the 10 World II fluid spheres and the Vortex Ring (TOROIDAL). World V shows **31** spheres, none of the Stokes set. | **AMBER — index lag.** The 14 World V Stokes pages (2026-12-06) are not in THE INDEX. The mayhem sheets aren't either, which may be by design: mayhem sits outside the palindrome. |

The search also found nothing outside these: 0 repositories are named for it, and code search indexes only toph-cortex.

### What the history says, taken together

1. **The equation itself:** three independent implementations exist.
   - World II: a JavaScript finite-difference check of one exact solution.
   - mayhem: JavaScript pseudo-spectral solvers.
   - This repo: I-13 finite differences in 2D periodic and axisymmetric-with-swirl form.
   - Where they overlap (Taylor–Green, dE/dt = −2νZ), they agree with first principles.
2. **The prize question:** every record keeps observation and proof apart. None of them claims a solution, and none claims priority. The World V critic page and the toph-cortex record use the same four categories.
3. **The gap:** nothing in the history tests a property of the 3D-type (axisymmetric with swirl) flow that the blowup question turns on. The tape already exists for it.

### STOP-FLAG-INFORM (concepts)

- **"six terms"** (World V). The incompressible momentum equation has **four** terms (time change, convection, pressure gradient, viscous diffusion), plus a forcing term when there is one, plus the constraint ∇·u = 0. "Six" counts the forcing and the constraint as terms; the quiet room is ∇·u = 0. That is a constraint, not a term of the momentum balance. The right word is "four terms, one force, one constraint". The flag matters because the constraint is what makes the pressure non-local, so it behaves unlike the others.
- **"solved" for Navier–Stokes** (in outside coverage, which the records quote). The Clay problem has outcomes A–D. A forced blowup answers one of the disproof options (C/D, which allow a force). An **unforced** blowup is the version most read as decisive. The records already keep this apart. Use "claimed blowup (forced or unforced)", not "solved".
- **"ring" / "torroid"**. In this repo the "ring" is a swirling **Hill's spherical vortex**, a ball-shaped region with no hole. A ring with a hole is a **vortex ring** (THE INDEX's Vortex Ring sphere). The two have different topologies; flagged in earlier threads and repeated here.

### External status (named, detail held per the standing rule)

As of the search on this date:

- The 2026-09-08 forced result and the 2026-11-20 unforced claim are public, and coverage reports a credit dispute.
- I found no independent verification of the unforced claim.
- The repo's own records stand as written.

### Deviation

The Poiseuille numbers above were measured in Node, not I-13. They measure what a JavaScript page computes, so the page's own arithmetic had to be rerun as written. Recorded as a deviation from "compute in I-13".

### Recommendation pre-registered for v0+1 (not run)

**The swirl ceiling.** In axisymmetric viscous flow, G = s·u_φ obeys a maximum principle: the equation for G has advection and diffusion but no source. So max|G| over the domain can never rise.

- **Test:** compute max|G| for all 21 tape snapshots in I-13 (`keep_spinning/q_pair_L.json`, M = 7, NZ = 32). It must be non-increasing.
- **Guess (AMBER):** the central Jacobian is not monotone, so tiny overshoots of order 1e-4 relative are possible on the grid even though the continuum forbids them.
- **Known-bad:** the same snapshots in reverse time order must show increases.
- **prior.py:** "maximum principle", "swirl ceiling", "max|G|" and "Lamb-Oseen" have 0 hits outside this thread. keep_spinning recorded the peak swirl only at the start and end (0.771 → 0.195), so per-snapshot monotonicity is new.
- **Price:** about 21 × 224 values and one comparison chain, well under 1M VM steps, with no regeneration.

## v0 correction · 2026-12-09 (appended; v0 above is left as written)

- Row 2 is misdated. The table gives "2026-08-22 → now". `git log` shows `examples/navier_stokes/` entered this repo in **e181f9b on 2026-12-05**, with 192 lines added. The 2026-08-22 date belongs to the I13-H1.1 witness commit cited in the oasis cross-reference, a different thing; I conflated the two.
- Caught while building the ad's history chart, which had first used an estimated 900 lines for that bar. The chart now uses the measured 192, and this review commit's measured 71.

## v0+1 · 2026-12-09 · the swirl ceiling: pre-registration (written before any run)

**Physics at 0.** For axisymmetric flow, G = s·u_φ obeys G_t + (u·∇)G = ν(∂²_s − (1/s)∂_s + ∂²_z)G. The equation has no zeroth-order term and no source. With G = 0 on the axis and the wall, max G cannot rise and min G cannot fall: a **maximum principle**. In the solver this is the equation G_t = −J(ψ,G)/s + ν·e2(G).

**Contrast built in.** u_φ = G/s has no such principle. A parcel carried toward the axis keeps its G while its s shrinks, so u_φ grows (spin-up, the skater pulling in her arms). The ceiling binds G, not the swirl speed.

**Discrete caveat.** The carrying term is a central (Arakawa-type) Jacobian, which is not monotone. The grid can overshoot where the continuum cannot.

**Run.** One I-13 program reads the 21 tape snapshots (`keep_spinning/q_pair_L.json`, M = 7, NZ = 32, H = 0.125; G sits at offset MN), copied as literals by `ceiling.py`. It also runs a planted-spike known-bad. Admission control through `machina/launch.py`.

| call | statement | how judged |
|---|---|---|
| C1 | max G (G is ≥ 0 at the start) never rises from one snapshot to the next | LIT if all 20 steps are ≤ 0 |
| C2 (AMBER guess) | any rise is below 1e-4 of max G at the start | LIT/DEAD against the largest rise |
| C3 | min G never falls below its starting min | LIT if it holds at all 21 snapshots |
| C4 | known-bad 1: the same order played backwards shows rises at all 20 steps | must make noise |
| C5 | known-bad 2: +0.01 planted at one interior node of snapshot 10 is caught as a rise from 9 to 10 | must make noise |
| C6 (AMBER guess) | max u_φ = max G/s falls too, since friction outweighs spin-up here; ratio of end to start below 1 | measured; not covered by the principle |

**Price:** 21 × 3 scans of 224 nodes plus one spike scan, about 64 scans. helicity v4 cost about 8.6k steps per scan, so the projection is **0.65M**. Stop 1.5M, guard 0.5M.

### v0+1 deviation, pre-registered before the fix run (after the main run, 508,664 steps)

C5's known-bad stayed silent. The +0.01 went to node k = 3·NZ + 16, whose G is far below the snapshot's maximum, so the "spiked" max of snapshot 10 was unchanged (SPIKE10 = GX_10). That is a design fault in the known-bad, not evidence about the flow.

- **Rethink:** a spike tests the ceiling only if it lands on the top node.
- **Fix run C5b:** plant +0.01 at the argmax node of snapshot 10 (found inside I-13). It must give a rise from 9 to 10, since GX_9 − GX_10 = 0.0049 < 0.01.
- **Also measured:** G at the old spike node, to show why C5 missed.
- **Price:** snapshots 9 and 10 only, 4 scans, about 50k.

### v0+1 results · 2026-12-09 (main run 508,664 steps, 0.78× its price; fix run 51,493, 1.03×)

| call | measured | stamp |
|---|---|---|
| C1 max G never rises | 0 rises in 20 steps; 0.2774 → 0.1892 (×0.682) | **LIT** |
| C2 any rise < 1e-4 of the start | no rise; the smallest fall is −0.0021 (−0.77%) | **LIT** (holds trivially) |
| C3 min G never below its start (0) | falls to **−0.0025** at snapshot 5 (0.9% of max G), then recovers to −0.0010 by snapshot 20; below 0 at all 20 later snapshots | **DEAD** |
| C4 known-bad: backwards | rises at 20 of 20 steps | **LIT** (noise made) |
| C5 known-bad: spike at k = 3·NZ + 16 | silent: that node's G is 1.7e-5, so the max never moved | **DEAD** (design fault) |
| C5b spike at the top node of snapshot 10 | caught: 0.23607 > max at snapshot 9, 0.23094 | **LIT** |
| C6 max u_φ falls too | ×0.731 (0.740 → 0.541), less than G's ×0.682 | **LIT** |

The top of max G sits at node 72 at the start and node 75 at the end: the same radius (i = 2), moved three cells along z as the ball travels.

**Rethink on C3 (house rule after a failure).**

- My guess had the mechanism right (a non-monotone Jacobian) and the side and size wrong. I expected small overshoots of the max, about 1e-4. The grid held the max exactly and broke the min by 0.9%, about 90 times bigger.
- First principles say why. Hill's vortex has G ∝ ψ inside and 0 outside, so G has a kink at the edge of the ball. Central differences carry a kink with ripples (dispersion), and the ripple on the zero side goes negative. At the top, G is smooth, so there is nothing to ripple.
- Friction then smooths the undershoot: it is deepest at snapshot 5 and fades after.
- **Verdict:** the ceiling holds; the floor leaks. The negative swirl is a grid artifact, not physics. Any result that depends on the sign of G near the ball's edge (for example "counter-rotation appears") must be discounted.

Bound: NR1–NR10 (two DEAD), links N1–N5 (5/5), tamper known-bad caught (OK_NR1, OK_L_N1), seals S126–S131. RULEBOOK v0+62.

**Next, priced (not run):** where does the negative swirl sit? Map the sign of G on snapshot 5 (224 nodes, about 15k steps) and test the kink explanation. The undershoot should hug the ball's edge, the ψ = 0 contour, and not the axis or the wall.

## v0+2 · 2026-12-09 · where is the negative swirl? Pre-registration (written before any run)

**Ambiguity, flagged and decided (CONTINUANCE).** The brief offers two edges: the ψ = 0 contour (needs the ψ solve, about 2.3M) or the cheap route. I take the cheap route with a better edge than "where G = 0 at snapshot 0". The ball moves about 0.75 cells by snapshot 5, so a snapshot-0 edge would be off by most of a cell.

The edge used: the boundary of G's own support at snapshot 5, "inside" = G > 1e-3 × max G. First principles for why that is the ball: G is carried with the fluid (plus slow smearing), and it starts as G ∝ ψ inside the ball and 0 outside. The region where G > 0 is therefore the fluid that started inside, which is the ball. The ψ = 0 check stays priced for later.

**Flag on the brief's known-bad.** η is **not** under a maximum principle. Its equation has a source, the swirl-tilting term J(G, G/s²)/s, so negative η can be physical. A bigger η ripple would therefore be consistent with the kink story but cannot prove it.

I keep the η test as asked, labelled "consistent / inconsistent", and add a detector known-bad that must make noise. This follows RULEBOOK v0+62: plant where the detector looks.

**Detector known-bad.** −0.001 is planted (inside I-13) at the axis row, i = 0, j = 25, half a period from the ball. The band test must count it **outside** the 2-cell band, and the axis-row count must rise by 1.

**Calls (snapshot 5 unless stated; z is periodic, so "toward" uses the periodic difference):**

| call | statement |
|---|---|
| E1 | every node with G < 0 is within Chebyshev distance 2 of an inside node (NOUT = 0) |
| E2 | no node with G < 0 on the axis row (i = 0) or the wall row (i = 6) |
| E3 | the most negative node is 1 or 2 cells from the inside set (just outside the edge) |
| E4 | the most negative node is on the travel side: its j is ahead of the j of max G (dj > 0, periodic) |
| E5 | snapshot 0 has no G < 0 (control: the undershoot is made by the run, not the start) |
| E6 (consistency) | η's relative undershoot, min η / max η, is larger than G's (0.0025 / 0.25 ≈ 1%) |
| E7 (known-bad) | the planted axis node gives NOUT + 1 and NAX + 1 |

**Price, corrected before the run.** The brief's 15k left out the literals: 2 snapshots × 448 values × about 48 steps = 43k (RULEBOOK v0+57), plus about 25 neighbour reads per negative node and 3 full counting passes. Projection: **250k**. Stop 0.6M, guard 0.2M.

**Also emitted:** the sign map of G at snapshot 5, as per-row bit masks computed in I-13, printed by Python as characters only.

### v0+2 results · 2026-12-09 (359,013 steps, 1.44× the projection; under the 1.5× re-pricing line)

Sign map of G at snapshot 5. Rows are i = 0 (axis side) to 6 (wall side) and columns are j = 0..31 (z, periodic). `#` = inside the ball (G > 1e-3 max), `-` = G < 0, `.` = between. Computed in I-13 as bit masks; Python only turned the bits into characters.

```
i=0 ...-###########.................
i=1 ..--###########.................
i=2 -----##########...........------
i=3 ...---########..................
i=4 ....--#######.............-----.
i=5 -...--.#####................----
i=6 -...-.................-.....----
```

Max G sits at i = 2, j = 9. The ball travels toward larger j (max G moved from node 72 to node 75 over the run).

| call | measured | stamp |
|---|---|---|
| E1 every G < 0 within 2 cells of the ball | 38 negative nodes, **24** farther than 2 cells | **DEAD** |
| E2 none on the axis row or the wall row | axis 1, wall **7** | **DEAD** |
| E3 the most negative is just outside the edge | 1 cell (i = 2, j = 4), −0.00248 | **LIT** |
| E4 the most negative is on the travel side | **dj = −5**: behind the ball | **DEAD** |
| E5 none at snapshot 0 | 0 | **LIT** |
| E6 η undershoots more than G (consistency only; η has a source) | η −4.0% against G −1.0% | **LIT** (consistent) |
| E7 known-bad: planted axis node is caught | outside 24 → 25, axis 1 → 2 | **LIT** |

Only 6 of the 38 negative nodes are below −1e-3 × max G. Most of the far negatives are tiny.

**Read off the map (AMBER: not yet counted inside I-13).** Every `-` sits at j ≤ 5 or j ≥ 22, which is behind the ball (j = 22..31 is j = −10..−1 by periodicity). None sits in front, j = 10..21. The negative swirl is a **wake**.

**Rethink (house rule after a failure).** Two calls died, and both died the same way: I put the ripple at the front, and it trails.

- First principles for the trailing: a central second-order difference carries a wave of wavenumber k at speed c·sin(kh)/(kh). That is always slower than c, and the slowest are the shortest waves (kh → π gives speed → 0).
- The kink at the ball's edge sheds exactly those grid-scale ripples. They fall behind the ball and spread into a trailing wake, out to the wall rows.
- So the kink explanation survives (the deepest point is 1 cell from the edge, E3), but my geometry was wrong. **The source is at the edge; the leak is carried backward by the grid's slow short waves.** E1 and E2 failed because the wake has had five snapshots to stretch out.
- E6 is consistent with this, but because η's equation has a source, it can't prove it.

Bound: NR11–NR18 (three DEAD), links N6–N10 (10/10 in the chain). The tamper was caught (OK_L_N6, OK_L_N10). Seals S132–S135. RULEBOOK v0+63.

### v0+2 correction · 2026-12-09 (appended; the block above stays as written)

The AMBER read "every `-` is behind the ball, none in front" **does not hold**, and I withdraw it. The reason is reach.

- G's equation is local: J(ψ, G) and e2(G) both use only the 1-cell neighbours of G, so nonzero G can spread at most 1 cell per right-hand-side evaluation. Heun makes 2 evaluations per step, and the tape has 1 step per snapshot (t = 0 to 0.8 in 20 steps of 0.04). So by snapshot 5, a ripple can be at most 10 cells from where it was made.
- At snapshot 5 the ball spans about j = 4..14 in a periodic box of 32. j = 22..24 are 8–10 cells **ahead** of the front edge and 12–14 behind the rear edge, so they can only come from the front. The map has a `-` at (6, 22).
- j = 25..31 are within 10 cells of both edges, so the map can't say which side they came from.
- What stands, measured: the **deepest** negative is behind, 1 cell from the rear edge (E3, E4 as bound). What falls: "a wake with nothing in front". RULEBOOK v0+63's first bullet is corrected by an appended note.
- Dispersion still says something, but it's subtler than I wrote. For second-order central differences, the group velocity is c·cos(kh). It is **negative** for kh > π/2, so grid-scale ripples travel against the carrying flow. Which way that sends them depends on the local flow at each edge, not on the ball's travel direction.

**Test that settles it (priced, not run):** the origin of the first negatives. At snapshot 1 the reach is 2 cells, so every G < 0 node must lie within 2 cells of the edge it was made at, and front and rear can be told apart. Count front/rear at snapshots 1–5 inside I-13, with the edges taken per snapshot from the inside set.

### v0+2 second correction · 2026-12-09 (appended)

The first correction got its own reach arithmetic wrong. It said j = 25..31 "are within 10 cells of both edges". Done properly, with the rear edge at j = 4, the front edge at j = 14 (axis-side rows) and a reach of 10:

- j = 22..24: front only (8–10 ahead).
- j = 25: neither (11 either way).
- j = 26..31 and j = 0..3: rear only (5–10 behind wrapping, or 1–4 behind).

Read off the map, that makes **37 negative nodes attributable to the rear edge and 1, (6, 22), to the front**. Stamp AMBER until it is counted inside I-13 with the edges taken row by row. Caught while drawing the ad's periodic-ring chart, which colours each column by reach.

## v0+3 · 2026-12-09 · where do the first negatives appear? Pre-registration (written before any run)

**Checked before writing:** the tape writer (`keep_spinning/pair.py`) saves after every Heun step, which has two stages. So snapshot n is 2n right-hand-side evaluations after the start.

**First principles: the domain of dependence is exact here, not approximate.**

- G's tendency is −J(ψ,G)/s + ν·e2(G). Every term multiplies a G value within 1 cell (Chebyshev, diagonals included, for Arakawa's J). ψ is global, but it only ever multiplies G differences or G values.
- So a node whose 3×3 neighbourhood holds G = 0 has a tendency of exactly 0 (0·x = 0 in floating point), and nonzero G spreads **at most 1 cell per stage, 2 per step**.
- The start sets G = RA·K·p inside the ball and leaves it exactly 0 outside.

**Ambiguity, flagged and decided.** The brief says to take front and rear edges from each snapshot's inside set. A domain of dependence is measured from where the information **was** (the snapshot-0 support), not from where the ball is now, so I measure from the snapshot-0 support, row by row.

**Classification.** For a node x and a reach R: front-reachable if some supported y with Chebyshev(x, y) ≤ R has x ahead (periodic dz in 1..15); rear-reachable if some such y has x behind. Categories: front only, rear only, both, beside (reached only at dz = 0), neither.

| call | statement |
|---|---|
| D0 | every node with G ≠ 0 at snapshot n (n = 1..5) is within Chebyshev 2n of the snapshot-0 support: 0 violations |
| D0b | the support grows at full speed: the farthest nonzero node is exactly 2n away (until walls or the wrap stop it) |
| D1 | snapshot 1: every G < 0 node within 2 cells; none "neither" |
| D2 | the first front-only negative appears no earlier than the first rear-only one |
| D3 | snapshot 5 reproduces 37 rear-only / 1 front-only (last turn's AMBER read, made with different edges, so it may legitimately differ) |
| D4 known-bad | the same counter with R = n (too small) finds "neither" nodes by snapshot 3 |
| D5 control | the snapshot-0 support is one unbroken run of j in each row (otherwise the interval method is invalid) |

**Price:** 6 snapshots of literals (about 130k), a distance pass over all 224 nodes for 5 snapshots (7 rows each, about 0.34M), plus classification. **0.55M.** Stop 1.0M, guard 0.3M.

### v0+3 results · 2026-12-09 (773,865 steps, 1.41× the projection; under the 1.5× line)

Snapshot-0 support, by row (j range, count): i = 0: 4–12 (9) · i = 1: 4–12 (9) · i = 2: 5–11 (7) · i = 3: 6–10 (5) · i = 4, 5, 6: empty. The ball reaches s = 0.5; RA = 0.6 falls between rows 3 and 4.

| snapshot | reach 2n | farthest G ≠ 0 | beyond reach | G < 0 | front only | rear only | both | neither | known-bad (reach n): neither |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 2 | 2 | 0 | 11 | 0 | 10 | 1 | 0 | 4 |
| 2 | 4 | 4 | 0 | 24 | 3 | 18 | 3 | 0 | 12 |
| 3 | 6 | 6 | 0 | 27 | 2 | 22 | 3 | 0 | 13 |
| 4 | 8 | 8 | 0 | 33 | 1 | 29 | 3 | 0 | 15 |
| 5 | 10 | 10 | 0 | 38 | 1 | 34 | 3 | 0 | 17 |

| call | measured | stamp |
|---|---|---|
| D0 nothing nonzero beyond 2n | 0 at all 5 snapshots | **LIT** |
| D0b the reach is used to the last cell | farthest = 2n exactly, every snapshot | **LIT** |
| D1 snapshot 1: all within 2, none "neither" | 11 negatives, 0 neither | **LIT** |
| D2 front no earlier than rear | front first at 2, rear first at 1 | **LIT** |
| D3 snapshot 5 = 37 rear / 1 front | 34 rear only + 3 both, 1 front only | **DEAD** (37 = 34 + 3; the front count stands) |
| D4 known-bad: reach n finds "neither" by 3 | 4 at snapshot 1, 13 at snapshot 3 | **LIT** (noise made) |
| D5 support rows unbroken | 7 of 7 | **LIT** (control) |

**What it says.**

1. **The domain of dependence is exact, and the grid uses all of it.** Every nonzero G is within 2n cells of where G started, and something always reaches exactly 2n. That is a first-principles check of the solver itself: there is no hidden global coupling in G's update.
2. **The backwards swirl is born at the rear.** At the first step, 10 of 11 negative nodes can only have come from the rear edge, and none from the front. Front-only negatives first appear at step 2, peak at 3, and fall back to 1 as the advancing ball runs over them. Rear-only negatives grow every step: 10 → 18 → 22 → 29 → 34.
3. **Last turn's AMBER "37 rear / 1 front" was close but not exact.** With the exact reach, 3 of those 37 can be reached from both edges. The bound split is **34 / 3 / 1**.

**Rethink on D3 (house rule).** The call died on a definition, not on physics. Last turn's reach was 1D, along z from the snapshot-5 edges j = 4 and 14. This turn's is 2D Chebyshev from the snapshot-0 support, which is the correct domain of dependence. The rows near the wall are reachable diagonally from both ends of the shorter rows, and that is where the 3 "both" nodes come from. Lesson: an attribution stated under one distance doesn't carry over to another.

**Why the rear (AMBER, first principles, not yet tested).** In the ball's frame, outside fluid arrives at the front carrying G = 0 and leaves at the rear. At the rear, the ball's sharp-edged G is being carried *out of* its support into zero, and that is where a central scheme's dispersive ripples overshoot below zero. At the front, zeros are carried *into* the support, so ripples there are swallowed as the ball advances.

**Test that would settle it (priced, not run):** the same counter on the tape played on a ball moving the other way. Mirror z → −z at snapshot 0 and re-run 5 steps (about 11M). The birth side must flip to the new rear.

Bound: NR19–NR28 (one DEAD), links N11–N15 (15/15 in the chain). Tamper caught (OK_NR25, OK_L_N13, OK_L_N15). Seals S136–S139. RULEBOOK v0+64.

### v0+3 note on the priced test (appended the same day)

The mirrored run priced above **cannot discriminate**. The solver is symmetric under z → −z (central stencils, Arakawa's J), so a mirrored start gives the mirrored run, up to rounding, whatever the mechanism. It would test the code's symmetry, which sawtooth v1 already used as a known-bad with static mirrors. I withdraw it.

**The discriminating test:** the outflow mechanism predicts that the first negatives sit next to edge nodes where the flow leaves the support (u·n > 0), not merely "at the rear".

- Solve ψ at snapshot 0 with the solver's own Poisson routine.
- At every support-edge node, take the outward normal velocity from ψ.
- Check that each of the 11 step-1 negatives is adjacent to an outflow edge node.
- **Known-bad:** the same test with the sign of u flipped must fail.
- **Price:** one ψ solve (about 1.1M) plus the edge pass, so about **1.3M**.

## v0+4 · 2026-12-09 · are the first negatives next to outflow edges? Pre-registration (written before any run)

**First principles, worked before the run, and they disagree with the brief.** The brief's mechanism, which I wrote last turn, mixed up frames.

- The grid computes in the **lab** frame. In that frame the ball's surface is carried along with the ball, so u·n on it equals U·n_z: positive (outflow) on the front half, negative (inflow) on the rear half. "Outflow at the rear" holds only in the ball's own frame, where the surface is a streamline and u·n = 0.
- Take a node just outside the rear edge, where G = 0. Its upstream neighbour (behind) is also 0, and its downstream neighbour (inside the ball) is positive. A **central** difference reads the downstream value, so −u·∂G is negative there, and the node is pushed below zero in one step. An upwind difference would read the upstream 0 and leave it at 0.
- At the front, the outside node's upstream neighbour is the positive one, so the push is upward, with no undershoot.
- **So first principles predict the first negatives sit next to *inflow* edges (u·n < 0, lab frame), and the brief's call should die.** I run it as written, and pre-register the counter-call alongside it.

**Method.**

- ψ at snapshot 0 comes from the solver's own two-program Poisson solve (`fwd`, then `tri` + `inv`), launched through `launch.py`.
- Lab velocity is u = SGN·(−ψ_z/s, ψ_s/s), with SGN fixed inside I-13 so that the axial velocity on the axis inside the ball points the way the ball travels (+z, known from the tape).
- Edge nodes are support nodes with a non-support 4-neighbour; the axis is not an edge. The outward normal is n = −∇χ (χ = support indicator, mirrored at the axis), and UN = u·n.

| call | statement |
|---|---|
| O1 (brief) | all 11 step-1 negatives are adjacent (Chebyshev 1) to an edge node with UN > 0 |
| O1b (brief, nearest form) | for all 11, the nearest edge node has UN > 0 |
| O2 (brief) | the step-1 "both" node is adjacent to outflow on at least one side |
| O3 (brief) | the outflow share of edge nodes is about half (0.35–0.65) |
| **O4 (counter-call)** | at least 9 of 11 have an **inflow** (UN < 0) nearest edge node, so O1b dies |
| O5 (mechanism) | every step-1 negative at distance 1 has stage-1 advective tendency −J(ψ,G)/s < 0, larger in size than the viscous ν·e2(G) |
| O6 (calibration) | at least 80% of front-half edge nodes (j > 8) are outflow, as a lab-frame material surface requires |
| KB (brief) | flip the sign of u: the outflow and inflow counts swap exactly. *Flag:* this swap is guaranteed by construction, so it checks the code path, not the physics. |

**Price:** ψ in two programs, projected 0.6M each (probe the first, re-price at 1.5×), plus the analysis at about 0.1M (3 literal arrays, about 54k). **1.3M.** Stop 2.0M, guard 0.4M.

### v0+4 results · 2026-12-09 (ψ 210,614 + 301,409; analysis 278,894 = **1.86× its 150k projection**, a deviation, see below; total 790,917 against the 1.3M price)

The velocity sign calibrated itself: the raw ∂ψ/∂s/s on the axis inside the ball is +1.73, along travel, so SGN = +1.

The support at snapshot 0 has 11 edge nodes:

- Front half (j > 8): 5, all outflow.
- Rear and top: 6, of which 5 are inflow. The one outflow node is at the top (3, 8), where the lab-frame u·n is near 0 (the equator of a moving surface).

| node (i, j) | distance to edge | nearest edge | stage-1 advective push | viscous push | G after step 1 |
|---|---|---|---|---|---|
| (0, 3) | 1 | inflow | −2.22e-2 | +7.4e-3 | −4.4e-4 |
| (1, 3) | 1 | inflow | −2.48e-2 | +1.43e-2 | −3.2e-4 |
| (2, 2) | 2 | inflow | 0 (stage 2) | 0 | −6.8e-7 |
| (2, 3) | 1 | inflow | −6.7e-3 | 0 | −2.2e-4 |
| (2, 4) | 1 | inflow | −1.05e-1 | +7.2e-2 | **−1.06e-3** |
| (3, 3) | 2 | inflow | 0 (stage 2) | 0 | −7.7e-6 |
| (3, 4) | 1 | inflow | −2.24e-2 | 0 | −7.7e-4 |
| (3, 5) "both" | 1 | inflow | −1.31e-1 | +1.20e-1 | −3.4e-4 |
| (4, 4) | 2 | inflow | 0 (stage 2) | 0 | −7.5e-6 |
| (4, 5) | 1 | inflow | −6.2e-3 | 0 | −2.1e-4 |
| (5, 5) | 2 | inflow | 0 (stage 2) | 0 | −1.3e-6 |

| call | measured | stamp |
|---|---|---|
| O1 (brief) all 11 adjacent to an outflow edge | **0** | **DEAD** |
| O1b (brief) nearest edge is outflow for all 11 | **0** | **DEAD** |
| O2 (brief) the "both" node is adjacent to outflow | 0 | **DEAD** |
| O3 (brief) outflow share about half | 6 of 11 = 0.545 | **LIT** |
| **O4 (counter-call) at least 9 of 11 nearest an inflow edge** | **11 of 11** | **LIT** |
| O5 every distance-1 negative: advection pushes down and beats viscosity | 7 of 7 | **LIT** |
| O6 front-half edges are outflow (material surface) | 5 of 5 | **LIT** |
| KB flipping u swaps the classes | 11 ↔ 0 exactly | **LIT** (by construction) |

**What it says.** The first-principles reading worked out before the run is right, and the brief's (mine from last turn) is wrong. Every first negative sits next to a lab-frame **inflow** edge.

- At the 7 nodes that touch the ball, the stage-1 advective push is negative and beats viscosity's smoothing. The central stencil reads the ball's positive G *downstream*, while the true upstream value is 0.
- The other 4 are second-stage spill, 2 cells out, at roughly 1e-6 to 1e-5.
- In the ball's frame this inflow side is the rear, which is why "born at the rear" (v0+3) held while "outflow" died. The same place gets opposite names in the two frames.

**Deviation.** The analysis cost 1.86× its projection: I priced the edge scans once and ran them twice (true and flipped u), with 224 reads per negative each time. That crosses the 1.5× re-pricing rule. No further launch followed this turn, and the next brief is re-priced with it in mind: about 25k steps per negative-node scan pair.

**Rethink on O1/O2 (house rule).** My v0+3 mechanism said "carried out of its support at the rear, in the ball's frame". The grid has no ball frame. Its stencil sees lab-frame velocities, and the undershoot is decided by which neighbour the central difference reads. The right statement: **a central difference applied where the flow enters a sharp-edged region reads the downstream value, and overshoots below the upstream 0.** That is a local, frame-specific mechanism. It is now measured (O4, O5), not AMBER.

Bound: NR29–NR38 (three DEAD, all brief calls), links N16–N20 (20/20 in the chain). Tamper caught (OK_NR34, OK_L_N17, OK_L_N18). Seals S140–S145. RULEBOOK v0+65.

## v0+5 · 2026-12-09 · does upwind remove the leak? Pre-registration (written before any run), then the closing table

**Method.** One Euler stage from snapshot 0, G* = G0 + DT·(A + V), with ψ from `psi0.json` (saved last turn, so the solve is not repeated). V = ν·e2(G) is the solver's own term, the same in all three schemes. A comes three ways:

- **central:** the solver's −J(ψ,G)/s (Arakawa);
- **upwind:** −(u_s·∂_sG + u_z·∂_zG), each derivative one-sided toward the upstream neighbour, as chosen by the sign of the lab-frame velocity component;
- **downwind** (known-bad): the same, one-sided toward the downstream neighbour.

The lab-frame u comes from ψ by central differences, with SGN = +1 (bound NR29).

**First principles before the run.**

1. **Positivity of upwind is a theorem, given a margin.** On the 5-point stencil, G* is a weighted sum of G0 values. The centre weight is 1 − c_s − c_z − 4ν·DT/h², where c = |u|·DT/h. Every neighbour weight is ≥ 0, including the −(1/s)∂_s part of e2: its weights are ν·DT/h²·(1 ∓ h/2s), and h/2s ≤ 1/2. So if the smallest centre weight over all nodes is ≥ 0, upwind **cannot** make a negative from G0 ≥ 0. I compute that margin rather than trust the brief's estimate of 0.55.
2. **Flag on the brief's downwind call.** Arakawa's J includes the diagonal neighbours; the 5-point upwind and downwind stencils do not. From the v0+4 table, 3 of the 7 central negatives touch the ball only diagonally: (2,3) through (1,4), (3,4) through (2,5), and (4,5) through (3,6). Downwind cannot reach those, so its count may well **not** exceed central's, even though each of its pushes is twice as hard (−c·G_down against central's −c·G_down/2). I keep the brief's count call and add a depth call.

| call | statement |
|---|---|
| U1 | central gives exactly 7 negatives, the same set as v0+4's distance-1 step-1 negatives (7 of 7 matched, none extra) |
| U2 | upwind gives 0 negatives |
| U2m | the positivity margin, the smallest centre weight 1 − c_s − c_z − 4ν·DT/h² over all nodes, is ≥ 0 (the reason U2 must hold) |
| U3 (brief) | downwind gives more negatives than central |
| U3d (added) | downwind's deepest value is below central's deepest (its push is twice as hard) |
| U4 | exactly 3 of central's negatives touch the support only diagonally |

**Price:** S0, S1 and ψ literals (about 54k), plus per node three advection forms, e2 and a 9-point support check (about 1k steps per node), about **0.3M**. Stop 0.6M, guard 0.2M.

### v0+5 results · 2026-12-09 (761,905 steps, **2.54× the 0.3M projection**; deviation below)

| scheme (one Euler stage from snapshot 0) | G < 0 nodes | deepest G |
|---|---|---|
| central (the solver's Arakawa J) | **7**, all 7 in the tape's distance-1 set | −0.00130 |
| **upwind** | **0** | **0** exactly |
| downwind (known-bad) | 6 (4 shared with central + 2 new) | −0.00643 |

Upwind positivity margin: the smallest centre weight is **+0.325** (largest Courant number 0.555; the smallest viscous neighbour weight, from the solver's own `ca`/`cc`, is +42.7 > 0). So upwind's 0 is guaranteed, not lucky.

*Correction to the pre-registration:* it wrote the viscous centre weight as 4ν·DT/h². The solver's e2 uses face coefficients, with centre weight ν·DT·(ca + cc + 2/h²). The margin was computed with the solver's form.

| call | measured | stamp |
|---|---|---|
| U1 central = the same 7 | 7, matched 7 of 7 | **LIT** |
| U2 upwind gives 0 | 0, deepest exactly 0 | **LIT** |
| U2m positivity margin ≥ 0 | +0.325 | **LIT** |
| U3 (brief) downwind gives more than central | **6 < 7** | **DEAD** (as flagged before the run) |
| U3d downwind goes deeper | −0.00643, 5× central | **LIT** |
| U4 3 of central's 7 touch the ball only diagonally | 3 | **LIT** |

Linked identity: downwind = central − diagonal-only + new, 6 = 7 − 3 + 2. Downwind pushes twice as hard, so it goes deeper, but its 5-point stencil can't reach the 3 diagonal nodes that Arakawa's 9-point J touches.

**Deviation.** The cost was 2.54× the projection. Arakawa's J and e2 at every one of 224 nodes cost about 3.4k steps per node, against my 1k estimate. The run was inside its stop (0.6M + guard?): it was **not**. 761,905 exceeds stop 0.6M. Admission control checks the *projection* before launch, not the measured cost after, so the over-run went through. That is a gap in `launch.py`, recorded as a fix.

### Closing table · ns_review · 2026-12-09 (thread closed)

| stage | question | answer | stamp |
|---|---|---|---|
| v0 | what is in the history about Navier–Stokes? | 11 places; 3 independent solvers agree; one false alarm (6 of 20,280); the index lags; no claims of a solution | LIT (review) |
| v0+1 | does the grid keep the swirl's maximum principle? | the ceiling holds: max G fell at every one of 20 steps. **The floor leaks**: min G fell from 0 to −0.0025, 0.9% of max | LIT / **DEAD** |
| v0+2 | where is the negative swirl? | 38 nodes at snapshot 5; deepest 1 cell from the rear edge; spread past 2 cells and onto the wall | 3 DEAD, then corrected twice |
| v0+3 | where is it born? | exact domain of dependence, 2 cells per step, used to the cell; 10 of 11 first negatives rear-only, 0 front-only; snapshot 5: 34 rear / 3 both / 1 front | LIT (D3 DEAD on definition) |
| v0+4 | inflow or outflow? | **lab-frame inflow, 11 of 11** (the counter-call); outflow 0 of 11; at touching nodes advection beats viscosity 7 of 7 | brief DEAD, counter LIT |
| v0+5 | does upwind remove it? | **yes: 0 negatives, guaranteed by a +0.325 positivity margin**; central makes exactly the 7; downwind goes 5× deeper but reaches fewer nodes | LIT (U3 DEAD as flagged) |

**The finding, in one line:** the swirl solver's undershoot is a **non-monotone central-difference artifact at lab-frame inflow edges of a sharp-edged field**. It is ≤ 1% of the peak, carried backward as a dispersive wake, and absent under upwinding. The maximum principle's ceiling is untouched.

**What it means for the other threads.** Nothing bound elsewhere depends on the sign of G near the ball's edge. Arakawa's exact conservation of energy, Σ s·G² and Hd (helicity thread) is the reason to keep the central scheme, and the price is this 1% floor leak. A limiter would trade those exact invariants for positivity. **Not recommended:** flag the artifact instead.

**What the board can't see.** Everything here is from one tape: one ball, M = 7, H = 0.125, 20 steps. How the leak scales with h (expected O(h²) for a kink under a second-order scheme) was never measured.

Bound: NR1–NR47 (12 DEAD), links N1–N25, seals S126–S149. RULEBOOK v0+62 to v0+66.

*Clarification of the v0+5 deviation sentence above (appended):* at launch, spent 0 + projected 0.3M + guard 0.2M = 0.5M ≤ stop 0.6M, so the run was admitted. It then measured 0.762M, above the stop. The launcher has no post-run check, so nothing refused it.

*Correction to the closing table's binding line (appended):* the bound rows NR1–NR47 hold **10 DEAD**, not 12. Per version: v0+1 2, v0+2 3, v0+3 1, v0+4 3, v0+5 1. Counted from BOUND_t_ns_review.md while building the ad's chart. 37 rows are LIT.

## v0+6 · 2026-12-10 · the review's AMBER rows: the 13 unopened sheets and the 24 Stokes pages. Pre-registration (written before any page is run)

Reopened for rows 5 and 8 of the v0 inventory only; the closing table above stands. Source: a read-only shallow clone of DavidWise01/mayhem at `c90af32` (public), kept outside this repo. **Deviation:** these pages are JavaScript, so their checks are run in a headless browser as written, not in I-13.

**What reading before running found.**

- **The physics checks are shared.** All 14 Navier–Stokes sheets carry the same set of 14 physics check functions; 13 of the sheets each call their own one on load. The 14th, big-whirls, is a 4,539-line page with its own cascade check.
- **I worked each claimed constant from first principles before running anything:**
  - Poiseuille Q = Gh³/12μ and u_max = Gh²/8μ;
  - impulsive plate: erfc profile, thickness ∝ √t;
  - d'Alembert: top speed 2U, drag 0;
  - Taylor–Green decays as e^(−2νt);
  - dE/dt = −2νZ;
  - 2D inviscid flow keeps E and Z;
  - Taylor–Couette: u = Ar + B/r and torque 4πμr₁²r₂²Ω/(r₂² − r₁²);
  - Lamb–Oseen core 2√(νt);
  - Kelvin's polygon turns at (N − 1)Γ/4πR², stable for N ≤ 6, and the page stays silent on N = 7, which is correct;
  - Ekman surface turning 45° and profile 1 − e^(−z/δ)cos(z/δ);
  - Burgers core √(4ν/α).

  All match. The lid-driven-cavity numbers (centre (0.6172, 0.7344), centreline u_min −0.2109) are the standard Re = 100 benchmark values the page itself names.
- **Each of the 24 Stokes pages has one `fact()`** that throws on mismatch. Read before running:
  - **5 are definitional** and can only fail on a typo: Ampère (sums the answer it assumes), generalized Stokes (hard-codes the one edge it integrates), Millikan (inverts its own formula), Millennium (7 − 1 = 6) and the index (24 = 10 + 7 + 3 + 2 + 1 + 1). George Stokes' dates are arithmetic on stated years.
  - **1 page leaves a physics correction unflagged: Millikan.** It uses plain Stokes drag for a 1 µm oil drop in air. At that size the air's mean free path (about 0.068 µm) makes the drop slip. The correction factor 1 + Kn·(1.257 + 0.4e^(−1.1/Kn)) is **1.085**, so the page's terminal speed (108.4 µm/s) is about 8.5% low. The page never mentions slip.
  - The Millennium page *does* flag it: "still unsolved as of 2026 … claimed proofs appear regularly".
- **Classification of the 24 Stokes pages (index excluded):**
  - **9 fluid mechanics:** falling sphere, Millikan, Navier–Stokes, Reynolds number, Stokes drag, Stokes flow, Stokes waves, circulation, Millennium prize;
  - **9 vector calculus:** Kelvin–Stokes, generalized Stokes, Green, divergence, curl, differential forms, wedge product, FTC, Ampère;
  - **6 name-only:** Stokes shift, Stokes parameters, Poincaré sphere, Stokes phenomenon, Airy function, George Stokes.

| call | statement |
|---|---|
| M1 | all 14 Navier–Stokes sheets show their self-check passed when loaded as written (no page error, a LIT proof line) |
| M2 | all 24 Stokes pages load with no thrown error (their `fact()` passes) |
| M3 (brief) | at least one claimed constant or limit in the 38 pages is wrong or unflagged: the Millikan slip, read before running |
| M4 known-bad | Taylor–Green's `claimRate` 2 → 1 in a copy makes that sheet's self-check fail visibly; Stokes drag's 2.658e-5 → 2.758e-5 in a copy makes its page throw |
| M5 | the split is 9 fluid / 9 vector calculus / 6 name-only (stated above; reported, not tested) |

**Price:** no VM steps. 38 page loads plus 2 tampered copies in one headless-browser script.

### v0+6 results · 2026-12-10 (40 page loads in a headless browser; 2 small I-13 programs, 8,312 steps)

| call | measured | stamp |
|---|---|---|
| M1 all 14 Navier–Stokes sheets pass as written | **14 of 14**, no page errors (big-whirls re-proves all 13 shared checks in 5.2 s) | **LIT** |
| M2 all Stokes pages pass as written | **25 of 25** (24 + index), no page errors | **LIT** |
| M3 (brief) at least one constant or limit wrong or unflagged | **Millikan**: plain Stokes drag for a 1 µm drop in air, no slip correction. Kn = 0.068, Cunningham factor **1.0855**, so the true terminal speed is **117.7 µm/s** against the page's 108.4: the page is 7.9% low (the pre-registration's "about 8.5%" was the factor, not the shortfall) | **LIT** |
| M4 tampered copies fail | Taylor–Green rate 1: "FAIL … amplitude 0.670320, the claim 0.818731"; Stokes drag: "FAIL f" | **LIT** (noise made) |
| M5 classification | 9 fluid mechanics / 9 vector calculus / 6 name-only (the page's own index groups them 10 + 7 + 3 + 2 + 1 + 1 by a different scheme) | reported |

**Strength of the checks.** All 14 Navier–Stokes checks are real solvers checked against closed forms or benchmarks. Of the Stokes facts:

- **5 are definitional** (Ampère, generalized Stokes, Millikan's round trip, Millennium, index). They pass because they restate their inputs, not because they test anything. Their "verified on load" badge is LIT for arithmetic, AMBER as evidence.
- The other 19 test real identities or numbers, and every one is right on first principles.

**Control that caught my own bug.** The first slip computation in I-13 gave 1.107, because I summed e^(−16.2) as an alternating series cut at 40 terms, which hadn't converged. My hand value of 1.0855 disagreed, so I rewrote it as 1/e^(+16.2) over 150 positive terms. It now matches, and the series reproduces e to the last digit (row NR55). The bad run is kept as `cunningham_bad`.

**The v0 inventory rows 5 and 8 are now LIT.** The review is complete: every page named in the history has been opened and stamped.

Bound: NR48–NR55, links N26–N29, seals S160–S165.

## v0+7 · 2026-12-10 · applying the two page fixes. Pre-registration (written before any edit)

The brief ("next") follows the v0+6 recommendation. Sources: read-only clones of DavidWise01/ud0 (World II only, sparse) and DavidWise01/mayhem, outside this repo.

**Checked before editing: neither fix touches a seal.**

- ud0's World II chain is `sha256(name|slug|blurb)`, folded into a Merkle root.
- mayhem's `.dlw` seal is the same rule, `write: if-missing`.
- Page bodies aren't hashed, so the fixes leave name, slug and blurb unchanged, and no seal or root moves.

**STOP-FLAG on the brief's tolerance.** `1e-9·max(1, μ·v_max/h²)` leaves out machine epsilon.

- μ·v_max = G·H²/2, so the factor alone is about 4.5×10⁶ at the largest sliders, which would loosen the alarm to about 5×10⁻³.
- The rounding in a centred second difference is about ε·v/h², so the right scale is ε·G·H²/h².
- **Fix:** tol = max(1e-9, k·ε·G·H²/h²), with k fixed from a measured sweep at 4× the worst observed ratio.

| call | statement |
|---|---|
| P1 | patched pipe page: 0 of 20,280 slider settings flag the exact Poiseuille profile (Node sweep of the page's own functions) |
| P2 | patched pipe page: the largest tolerance anywhere on the sliders is below 1% of the smallest tampered residual (G ≥ 0.2), so dropping the viscous term still goes red |
| P3 | patched pipe page loads with its self-check LIT; clicking the tamper button turns the witness red (headless browser) |
| P4 | patched Millikan page loads LIT and its fact line now reports the slip factor 1.0855 and the corrected speed 117.7 µm/s |
| P5 known-bad | a Millikan copy whose fact expects C = 1.10 fails visibly |
| P6 | the Millikan page's in-page seal still recomputes (LIT line says "seal recomputed"); name, slug and blurb are untouched in both diffs |
| P7 | pushing needs write access to ud0 and mayhem. If it's granted, push; if not, deliver both patched pages as files |

**Price:** no VM; Node sweeps and two headless reruns.

### v0+7 results · 2026-12-10 (no VM; one Node sweep, two headless reruns)

| call | measured | stamp |
|---|---|---|
| P1 patched pipe page: 0 false alarms in 20,280 settings | **0 of 20,280** (worst rounding ratio 1.26, so k = 8) | **LIT** |
| P2 largest tolerance below 1% of the smallest tampered residual | max tol 1.6e-8; tol / 0.2 = 8e-8 | **LIT** |
| P3 patched pipe page: loads LIT; tamper turns the witness red | LIT on load; tamper gives "✗ WITNESS — broken", residual 2.000. The original page at μ 0.15, G 3.4, H 1.4 shows "UNBALANCED · residual = 0.000"; the patched page shows BALANCED | **LIT** |
| P4 patched Millikan page loads LIT and reports the slip | "… with slip (Cunningham C = 1.0855, Kn = 0.068) v_t = 117.7 µm/s" | **LIT** |
| P5 known-bad: a copy expecting C = 1.10 fails | "FAIL slip 1.0854760025657657" | **LIT** |
| P6 seals untouched | "seal recomputed" on the patched Millikan page; both diffs leave name, slug and blurb alone | **LIT** |
| P7 push | write access granted. Branches pushed and pull requests opened: **ud0 #1** `fix/poiseuille-rounding-tolerance` (873a172), **mayhem #36** `fix/millikan-slip-note` (335f275). Not merged: the live pages change when the pull requests are merged | **LIT** (open for review) |

**STOP-FLAG kept:** the brief's `1e-9·max(1, μ·v_max/h²)` would have loosened the alarm about 4.5×10⁶-fold, to about 5×10⁻³, because it leaves out ε. The shipped tolerance is ε-scaled.

**With both fixes merged, every fault the review found is fixed.** Still open: the index lag (World V's 14 Stokes pictures missing from THE INDEX) and the "six terms" naming, both reported in v0 and not changed here.

## v0+8 · 2026-12-10 · the index lag. Pre-registration (written after looking, before measuring or editing)

**What looking found before any call was written.**

- `build.py` writes the front door (`index.html`), not THE INDEX. No script in ud0 writes `the-index.html`; `_sitemap_gen.py` only lists it.
- World V keeps its own registry, `world5/i13.json`. It has 639 sphere entries, but its own `counts` field says 163.
- `world5/` holds about 1,085 pages, and THE INDEX lists 31 of them.

**So the brief's premise ("14 pictures missing") is too small by a wide margin.** The gap is not one batch; THE INDEX's World V section looks frozen at an early state. Hand-adding the 14 Stokes pages would make the index look current while hundreds of registered spheres stay unlisted. **I won't do that.** What THE INDEX should list for World V (the registry, every page, or only sealed pages) is the owner's rule to set.

**What I do instead (CONTINUANCE):** measure the gap exactly, with a reusable checker that has a known-bad.

| call | statement |
|---|---|
| I1 | THE INDEX lists fewer than 10% of the registry's World V spheres |
| I2 | none of the 14 Stokes pages (13 + critic) is in the registry either; the lag starts upstream of THE INDEX |
| I3 | the registry's own `counts.spheres` disagrees with its list length |
| I4 known-bad | removing one listed World V entry from a copy of THE INDEX raises the checker's "registered but unlisted" count by exactly 1 |
| I5 | every World V entry THE INDEX does list is in the registry (no strays) |

**Price:** no VM; one Python checker over three files (the checker is tooling, not arithmetic).

### v0+8 results · 2026-12-10 (checker only; nothing pushed to ud0)

| quantity | value |
|---|---|
| World V pages (`world5/*.html`, excluding the room index) | 1,085 |
| World V registry entries (`world5/i13.json` spheres) | 639 (its `counts.spheres` says **163**) |
| World V seals (`world5/seals/*.dlw`) | 444 |
| THE INDEX's World V entries | **31** |
| registry spheres not in THE INDEX | **608** |
| pages not in the registry | 446 (the 14 Stokes pages among them) |
| registry entries with no page | 0 |

| call | measured | stamp |
|---|---|---|
| I1 THE INDEX lists < 10% of registry spheres | **4.85%** (31 of 639) | **LIT** |
| I2 the Stokes set is missing from the registry too | 0 of 14 in the registry (all 14 pages exist) | **LIT** |
| I3 the registry's count disagrees with its list | 163 against 639 | **LIT** |
| I4 known-bad: one removed entry gives +1 unlisted | 608 → 609 | **LIT** |
| I5 no strays in THE INDEX | 0 | **LIT** |

**What this means.** The lag isn't 14 pictures. It has three layers:

1. THE INDEX's World V section stopped at 31.
2. The World V registry stopped short of the pages: 446 pages are unregistered, including the Stokes set.
3. The registry's own count field stopped at 163.

**Brief's literal step, not done, on purpose.** Hand-adding 14 entries would hide the other 594 registered and 432 unregistered pages behind an index that looks current.

**The decision is the owner's:** what counts as a World V sphere for THE INDEX? Every page, every registry entry, or every sealed page? The checker (`index_check.py`) reports all three gaps and can be rerun after any change.

Bound: NR64–NR70, links N32–N35, seals S170–S174. RULEBOOK v0+70.

## v0+9 · 2026-12-10 · rebuild THE INDEX's World V section from the register. Pre-registration (written before any edit)

The brief ("next") takes v0+8's default: the register (`world5/i13.json`) is World V's own declared list.

**Checked before writing calls.**

- **The 31 indexed entries are exactly the first 31 register entries (positions 0–30).** THE INDEX is a snapshot that stopped, not a filter. It isn't a stamp filter either: 25 of the 31 are stamped DEMO, like the 608 missing ones.
- **The footer says THE INDEX was "read live from corpus.json + fold.json + sonia.json + i13.json".** The generator isn't in the repo, so I rebuild the World V block the same way.
- **The register's count line is stale:** spheres 163 against 639 listed; darts 149 against 633 in the darts room. `lit: 8` has no derivable meaning, so it is left alone.

| call | statement |
|---|---|
| X1 control | the generator fed only the first 31 register entries reproduces the current World V block **byte for byte** |
| X2 | after the rebuild, the checker reports 0 registered-but-unlisted and 0 strays |
| X3 known-bad | a rebuilt copy with one entry removed reports exactly 1 unlisted |
| X4 | the rebuilt page loads in a headless browser with no page errors, and its live sphere count shows 4,789 (= 4,181 + 608) |
| X5 | the 14 Stokes pages stay out (unregistered, 446 unregistered pages unchanged): registering pages is a separate decision |
| X6 | the register's count line moves only `spheres` 163 → 639 and `darts` 149 → 633; nothing else in `i13.json` changes |

**Delivery:** one branch on ud0, one pull request; nothing merged. **Price:** no VM.

### v0+9 results · 2026-12-10 (no VM; generator, checker, headless load; pull request ud0 #2)

| call | measured | stamp |
|---|---|---|
| X1 control: the first 31 entries reproduce the old index byte for byte | identical | **LIT** |
| X2 after the rebuild: 0 unlisted, 0 strays | 0 and 0 (639 of 639 listed) | **LIT** |
| X3 known-bad: one removed entry gives 1 unlisted | 1 | **LIT** |
| X4 loads clean; live count up by 608 | no page errors; 4,189 → 4,797 items (spheres + 8 stewards), so 4,181 → 4,789 spheres | **LIT** |
| X5 the 14 Stokes pages stay out | 446 unregistered, unchanged | **LIT** |
| X6 the register's count line moves only spheres and darts | 163 → 639, 149 → 633; `lit` untouched | **LIT** |

**Caught after the first push, fixed on the same branch.** The generator hard-coded the old total "4,181", so a later rebuild would have left the corpus totals stale. It now shifts whatever the current total is. Re-tested: the control is still byte-exact, the rebuild is identical to the commit, a rerun is idempotent, and a 600-entry run lowers the total by 39.

**Delivered:** ud0 pull request **#2**, branch `index/world5-from-register` (`5cdd721`, `d8db531`). It carries the rebuilt `the-index.html`, the register count fix and `_w5_index_gen.py`, so the drift can't silently recur. Not merged.

**Still the owner's call:** the 446 World V pages outside the register, the Stokes set among them.

Bound: NR71–NR78, links N36–N38, seals S175–S180.

## v0+10 · 2026-12-10 · register World V's sealed pages from their own seals. Pre-registration

**Deviation, stated first.** While pricing this, I ran the seal check once before writing this block: all 444 `world5/seals/*.dlw` reproduce as `sha256(name|slug|blurb)`, every file name matches its slug, and every seal belongs to an unregistered page. The 2 unsealed, unregistered pages are `the-map-of-i13` and `whetstone`. The reproduction call is therefore no longer blind. It is kept as a recorded control, not counted as a prediction.

**Plan.**

- Append the 444 sealed pages to `world5/i13.json`, each built only from its seal: `name` as the title, the seal's `blurb`, `seal`, and `source` = its `.dlw` path.
- They go in a **new room**, key `sealed`, named "THE SEALED", with a default blurb that says how they got there. The owner may rename it.
- Stamp: `UNSTAMPED`. The seal proves the name, slug and blurb are what was sealed, not a LIT/AMBER/DEMO verdict, so none is invented.
- Update `counts.spheres` from the list, then rerun `_w5_index_gen.py`. It is extended to add a room block when a new room appears, in the same markup.
- Stacked on ud0 #2: branch from `index/world5-from-register`, pull request against that branch.

| call | statement |
|---|---|
| R1 control (pre-run) | 444 of 444 seals reproduce; any that didn't would be left out |
| R2 known-bad | a seal copy with one blurb character changed fails to reproduce and is excluded |
| R3 | after registering and rebuilding, the checker reports 0 registered-but-unlisted, 0 strays, and exactly 2 unregistered pages: `the-map-of-i13` and `whetstone` |
| R4 | the 14 Navier–Stokes pages (13 + critic) are registered and indexed: 14 of 14 |
| R5 | the generator's 31-entry control still reproduces the original index byte for byte, after the new-room extension |
| R6 | the rebuilt page loads with no errors; live count = 4,797 + 444 = 5,241 items |
| R7 | none of the 639 existing register entries changes (compared field by field) |

**Price:** no VM; about 15 calls.

### v0+10 results · 2026-12-10 (no VM; pull request ud0 #3, stacked on #2)

| call | measured | stamp |
|---|---|---|
| R1 control: seals reproduce | 444 of 444 (run before this block; disclosed) | **LIT** (control, not a prediction) |
| R2 known-bad: a changed blurb character is excluded | added 443, excluded `the-water-ring` | **LIT** |
| R3 after rebuild: 0 unlisted, 0 strays, 2 unregistered | 0, 0, and `the-map-of-i13` and `whetstone` (no seal) | **LIT** |
| R4 the 14 Navier–Stokes pages registered and indexed | 14 of 14 | **LIT** |
| R5 the 31-entry control is still byte-exact after the new-room extension | identical | **LIT** |
| R6 loads clean; live count 5,241 | 5,241 items, no page errors; the page's own search finds "water ring" (1 match) | **LIT** |
| R7 existing register untouched | 639 of 639 entries identical; other top-level fields unchanged; `counts` spheres 639 → 1,083, rooms 6 → 7 | **LIT** |

The register now holds 1,083 spheres in 7 rooms; THE INDEX lists all of them; the corpus total moves 4,789 → 5,233.

- **The new room is "THE SEALED"**, a placeholder name, stamped UNSTAMPED: a seal proves what was sealed, not a verdict.
- **Rerunnable and idempotent:** `_w5_register_seals.py` then `_w5_index_gen.py`.
- **The JSON is written back exactly.** The register's formatting (indent 2, UTF-8, no trailing newline) was matched before writing, so the diff holds only the additions.

**The v0 index-lag row is now closed, pending the owner's merge of #2 and #3.**

Bound: NR79–NR86, links N39–N41, seals S181–S186. RULEBOOK v0+72.

## v0+11 · 2026-12-10 · the front door's index count. Pre-registration (with what pricing found)

**Found while pricing (a scratch run of the committed `build.py`, disclosed):** `build.py` no longer reproduces the live front door.

- The live `index.html` says "THE INDEX **4,180** SPHERES"; `build.py` writes 4,176; THE INDEX itself says 4,181.
- The live page also has **5 more links** in its key row (THE VOLUME, THE i13 CONSTELLATION, THE LOOM, THE SUGGESTION BOX, AGENT GROUNDING) and a chain head that `build.py` doesn't produce.
- So the live front door is maintained outside `build.py`. **Rerunning `build.py` would silently drop those 5 links.**

**Decision.**

- Edit the live `index.html` directly, changing **only** the count span, set to THE INDEX's own total. The branch is stacked on ud0 #3, so it reads 5,233.
- Change `build.py` so that span is computed from `the-index.html` (fail-loud if it can't be read) instead of a literal.
- Do **not** run `build.py` against the repo. Its drift from the live page is reported for the owner.

| call | statement |
|---|---|
| F1 | the live `index.html` diff is exactly one span: `4,180 SPHERES` → `5,233 SPHERES` |
| F2 | in a scratch folder, the patched `build.py` writes a front door identical to the unpatched one except that span (4,176 → THE INDEX's total) |
| F3 known-bad | with the total line removed from a scratch `the-index.html`, the patched `build.py` exits non-zero with a message and writes no `index.html` |
| F4 | the patched live `index.html` loads headless with no page errors and shows "THE INDEX 5,233 SPHERES" |

**Price:** no VM; scratch runs of `build.py` (about 2 s each), one pull request.

### v0+11 results · 2026-12-10

| call | result | stamp |
|---|---|---|
| F1 | live `index.html` diff is exactly one span, 4,180 → 5,233, equal to THE INDEX (NR87–NR89, N42) | LIT |
| F2 | patched `build.py` output equals the unpatched output except that span (NR90) | LIT |
| F3 known-bad | total line removed → exit 1, message, no `index.html` written (NR91, NR92) | LIT |
| F4 | headless: no page errors, "THE INDEX 5,233 SPHERES", 8 key-row links (NR93) | LIT |
| found | `build.py` writes 3 key-row links, the live page has 8: drift of 5 (NR94, N43) | LIT (reported, not fixed) |

ud0 PR #4 (stacked on #3). Chain 94/94 rows, 44/44 links; tamper on FD_NEW refused (NR88, N42, N44). Seals S187–S189. RULEBOOK v0+73.

## v0+12 · 2026-12-10 · make build.py rebuild the live front door. Pre-registration

**Correction to v0+11 (first principles, measured while pricing):** the drift is not "5 links". A scratch build differs from the live front door by **1,018 diff lines**, because the scratch folder lacked the build's own inputs: domain medallion PNGs, `witness.png`, `ada-portrait.jpg` and `dlw-chain.json` (sealed badges, chain head). From the root tree, without downloading content: 42 input files, 2.7 MB. The v0+11 row NR94 (5 links) stays LIT as a count of the key row only. It was never a count of all drift, and v0+11's text overstated it as "the" drift.

**Plan:** fetch only those inputs into the sparse checkout, rebuild in a scratch copy, then classify every remaining difference.

| call | statement (best guess) |
|---|---|
| D1 | with inputs present, what remains vs the live page is: the 5 key-row links, the build date, and possibly the chain head (if `dlw-chain.json` moved after the page was built). Nothing else. |
| D2 | after adding the 5 links to the template, the build equals the live page except the build date (and the head, if D1 finds it moved) |
| D3 known-bad | drop one of the 5 links from the patched template: the comparison fails and names that link |
| D4 | `keepers.html` and `corpus.json` from the same build are compared with the live copies; drift reported, not fixed |

**Stop rule:** if D1 finds differences in more than these places, I report the classes and do not patch the template.
**Price:** about 2.7 MB fetched, no VM, about 15 calls.

### v0+12 results · 2026-12-10

| call | result | stamp |
|---|---|---|
| correction | without the build's inputs: 1,018 diff lines (NR95). With the 42 inputs (2.7 MB, NR96) | LIT |
| D1 | 2 differences: the 5 links and the build date; chain head matched (NR97) | LIT |
| D2 | after the patch, 1: the date only (NR98, N45) | LIT |
| D3 known-bad | THE LOOM dropped → 2 differences, `_build_check.py` exit 1, prints it (NR99, NR100, N46, N47) | LIT |
| D4 | `keepers.html` differs only by date; `corpus.json` identical (NR102, NR103) | LIT |
| not checked | the 64 keeper pages in `d/` (outside the checkout) | — |

ud0 PR #5 (stacked on #4), adds `_build_check.py`. The live pages say "built 2026-08-12". Chain 103/103 rows, 47/47 links; the tamper on D1_HUNKS was refused. Seals S190–S192. RULEBOOK v0+74.

## v0+13 · 2026-12-10 · the 64 keeper pages in `d/`. Pre-registration

**Observed at resumption:** ud0 #1–#5 were all merged by the owner (2026-12-10 12:40–12:41 UTC). `main` (fc4aceb) carries `resTol`, the rebuilt World V index (5,233), the sealed register, the front-door count (5,233), the template's 5 links and `_build_check.py`. mayhem #36 is still open. From here the work runs on `main`; no stacking.

**Priced before fetching (GitHub tree):** `d/` has 64 files, 1,780,189 bytes.

| call | statement (best guess) |
|---|---|
| K1 | with `d/` added to `_build_check.py`, a scratch rebuild on `main` differs from the 64 live keeper pages only by the `built` date (masked), so the check exits 0 |
| K2 | the 3 root outputs still match on `main` after the merges (exit 0 includes them) |
| K3 known-bad | one character changed in one live keeper page (a scratch copy): the check fails, exit 1, and names that page |
| K4 | `build.py` writes exactly 64 pages into `d/` and the live `d/` has exactly 64: no orphans either way |

**Stop rule:** if K1 finds content differences, I report them by page and class and do not change the template.
**Price:** 1.8 MB fetched, no VM, one pull request, about 15 calls.

### v0+13 results · 2026-12-10

| call | result | stamp |
|---|---|---|
| K1 | on `main`, 67 of 67 outputs match a scratch rebuild; exit 0 (NR104–NR106, N48, N49) | LIT |
| K2 | root pages still match after the merges (included in K1) | LIT |
| K3 known-bad | one character in `d/exereunesis.html` → exit 1, 66 of 67, names the page and line (NR109, NR110, N51) | LIT |
| K4 | 64 live, 64 built, no orphans (NR107, NR108, N50); a stray page → exit 1, named (NR111) | LIT |
| also | keeper pages carry no build date: they match byte for byte | LIT |

**Published check:** davidwise01.github.io/ud0/ shows "THE INDEX 5,233 SPHERES" with all 8 key-row links (NR112, N52).

**Correction (link):** earlier turns linked **0root.ai** as this front door. ud0 has no CNAME; its Pages site is davidwise01.github.io/ud0/. A stored copy of 0root.ai (dated 2026-12-09) shows a different page whose index link reads "4,176 spheres": the old literal. Its source repo is not attached to this session. AMBER: not verified live.

**Seen, not yet measured:** the published front door's headline and footer say **2,049 spheres**, while its index link says 5,233. These may count different things (the build's own corpus vs every world). Not yet checked.

ud0 PR #6 (on main). Chain 112/112 rows, 52/52 links; the tamper on OUTPUTS_MATCH was refused. Seals S193–S195. RULEBOOK v0+75.

## v0+14 · 2026-12-10 · what "2,049" and "5,233" each count. Pre-registration

**Known before computing (read, not counted):**
- In `build.py`, 2,049 is `NS = len(ALL)`: the slug-deduplicated spheres in its `BANDS`.
- 5,233 is THE INDEX's header total "spheres + 8 stewards across 5 worlds".
- THE INDEX has five world sections: THE CORPUS, THE FOLD, THE HALLWAY, SONIA, SONNY 5.

**Ambiguity flagged:** "a subset" could mean by slug or by link. **Committed reading:** by slug. A sphere's slug is `ALL[i][0]` in the build, and the first word of `data-s` in THE INDEX.

| call | statement (best guess) |
|---|---|
| C1 | every slug in `ALL` (2,049) appears in THE INDEX: 0 build-only slugs |
| C2 | the 2,049 sit entirely in one section, THE CORPUS (World I), and THE CORPUS has exactly 2,049 spheres |
| C3 | the other 3,184 (5,233 − 2,049) split cleanly by section: FOLD + HALLWAY + SONIA + SONNY 5 = 3,184, stewards excluded |
| C4 known-bad | a made-up slug added to a scratch copy of `ALL` shows up as exactly 1 build-only slug |

**Fix only if C1–C3 hold:** draft a label for the headline that says what each total counts. The wording is the owner's; I'll draft it and not push it unasked. If any call fails, report the mismatches by slug.
**Price:** no VM, no fetch, about 12 calls.

### v0+14 results · 2026-12-10

| call | result | stamp |
|---|---|---|
| C1 | case-folded: 0 build slugs missing from THE INDEX (NR121). Exact case: 2, `Akasha` and `The-Garden`, case only (NR120); THE INDEX stores all 5,241 search strings in lowercase (NR122) | LIT (reading disclosed) |
| C2 | THE CORPUS = the build's ALL, 2,049 = 2,049, the same set (NR113, NR114, N53) | LIT |
| C3 | the rest: FOLD 2,048 + HALLWAY 0 + SONIA 53 + SONNY 5 1,083 = 3,184; with the 2,049, all five sections sum to 5,233; stewards 8 are separate (NR115–NR119, N54) | LIT |
| C4 known-bad | one made-up slug → exactly 1 build-only slug (NR123, N55) | LIT |
| seen | THE FOLD is 1 short of World I (N56), but they share only 131 slugs: different sets, the near-tie means nothing by itself. 2,048 = 2¹¹ | noted |
| seen | one FOLD entry's search text begins `../the-4096` (a path, not a slug) | not measured |

**So:** 2,049 is World I (THE CORPUS), the spheres `build.py` sorts into 64 domains. 5,233 is all five worlds. Both are right.

**Draft label, not pushed (the wording is the owner's):** the front door's `counts` line could read "2,049 SPHERES IN WORLD I · 64 DOMAINS · …", and its footer "64 domains · 2,049 World I spheres · …". That way the 5,233 on the index link reads as the all-worlds total.

Chain 123/123 rows, 56/56 links; the tamper on CORPUS was refused (NR114, N53, N54). Seals S196–S198. RULEBOOK v0+76.

## v0+15 · 2026-12-10 · THE INDEX's two "broken" entries. Pre-registration (after the source lookup; disclosed)

**Disclosed deviation:** I traced both entries before writing this block. What I found changes the calls, so the lookup counts as context, not as a prediction.

**Correction (first principles):** neither entry is broken.
- **`-we-`** (SONNY 5) is a real sphere name. `world5/i13.json` registers slug and title "-we-", `world5/-we-.html` exists, and so does its seal `world5/seals/-we-.dlw`. My v0+14 "clean name" pattern `[a-z0-9][a-z0-9._-]*` was wrong to require a letter or digit first. **Retracted:** the claim in v0+14 that it is a broken entry.
- **`../the-4096`** (THE FOLD) is deliberate. `world2/fold.json` gives the slug as `../the-4096`, so the generated link `world2/../the-4096.html` resolves to the root page `the-4096.html`, which exists. That is a cross-folder reference. "Fixing" it at the source would rewrite the owner's `fold.json` and move the link.

**Decision:** no source edit. The right instrument is the one the v0+14 pattern stood in for, badly: **does every link in THE INDEX resolve to a page in the repo?**

| call | statement |
|---|---|
| L1 | every THE INDEX link under `davidwise01.github.io/ud0/`, normalised (`..` resolved, `#` dropped), names a file in the `main` tree: 0 unresolved |
| L2 | the two flagged entries resolve: `the-4096.html`, `world5/-we-.html` |
| L3 known-bad | a scratch copy with a planted `world2/../x.html` entry gives exactly 1 unresolved, named |
| L4 | the check runs from the tree listing alone (no page content fetched) and goes in ud0 as `_index_links_check.py`, one pull request |

**Price:** no VM, nothing fetched, about 12 calls.

### v0+15 results · 2026-12-10

| call | result | stamp |
|---|---|---|
| L1 | 3,340 site links, 0 unresolved; exit 0 (NR125, NR127) | LIT |
| L2 | `the-4096.html` and `world5/-we-.html` both exist (NR128) | LIT |
| L3 known-bad | planted `world2/../x.html` → 1 unresolved, named, exit 1 (NR129, NR130, N59) | LIT |
| L4 | runs from `git ls-tree` names only; ud0 PR #7 | LIT |
| also | the 2,049 links to other repos are exactly the World I sphere repos (N58) | LIT |

**Retracted (v0+14):** "two entries whose search text isn't a name". Both are legitimate. The pattern was the defect.
Chain 130/130 rows, 59/59 links; the tamper on UNRESOLVED was refused. Seals S199–S201. RULEBOOK v0+77.

## v0+16 · 2026-12-10 · the 414 names THE INDEX lists more than once. Pre-registration

**Known before computing:** in v0+15's pricing, 414 search-text first words occur more than once among THE INDEX's 5,241 entries. Their split by section has not been looked at.

**Ambiguity flagged:** "the same sphere" could mean the same title, the same page, or the same seal. **Committed reading:** an entry's *title* is its link text and its *page* is its resolved link. A shared name is:
- (a) a **twin** if the titles match ignoring case and spacing;
- (b) a **collision** if the titles differ.

Separately, I record whether the two entries open the same page.

| call | statement (best guess) |
|---|---|
| T1 | the 414 names account for 828 entries: each repeated name occurs exactly twice, none three or more times |
| T2 | most of them, at least 131, are World I × THE FOLD pairs (the 131 shared slugs of v0+14); the rest pair World V with an older world |
| T3 | the majority are twins (a): best guess at least 80% share a title |
| T4 | no two entries with a shared name open the same page. A same-page pair would be a true duplicate listing, counted twice in 5,233 |
| T5 known-bad | a made-up pair (same name, different titles) planted in a scratch copy lands in (b), and a same-page pair lands in T4's count |

**Fix only if T4 finds true duplicates:** then 5,233 overcounts, and I report by how many. Twins and collisions are reported, not changed.
**Price:** no VM, nothing fetched, about 12 calls.

### v0+16 results · 2026-12-10

| call | result | stamp |
|---|---|---|
| T1 | not "each exactly twice": among spheres, 372 names twice and **41 three times** (World I × FOLD × V); 413 names, 867 entries (NR132–NR135, N60, N61). The 414th is the stewards' word "the", ×7 | **DEAD** |
| T2 | World I × FOLD = 90 + 41 = **131**, as in v0+14 (N62). Every other repeat involves SONNY 5: 233 with World I, 49 with FOLD (N63) | LIT |
| T3 | as registered, 60 of 413 match (14.5%, not ≥80%) (NR139) | **DEAD** |
| T3 post hoc | World I's link text is its slug, so read hyphens as spaces: 373 match (90.3%) and 40 differ (NR140, NR141, N64). The 40 look like longer titles for the same subject ("THE ADSR" vs "THE ADSR ENVELOPE"), not clashes. I haven't checked them against page content | AMBER |
| T4 | 0 sphere names whose entries open the same page (NR142): **5,233 has no double-listed sphere** | LIT |
| T5 known-bad | a planted same-page, different-title pair adds exactly 1 to each count (NR143, NR144, N65, N66) | LIT |

**Reading:** the repeats are spheres retold. World I's repo, THE FOLD's page and World V's page are distinct pages that share a name, usually with the same subject. They are not duplicate listings. No fix.
Chain 144/144 rows, 66/66 links; the tamper on SPHERE_TRIPLES was refused (5 places). Seals S202–S204. RULEBOOK v0+78.

## Closing table (standard form) · ns_review · 2026-12-10

*Appended by close_audit v0+1. The original closing text above is unchanged; this block restates it in the form `machina/closing_check.py` reads. Each reason is the thread's own line, with table cells joined by " — " and bold marks removed.*

**Stamps:** 144 rows, 134 LIT, 0 AMBER, 10 DEAD

- NR4: C3 min G never below its start (0) — falls to −0.0025 at snapshot 5 (0.9% of max G), then recovers to −0.0010 by snapshot 20; below 0 at all 20 later snapshots — DEAD
- NR6: C5 known-bad: spike at k = 3·NZ + 16 — silent: that node's G is 1.7e-5, so the max never moved — DEAD (design fault)
- NR12: E1 every G < 0 within 2 cells of the ball — 38 negative nodes, 24 farther than 2 cells — DEAD
- NR13: E2 none on the axis row or the wall row — axis 1, wall 7 — DEAD
- NR15: E4 the most negative is on the travel side — dj = −5: behind the ball — DEAD
- NR25: D3 snapshot 5 = 37 rear / 1 front — 34 rear only + 3 both, 1 front only — DEAD (37 = 34 + 3; the front count stands)
- NR32: O1 (brief) all 11 adjacent to an outflow edge — 0 — DEAD
- NR33: O1b (brief) nearest edge is outflow for all 11 — 0 — DEAD
- NR35: O2 (brief) the "both" node is adjacent to outflow — 0 — DEAD
- NR44: U3 (brief) downwind gives more than central — 6 < 7 — DEAD (as flagged before the run)

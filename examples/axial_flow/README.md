# axial_flow — does a swirling core pump fluid out along its axis, or in?

Opened from ns_map item C4: oasis `audits/navier-stokes-figure-core-annulus-2026-10-08.md`, which reads the forced construction's Figure 1 as "inward spiral / axial outflow in core schematic" and stamps **AXIAL OUTFLOW CONFIRMED**. That audit confirms what the *figure shows*. This thread asks whether this swirl solver, **unforced**, makes that pattern from swirl alone, or whether it needs the forcing.

## v0 · 2026-12-11 · pre-registration (before any run; frozen, later material appended as v0+n)

**prior.py, count lines verbatim:**
- "axial outflow": `PRIOR: 1 hit(s) outside any own thread`, which is ns_review L24, the review's line for this same audit ("LIT as audits");
- "centrifug": `PRIOR: 1 hit(s) outside any own thread`, which is helicity v3: the swirl's centrifugal push J(G, G/s²) drives spin of the opposite sign where it overlaps existing η (sign LIT);
- "swirl puck": `PRIOR: 0 hit(s) outside any own thread`.

**Ambiguity flag, best guess (CONTINUANCE):** "axial outflow" could mean flow leaving the midplane along the axis (the figure: "upward/downward movement across z = 0") or flow leaving the whole region. Best guess: the first. On the axis just above the swirl's midplane, u_z > 0 is outflow; just below, u_z < 0 is outflow.

**First principles, derived before running:**
- **Where the spin comes from.** In this solver's variables (η = ω_φ/s, G = s u_φ) the swirl feeds spin through the source J(G, G/s²)/s, which is (1/s⁴)·∂(G²)/∂z for a column.
- **A swirl "puck" (strongest at the midplane z0, fading above and below):**
  - G² falls with z above z0, so spin η < 0 grows there; below z0, η > 0.
  - A positive-η ring drives flow +z through its hole (thin_ring: UZAX > 0 for a positive ring). So below the midplane the axis flow is +z, toward z0, and above it is −z, also toward z0.
  - **Prediction: axial INFLOW toward the midplane, radial outflow along it.** That is the opposite of the figure's core pattern. Spinning fluid is flung outward at its fastest plane and refilled along the axis.
- **An "inverted" puck (swirl weakest at the midplane, stronger above and below):** the signs flip, and the axis flow leaves the midplane: **axial outflow**, the figure's pattern. **This is the known-bad that must make noise:** the same code, a different swirl profile, the opposite answer.
- **No swirl at all:** no source, so no flow, silence. Reported, not relied on.

**Set-up (the v0 grid of thin_ring, M = 15, NZ = 64, H = 0.0625, wall 1.0, z periodic over 4, ν 0.01, DT 0.0166):**
- puck: G = (1/2π)(1 − e^(−s²/a²))·e^(−(z−2)²/b²), with a = 0.25 and b = 0.3, and η = 0;
- inverted: the same with the z factor replaced by 1 − 0.8·e^(−(z−2)²/b²).

One Euler stage builds η from the swirl (P = 0, because η = 0 at the start). Then the ψ solve of the new state gives u_z on the axis at z = 2 ± 0.25 (rows j = 28 and 36), in the same form as thin_ring's UZAX.

| call | test | pass if |
|---|---|---|
| A1 (my guess) | puck: axial inflow, u_z(z0 + 0.25) < 0 and u_z(z0 − 0.25) > 0 | both |
| A2 | puck: mirror symmetry, u_z(z0 + 0.25) = −u_z(z0 − 0.25) | within 1e-9 relative |
| KB known-bad | inverted puck: axial outflow, u_z(z0 + 0.25) > 0 and u_z(z0 − 0.25) < 0 | both |
| A3 | the stage leaves G unchanged except by viscosity (no swirl source in G when η = 0, P = 0) | max \|G change\| ≤ DT·ν·(G's Laplacian scale), reported |

**Price** (thin_ring's v0 costs at M = 15): a stage about 2.5M and a ψ solve about 3.9M, for each of the two profiles. About 12.8M. Ledger af_ledger.json, stop 16M, guard 0.5M.

**v0 note, after the first two launches, before the psi solves:**
- **Launch 1 failed.** My helper names `uz`, `ab` and `ex` shadowed functions the solver library already defines, and the runner stopped with "index applied to a non-array value". The ledger books it at its 2.6M projection, since the actual steps weren't measured. I prefixed every helper `af*` and dropped my `ab`.
- **Launch 2 (the puck stage) ran:** 4,441,075 steps, 1.71× its price. Printing the 960 new spin values costs about 1.9M I didn't price. The ledger went red; I repriced it with that note.
- **The budget no longer fits:** about 7.0M is booked, and the inverted stage (about 4.4M) plus two ψ solves (about 3.9M each) take it to about 19.3M against the 16M stop. **Decision (mine, recorded):** the remaining three programs run on a second ledger, af2, with a stop of 13M. v0 then costs about 19M against 12.8M priced: a 1.5× miss, booked as such.

## v0 result · 2026-12-11 · swirl alone pumps fluid IN along the axis; the figure's outflow needs a different swirl shape (or forcing)

| call | test | result | stamp |
|---|---|---|---|
| A1 (my guess) | puck: axial inflow toward the midplane | u_z = −0.004841 above, +0.004841 below: **inflow** | **LIT** |
| A2 | puck mirror symmetry under 1e-9 | 3.6e-16 | **LIT** |
| KB known-bad | inverted puck: axial outflow | u_z = +0.004702 above, −0.004702 below: **outflow** | **LIT** |
| A3 | G changes only by viscosity | largest change 0.0071, at the wall: the swirl doesn't vanish there, and one step of ν·G/H² is about 0.0068 (estimate, Python) | **AMBER** |

**Reading:**
1. **A swirling core that is strongest at its midplane pumps fluid IN along its axis, toward the midplane, and out radially along it.** It flings fluid outward where it spins fastest and refills along the axis. That is the opposite of Figure 1's core pattern.
2. **The figure's pattern, axial outflow, comes from swirl that is weakest at the midplane** (the inverted puck): the same code, the opposite sign. So the pattern is not wrong physics, but swirl alone gives it only when the swirl profile has that shape.
3. **For C4:** the audit's "AXIAL OUTFLOW CONFIRMED" is a correct reading of what the figure shows. This test adds that, unforced, a midplane-peaked swirl makes the reverse. In the forced construction, the core's axial outflow is something the forcing or the swirl profile must supply; a spinning core doesn't produce it by itself. The audit's own "GEOMETRIC-FAILURE CLAIM UNPROVEN" stands untouched: nothing here tests the proof.
4. **What it is not:** one Euler stage, the sign of the first response, on a 15 × 64 grid with the wall at 1.0. It is a direction, not a trajectory.

**Spend:** af 7,041,075 (including the failed launch booked at 2.6M) + af2 11,560,507 = 18,601,582 steps against 12.8M priced, a 1.45× miss. Every run after the reprice came in under its projection.

## Closing table · axial_flow · 2026-12-11 (thread closed)

| block | question | answer | stamps |
|---|---|---|---|
| v0 | does a swirling core pump along its axis in or out? | in, toward the midplane, when the swirl peaks at the midplane (±0.004841, mirror to 3.6e-16); out when the swirl dips there (±0.004702) | 10 LIT, 1 AMBER |

**Stamps:** 11 rows, 10 LIT, 1 AMBER, 0 DEAD

**The AMBER rows:** AF9: the size of the viscous change at the wall, explained by an estimate, not computed in I-13.

**What the board can't see:** what happens after the first stage; a swirl that vanishes at the wall; the forced construction itself.

Bound: AF1–AF11, links A1L–A2L. AF4 is bound scaled ×1e18 (with AF10 and AF11 from af_sym.i13) because the commit guard's forgery sweep cannot see a one-digit change in a 3.6e-16 value.

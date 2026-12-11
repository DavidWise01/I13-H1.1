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

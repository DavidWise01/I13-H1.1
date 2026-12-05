# A toroidal flow, not a doughnut

The brief: *"its a torroidal flow not a dougnat, think 4 quads, 3 sectors, 2 halves, 1 core {{ quad a sector 1 side light,
quad b sector 2 side light, quad c sector 3 side dark, quad d sector 1 side dark }} each with vectors or sworls with
arrows pointing six ways {{ x , y : z }} + n/s/e/w = qcd 8 + 1 1"*.

Readings committed to (AMBER):
- **Toroidal flow:** a vortex ring. Fluid runs up a core, out over the top, down the outside and back in underneath. The
  ring shape is the circulation, not a solid.
- **Quads:** the four quadrants of a cut through the axis: a upper-right, b upper-left, c lower-left, d lower-right.
  Upper is "light", lower is "dark".
- **4 + 3 + 2 + 1 = 10:** the ten numbers of a symmetric 4 x 4 tensor, whose upper triangle has rows of 4, 3, 2 and 1.

## The flow: Hill's spherical vortex, in I-13 (`hill.py`)

This is the exact steady vortex ring of an ideal fluid. Units: radius 1, far speed 1, density 1, in the frame moving with
it. Stream function: inside, `psi = (3/4) s^2 (1 - r^2)`; outside, `psi = -(1/2) s^2 (1 - 1/r^3)`. Velocities come from psi
by central differences in I-13. Checks on a 40 x 40 grid of the cut:

| check | worst over the grid |
|---|---|
| velocity against the closed form inside | 3.0e-8 |
| divergence (incompressible) | 1.7e-12 |
| swirl per radius inside = 15/2 everywhere (steady Euler) | 1.4e-8 |
| swirl outside = 0 (no swirl outside) | 2.2e-7 |
| **known-bad: a doughnut flow psi = s^2 (1 - r^2)^2** | divergence 1.7e-12 (passes), **swirl-per-radius spread 14.9 (fails)** |

Any stream function gives a divergence-free flow, so the divergence check cannot catch the fake. The steady-Euler check
catches it by a factor of 1e9. Only a flow whose swirl per radius is constant along streamlines can stand still. 4.3M VM steps.

## The four quads (`quads.py`)

Mean flow over each quarter disk inside the vortex:

| quad | u_x | u_z | bearing (0 = up/north, 90 = right/east) |
|---|---|---|---|
| a upper-right (light) | +0.238 | +0.376 | 32.4 |
| b upper-left (light) | -0.238 | +0.376 | 327.6 |
| c lower-left (dark) | +0.238 | +0.376 | 32.4 |
| d lower-right (dark) | -0.238 | +0.376 | 327.6 |

- Every quad carries net flow **north**. The core jet dominates the inside of the ring.
- The upper (light) half spills **outward** and the lower (dark) half draws **inward**. So light against dark is outflow
  against inflow.
- The flow pairs **diagonal** quads: a with c, b with d. It is symmetric under a half-turn about the centre. **The stated
  sector pairing (a with d as "sector 1") is not what the flow pairs.** Recorded as dissent, not resolved.
- The ring is round, so all **three sectors** around the axis carry the same flow. Any difference between sectors would
  have to come from outside the flow (light, for example).

## The ten numbers: rows 4, 3, 2, 1

At each quad's centre (s = 0.5, z = ±0.5) and at the core, I-13 builds the flow's energy-momentum table: energy u^2/2,
momentum u_i, momentum flux u_i u_j + p delta_ij, with p from Bernoulli. The upper triangle has rows of **4** (energy and
the three momenta: four entries, a "n/s/e/w" row), **3**, **2** and **1**. Those last six are the stresses on the
x, y and z axes, the "six ways".

| point | row 4 | row 3 | row 2 | row 1 | principal values (Jacobi in I-13) |
|---|---|---|---|---|---|
| quad a | .1406 .3750 0 .3750 | .2969 0 .1406 | .1562 0 | .2969 | -0.2616, 0.1563, 0.1563, 0.8398 |
| core | 1.1250 0 0 1.5000 | -.1250 0 0 | -.1250 0 | 2.1250 | -0.1250, -0.1250, 0.0439, 3.2061 |

- All four quads have the same principal values: the quads differ only by reflection.
- The core is different: a strong jet along the axis and low pressure.
- I-13's principal values agree with numpy to 1e-16.
- Mixing energy and momentum in one table is a layout, not a relativistic tensor. AMBER.

## On "qcd 8 + 1 1"

The count matches (10 = 8 + 1 + 1), but the structure does not. Under rotations, these ten numbers split as
**1 + 3 + 6**: an energy, a momentum vector and a stress. The stress splits further into pressure (1) and shear (5):
**1 + 3 + 1 + 5**. QCD's 8 is the count of the generators of SU(3) (3^2 - 1). Nothing here is SU(3).

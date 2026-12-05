# The swirling ring settles the quads

Follows `examples/toroidal_flow`. Without swirl, Hill's vortex pairs its quads diagonally (a with c, b with d). The stated
map pairs a with d as "sector 1". Here a swirl around the axis is added to test that.

## The flow (`swirl.py`, all in I-13)

A swirling Hill's vortex inside a sphere with a slip wall: an exact steady solution of the Euler equations. With swirl
s u_phi = K psi, steady axisymmetric Euler reduces to `E^2 psi + K^2 psi = -C s^2`. The solution that is regular on the
axis and zero on the sphere is

    psi = s^2 g(r),   g(r) = (C/K^2) [ (j1(K r)/(K r)) / (j1(K)/K) - 1 ],   j1(x) = sin x / x^2 - cos x / x

with C chosen so the core jet matches Hill's (u_z = 3/2 on the axis). As K → 0 this returns to Hill's vortex.

| check (central differences, h = 1e-3) | result |
|---|---|
| steady-Euler residual, K = 3 | **3.0e-6** (finite-difference level) |
| steady-Euler residual, K = 0.05 | 3.6e-6 |
| K → 0 limit, distance from Hill's g at r = 0.5 (K = 0.05) | 1.3e-5 (goes as K^2) |
| **known-bad: Hill's psi with swirl bolted on (not re-solved), K = 3** | **residual 1.68**, 560,000x larger |

Swirl cannot be painted onto a vortex ring. The ring has to re-shape itself to carry it (C falls from 7.5 to 3.57 at
K = 3), or it will not stand still.

## The quads (mean over each quarter disk of the cut y = 0)

| quad | u_x | u_y (swirl) | u_z |
|---|---|---|---|
| a upper-right | +0.210 | **+0.327** | +0.335 |
| b upper-left | -0.210 | **-0.327** | +0.335 |
| c lower-left | +0.210 | **-0.327** | +0.335 |
| d lower-right | -0.210 | **+0.327** | +0.335 |

- **With swirl, no two quads are the same any more.** Each quad points into its own octant of (x, y, z).
- **The two pairings live on different components:**
  - the flow in the cut (u_x) pairs **diagonals**: a with c, b with d;
  - the swirl (u_y) pairs **sides**: **a with d** (the right side, where the swirl comes toward the viewer) and b with c.
- **So the stated "sector 1 = a and d" is the swirl's pairing.** The dissent from `toroidal_flow` resolves to both being
  right, on different components. Not resolved: the stated map puts b and c in different sectors (2 and 3), but the swirl
  gives them the same sign.
- Reading, AMBER: ±x, ±y, ±z (the six arrows) combine into 8 octant directions. This ring uses 4 of them (all with +z).

21.5M VM steps.

## Not done here

The full melt, Hill's vortex decaying under viscosity, needs an axisymmetric Navier-Stokes solver with a variable-
coefficient Poisson solve (the E^2 operator). On the vortex solver's budget that will not fit the 8M-step ceiling without
a faster solver, so it is parked rather than half-done.

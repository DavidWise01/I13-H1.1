# Navier-Stokes in I-13, at the primitive scale

2D incompressible Navier-Stokes on the periodic square [0, 2 pi)^2, in vorticity-streamfunction form:

    d omega / dt = J(psi, omega) + nu lap(omega),    lap(psi) = -omega,    u = d psi / dy,  v = -d psi / dx

Everything runs in I-13 (`ns.py`):
- **Advection:** Arakawa's Jacobian, the average of three central forms. It conserves energy and enstrophy exactly in
  space.
- **Viscosity:** the 5-point Laplacian.
- **Streamfunction:** solved exactly in Fourier space with the same 5-point eigenvalues, using a separable complex DFT
  written in I-13. Its cos/sin tables come from Taylor series.
- **Time stepping:** Heun (the explicit trapezoid).
- **Diagnostics:** energy E = (1/2) sum psi omega h^2, enstrophy Z = (1/2) sum omega^2 h^2, and the Taylor-Green amplitude.

The host only carries the vorticity field (shortest round-trip decimals) between programs. One Heun step costs about
3.1M VM steps on a 16 x 16 grid. A 32 x 32 Poisson solve alone would exceed the 8M ceiling, so the grids are 8 x 8 and
16 x 16.

## 1. Taylor-Green: an exact answer to hit

omega = 2 sin x sin y, nu = 0.1, dt = 0.05, 20 steps to t = 1. The advection term cancels exactly for this flow, so the
amplitude only decays. For this one mode, the discretised equation predicts the amplitude in closed form:
`(1 + z + z^2/2)^20`, with z = nu dt lambda_h and lambda_h = -(8/h^2) sin^2(h/2).

| grid | I-13 amplitude at t = 1 | discrete prediction | miss | error against the continuum, e^-0.2 |
|---|---|---|---|---|
| 8 x 8 | 0.8270208558277 | 0.8270208558277 | 2e-16 | 8.29e-3 |
| 16 x 16 | 0.8208296062656 | 0.8208296062656 | 1e-15 | 2.10e-3 |

- The I-13 solver hits its own discrete prediction to machine precision.
- The error against the exact continuous solution falls by a factor of **3.95** from 8 to 16 points. That is second-order
  convergence (4 expected).

## 2. A genuinely nonlinear flow, no viscosity

omega = 2 sin x sin y + 1.5 sin 2x sin 3y. The two modes interact; the Taylor-Green part's amplitude moves from 1.000 to
1.006. 40 steps.

| advection scheme | energy drift | enstrophy drift |
|---|---|---|
| Arakawa | +7.4e-6 | +3.3e-5 |
| **known-bad: one central form alone** | **+1.7e-2** | **+9.7e-2** |

With no viscosity, energy and enstrophy must be conserved. Arakawa's scheme keeps them to the time-stepping error. The
known-bad scheme creates energy out of nothing, 2,300 times faster, and it made noise as it should.

## 3. The energy budget, with viscosity

The same nonlinear flow at nu = 0.05: energy must fall at exactly dE/dt = -2 nu Z. Over 20 intervals the worst miss is
**8.8e-5** (finite differencing in time). E goes from 10.94 to 6.84.

## Cost

Taylor-Green 10.2M (8 x 8) and 76.9M (16 x 16) VM steps. The nonlinear runs took 152.5M, 140.0M and 152.5M.

## Where this goes

This is the fluid half of a plasma. Magnetohydrodynamics adds the Lorentz force j x B to this equation and an induction
equation for B. Its 2D form uses the same Jacobian and the same Poisson solve for the magnetic flux function, so the solver
above is the base it would be built on.

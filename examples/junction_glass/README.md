# The junction in the glass house

A Josephson junction's two electrodes are a plate pair across a nanometre oxide gap. This example asks how the Casimir
pull across that gap compares with the junction's own coupling energy E_J. All arithmetic is in I-13 (`junction.py`),
checked against scipy (`ref.py`).

## Inputs (stated, AMBER)

- Electrodes: aluminium, plasma frequency 15 eV; and electrum, 9 eV (as in `examples/glass_house`).
- Gap: 1 and 2 nm of **vacuum**. The oxide's own permittivity is not modelled; a dielectric filling weakens the pull,
  so these numbers are an upper bound in that respect.
- Junction: J_c = 100 A/cm^2 over 1 um^2, so I_c = 1 uA. Aluminium gap Delta = 0.18 meV.

## The Casimir energy across the gap

`E/A = (hbar c / (32 pi^2 d^3)) I`, with I a Lifshitz double integral (plasma model). Quadrature: x = t^2, Simpson
800 panels, run as four I-13 programs carrying the partial sum; TM inner integral z = zmax u^2, Simpson 60 panels.

- **Control:** with W = 1e4 (a near-perfect mirror), I-13 gives I = 0.9992 of the perfect-mirror value -4 pi^4 / 90. The
  first-order skin-depth correction predicts exactly 1 - 8/W = 0.9992.

| electrodes, gap | I in I-13 | I, scipy | E/A (J/m^2) | over 1 um^2, in kelvin |
|---|---|---|---|---|
| Al, 1 nm | -0.091893 | -0.091893 | -9.199e-3 | **-6.66e8 K** |
| Al, 2 nm | -0.178395 | -0.178395 | -2.232e-3 | -1.62e8 K |
| electrum, 1 nm | -0.0557113 | -0.055711 | -5.577e-3 | -4.04e8 K |
| electrum, 2 nm | -0.109648 | -0.109648 | -1.372e-3 | -9.94e7 K |

- At these gaps the pull is in its short-range (van der Waals) form: the energy falls as d^-2.04 between 1 and 2 nm.
  The pressure at 1 nm is then about 2.04 |E|/d ≈ 1.9e7 Pa, roughly 185 atmospheres. That is a finite-difference
  estimate, AMBER.

## The one number

**E_J = hbar I_c / (2e) = 23.84 K. The Casimir binding across 1 nm of aluminium junction is 2.8e7 times E_J**
(6.8e6 at 2 nm; electrum 1.7e7).

The two energies do different jobs. The Casimir energy depends on the gap, not on the phase phi, so it does not enter the
lock law: it holds the electrodes together and leaves the dynamics alone. Read as "the vacuum adds a term to the
junction's equation", the joining is **DEAD**. It joins the shells only as a scale.

## The ceiling on what superconductivity can touch

Superconductivity changes the electrodes' response only below the pair-breaking edge 2 Delta / hbar. The share of the
Casimir energy carried by those frequencies is about zD * g(0), with zD = 2 d (2 Delta / hbar) / c = 3.65e-6 at 1 nm, and
g(0) is the integrand at zero frequency.

- g(0) = -1.204 in I-13. The TM part alone is int x ln(1 - e^-x) dx = -zeta(3) = -1.20206; TE adds the rest.
- That share is **3.2e4 K at 1 nm, about 1,300 E_J** (340 E_J at 2 nm). It is a **ceiling**: the most a transition
  to superconductivity could move. The real change is a fraction of it, which is not computed here. AMBER.

110,989,413 VM steps.

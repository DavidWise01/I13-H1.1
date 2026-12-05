# four_forces: --&-- weak, --@-- electromagnetic, --#-- strong, --~-- fusion/fission (I-13)

`forces.py` builds everything in I-13 from carrier masses, couplings and one nuclear density.
- exp and ln are series, the cube root is Newton's method.
- No exponent literals: 10⁻³⁹ is written as exp(−39 ln 10).

## Part 1: the three forces as exchange potentials
Each force is V(r) = −α ħc e^(−r/λ)/r, with λ = ħ/(mc) for its carrier. Its strength at distance r is α_eff(r) = r|V|/ħc.

| glyph | carrier | range λ | α at 0.001 fm | at 1 fm | at 10 fm |
|---|---|---|---|---|---|
| --#-- strong | pion, 139.57 MeV, g²/4π = 13.6 | 1.414 fm | 13.59 | 6.70 | 0.0115 |
| --@-- EM | photon, massless | ∞ | 0.00730 | 0.00730 | 0.00730 |
| --&-- weak | W, 80379 MeV, g_w = 0.65 | 0.00245 fm | 0.0224 | 4.2e-179 | ~0 |

Crossings:
- # equals @ at 10.65 fm;
- & equals @ at 0.00375 fm. Inside that distance the weak force is stronger than EM.
- # and & never cross in this model, because the pion picture keeps # at about 13.6 all the way in. At such short distances the real strong force is carried by gluons, not pions, and the pion picture stops applying (AMBER).

Not asked for, printed once for scale: gravity between two protons, G m_p²/ħc = 5.9e-39.

Checks: e computed as 2.718…, ln 10 as 2.303…, and the cube root of 1000 as 10, exact.

## Part 2: --~-- the fusion/fission principle, built from the forces
**#: strong bonds.** A nucleus is A nucleons packed face-centred-cubic, with a bond of energy ε between nearest neighbours. Because the force is short-range, each nucleon has at most 12 bonds.
- Measured on 25 spherical fcc clusters (A = 13 to 767): bonds = 6A − c·A^(2/3), with c = 8.08 (relative rms 2.1%).
- An np bond is stronger than an nn or pp bond. This gives a potential symmetry cost −a_p(N−Z)²/A.

**@: Coulomb.**
- The self-energy of a uniform sphere, integrated numerically, gives 3/5 to 3e-8.
- With R = r₀A^(1/3) and r₀ = 1.143 fm (from a density of 0.16 fm⁻³), a_c = 0.756 MeV.

**Pauli cost of N ≠ Z.** Two Fermi seas at E_F = 36.8 MeV, using the exact 5/3 powers.

**Calibrations, two measured values used once each:**
- ε comes from the binding of ¹⁶O (127.62 MeV), giving ε = 3.23 MeV.
- a_p comes from requiring that the most stable A = 56 nucleus has Z = 26 (iron). Any a_p from 15.4 to 35.7 gives that; the midpoint 25.5 is used.

**Results.** B(A, Z) is maximised over Z for every A from 4 to 260.

| | kinetic symmetry only | **full** | known-bad: no Coulomb | measured (check only) |
|---|---|---|---|---|
| peak of B/A at A | 134 | **81** | 260 (no peak) | 56–62 |
| peak B/A (MeV) | 10.80 | **10.19** | 13.51 | 8.79 |
| most stable Z at A = 238 | 79 | **100** | 119 | 92 |
| B/A at 238 | 10.62 | **9.13** | 13.40 | 7.57 |
| fission Q, 236 → 2 × 118 (MeV) | 39.9 | **217.5** | **−228.8** | ≈ 200 |
| fusion Q, ¹²C + ¹²C → ²⁴Mg (MeV) | 45.4 | **41.6** | 49.9 | 13.9 |

Stamps:
- LIT, the principle: B/A rises, peaks and falls. Light nuclei fusing and a heavy nucleus splitting both climb toward the peak, so both release energy. The peak exists only because @ (long range, every proton repels every proton) loses to # (short range, saturates) as A grows.
- LIT, known-bad: switch @ off and the curve never turns over, and fission absorbs 229 MeV instead of releasing it.
- AMBER, the numbers:
  - fission Q is within 9% of measured;
  - the peak sits at A = 81 instead of about 60, and is 16% too high;
  - fusion Q of light nuclei is about 3× too large, because a 12-nucleon fcc cluster is a poor nucleus;
  - Z at A = 238 is 100 instead of 92, because the window for a_p is wide.
- --&-- has no term in the binding. It enters ~ elsewhere: it is the only force that turns a proton into a neutron, which is the first step of hydrogen fusion in a star. Not modelled here.

Cost: about 33M VM steps in total.

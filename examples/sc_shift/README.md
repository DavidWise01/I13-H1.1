# How much does the vacuum feel superconductivity?

Follows `examples/junction_glass`. That example put a ceiling on the superconducting change in the Casimir energy across a
junction gap (about 1,300 E_J at 1 nm). Here is the actual change.

## Model (`scshift.py`, all arithmetic in I-13)

- **Normal electrode:** Drude, `eps_n(i xi) = 1 + sig0 / (eps0 xi (1 + xi/gam))`.
- **Superconducting electrode:** T = 0, dirty limit, Mattis-Bardeen:
  `sigma_1s / sigma_n = s(x) = (1 + 1/x) E(k) - (2/x) K(k)`, with `x = hbar w / 2 Delta` and `k = (x - 1)/(x + 1)`;
  s = 0 below the gap. The weight it loses goes into a delta function at w = 0, the superfluid. The loss is weighted by
  the real normal-state sigma_n(w), so the dirty-limit form is not trusted above the scattering rate.
- **Elliptic integrals:** by the arithmetic-geometric mean, 20 rounds, in I-13.
- **The Lifshitz difference E_s - E_n** is written without cancellation: the permittivity difference is factored out of
  r_s - r_n for both polarisations.
- **Inputs (stated, AMBER):** wp = 15 eV, sig0 = 5e7 S/m (so hbar gam = 0.061 eV and the London depth is 136 nm),
  Delta = 0.18 meV, a vacuum gap, and 1 um^2 of junction. E_J = 23.84 K (I_c = 1 uA).

## Controls

- **Sum rule:** the weight lost from sigma_1 must integrate to exactly pi^2/4 (in units of 2 Delta / hbar times sigma_n).
  I-13 gives **2.467329** against 2.467401. The 3e-5 shortfall is the tail beyond x = 1e5, which was cut off.
- **Permittivity change against scipy:** it agrees to 1e-9 at xi = 2 Delta / hbar, and to 2e-4 at 0.01 of that.
- **Quadrature:** at the gap frequency, 300 and 1,200 panels agree to 1e-11, and a tight scipy integral agrees to 1e-9. A
  default-tolerance scipy integral in the first prototype was 1.6% off there. I-13's value is the one used.

## Result

241 frequencies over 12 decades, 49 programs per gap; 316,404,153 and 312,671,659 VM steps.

| gap | TM | TE | **total shift, 1 um^2** | / E_J |
|---|---|---|---|---|
| 1 nm | -5.237 K | -3.961 K | **-9.20 K** | **0.386** |
| 2 nm | -1.296 K | -3.721 K | **-5.02 K** | 0.210 |

- Superconductivity makes the electrodes better mirrors, so the vacuum binds them **more** strongly. Across 1 nm the binding
  gains **9.2 K over a square micron: 0.39 E_J**. That is the same order as the junction's own coupling, and
  **3e-4 of the ceiling** set in `junction_glass`.
- The TE part is the same zero-frequency mode on which the Drude and plasma descriptions disagree (`examples/glass_house`).
  Here superconductivity really does switch it on, and its share grows with the gap: 43% at 1 nm, 74% at 2 nm.
- The shift is still independent of the junction's phase phi. It changes what the vacuum does when the metal goes
  superconducting, not the junction's rhythm, so it still does not enter the lock law.
- For scale (AMBER inputs: Al critical field 10 mT, 100 nm electrodes): the condensation energy of one electrode over the
  same area is about 2.9e5 K. The vacuum shift is about 3e-5 of it.

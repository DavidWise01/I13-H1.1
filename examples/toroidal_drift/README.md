# A proton in a toroidal field, and why the field alone can't hold it

The first step into the toroidal plasma itself: one proton, pushed by the Boris method in I-13 (`boris.py`) through a
purely toroidal magnetic field.

## Set-up

- **Units:** q/m = 1 and B0 = 1 at R0 = 1, so the gyrofrequency there is 1. Time step dt = 0.05 (twenty steps per radian of
  gyration). 40,000 steps (t = 2,000) per case, two programs of 20,000; only the state carries between them.
- **Field:** B = B0 R0 / R around the torus, `B = (-y, x, 0) / R^2`. That is the vacuum field of a toroidal coil: no current
  inside, falling as 1/R.
- **Boris step:** a half rotation and a full rotation of the velocity, which keeps |v| exactly (there is no electric field).
- **Drift measurement:** z is sampled every 20 steps, and the least-squares slope is accumulated in I-13.
- **Prediction (guiding-centre theory):** v_z = (v_par^2 + v_perp^2 / 2) / (B R) in these units. Here B R = 1 everywhere,
  so v_z = v_par^2 + v_perp^2 / 2. The v_par^2 part is the curvature drift, the v_perp^2 / 2 part the grad-B drift.
- **Mirror:** every program is replayed in Python in the same operation order.

## Result

| case | drift in I-13 | predicted | relative miss | change in |v| | mirror |
|---|---|---|---|---|---|
| curvature (v_par 0.01, v_perp 0.001) | 1.004854e-4 | 1.005000e-4 | -1.4e-4 | 7e-15 | 2 / 2 bit-identical |
| grad-B only (v_par 0, v_perp 0.01) | 4.998226e-5 | 5.000000e-5 | -3.5e-4 | 8e-15 | 2 / 2 |
| mixed (0.01, 0.01) | 1.499923e-4 | 1.500000e-4 | -5.2e-5 | 9e-15 | 2 / 2 |
| mixed, half speed (0.005, 0.005) | 3.749238e-5 | 3.750000e-5 | -2.0e-4 | 4e-15 | 2 / 2 |
| **known-bad: straight uniform field** | **-2.2e-8** | 0 | (7,000x below the real drifts) | 5e-15 | 2 / 2 |

- Both drift terms appear separately and in sum, to a few parts in 10,000. The residual is mostly the fit: a line through
  a gyrating z(t) over a finite window.
- The straight field shows no drift beyond the same fitting residue, so the known-bad made the expected silence and the
  instrument can tell the two fields apart.
- Speed is kept to 1e-14, as the Boris method promises.
- 43,442,726 VM steps in total.

## Scaled to a hot proton (`scale.py`, inputs AMBER)

kT = 1.353 keV (the solar-core temperature from `examples/sc_warm`), B = 5 T, major radius 1.65 m. The thermal average of
v_par^2 + v_perp^2/2 is 2kT/m, so the mean vertical drift is 2kT / (qBR) = **328 m/s**. Across a 0.5 m minor radius that is
**1.5 ms**.

Ions drift one way and electrons the other. The separated charge makes a vertical electric field, and the E x B drift it
causes pushes the whole plasma outward. That is why a purely toroidal field cannot confine a plasma, and why toroidal
devices twist the field lines with a poloidal component.

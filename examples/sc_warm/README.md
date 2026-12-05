# The vacuum shift, warmed from 0 to Tc

Follows `examples/sc_shift`: aluminium electrodes, a 1 nm vacuum gap, 1 um^2 of junction, all arithmetic in I-13.

## The gap, Delta(T) (`bcs.py`)

The weak-coupling BCS equation `ln(D0/D) = 2 int f(E)/E de`, with D0 = 1.76388 k Tc (so Tc = 1.184 K for D0 = 0.18 meV).
It is solved by bisection in I-13, one program per temperature. The integral uses e = D sinh w, which makes de/E = dw.
The first version integrated in e directly and was 18% high at 0.99 Tc, because the integrand there is a narrow peak.

| T/Tc | 0.1 | 0.3 | 0.5 | 0.7 | 0.85 | 0.95 | 0.99 |
|---|---|---|---|---|---|---|---|
| D/D0, I-13 = scipy | 1.000000 | 0.997124 | 0.956885 | 0.828772 | 0.630323 | 0.380323 | 0.172968 |
| superfluid weight S = (D/D0) tanh(D/2kT) | 1.000 | 0.991 | 0.894 | 0.646 | 0.362 | 0.129 | 0.026 |

Control: near Tc, D/D0 → 1.7367 sqrt(1 - T/Tc), which predicts 0.1737 at 0.99 Tc (I-13: 0.1730).

## The shift (`warm.py`)

- **The electrode:** the Mattis-Bardeen shape with D → D(T), and the superfluid weight scaled by tanh(D/2kT). The weight is
  exact in the dirty limit; the shape is an approximation (AMBER).
- **The field:** a free energy over Matsubara frequencies. Terms l = 0 to 40 are summed one by one; above that the sum is
  replaced by its integral (Euler-Maclaurin).
- **The l = 0 term is pure TE.** The superconductor reflects static TE fields (because it has a superfluid); the Drude metal
  does not.

| T/Tc | 0 | 0.1 | 0.3 | 0.5 | 0.7 | 0.85 | 0.95 | 0.99 | 1 |
|---|---|---|---|---|---|---|---|---|---|
| **shift (K, 1 um^2)** | -9.198 | -9.199 | -9.107 | -7.961 | -5.160 | -2.346 | -0.571 | -0.066 | 0 |
| shift / shift(0) | 1 | 1.000 | 0.990 | 0.866 | 0.561 | 0.255 | 0.062 | 0.0072 | 0 |
| zero-frequency TE term (K) | 0 | -0.048 | -0.142 | -0.214 | -0.217 | -0.149 | -0.060 | -0.013 | 0 |

**Controls**
- At 0.1 Tc the Matsubara calculation gives -9.19910 K. The separate T = 0 integral (`examples/sc_shift`) gave -9.19830 K:
  agreement to 9e-5.
- Moving the sum/integral split from l = 40 to l = 80 at 0.5 Tc changes the total from -7.960895 to -7.960940 K (6e-6).
- 1.72 billion VM steps for the seven temperatures, plus 0.29 billion for the control.

**What the curve says**
- The shift falls **faster than the superfluid weight** near Tc: at 0.95 Tc it keeps 6.2% while S keeps 12.9%; at
  0.99 Tc, 0.72% against 2.6%. Between those two points it goes as about S^1.36 (AMBER: two points).
- The zero-frequency TE term (the "thermal Casimir" piece) grows with T and peaks near 0.7 Tc at about -0.22 K. Warmth
  feeds it while the superfluid that makes it fades. It is 2 to 6% of the total until close to Tc.
- The curve meets zero at Tc with no step, as it must: there is no superfluid left.

## The dip (`dip.py`): toward the toroidal, gyroscopic and solar direction

The brief ended: *"this is where we dip into navier stokes i think, its torroidal plasma and gyroscopic, think sun fussion
at primitive scale."* Level-0 numbers in I-13 (inputs AMBER: solar core 15.7 MK, a 5 T toroidal-device field):

| | I-13 (= Python) |
|---|---|
| kT in the solar core | 1.353 keV |
| p+p Gamow energy | 493.1 keV |
| **Gamow peak** E0 (where p+p fusion actually happens) | **6.09 keV = 4.50 kT** |
| peak width | 6.63 keV |
| tunnelling suppression at the peak, exp(-3 E0/kT) | 1.37e-6 |
| thermal proton in 5 T: cyclotron frequency | 4.79e8 rad/s |
| Larmor (gyration) radius | **0.75 mm** |

The bridge from the junction: the superfluid weight S(T) in the table above is the superfluid fraction of a two-fluid
model. The superfluid part flows without viscosity (Euler); the normal part 1 - S carries the viscosity (Navier-Stokes).
A hot plasma is a third fluid. Its large-scale flow is Navier-Stokes plus the magnetic force (magnetohydrodynamics), and
its particles gyrate on Larmor circles. Those circles are the "gyroscopic" part.

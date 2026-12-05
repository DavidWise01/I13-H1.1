# galaxy_toroid: the toroid as a Milky Way analog, merged with the four forces (I-13)

## A. The toroid read as a galaxy
The swirling ring from issue 197 (K = 3) has two flows:
- its swirl u_φ along the midplane plays the part of a disk's rotation;
- its poloidal flow (up the core, down the outside) plays the part of a galactic fountain.

Rotation along the midplane, s = 0.05 to 0.95 of the ring's radius:
- 0.11 0.22 0.33 0.43 0.52 0.59 0.66 0.71 0.75 0.77 **0.77** 0.75 0.72 0.67 0.60 0.51 0.40 0.28 0.15
- It rises almost linearly (like a solid body), peaks at s ≈ 0.5, and falls to 0.15 at the edge.

Control: at K = 0.05 the rotation is ≤ 0.014 everywhere (it scales with K) (LIT).

## B. Gravity on a Milky-Way-like visible mass
This is the fourth force, left out last issue. Inputs (stated, not derived):
- disk 5×10¹⁰ M☉ with scale length 2.6 kpc, plus a bulge of 10¹⁰ M☉;
- enclosed mass treated as spherical, v² = GM(<r)/r (AMBER: an exact thin disk differs by about 10–15%).

| r (kpc) | 1 | 2 | 4 | 8.2 | 15 | 20 | 30 |
|---|---|---|---|---|---|---|---|
| v from visible mass (km/s) | 177 | **182** | 182 | 162 | 129 | 113 | 92 |
| share of mass that must be unseen to hold 230 km/s | 0.41 | 0.37 | 0.38 | **0.50** | 0.68 | 0.76 | **0.84** |

- LIT: visible mass alone gives a curve that peaks and then falls.
- LIT: holding the curve flat needs unseen mass, half of it at the Sun's radius and 84% by 30 kpc.

## C. The forces sorted by scale: the lightest star that can light
A hydrogen ball of mass M is held up by thermal pressure plus electron degeneracy (Pauli, the same rule as the nucleus's Fermi seas). Its centre reaches at most kT_max = (GMm_p/10)²/(4·E_F R²/5) as it shrinks. Ignition uses T = 3×10⁶ K (an input).
- LIT: the lightest star is M_min = **0.26 M☉** (measured ≈ 0.075–0.08). The answer is right within the order-unity factors of a uniform-ball balance; the number itself is AMBER.
- For the Sun this limit is T_max = 1.77×10⁷ K, against a measured core of 1.57×10⁷.
- LIT, known-bad: remove degeneracy and every mass ignites (M_min hits the search floor of 10⁻⁶ M☉).

## The merge
| scale | force in charge | in the analog |
|---|---|---|
| the whole galaxy | gravity (visible plus unseen mass) | the toroid's swirl: rises, peaks, falls without a halo |
| gas and plasma | --@-- | the toroidal plasma and its fountain |
| stars | --#-- binds nuclei, --~-- fusion releases energy, --&-- turns p into n | only balls above M_min light up |

AMBER: the analog's shape. The ring peaks at half its radius; visible Milky Way mass peaks at about 0.07 of 30 kpc. Neither stays flat, and only unseen mass does.

Cost: about 0.4M VM steps.

## v0+1 (2026-12-05): the scale {{ plank [[ earth (( sag a )) ]] }}, three bodies, and a halo for the toroid (`scale.py`)
**Three bodies on one ladder.** Built from G, ħ and c, plus each body's mass and size.

| body | log₁₀ mass (kg) | Schwarzschild radius | compactness r_s / size |
|---|---|---|---|
| Planck body | −7.66 | 2 l_P (and Compton wavelength = 1 l_P) | ~1: gravity and quantum meet |
| Earth | 24.78 | 8.87 mm | 1.4e-9 |
| Sgr A* (4.3×10⁶ M☉) | 36.93 | 0.085 AU | 1 (a black hole) |

- The two ends of the scale both sit at the gravity edge, and Earth sits in the valley between them (LIT).
- Distance rungs:
  - Earth's radius is 10^25.2 Planck lengths;
  - Sgr A*'s horizon is 10^3.3 Earth radii;
  - Earth's galactic orbit is 10^10.3 Sgr A* horizons.
- Check that made noise on our own code: the first run gave r_s/l_P = 7e-17 instead of 2. The square root wasn't converging for tiny numbers. After the fix: exactly 2 and 1 (LIT, control).

**The three bodies in the galaxy.**
- Sgr A* rules the rotation only inside its sphere of influence, 0.35 pc. That is the toroid's innermost core.
- The halo density computed from the unseen mass approaches the flat-curve law v₀²/(4πG r²). It reaches 0.78 of it at 8.2 kpc, 0.97 at 15, 0.999 at 30 and 0.9998 at 60 kpc (LIT).
- Galactic year at the Sun: 219 Myr with the halo. Without it, the Sun would move at 162 km/s and take 311 Myr.
- Earth around the Sun: 365.25 days at 29.8 km/s, so one galactic year is 2.19×10⁸ Earth years.

**The toroid's halo.** Outside the ring, add a swirl that holds the rim speed (0.148). Any swirl u_φ(s) with no poloidal flow is steady, because pressure balances it.
- Flat halo: the circulation s·u_φ doubles from s = 2 to s = 4. The galaxy's enclosed mass also doubles from r to 2r (LIT: circulation plays the role of enclosed mass).
- Known-bad: a free vortex (constant circulation). Its speed halves from s = 2 to s = 4, 0.074 → 0.037. It cannot hold the rim (LIT, noise).
- The unseen part of the toroid is a sea of spin: vorticity ω_z = u_rim / s spread outside the ring (AMBER: an analog, not a mechanism).

Cost: 32k VM steps (plus a 28k-step run with the square-root bug).

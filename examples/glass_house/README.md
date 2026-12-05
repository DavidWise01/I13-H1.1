# The glass house: two electrum plates at -1 K, 0 and +1 K

The brief: *"now with kelvin and cassimir, think -1k, 0 (ice ix), +1 k, all wrapped in electrum and acting
diatomically, like a glass house."* Readings committed to:
- **electrum** is the metal of two parallel plates;
- **diatomically** means the two plates act as a bonded pair, held by the Casimir pull;
- **-1 K, 0, +1 K** are three temperatures for that pair;
- **0 (ice IX)** is absolute zero seen through ice: proton-disordered ice keeps entropy at 0 K, while ice IX, the
  proton-ordered phase, does not;
- **glass house** is frozen-in disorder, a glass at absolute zero.

All arithmetic runs in I-13. The Casimir numbers are checked against independent scipy quadrature (`ref.py`); they are
not bit-mirrored. The ice count is checked against an independent Python count.

## 0 K: the Casimir pull between electrum plates (`glass.py`)

Lifshitz formula, plasma model `eps(i xi) = 1 + wp^2 / xi^2`, with wp = 9.0 eV as a stated input (gold and silver both
sit near 9 eV; the alloy is assumed to as well). eta is the pressure as a fraction of the perfect-mirror value,
`pi^2 hbar c / (240 d^4)`.

| gap d | eta in I-13 | eta, scipy | TE share of eta |
|---|---|---|---|
| 100 nm | 0.4424479 | 0.4424476 | 0.120 |
| 300 nm | 0.7104443 | 0.7104440 | 0.290 |
| 1 um | 0.8937385 | 0.8937382 | 0.421 |

I-13 and scipy agree to 6e-7. At 100 nm, real electrum pulls with 44% of a perfect mirror's force, because light leaks
into the metal over its skin depth c/wp ≈ 22 nm. 9,629,877 VM steps for the three gaps.

## +1 K: the metal's two descriptions disagree

The zero-frequency TE term is the one place the Drude and plasma descriptions of the same metal part ways. As a fraction of
the ideal pressure at d = 1 um:

| T | Drude-minus-plasma gap, I-13 | scipy |
|---|---|---|
| 1 K | **4.4657e-4** | 4.4657e-4 |
| 300 K | 0.13397 | 0.13397 |

At 1 K the two descriptions differ by 0.045%; at room temperature by 13%. Which one is right is decided by measurement,
not by this calculation.

## -1 K: the plates can't go there; a pair of levels can (known-bad included)

For a field mode with hbar w = k x 1 K, and a two-level pair with splitting k x 1 K, in I-13:

| | +1 K | 0 K (T = 0.01 K) | -1 K |
|---|---|---|---|
| field mode occupation `1/(e^(hw/kT) - 1)` | 0.582 | 3.7e-44 | **-1.582 (impossible)** |
| upper-level population `1/(1 + e^(dE/kT))` | 0.269 | 3.7e-44 | **0.731 (inverted)** |

- The **field between the plates has no -1 K state**. Its occupation comes out negative: a field's spectrum has no top,
  so its partition function diverges for T < 0. This is the known-bad, and it makes noise.
- A **two-level pair** has a top, so -1 K is a real state: 73% of the pairs sit in the upper level, a population
  inversion. Negative temperature belongs to the pair, not to the cavity.

## 0, through ice: count the glass (`ice.py`)

Ice whose protons are disordered keeps entropy at absolute zero. Pauling's estimate, computed in I-13:
**R ln(3/2) = 3.3712 J/(mol K)**. Ice IX, the proton-ordered phase, keeps none.

That count was checked directly on a small lattice: square ice on a 3 x 3 torus (9 oxygens, 18 bonds), with every one of
the 2^18 = 262,144 hydrogen patterns checked against the ice rule (two hydrogens near every oxygen) in I-13.

- **148 ice-rule states** in I-13 (16 programs, 82,083,864 VM steps); an independent Python count also gives 148.
- That is 1.742 per vertex. Pauling's estimate is 1.5, (3/2)^9 = 38.4. The small torus over-counts, as small periodic
  lattices do.
- Known-bad: the rule "three hydrogens at every oxygen" must give 0 on this torus (18 hydrogens cannot fill 27 places).
  Python counts 0.
- **The glass has 148 states at absolute zero; the ordered phase has one.** That is the difference between a glass house
  and ice IX.

# keep_spinning: one full toroid (11), held against friction, with ten arrows per quad (I-13)

**Setup**
- Solver: the energy-conserving axisymmetric solver from `ring_wide/wide.py`, in the narrow tube (16 × 32 grid).
- Ring: the swirling ring, K = 3, a = 0.6.
- Drive: a push/pull toward the ring's own starting state, η_t += κ(η₀ − η) and G_t += κ(G₀ − G). It pushes where the ring has run down and pulls where it has overshot.
- Energy books: dE/dt = P_in − D.
- Run length: t = 1.6 (80 Heun steps).

## Does it keep spinning?
| drive κ | energy kept | dE/dt at the end | friction D at the end | drive power P_in at the end | peak swirl, start → end | books over the run |
|---|---|---|---|---|---|---|
| 0 (off) | 43% | −0.111 | 0.111 | 0 | 0.771 → 0.195 | 2.7e-4 |
| 1 | 53% | −0.042 | 0.140 | 0.098 | — | 4.5e-4 |
| **5** | **85%** | **−2.4e-5** | **0.2773** | **0.2773** | **0.771 → 0.674** | 6.2e-5 |
| −1 (known-bad: pushes the wrong way) | 260%, runs away | +2.49 | 1.05 | 3.53 | — | 3.4e-4 |

- LIT: with κ = 5 the toroid settles into a steady spin at 85% of its starting energy. The drive puts in exactly what friction takes out: 0.2773 against 0.2773, a mismatch of 1e-4 of D. The ring also stays near home (centre 1.10, against 1.27 with the drive off).
- LIT: κ = 1 is too weak. The toroid still drains, just more slowly.
- LIT, known-bad: driving the wrong way pumps the toroid up without limit (noise).
- The run books close to within 6e-5 to 4.5e-4 relative, which is time-step error as before.

## The ten arrows of each quad (held toroid, κ = 5, t = 1.6)
The quads are the cut through the axis: right half x = s, left half x = −s, split top and bottom at the ring's centre. Each quad has ten arrows:
- Six are gross flow through the quad, each way: +x, −x, +y, −y, +z, −z. The y arrows are the swirl carrying liquid through the cut plane.
- Four are net flow out across its edges: n, s, e, w (outward positive).

| quad | sector | side | +x | −x | +y | −y | +z | −z | n | s | e | w |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| a | 1 | light | .113 | 0 | **.087** | 0 | .262 | .061 | +.047 | **−.392** | 0 | 0 |
| b | 2 | light | 0 | .113 | 0 | .087 | .262 | .061 | +.047 | **−.392** | 0 | 0 |
| c | 3 | dark | .113 | 0 | 0 | .088 | .260 | .062 | **+.392** | −.047 | 0 | 0 |
| d | 1 | dark | 0 | .113 | **.088** | 0 | .260 | .062 | **+.392** | −.047 | 0 | 0 |

Readings (LIT):
- **Sector 1 overlap, a and d.** Both carry +y (the same swirl direction, which is why they share sector 1), with the same z arrows. They differ in x, and in which edge carries the big exchange (0.392). **Light (a) receives the core flow through its s edge; dark (d) sends it through its n edge.** Light and dark are the intake and outlet of the toroid's roll, and that is where a and d differ.
- **b and c** are the same pair on the other side: light b receives from dark c.
- **e and w are zero** because no liquid crosses the axis or the wall in the cut. Left and right halves connect only through the y arrows: the swirl carries liquid around the full toroid, a half-turn from a to b and from d to c. It is one toroid, seen twice in the cut.
- Held vs start: every arrow keeps 86–92% of its starting size (for example, a's +y goes from 0.101 to 0.087).

AMBER: n and s are flows per unit length in the cut, not volume flows, so they don't sum to zero around a quad. A volume budget would weight each by 2πs.

Cost: about 2.04G VM steps: four runs at about 510M each, plus readings.

# halo_melt: the toroid with its sea-of-spin halo, through the energy-conserving solver (I-13)

**Setup**
- Solver: from `ring_wide/wide.py`.
- Tube: wide, radius 2 and period 4, on a 32 × 64 grid.
- Run parameters: ν = 0.01, dt = 0.02, 40 Heun steps (t = 0.8).
- Starting state: the swirling ring (K = 3, a = 0.6), plus a halo swirl outside its sphere that holds the rim speed u_h = 0.148. The halo is tapered to zero on the axis (q/(1+q)) and at the wall (cos² from s = 1.5 to 2).
- Reference: issue 200's identical ring without the halo.

## Energy books
| | halo | no halo |
|---|---|---|
| start energy | 0.924 | 0.608 |
| energy lost | 0.2177 | 0.2032 |
| friction over the run | 0.2177 | 0.2031 |
| run gap (time-step error, O(dt²)) | 4.1e-4 | 5.0e-4 |
| worst per-step power + dissipation | 1.7e-15 | 4.2e-16 |

- The known-bad (J++ swirl advection), run at the final, lopsided halo state, leaves a power gap of 6.4e-4 against 2.8e-16 for the good scheme (LIT, noise).
- The halo carries 0.315 of the energy but adds only 0.0146 of extra loss. Over the same time the ring loses about 33% of its energy and the halo about 4.6%. The halo is the long-lived part (LIT).

## Does the rim speed survive?
Halo swirl speed far from the ring (z = 3), start → end, compared with the level-0 rate for a flat swirl. Friction acts through E²G, and E²(u s) = −u/s, so a flat swirl slows by e^(−νt/s²).

| s | start | end | kept | flat-swirl prediction |
|---|---|---|---|---|
| 0.625 | 0.1203 | 0.1152 | 95.8% | 98.0% |
| 0.75 | 0.1276 | 0.1238 | 97.0% | 98.6% |
| 1.00 | 0.1358 | 0.1336 | **98.4%** | 99.2% |
| 1.25 | 0.1399 | 0.1384 | 98.9% | 99.5% |
| 1.50 | 0.1423 | 0.1316 | 92.5% | 99.6% (start of the wall taper) |

- LIT: the rim speed survives friction, slowly. It keeps 98–99% between s = 1 and 1.25 over t = 0.8.
- AMBER: the halo erodes about twice as fast as the ideal flat swirl. Suspected causes, not separated here: the axis taper, and coupling to the ring's poloidal flow. At s = 1.5 the loss of 7.5% comes from the wall taper's curvature, which is an artefact of fitting the halo into a tube.
- Level 0: a free vortex (constant circulation) has E²G = 0 and feels no friction at all, but it cannot hold a flat curve. The flat halo can hold the curve, and so it pays a small friction tax.
- LIT: the halo doesn't change how the ring travels. The centroid ends at z = 1.46074 with the halo and 1.46065 without.

Cost: about 1.40G VM steps (1.36G for the run, 36M for readings and power checks), plus one failed launch (the halo taper called a function the solver library doesn't have).

## v0+1 (2026-12-06): the halo alone, to find the extra wear (`alone.py`)
With no ring, the halo is the same at every z. The tilting term and the stream function then stay exactly zero, and the solver reduces to G_t = νE²G down a single column.

**Check:** the full wide-tube solver, run 2 steps on the halo alone, gives η = 0 exactly, zero spread in z, and a difference of 0.0 from the one-column run (LIT).

Speed lost at s = 1 over t = 0.8:

| run | lost | stamp |
|---|---|---|
| ideal flat swirl, 1 − e^(−νt/s²) | 0.80% | level 0 |
| halo alone, axis taper 0.3 (as run in v0) | 1.04% | LIT |
| halo alone, axis taper 0.15 | 0.88% | LIT |
| free vortex alone, same tapers (control; ideal 0) | 0.53% | LIT |
| known-bad: ordinary Laplacian instead of E² | −0.85% (the halo speeds up) | LIT (noise) |
| halo with the ring (v0, far from the ring) | 1.59% | LIT |

**The wear budget at s = 1:** 0.80 (ideal friction) + 0.24 (the axis taper) + 0.55 (the ring's flow rubbing the halo) = 1.59%.
- About two-thirds of the excess is the ring, and one-third is the taper.
- Narrowing the taper to 0.15 cuts its share from 0.24 to 0.08.
- The free-vortex control isn't zero. Its 0.53% comes from the same tapers bending its profile, which confirms the taper is a real, separate cause (LIT).
- Verdict: both suspects are guilty, the ring more than the taper. "If it still wears 2×" doesn't apply: alone, it wears 1.3× the ideal rate, and 1.1× with the narrower taper.

Cost: about 79M VM steps.

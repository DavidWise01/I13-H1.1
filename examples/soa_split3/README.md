# Three-way split: Anton admits a 43

Follows `examples/soa_flay`. There the walk passed an exact 43-neuron network on the way down, but the law judged only the
walk's end. The fix is to split the 529 pairs three ways (same permutation, seed 108):

| set | pairs | used for |
|---|---|---|
| TRAIN | 352 (11 gates x 32, hardest first) | proposing and gating every step (CONSENSUS nest + ancestry, `sun_of_anton.i13` unchanged) |
| STOP | 88 | scoring every network the walk admits, in I-13; nothing else |
| FINAL | 89 | touched once, for the chosen network only |

**Stopping rule, declared before the run:** take the walk network with the most STOP pairs right; ties go to the
smallest. Then `FINAL = embassy(ARCH, FINAL-set trit, ANCESTRY)` against the 51-neuron incumbent.

## Result (`walk3.log`)

| size | 51 | 50 | 49 | 48 | 47 | 46 | 45 | 44 | **43** | 42 | 41 | 40 | 39 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| STOP (of 88) | 88 | 88 | 88 | 88 | 88 | 85 | 85 | 88 | **88** | 87 | 87 | 87 | 87 |

- Walk: 12 moves (11 swaps, 1 drop), 51 → 39. At 39, the 20 proposals came back 13 FLAY and 7 HOLD, none admitted
  (this run has no repair rule).
- Stopping rule: the best STOP score is 88 / 88, and the smallest network with it is **43**.
- **FINAL set: 89 / 89. Anton's FINAL = +1 (arch +1, final +1). The 43 is admitted and replaces the 51.** This is the first
  change Anton has admitted since the 51.
- I-13 on all 529 pairs: 529.
- Known-bad swap: fails all 11 gates, N1.
- 379 gate programs, 412,014,400 VM steps.

## Post-hoc audit (`audit3.py`, after the decision was recorded)

- On all 529 pairs (numpy), the walk's networks score 51: 529, 50: 525, 49: 526, 48: 528, 47: 528, 46: 525, 45: 526,
  44: 528, **43: 529**, 42 to 39: 527 each.
- **88 STOP pairs cannot tell these apart.** Sizes 50, 49, 48, 47 and 44 are also perfect on STOP but not exact on all 529.
  The rule landed on an exact network because the smallest STOP-perfect network, 43, happens to be exact. The untouched
  FINAL set is what confirms it, and it would have refused 44.
- This 43 differs from the earlier ones: it shares 31 neurons with the 43 from `examples/soa_neurons` and 36 with the one
  on the `examples/soa_flay` walk. There are at least three distinct exact 43s.

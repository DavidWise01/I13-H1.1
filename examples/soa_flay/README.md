# The swap walk under CONSENSUS, with a job for FLAY

Follows `examples/soa_brackets`. The 11-gate verdict now uses the CONSENSUS toroid, so a refusal comes back as either
N1 HOLD or P0 FLAY. FLAY gets a job:
- **P1 PROCEED:** admitted.
- **N1 HOLD:** dropped at once.
- **P0 FLAY:** one repair. The proposer picks the single exchange it ranks best for that candidate (one neuron out, one
  pruned neuron in, same size), and the exchange is scored through the gates. It is admitted only on P1, otherwise dropped.

The training share is larger too: 396 of the 529 pairs (11 gates x 36), and 133 held-out, from the same permutation
(seed 108). The walk starts from Anton's admitted 51, which is exact on both halves. There are up to 20 proposals per
generation, and every proposal runs all 11 gates in I-13 (with CONSENSUS, telling FLAY from HOLD needs every gate).
`sun_of_anton.i13` is unchanged.

## Result (`walk_flay.log`)

| | |
|---|---|
| walk | 10 swaps, 51 → **41**, each the first proposal and P1 on all gates |
| at 41 | 20 proposals, **all N1 HOLD**. 19 fail gates 1 and 2; one fails gates 1 and 3 |
| FLAY fired | **0 times**, so repair never ran |
| frozen end, 41 | train 396 / 396, held-out **130 / 133**: FINAL -1 (arch +1, held-out -1). **The 51 is retained.** |
| known-bad swap | `xxxxxxxxxx.`, N1 HOLD |

The run crashed on its last line (the known-bad used a name the script never defined), before its summary JSON was written.
`finish.py` re-ran the known-bad and the checks below. 232 gate programs and 260,135,231 VM steps for `finish.py`; the
walk itself ran 112 gate programs to reach 41, plus 220 for the stop generation.

## Why FLAY never fired

The gates are ordered hardest first, so a near miss fails gates 1 and 2. In the CONSENSUS tree,
`con(G1, meet(G2, ...))` with G1 = N1 and a failure inside gives N1. **With hardest-first ordering, CONSENSUS acts like
MEET on real near misses.** Ordered easiest first, the same failures would land on gates 10 and 11 and come back FLAY.
The gate order decides which kind of refusal a candidate gets.

## The repair, run anyway (`finish.py`, counterfactual)

Each of the 20 stop proposals got its best single exchange, scored in I-13 through the gates: 18 HOLD, 2 FLAY,
**0 admitted**. The best repair still has a negative training margin (-0.137) in numpy. One exchange is not enough to
fix any of them, so FLAY's job would not have changed the walk.

## Reported, never used to choose

- The walk passes through a **43-neuron network that I-13 scores 529 / 529**, a second exact 43 alongside the one in
  `examples/soa_neurons`. On held-out along the walk: 50 → 129, 49 → 130, ..., 43 → 133, 42 → 132, 41 → 130
  (numpy rehearsal; the 43 is confirmed in I-13).
- With more training evidence the walk overshoots less (to 41 instead of 37), but it still overshoots, and GA-108 still
  refuses the end. Stopping at the best held-out point would mean choosing with the held-out half (early stopping), which
  needs a third, untouched split to stay honest.

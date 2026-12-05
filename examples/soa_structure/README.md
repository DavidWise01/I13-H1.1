# Anton selects structure

The Sun of Anton (DavidWise01/geometria @ 264f85b) does what it is built for: selection under evidence, with
exact reconstruction required. The candidates are sets of kept frequencies for the folded flag network
(`examples/flag`, position pair 0-1: `h = relu(A[x] + A[y] + c)`, `logits = U h + d`). Frequencies outside the set are
removed from both A and U.

## The law, as applied (`anton_struct.py`)

- **Payload** is the number of kept frequencies (of 11).
- A candidate is **valid** on a population only if I-13 inference answers every pair in it exactly (GA-107's exact
  reconstruction).
- **Training** is a random half of the 529 value pairs (264); **held-out** is the other half (265). The two SHA-256
  commitments differ.
- **GA-107:** each generation scores every one-frequency removal on training. It admits a strictly smaller valid payload
  and stops at a local optimum. Among several valid removals it drops the highest frequency (a declared tie-break).
- **Every step decision runs in I-13** through `sun_of_anton.i13` retained verbatim:
  `STEP = meet(TRAIN_TRIT, ANCESTRY)`. The final admission is `FINAL = embassy(TRAIN_TRIT, HOLD_TRIT, ANCESTRY)` (GA-108).

## Result

| gen | removals valid on training | dropped | kept |
|---|---|---|---|
| 1 | 1, 3, 7, 8, 9, 11 | 11 | 10 |
| 2 | 1, 3, 7, 8, 9 | 9 | 9 |
| 3 | 1, 3, 7, 8 | 8 | 8 |
| 4 | 7 | 7 | 7 |
| 5 | 1 | 1 | 6 |
| 6 | none (local optimum) | | **{2, 3, 4, 5, 6, 10}** |

- Held-out: 265 / 265 exact. Anton's verdict FINAL = +1 (PROCEED), with training and held-out trits both +1.
- **Adverse shift** (reported, not used to select): the same six frequencies, applied to the other 14 flagged-position
  pairs, are exact on all 529 value pairs for every pair.
- 2,623,301,019 VM steps in total.

## Audits

- **The local optimum is a global one.** Exhaustive search over all subsets (numpy, 2,047 sets): no set of 5 or fewer
  frequencies is exact. Exactly two 6-sets are: {2, 3, 4, 5, 6, 10}, which Anton found, and {2, 4, 5, 6, 10, 11}, which
  I-13 confirms at 529 / 529.
- **The power ranking agrees at size 6.** The six highest-power frequencies are the same set Anton chose. Power alone
  does not say how many to keep: the top 3 give 90.7% (`examples/flag`). Anton's search finds the size.

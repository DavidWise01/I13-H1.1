# Anton prunes neurons

Same law as `examples/soa_structure`, new candidates: which of the 128 hidden neurons of the folded flag network
(`fe_01`, `h = relu(A[x] + A[y] + c)`, `logits = W h + d`) can go. Removing a neuron removes its column from A, c and W.

## The law, as applied (`anton_neurons.py`)

- **Payload** is the number of kept neurons. A candidate is **valid** only if I-13 inference answers every pair in the
  population exactly. Training is 264 of the 529 value pairs, held-out the other 265 (the same split as before).
- **The proposer ranks, I-13 scores, Anton decides.** With 128 removals per generation, scoring all of them in I-13 every
  generation would cost about 100B VM steps. So a numpy proposer ranks the one-neuron removals and I-13 scores proposals in
  that order. Each step verdict is `STEP = meet(TRAIN_TRIT, ANCESTRY)` from `sun_of_anton.i13`, unchanged.
  The final verdict is `FINAL = embassy(TRAIN_TRIT, HOLD_TRIT, ANCESTRY)` (GA-108).
- Two proposers are governed:
  - **MARGIN:** drop the neuron whose removal leaves the widest worst-case logit margin on training.
  - **CONTRIB:** drop the smallest contributor (mean |W| times mean activation) whose removal numpy predicts stays exact.
- At MARGIN's stop, I-13 scores every remaining one-neuron removal, to certify that the stop is a local optimum.

## Result

| proposer | kept | held-out | all 529 | Anton FINAL |
|---|---|---|---|---|
| MARGIN | **51** | 265 / 265 | 529 | **+1 PROCEED** |
| CONTRIB | 51 | 261 / 265 | 525 | **-1 HOLD** (train +1, held-out -1) |

- **MARGIN's stop is certified in I-13.** The best of its 51 remaining removals scores 263 of 264 on training.
- **CONTRIB is the overfit, and the law catches it.** It is exact on training and wrong on 4 held-out pairs. GA-108 refuses it.
- **Known-bad:** dropping the 64 largest contributors gives 55 of 264 on training. STEP = -1.
- **Adverse shift** (reported, not used to select): MARGIN's 51 neurons are exact on all 529 value pairs for each of the
  other 14 position pairs.
- 224 I-13 scorings, 3,384,968,354 VM steps.

## Audits (`np_prune.py`, `np_floor.py`, `neuron_audit.py`)

- **Greedy order matters a lot here.** 300 random-order greedy runs, exact on all 529 pairs, stop anywhere from 43 to 79
  neurons (median 60).
- **The smallest set found has 43 neurons.** It comes from the best random order, and a 2-for-1 swap search could not
  shrink it further. I-13 confirms it at 529 / 529. MARGIN's 51 is 8 above it. Whether 43 is the true floor is not known:
  the subsets of 128 cannot be enumerated, and no lower bound was proved.
- **Pruning thins every frequency evenly.** By dominant frequency of A, the 128 neurons split {2: 42, 3: 9, 5: 33, 6: 39,
  10: 5}. MARGIN keeps {2: 16, 3: 5, 5: 13, 6: 15, 10: 2}, about 40% of each group, and abandons none. No neuron is
  dominated by frequency 4, although 4 is one of the six frequencies the network needs.

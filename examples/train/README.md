# I-13 trains a network

The flag network from `examples/flag` (one attention head, 128 ReLU neurons, 13,015 parameters), with its forward
pass, its full backward pass and the SGD update all written in I-13. Each program is one training step. The host
does no arithmetic: it draws the batches and carries the printed parameters (shortest round-trip decimals, so exact)
into the next program.

## The gradient (`gen_train2.py`, `gradcheck2.py`)

Every one of the 13,015 gradient entries, for a batch of 2, is checked three ways:

| model | I-13 vs pure-Python mirror (same order) | I-13 vs numpy backprop (different order) |
|---|---|---|
| untrained | 13,015 / 13,015 bit-identical | at most 1.5e-15 relative, per tensor |
| damaged (the training start) | 13,015 / 13,015 bit-identical | at most 2.0e-15 |
| trained | 13,015 / 13,015 bit-identical | at most 1.3e-7, because p(correct) - 1 is about -5e-9 there, so the gradient itself is a cancellation of size 1e-16 / 5e-9 |

numpy's backprop is the one gradient-checked against finite differences in `examples/flag` (1.5e-6).

Cost: about 5.3M VM steps and 0.68 GB per 2-sequence step.

## Memory

The VM keeps every functionally-updated array until the run ends. The first trainer (`gen_train.py`) packed all
parameters and all gradients into single 13,015-wide arrays. Every scalar write copied the whole array, about 5 GB per
sequence, and two sequences were killed by the out-of-memory handler. `gen_train2.py` keeps one array per tensor,
and the same arithmetic fits in 0.68 GB. Loops are also nested so no recursion is deeper than 263 frames (the limit is 4,096).

## The training run (`train2.py`, `replay.py`)

Starting point: the trained flag network with its unembedding damaged, `U <- U + N(0, 1)`. Held-out accuracy 9%.
300 SGD steps at learning rate 0.03, batch 2; the full gradient is computed, only `U` and `bu` are stepped. (Plain SGD on
all parameters at this batch size diverged in numpy probes; the convex head-only update is stable.)

| step | 0 | 50 | 100 | 150 | 200 | 250 | 300 |
|---|---|---|---|---|---|---|---|
| held-out accuracy, I-13 inference, 300 sequences | 9.0% | 27.7% | 27.3% | 44.0% | 51.7% | 56.3% | 62.7% |

- 300 programs, 1,592,120,845 VM steps.
- **Every step reproduced bit for bit** by the pure-Python mirror: the updated `U` (hashed as exact hex) and both
  p(correct) values, 300 of 300.

## Not done

Training from scratch. Plain SGD at batch 2 learned nothing in 600 numpy steps; the network originally needed 30,000 Adam
steps at batch 512. At about 2.6M VM steps per sequence that is roughly 40 billion steps, and Adam would also need a
square root built from arithmetic.

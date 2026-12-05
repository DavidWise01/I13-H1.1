# Adam in I-13: every weight trained

Follows `examples/train`. The optimiser is now Adam, written in I-13, square root included, and all 13,015 weights
are trained.

## The square root

I-13 has `+ - * /` and comparison. `sqrtz(x)` scales x into [1, 4) by powers of 4 (exact), takes eight Newton steps
`y <- (y + x/y)/2` from 1.5, then scales back by powers of 2 (exact). On 1,000 inputs from 1e-300 to 7e300:

- 1,000 / 1,000 bit-identical to the Python mirror;
- 721 / 1,000 equal to the correctly rounded `sqrt`; the rest are 1 ulp off (worst relative error 2.2e-16).

## One Adam step = four I-13 programs

1. Forward and full backward over 2 sequences, giving the gradient (`examples/train/gen_train2.py`).
2. to 4. Adam on {E, Pos, Wq, Wk, Wv, Wo}, then {W1, b1}, then {U, bu}. The update was split in three because one
   program for all 13,015 weights exceeded the 8M-step ceiling. Each program reads parameters, gradient and both moments, and writes
   parameters and both moments:

       m <- B1 m + (1 - B1) g
       v <- B2 v + (1 - B2) g^2
       w <- w - LR (m / C1) / (sqrtz(v / C2) + EPS)
       C1 = 1 - B1^t,  C2 = 1 - B2^t   (computed in I-13 by repeated multiplication)

   B1 = 0.9, B2 = 0.98, LR = 1e-3, EPS = 1e-8, no weight decay.

The host draws the batches and carries printed numbers between programs. It does no arithmetic.

## The repair

Damage: every tensor gets Gaussian noise of half its own standard deviation (`damaged_all.json`). Held-out
accuracy 29.7%. Then 300 Adam steps, batch 2, all weights.

| step | 0 | 50 | 100 | 150 | 200 | 250 | 300 |
|---|---|---|---|---|---|---|---|
| held-out accuracy (I-13 inference, 300 sequences) | 29.7% | 60.0% | 75.7% | 82.0% | 84.0% | 90.7% | **94.3%** |

- 1,200 programs, 3,184,381,558 VM steps.
- **300 / 300 steps bit-identical** to the pure-Python mirror: all 13,015 parameters, both moment arrays (39,045
  numbers per step) and the two per-step p(correct) values.

## What didn't work, measured in numpy rehearsal

- Full-network Adam on the earlier damage (noise only on U): 12.6% to 12.6% in 300 steps. Head-only SGD (`examples/train`) repairs that one.
- Plain SGD on all weights at batch 2: diverged.
- From scratch: not attempted (an estimated 40B VM steps).

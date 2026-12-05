# I-13 runs an attention model

The second network in I-13: one attention layer, one ReLU MLP, on a sequence task. Same rules as
`examples/inference`: trained in numpy (`train_attn.py`, hand-written backprop, gradient-checked to 9e-8),
run in I-13 with nothing added to the language, compared bit for bit with a pure-Python pass in the same order.

## The task and the model

Six tokens from Z_23. Answer `(first + last) mod 23`, read at the last position; the four middle tokens are
distractors.

    x_i = E[t_i] + Pos[i]
    q = Wq x_5,  k_i = Wk x_i,  v_i = Wv x_i,  a = softmax(q . k_i / sqrt 32)
    r = x_5 + Wo (sum_i a_i v_i)
    h = relu(W1 r + b1)       (128 neurons)
    logits = U h + bu

d = 32, 20,000 steps of fresh random batches, so it cannot memorise: 100% on unseen sequences.

## In I-13 (`gen_attn.py`, `run_attn.py`)

Softmax needs `exp`, which I-13 does not have. It is built from what is there: halve until x > -0.5, a
17-term Horner Taylor series, then square back. The reference uses the same steps, so it agrees to the bit.

- 2,000 random sequences in 182 programs, 1,378,357,388 VM steps.
- **2,000 / 2,000 bit-identical** to the reference in the prediction, the top logit and all six attention weights.
- Accuracy 100%. Known-bad (the untrained model): 5.6%, attention spread anyhow.

## What's inside

**Where it looks.** Mean attention: position 0 = 0.521, last = 0.472, each middle position about 0.0016.
It splits its attention half and half between the two tokens that matter, almost regardless of content
(standard deviation 0.04).

**Attention surgery, in I-13** (500 sequences each):

| attention forced to | accuracy |
|---|---|
| 50% first, 50% last | 100% |
| 100% first | 6.2% |
| 100% last | 4.2% |
| uniform over all six | 11.8% |

A pure pointer to the first token fails. The model learned the half-and-half mix itself, not "go fetch the first token".

**Folded into the two-input engine.** With attention fixed at 50/50 the whole model is linear up to the MLP, so it
folds exactly into `examples/inference`'s form, `h = relu(A[t0] + B[t5] + c)` (`distill.py`). Run in I-13 over all
529 pairs: 99.62%. Known-bad (the untrained model, folded the same way): 3.2%.

**The Fourier look, in I-13** (`inside_attn.py`; I-13's spectrum matches numpy to about 1e-15):

- The neurons lean toward one frequency: median per-neuron purity 0.63 / 0.64 / 0.59 (A, B, U). Untrained: 0.25.
  91 of 128 share one frequency across A, B and U (untrained: 6).
- The phase law again: phi_U = phi_A + phi_B, median miss 0.25 rad (untrained: 1.57).
- **Unlike the first network, it uses a few frequencies.** Frequencies 5, 8, 10 and 11 carry 89% of the power.
  The first network spread over 28 of 29.
- Surgery, in I-13: keep only frequencies {5, 8, 10, 11} for every neuron: 94.9%. Keep {8, 10, 11}: 88.1%.
  Keep each neuron's own frequency only: 88.8%. Remove it: 9.3% (chance 4.3%).

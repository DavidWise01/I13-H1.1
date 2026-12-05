# I-13 as an inference engine

A small neural network runs inside I-13: its forward pass, over every input it can be given, using only
the H1.1 surface (f64, bounded arrays, `+ - * /`, `%`, comparison, bounded recursion). No new alphabet,
no compiler change. Training happens outside, in numpy (`train.py`): I-13 has no gradients and an
8,000,000-step ceiling per run, so it is the engine, not the gym.

## The network

`(a + b) mod 59`. Two inputs, each a residue 0..58; one output, the sum's residue.

    h_k     = relu(A[a,k] + B[b,k] + c_k)          k = 0..127
    logit_j = d_j + sum_k W[j,k] * h_k             left fold, k ascending
    answer  = argmax_j logit_j                     first index wins ties

Trained on a random half of the 3,481 pairs: 100% train, 98.62% on the held-out half.

## Inference in I-13 (`gen.py`, `run_all.py`)

`gen.py` writes the weights as array literals (shortest round-trip decimals, so the lexer reads back the
exact doubles) and the law as four recursive functions (`relu`, `hid`, `dot`, `best`). `run_all.py`
puts all 3,481 inputs through `i13 run` in 205 programs (17 inputs each, under the step ceiling) and
compares each prediction and each top logit with a pure-Python reference written in the same order.

- 3,481 / 3,481 predictions and top logits **bit-identical** to the reference (compared as hex).
- 1,519,706,237 VM steps in total; about 437k steps per input.

## What's inside

`spectrum.py` computes, **in I-13**, the Fourier power of each weight matrix over the residue axis
(cos/sin by Horner-form Taylor series after reduction to [-pi, pi]). It agrees with numpy's FFT to 1e-15.

- **Every neuron is one frequency.** Median share of a neuron's power in its own top frequency: 0.88 (A),
  0.88 (B), 0.92 (W). The known-bad model, trained on a random answer table, reads 0.13.
- **One frequency per neuron across all three matrices.** 125 of 128 neurons use the same frequency in
  A, B and W; the random model, 0.
- **The phase law.** With A[:,k] ~ cos(2 pi f a/59 + pA) and B, W likewise, the output phase is the sum
  of the input phases: pW - pA - pB has median |.| 0.048 rad (random model: 1.80). That is what makes the
  logits peak at j = a + b.
- **The whole-matrix spectrum is the wrong instrument.** Summed over neurons, the top five frequencies
  carry 25% (trained) against 19% (random). The network uses 28 of 29 frequencies, a few neurons each;
  only the per-neuron view separates it from noise.
- **Ablations, run in I-13.** Keep only each neuron's own frequency (and the constant term): 98.91% held-out
  (better than the original's 98.62%), 99.31% train. Remove it: 0.57% held-out, 1.84% train, which is chance (1.69%).

Files: `m_c.json` (the model), `m_rand.json` (the known-bad), `infer_*.json` (I-13 runs), `spectrum.json`
(I-13's spectra), `inside.json` (per-neuron frequency, purity, phases), `net_three_inputs.i13` (one
generated program, three inputs, runnable with `i13 run`).

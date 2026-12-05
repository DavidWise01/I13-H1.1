# I-13 runs content-based attention

The third network in I-13. Where to look now depends on the input.

## The task

Seven tokens. The first six each carry a value in Z_23 and a flag bit, encoded as one token: `v` unflagged,
`v + 23` flagged. Exactly two of the six are flagged, at random positions. The seventh is a query token, 46.
The answer is the sum of the two flagged values mod 23. Same model shape as `examples/attention`: one head,
d = 32, 128 ReLU neurons. The vocabulary is 47 tokens. Trained in numpy on fresh random batches; gradient check 1.5e-6.

## In I-13

- 2,000 sequences in 223 programs (9 per program; each takes ~770k steps), 1,500,479,772 VM steps.
- **2,000 / 2,000 bit-identical** to the reference in the prediction, the top logit and all seven attention weights.
- Accuracy 100%. Known-bad (untrained): 3.2%.

## Where it looks, and why that's content

| any position 0..5 | mean attention |
|---|---|
| when flagged | 0.493 (range 0.41 to 0.57) |
| when not flagged | 0.0032 |
| the query itself | 0.0001 |

Every position behaves the same: about 0.49 when its token carries the flag, 0.003 when it doesn't. The two
flagged positions together get 0.987. The same head looks at different places for different inputs, and the flag
is what moves it.

## Interventions, in I-13 (500 sequences each)

| attention forced to | accuracy |
|---|---|
| 1/2, 1/2 on the two flagged tokens | 100% |
| all on the first flagged token only | 4.8% |
| spread evenly over the four unflagged | 5.0% |
| all on the query | 5.2% |

## Folded, and the Fourier look

With ideal attention (1/2, 1/2 on the flagged pair at positions i < j), the model folds exactly into
`h = relu(A[v_i] + A[v_j] + c_ij)`, with one shared table A for both values and a constant per position pair
(`fold_flag.py`). All **15 position pairs, run in I-13 over all 529 value pairs: 100% each.** Known-bad: 5.1%.

I-13's Fourier pass (matches numpy to ~1e-15) on A and the unembedding U:

- Median per-neuron purity 0.83 (A) / 0.75 (U), untrained 0.26. 112 of 128 neurons share a frequency between A and U (untrained: 11).
- **The phase law changes form, as it should.** Both values go through the same table, so the output phase is
  twice the input phase: phi_U = 2 phi_A, median miss 0.19 rad (untrained 1.60).
- Three frequencies carry it: 6 (38%), 2 (33%), 5 (18%). Keep only {6, 2}: 81.5%. {6, 2, 5}: 90.7%. Add 3: 94.0%.

# The head-to-head: plain Adam on the governed run's exact batches

Owed since `examples/soa`. In the governed run, all candidates in generation g used the batches from
`rng(1000 + g)`: 25 batches of 2, for g = 1 to 4. `plain_adam.py` runs plain Adam at lr 1e-3 with no governance on exactly
those 100 batches. It starts from the same damaged network and is scored by I-13 inference on the same 200
training-distribution and 200 held-out sequences.

| steps | 25 | 50 | 75 | 100 |
|---|---|---|---|---|
| plain Adam, train / held-out | 86 / 97 | 114 / 120 | 125 / 135 | **139 / 158** |
| governed (Anton), incumbent | 86 / 97 | 120 / 133 | 133 / 138 | **144 / 155** |

- **Controls.** At steps 25 and 50 the plain run reproduces the governed run's own lr 1e-3 candidates exactly
  (86/97 and 114/120), so the batches really are the same.
- **Verdict: a tie.** Governed is +5 on training, plain is +3 on held-out. At 200 sequences, with accuracy around 70 to 80%,
  one standard error is about 6. The governed run used 3x the compute (4x in generation 1).
- **Replay.** 100 / 100 steps are bit-identical in the pure-Python mirror (`adam_replay.py` from `examples/adam`): all
  parameters, both moment arrays and p(correct).
- **Known-bad.** One batch label is changed at step 41, and the replay reports MISMATCH at step 41 (40 / 100).

1,059,041,334 VM steps of training, plus evaluation.

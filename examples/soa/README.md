# Sun of Anton governs Adam

Bridge between `examples/adam` and DavidWise01/geometria (@ 264f85b), the repo he calls "our adam". In geometria the
optimiser is the Sun of Anton (SOA). It doesn't descend a gradient: it proposes candidates, scores them on evidence,
and admits a successor only under a trit law. The rules used here are GA-107 (select on training only; ties keep the
parent) and GA-108 (admit a change only on strict improvement on both training and a separate evaluation set).
`sun_of_anton.i13` is copied verbatim from `geometria/i13/` and runs unchanged in this I-13 build: `SOA_OK = 1`,
as do `anton_learn.i13` (`LEARN_OK = 1`) and `anton_evolve.i13` (`EVOLVE_OK = 1`).

## The loop (`soa_adam.py`)

Adam proposes, Anton admits. From the damaged network of `examples/adam` (every tensor + noise at half its spread):

1. Each generation, three candidates take the same 25 Adam steps in I-13 from the incumbent state, at learning rate /3, x1
   and x3. Generation 1 also carries a destructive known-bad, lr = 0.1.
2. I-13 inference counts correct answers on 200 training-distribution sequences and 200 separate held-out sequences.
3. The winner is chosen on training only; ties keep the parent (GA-107).
4. **The admission is decided in I-13** by appending to `sun_of_anton.i13`, unchanged:
   `cmp3` turns each comparison into a trit, then `embassy(train, holdout, ancestry)` gives P1 PROCEED, P0 FLAY or N1 HOLD.
   Ancestry is P1 when the candidate's recorded predecessor digest equals the incumbent's.
   A change of learning rate succeeds only on P1 (GA-108).
5. A SHA-256 receipt binds each generation (candidates, scores, decisions, incumbent digest, previous receipt).

## Result (4 generations x 3 candidates x 25 steps)

| gen | candidates: lr -> train / holdout (of 200) | Anton | incumbent |
|---|---|---|---|
| 0 | start | | 58 / 61 |
| 1 | 3.3e-4: 67/75 · **1e-3: 86/97** · 3e-3: 72/89 · 0.1 (known-bad): 12/5 | all N1 HOLD | lr 1e-3, 86 / 97 |
| 2 | 3.3e-4: 97/116 · 1e-3: 114/120 · **3e-3: 120/133** | 3e-3: P1 PROCEED | lr 3e-3, 120 / 133 |
| 3 | 1e-3: 128/140 · **3e-3: 133/138** · 9e-3: 86/93 | HOLD, HOLD | lr 3e-3, 133 / 138 |
| 4 | 1e-3: 141/157 · **3e-3: 144/155** · 9e-3: 83/92 | HOLD, HOLD | lr 3e-3, 144 / 155 |

- The destructive known-bad was refused (N1 on both evidence trits).
- One configuration change was admitted (generation 2, +6 training, +13 held-out).
- **Against plain Adam (lr 1e-3) at the same 100-step trajectory, on the same 200/200 sets: 143 / 156.** The governed run
  ends at 144 / 155. That is a tie within sampling noise, bought with 3x the compute (4x in generation 1). The plain run's
  batches differ, which confounds a closer comparison.
- In generations 3 and 4 the lr 1e-3 candidate was better on held-out (140 > 138, 157 > 155) and worse on training.
  GA-107 selects on training only, so it was not taken. That is the law working as written: held-out data never
  chooses, it only vetoes.

7,380,205,510 VM steps in total, training plus evaluation (`soa_adam.json`). The segments use the Adam code verified 300/300 bit for bit in
`examples/adam`; this run's segments were not separately replayed.

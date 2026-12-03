# TOMBSTONE: weighted forces at the old heat (2026-12-03)
- WHAT IT WAS: runner `--forces … --fweights 1,2,3,4` with the default heat (thi 1.6, tlo 0.28), seeds 901–903.
- KILLED BY: `force10_judge.sh`. The unweighted fold k901, which never saw the weights, scores 1503 under the weighted judge. The weighted runs scored 1365 / 1373 / 1350: worse than a fold that wasn't trying.
- CAUSE: weights of 1–4 make every energy step about 2.5 times larger (mean weight 2.5), so the same temperature is about 2.5 times colder relative to the moves, and the search freezes early.
- REPLACED BY: heat scaled with the weights, `--thi 4 --tlo 0.7`: 1533 / 1550 / 1556. Gyroscopic runs rose from 988 / 951 / 953 to 1116 / 1081 / 1080 in the same way.
- WHY IT'S KEPT: any change to the energy's scale needs the temperature rescaled with it, or the comparison is rigged against the change.

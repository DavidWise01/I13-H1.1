# TOMBSTONE: the kick of 3 (2026-12-02)
- WHAT IT WAS: runner v0+7 `--kick 3`. Before annealing, force 3 random 12-bead loop re-threads on the −252 fold, whatever they cost, then settle for the rest of the leg. Meant to shake the fold out of its valley so it could find a deeper one.
- KILLED BY: two rounds from −252, 8 legs, 16 threads. The legs' bests stayed −252, but only because the unkicked start counts. Measured apart in round 2: after the kick, threads sank to −212..−228 and recovered only to −234..−245 (mean 240.4, 8 threads). None returned to −252.
- CAUSE: −252 is a narrow, deep valley. Three random 12-bead re-threads cost 24–40 contacts. Re-folding them is about as hard as climbing from a fresh start, which also stalls around −245.
- REPLACED BY: nothing yet. The option stays in the runner, default 0. Kicks of 10 and 30 were measured too (−159 and −101 after the kick: near a reset).
- WHY IT'S KEPT: it measured the valley. The record is not one easy kick away from being beaten, or from being found again.

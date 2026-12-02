TOMBSTONE · "steer the runner toward tidier cores" (2026-12-02)
WHAT IT WAS   v0+35's recommendation N.1: penalise crowded + empty skin during search. Built as runner --tidy w: a penalty on
              sticky faces that look at empty space only, fading linearly to 0 over each leg.
KILLED BY     (1) Arithmetic, before building: contacts = (6k - chained - crowded - empty)/2 - HH bonds with k, chained and
              HH bonds fixed by the chain, so penalising crowded + empty IS maximising contacts. The recommendation as written
              was a no-op. (2) Measurement, after building the one non-trivial variant (empty only): 300 beads, 8-torus,
              4 seeds x 15 s per weight. Best / mean: w 0 -234 / 232.75; 0.25 -231 / 226.75; 0.5 -231 / 229.75;
              1.0 -228 / 223.75. Every weight did worse than none.
CAUSE         Pulling plain beads round the core early crowds it, and that crowding has to be undone later; the leg runs out
              first. The improvement that did come (-241 -> -243) came the other way: late, from a long leg starting at a good
              fold, trading empty skin for crowded (61 -> 44 empty, 67 -> 80 crowded).
REPLACED BY   Long legs continued from the best fold on file (60 s from -241 reached -243 on 1 seed of 4).
WHY IT'S KEPT The option stays in the runner (default off), so the experiment can be re-run. A fix proposed in prose gets
              checked in arithmetic before it gets built.

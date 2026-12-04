# TOMBSTONE: crossing fold families by splicing (2026-12-04)
- WHAT IT WAS: `splice.py`. Align one fold to another by the cube's 48 turns/mirrors and voted translations; cut at every k; child = head of one + tail of the other, legal if the cut joins neighbouring cells and no cell is used twice. Then anneal the best child cool.
- KILLED BY: a control. The best inside-cut child (newcomer x third, cut at bead 10, 242) annealed cool 120 s (seed 4001) to 254. The unspliced newcomer annealed the same way, same seed: also 254, and it is the SAME fold (254 of 254 contacts shared). Second control seed: 253. The splice added nothing a patient leg didn't.
- CAUSE: unrelated families share almost no geometry: at most 12 of 300 beads in the same cell under any alignment; 52–88 legal children per pair, only 6–16 cut inside the chain, none scoring above its better parent.
- REPLACED BY: patience on each family (one more cool leg found the newcomer's 254).
- WHY IT'S KEPT: the success looked like the splice's. Only the control showed it was the anneal.

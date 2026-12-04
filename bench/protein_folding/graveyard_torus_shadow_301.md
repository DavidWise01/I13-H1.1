# TOMBSTONE: pulling 301 down with a torus shadow ceiling (2026-12-04)
- WHAT IT WAS: the shadow ceiling rebuilt for wrap-around worlds (`torus_shadow.i13`, `torus_shadow.py`). Along each axis, full lines carry no skin and partial lines at least 2 faces; cell counts tie lines to cluster size; the three-shadow inequality still holds on a torus. Minimise skin over every consistent count.
- KILLED BY: arithmetic, and it was called before running: a 152-cell slab on the 8-torus has skin 144, so no shape-only bound can exceed 144, i.e. no ceiling below 383 - 72 = 311. Computed: skin floor 68, ceiling 349 (I-13 6.5M steps = Python).
- CAUSE: the 301 is a coupling problem (where the chain's plain beads must sit), not a shape problem. Shape alone allows the slab.
- REPLACED BY: nothing yet for 300 beads. The tool lives on for small tori, where it is real: never below a proven 4-torus best (0 of 31), beats parity on 22 of 31, exact on 3.
- WHY IT'S KEPT: a bound can be correct, useful elsewhere, and dead for the one job it was built for.

# Prediction, written and committed before the scan was run (2026-12-05)

The map {a, d}, {b}, {c} "holds" at a setting when, in the quad pressures, a–d is the closest of the six pairs.
Grid to be scanned: tilt 30, 35, …, 60° (7 values) × cut slide −0.250, −0.225, …, +0.050 (13 values) = 91 cells,
on the melted narrow-tube ring of issue 200, with the first-order pressure edge conditions of issue 204 (scan A) and with
second-order ones (scan B).

Rule P (a complete call for every cell, scan A):
- HOLDS where tilt ≥ 45° and −0.200 ≤ slide ≤ −0.050;
- HOLDS where tilt = 40° and −0.150 ≤ slide ≤ −0.050;
- FAILS everywhere else: tilt ≤ 35°, any slide ≥ −0.025 (including all slide ≥ 0), any slide ≤ −0.225.

Scoring: the fraction of the 91 cells called correctly; cells already measured in issue 204 (11 of them coincide) are
reported separately, so the score on new cells is not padded.

Prediction for scan B: the window moves by at most one grid step (5° or 0.025) along any edge; the call at the
issue-204 example (45°, −0.15) does not change.

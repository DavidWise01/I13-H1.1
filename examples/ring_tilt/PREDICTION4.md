# Fourth call, committed before the scan (2026-12-05): the wedge, redrawn from every cell measured so far

Ring and reading: the narrow-tube melted ring (the one the wedge was found on), scan-B pressure, the quad sampler of
scan2.py. The map holds when a–d is the closest of the six quad-pressure pairs.

One flag before the rule. The brief said "a straight left edge at about −0.34". That's where the edge sits on the
wide-tube ring. On this narrow-tube ring it sits at −0.325, and it's straight only from about 52° up. Below that it
slopes, which the first two scans measured: −0.175 at 42.5°, −0.2125 at 45°, −0.25 at 47.5°. So the rule commits to:
straight at −0.325 above, sloped below.

## Rule W2: HOLDS iff all three
- tilt ≥ 40°
- slide ≥ L(tilt) = max(−0.2125 − 0.015·(tilt − 45°), −0.325)
- slide ≤ R(tilt): −0.0875 for tilt ≤ 57.5°, then straight lines through (57.5, −0.0875), (62.5, −0.0625),
  (67.5, −0.0625), (72.5, −0.0375), (77.5, −0.0125)

## Fresh offset grid (no cell coincides with any earlier scan)
- tilt 38.75, 41.25, …, 76.25 (16 values)
- slide −0.38125, −0.35625, …, +0.00625 (16 values)
- 256 cells in total

## Pass marks (unchanged)
- ≥ 90%: the wedge is a law of this ring
- < 80%: DEAD
- in between: AMBER

Cells within 0.005 of an edge are scored like the rest; their count is reported.

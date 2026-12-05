# Second prediction, written and committed before the scan (2026-12-05)

Redrawn from the misses of the first scan. The map {a, d}, {b}, {c} holds where a–d is the closest of the six quad
pressure pairs. The scan uses scan B pressure (second-order edges), on the same melted ring.

## Rule W (the wedge), a call for every cell
HOLDS if and only if all three hold:
- tilt ≥ 40°
- slide ≤ R(tilt), where R = −0.100 + 0.005·clamp(tilt − 50°, 0°, 5°), i.e. −0.100 up to 50°, rising to −0.075 by 55°, flat after
- slide ≥ L(tilt), where L = −0.150 − 0.010·(tilt − 40°), i.e. the left edge moves out 0.05 per 5° of tilt (−0.40 at 65°, −0.525 at 77.5°)

## Fresh grid (no cell coincides with the first scan)
tilts 37.5, 42.5, …, 77.5 (9 values) × slides −0.3875, −0.3625, …, +0.0125 (17 values) = 153 cells.

## The 30° island (fine grid)
tilt 26–34° by 1° × slide −0.12 to +0.02 by 0.01 = 135 cells.
Rule I: the island HOLDS where 28° ≤ tilt ≤ 32° and −0.08 ≤ slide ≤ −0.02, and FAILS everywhere else on this grid.
(This is a guess around 3 measured cells; it's expected to score worse than rule W.)

Pass mark, stated now: rule W scoring ≥ 90% on the 153 fresh cells makes the wedge a law of this ring; below 80%, it's DEAD as stated.

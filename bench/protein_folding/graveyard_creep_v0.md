# TOMBSTONE: creep meter v0, cycle lengths 1, 2, 4 only (2026-12-03)
- WHAT IT WAS: `creep_meter.i13`, comparing the gap to the nearest cycle of length 1, 2 or 4 at steps 1,000 and 16,000.
- KILLED BY: `creep_meter_v0p1.i13`, which also tries length 8. At c = −1 ± ¼i the multiplier of the 2-cycle is 4(c + 1) = ±i, a quarter turn, so the cycle being born has length 2 × 4 = 8.
- CAUSE: the set of lengths tried was chosen by habit, not derived from the multiplier.
- REPLACED BY: v0+1 (lengths 1, 2, 4, 8). Those two points move from STALLED (ratio 0.505) to CREEPING (ratio 0.0287).
- WHY IT'S KEPT: a threshold just above 0.5 hid a point that was creeping toward a loop the meter wasn't looking for.

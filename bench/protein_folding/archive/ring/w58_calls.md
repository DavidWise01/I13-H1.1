# Calls for well 58 (2026-12-10), committed before any run
## Measured first (not calls): where the hugs are (archive/ring/regions.py v0; w58/regions_compare.txt, w58/core_vs_tail.txt)
    folds: 270-A 35  269 (all families) 13
    block (beads)      270-A mean   269 mean   diff
    0 (  0- 29)        39.00      39.00    +0.00
    1 ( 30- 59)        38.00      38.00    +0.00
    2 ( 60- 89)        59.00      58.92    +0.08
    3 ( 90-119)        47.00      47.08    -0.08
    4 (120-149)        50.00      49.92    +0.08
    5 (150-179)        33.00      33.15    -0.15
    6 (180-209)        30.00      30.15    -0.15
    7 (210-239)        49.00      51.00    -2.00
    8 (240-269)        48.00      46.77    +1.23
    9 (270-299)        49.00      49.62    -0.62
    block pairs where 270-A has MORE hugs than the 269s:
      8-8: 18.00 vs 14.46 (+3.54)
      7-7: 5.00 vs 3.85 (+1.15)
      8-9: 22.00 vs 21.23 (+0.77)
      5-5: 13.00 vs 12.69 (+0.31)
      6-6: 3.00 vs 2.85 (+0.15)
    block pairs where 270-A has FEWER:
      7-8: 8.00 vs 11.08 (-3.08)
      9-9: 14.00 vs 15.31 (-1.31)
      5-6: 10.00 vs 10.31 (-0.31)
      3-5: 5.00 vs 5.15 (-0.15)
      0-0: 10.00 vs 10.08 (-0.08)
    sticky beads with room: 270-A 54.00, 269 56.38; room units 270-A 70.00, 269 72.00
    269-A 3 per_block [39, 38, 59, 47.7, 50, 33.7, 30.7, 52, 46, 51]
    269-B 4 per_block [39, 38, 58.8, 47, 50, 33, 30, 53, 48, 50]
    269-C 1 per_block [39, 38, 59, 47, 50, 33, 30, 52, 46, 49]
    269-D 1 per_block [39, 38, 59, 47, 50, 33, 30, 51, 45, 49]
    269-E 1 per_block [39, 38, 59, 46, 49, 33, 30, 48, 48, 47]
    269-F 1 per_block [39, 38, 59, 47, 50, 33, 30, 49, 47, 46]
    269-G 2 per_block [39, 38, 59, 47, 50, 33, 30, 47.5, 46, 50.5]
    270-A 35 per_block [39, 38, 59, 47, 50, 33, 30, 49, 48, 49]
    269-A beads 0-209 differ: 55  beads 210-299 differ: 63  whole: 118
    269-B beads 0-209 differ: 19  beads 210-299 differ: 72  whole: 91
    269-C beads 0-209 differ: 14  beads 210-299 differ: 57  whole: 71
    269-D beads 0-209 differ: 21  beads 210-299 differ: 49  whole: 70
    269-E beads 0-209 differ: 22  beads 210-299 differ: 58  whole: 80
    269-F beads 0-209 differ: 18  beads 210-299 differ: 40  whole: 58
    269-G beads 0-209 differ: 21  beads 210-299 differ: 31  whole: 52
Read: beads 0-209 (blocks 0-6) give the same hug counts in every 269 and 270 fold (39 38 59 47 50 33 30, a few 269s off by < 1), though the coordinates differ by 14-55 beads. All the difference is in the tail, beads 210-299: the 270 has 18 hugs inside beads 240-269 (269s: 14.5) and 8 between 210-239 and 240-269 (269s: 11.1). All 35 270-A folds share one per-block vector.
## Calls
- (R) Eight 200M trips (best snapshot) from eight different 270-A folds: any beats 270, ~8%; at least 6 of 8 end at 270, ~55%; any ends at 270 in a NEW 270 family, ~15%.
- (H) The four stuck-269 trips of well 57 rerun with the cool leg starting at 0.15 instead of 0.1 (same hot legs and seeds): any reaches 270, ~12%; at least one ends in a different 269 family from its start, ~40%; mean end at least well 57's 269.0, ~50%.
- (F) Not a call: start lines now carry the seed; tripcompare v0.2 pairs by start + seed (old logs unchanged: well 56 pair gives the same line).

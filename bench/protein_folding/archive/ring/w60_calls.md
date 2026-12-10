# Calls for well 60 (2026-12-10), committed before any run
## Measured first (not calls)
- Upper bound (w60/tailbound.py; bipartite lattice, parity capacities, free core faces): with the 270's core (beads 0-209) fixed, NO tail can score above **282**. The 270 itself splits as core 167 + tail-internal 80 + cross 23 = 270. Known-good: cut at 300 gives exactly 270 (nothing to regrow); cut at 0 gives 301, the whole-chain ceiling found earlier. With the seven 269 cores the bound is 282-285. Read: the bound does not prove 270 is best; it leaves at most 12 hugs of room, and it is loose (it ignores that the tail is one connected path).
- Regrowing tails from scratch (w60/regrow.py, mirror agrees with its counts): 20,000 attempts per setting, 43% trapped; best tails 240 (weight 1), 246 (2), 247 (3 and 5). A fresh tail grown bead by bead lands 23 hugs short of the record's tail.
## Calls
- (G) Four frozen-core trips (hot 0.45, 200M) from the best four regrown tails (247, 246, 246, 246): any reaches 268+, ~25%; any reaches 270, ~8%; mean end at least 260, ~60%.
- (X) Four frozen-core trips from the 270 at hot 0.45 (well 59 used 0.28): tail moves more than 8 beads in at least 3 of 4, ~70%; any beats 270, ~5%; all 4 end at 269+, ~55%.
- (F) Not a call: each leg's exact command line is now in the log (known-good: a FREEZE test trip shows "--freeze 210 299" on all 3 legs; known-bad: without FREEZE, 0 of 3).

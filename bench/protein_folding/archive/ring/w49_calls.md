# Calls for well 49 (2026-12-08), committed before any run
- (A) Cold walks (0.02, 300 s, 10 snapshots each) from the three 268s: at least 20 of the 30 snapshots are distinct folds, ~70%; every 268 seen links into one family at <=50 beads, ~80%; any 269, ~2%.
- (B) Six long trips from the 268 record (600 s hot at 0.28 + 120 s cool + 900 s warm, same as well 48): any beats 268, ~15%; at least 4 of 6 end at 266+, ~60%; at least one new 268 fold (not within 0 beads of a known one), ~50%.
- (C) The same long trip once from each 267 family that has never had it (2ac71990, 7bf48672, 8df40080): any reaches 268, ~15%; any ends above 267, ~5%.
- (D) Fix: every trip's log.txt names the snapshot it cooled from and the hot leg's lowest snapshot score, ~95%. Known-bad: a trip whose hot leg leaves no snapshot must log NO SNAPSHOT and stop, not cool from nothing.

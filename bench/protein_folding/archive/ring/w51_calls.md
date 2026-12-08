# Calls for well 51 (2026-12-08), committed before any run
Reading of "the two new 269s" (flagged): the two 269 folds that are not the record and come from different trips: p269_01_w49_f7bf4_t0 (the record's twin, 12 beads away) and p269_w50_f2ac7_warm (the second 269 family).
- (A) Long trips (600 s hot at 0.28 + 120 s cool + 900 s warm), one from each of the two new 269s and one from each of the 270's other two thread files: any beats 270, ~15%; any reaches 270, ~35%; at least 3 of 4 end at 268+, ~60%.
- (B) Cold walks (0.02, 300 s, 10 snapshots) from the three 270s: all 30 snapshots at 270, ~80%; at least 20 of 30 distinct, ~70%; all 270s seen in one family at <=50 beads, ~85%; any 271, ~2%.
- (C) Fix, equal compute: each lane is pinned to its own core (taskset), so no run shares a core with another or gets two when alone; polish runs only after the trips finish. Known-bad: an unpinned process must show a 2-core mask, a pinned one 1 core, ~95%.
- (D) Fix, every snapshot's score in the trip log, ~95%. Known-good: the TRIP-LOG line lists 10 scores per trip.

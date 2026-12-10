# Calls for well 62 (2026-12-10), committed before any run
## Built and tested first (not calls)
- Runner v0+35: `--turns P`. With probability P a move is one of his four turns: half the time a tail turn (U, B, I or S on every bond after a random bead), half the time a stretch turn (beads i<j on one lattice line, the beads between them get the half-turn about that line or a mirror in one of its two planes; ends stay put).
- Known-good: 3M tries at heat 0.28 from the 270 with `--turns 1.0`: 3,002,367 turn moves proposed, 125,233 accepted (4.2%, close to the exhaustive 3.9-6.2%), end fold 270 and the house-language referee says LEGAL. Known-bad: `--turns 0` reports no turn moves.
- Correction to the last list: there are 16 folds at 269 in 10 families (269-A to J), not "seven". The seven were the 269 cores used for the ceiling. The walk is cheap, so all 16 get it.
## Calls
- (W) Walk (one turn or stretch turn per step, never revisit, floor 260, cap 30,000) from each of the 16 folds at 269: any walk reaches a 270, ~10%; any beats 270, ~2%; any walk hits the cap, ~35%; the biggest 269 island holds more 269s than the 270's island holds 270s (32), ~50%.
- (T) Four seed-paired trips from the 270, hot 0.28 for 200M tries then cool 0.1 -> 0.02 for 120M from the best snapshot (warm leg skipped to save cost), plain vs `--turns 0.02`: the turns arm ends higher in 3 or more of 4 pairs, ~25%; any trip beats 270, ~3%; the two arms' mean end scores within 1 hug, ~60%.
- (D) Not a call: the duplicate 270 (best_ring32_270.json and plateau270/p270_w50_t2_warm.json) is marked in a DUPLICATES file, not deleted.
- (C) Not a call: every result below is printed with its distance to the 282 ceiling.

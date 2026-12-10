# Calls for well 59 (2026-12-10), committed before any run
## Measured first (not calls)
- Graft test (w59/graft.py, w59/graft.txt): every 269 family's core (beads 0-209) + the 270's tail (210-299) is a legal fold scoring 270; the 270's core + every 269 tail scores 269. 14 of 14 hybrids legal. The 7 new 270s were refereed LEGAL 270 by the house-language judge (all label 270-A).
    family  core-diff | 269 core + 270 tail: overlaps bond score | 270 core + 269 tail: overlaps bond score
    269-A     55     |    0 True   270                |    0 True   269
    269-B     19     |    0 True   270                |    0 True   269
    269-C     14     |    0 True   270                |    0 True   269
    269-D     21     |    0 True   270                |    0 True   269
    269-E     22     |    0 True   270                |    0 True   269
    269-F     18     |    0 True   270                |    0 True   269
    269-G     21     |    0 True   270                |    0 True   269
- Per-bead tail hugs (w59/tailbeads.txt):
    beads 0-209: per-bead hugs, 270 vs mean of 13 269s, total 357 vs 357.0
    beads 210-299: total 183 vs 181.0
    sticky tail beads where the 270 has MORE hugs than the 269 average:
      bead 284 (H): 270 has 4, 269s average 2.77 (+1.23); 269 folds with fewer: 9 of 13
      bead 262 (H): 270 has 4, 269s average 2.85 (+1.15); 269 folds with fewer: 11 of 13
      bead 240 (H): 270 has 4, 269s average 3.15 (+0.85); 269 folds with fewer: 8 of 13
      bead 242 (H): 270 has 4, 269s average 3.23 (+0.77); 269 folds with fewer: 10 of 13
      bead 276 (H): 270 has 4, 269s average 3.31 (+0.69); 269 folds with fewer: 6 of 13
      bead 273 (H): 270 has 4, 269s average 3.31 (+0.69); 269 folds with fewer: 7 of 13
      bead 228 (H): 270 has 4, 269s average 3.31 (+0.69); 269 folds with fewer: 7 of 13
      bead 266 (H): 270 has 4, 269s average 3.46 (+0.54); 269 folds with fewer: 6 of 13
      bead 256 (H): 270 has 4, 269s average 3.46 (+0.54); 269 folds with fewer: 4 of 13
      bead 299 (H): 270 has 5, 269s average 4.54 (+0.46); 269 folds with fewer: 6 of 13
    tail beads where the 270 has FEWER:
      bead 290 (H): 270 has 1, 269s average 3.15 (-2.15)
      bead 226 (H): 270 has 2, 269s average 3.38 (-1.38)
      bead 274 (H): 270 has 2, 269s average 3.23 (-1.23)
      bead 288 (H): 270 has 3, 269s average 4.00 (-1.00)
      bead 287 (H): 270 has 3, 269s average 3.85 (-0.85)
      bead 234 (H): 270 has 2, 269s average 2.69 (-0.69)
    tail sequence 210-299: HHHPHHPPHHHPPHHHHPHHPPPPHPHPPHHHHHPHPPHHPHPPHPHHHHHPHPPPHPHPHPPHHHHHPHPPPPHHHHHHHPPHHPPHPH
- Read: core and tail are interchangeable; the score is set by the tail alone (183 tail-side hug ends vs 181). The record's tail gives beads 284, 262, 240, 242 a fourth hug that most 269 tails do not, and pays with bead 290 (1 hug vs 3.15).
## Tools (not calls; built and tested before this file)
- runner v0+34 --freeze LO HI: a 20M-try hot run with --freeze 210 299 moved 0 of beads 0-209 (8-12 tail beads moved); the same run without it moved 22-31 core beads. 1.85 million moves refused.
- windows_any v0.6 BEAD_LO/BEAD_HI: known-bad = the 270 dented twice in the tail (beads 233, 250: 270 -> 264, archive/ring/known_bad/r270_tail_dent.json). Tail-only stream 2-10 repaired it to 268; core-only found 0.
- post_prions.py v0+3: refuses a number already on the remote rack (known-bad: a copy posted as 361 was refused, naming the taken ad); stops and undoes the local commit if the push fails (that path is not exercised).
## Calls
- (T) Eight tail-only trips from the 270 (beads 0-209 frozen; 200M hot; best snapshot): any beats 270, ~10%; all 8 end at 269+, ~70%; any ends in a NEW 270 family, ~10%.
- (W) After the trips, the tail-only polisher on the 270 with windows of 15-16 beads (never tried at that size): any gain, ~5%.

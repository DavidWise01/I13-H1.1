# Calls for well 61 (2026-12-10), committed before any run
## The idea (his): each bead carries 4 explicit turns around 1 implicit singlet
- At bead p, the chain from p onward is turned by one of: U upside down (x,-y,-z), B backward (-x,y,z), I inversed (-x,-y,-z), S shadowed (x,y,-z, the reflection in the floor). The singlet is "leave it" (identity). Applied bond by bond, wrap-aware, on the 32x4x4 ring.
- Flag: I = U then B, so "inversed" is the other two composed; the four are not independent. A real shadow (a projection) breaks bonds, so S is the floor reflection.
- Turning the head instead of the tail is the same move up to a turn of the whole fold, which changes no hugs; tails only.
- Old grave: graveyard_pivot.md (2026-12-03), 0.91% of random pivots legal on a fold this full, the legal ones swing 298 of 300 beads.
## Calls (on the six 270 folds)
- (1) One turn at one bead, every bead x 4 turns (1,196 per fold): legal share under 3%, ~85%; any beats 270, ~3%; any legal move that changes the score at all, ~40%.
- (2) Two turns at two beads, every pair (about 1.43M per fold): any beats 270, ~4%; legal share under 1%, ~80%.
- (3) Segment flip (the turn applied only between beads i and j that sit on one straight line, U about that line, ends stay put): legal flips exist, ~60%; any beats 270, ~3%.
- (K) Known-bad: a fold with bead 5 set onto bead 9 must be reported illegal by the scorer; known-good: the untouched fold scores 270 in the scorer and in the house-language referee.
## v0+1 call (added after (1)-(3) ran, before the walk)
- (4) Level walk: from the 270, step by any one turn or segment turn that keeps the score at 269 or more, never revisit a fold, up to 30,000 folds per start. Any fold beats 270, ~6%. Distinct 270 folds found exceeds 1,000, ~60%.
## v0+2 call (after the 269-floor walk closed at 16-32 folds, before the deeper walks)
- (5) Same walk with the floor dropped to 265 and then 260 (30,000-fold cap): any fold beats 270, ~4%; the 260 walk hits the cap, ~75%.

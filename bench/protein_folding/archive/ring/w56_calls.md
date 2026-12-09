# Calls for well 56 (2026-12-09), committed before any run
Baselines from tripstats.py (w56/baselines.txt):
    == well 54 (300M, best)
    low: n=4 median=262.5 mean=262.25
    hotbest: n=4 median=267.5 mean=267.75
    last: n=4 median=266.5 mean=266.75
    coolfrom: n=4 median=267.5 mean=267.75
    cooled: n=4 median=267.5 mean=267.75
    end: n=4 median=267.5 mean=267.75
    end-start: n=4 median=-0.5 mean=-0.25 climbs=1
    == well 55 split (300M, last)
    low: n=4 median=262.5 mean=262.25
    hotbest: n=4 median=267.5 mean=267.75
    last: n=4 median=266.5 mean=266.75
    coolfrom: n=4 median=266.5 mean=266.75
    cooled: n=4 median=266.5 mean=266.75
    end: n=4 median=266.5 mean=266.75
    end-start: n=4 median=-1.0 mean=-1.25 climbs=0
STOP-FLAG on my own last turn: I said the 270 trip "a" was sent home because its best snapshot was the start. snapsel.py measures snapshot #0 at 15 beads from the record: not the start, but inside the record's own family (<= 50 beads). The rule "at least 10 beads" would not have changed it. The fix uses the family distance instead: COOLFROM=away = best snapshot at least 50 beads from the start, falling back to best if none is that far (logged). On the four old stranger starts, away(50) picks the same snapshot as best (79, 74, 53, 97 beads), so it only matters near a record.
- (A) Eight trips per arm: with four new starts (268-J, 269-E, 267-F, 267-G), the BEST arm's mean end minus the LAST arm's mean end over all 8 starts is > 0, ~75%; at least +0.5, ~55%.
- (B) The 270 with COOLFROM=away: a270b falls back and copies well 55's r270b exactly (known-good), ~95%; a270a does NOT copy (snap04, 58 beads) (known-bad for the copy rule), ~95%; any away trip ends in a NEW 270 family, ~15%; any beats 270, ~8%; away trips' mean end below the best trips' mean end, ~60% (leaving the family costs height).
- (C) 200M hot, best snapshot, old four starts: mean end at least 267.75 (the 300M figure), ~45%.
- (D) Not a call: post_prions.py v0+2 (leak check names word and author, blocks only the ad being posted) was built and tested before this file: own leak refused; ad-333's leak printed as a WARNING with its author.

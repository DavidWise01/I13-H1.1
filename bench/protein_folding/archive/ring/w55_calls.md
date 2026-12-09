# Calls for well 55 (2026-12-09), committed before any run
Baselines computed by archive/ring/tripstats.py v0.1 (files w55/baseline_w54.txt, w55/baseline_w53.txt):
    {'trip': 'n267e', 'well': 'w54', 'start': 267, 'low': 259, 'hotbest': 268, 'last': 266, 'coolfrom': 268, 'cooled': 268, 'end': 268}
    {'trip': 'n268f', 'well': 'w54', 'start': 268, 'low': 261, 'hotbest': 267, 'last': 266, 'coolfrom': 267, 'cooled': 267, 'end': 267}
    {'trip': 'n268g', 'well': 'w54', 'start': 268, 'low': 264, 'hotbest': 267, 'last': 267, 'coolfrom': 267, 'cooled': 267, 'end': 267}
    {'trip': 's269d', 'well': 'w54', 'start': 269, 'low': 265, 'hotbest': 269, 'last': 268, 'coolfrom': 269, 'cooled': 269, 'end': 269}
    low: n=4 median=262.5 mean=262.25
    hotbest: n=4 median=267.5 mean=267.75
    last: n=4 median=266.5 mean=266.75
    coolfrom: n=4 median=267.5 mean=267.75
    cooled: n=4 median=267.5 mean=267.75
    end: n=4 median=267.5 mean=267.75
    end-start: n=4 median=-0.5 mean=-0.25 climbs=1
Three arms. Hot legs are deterministic (pinned, one thread, tries-limited), so the split arm REUSES well 54's hot legs and changes only where cooling starts.
- (S) Split, cooled from the LAST snapshot, cool+warm seeds as well 54. Known-good: n268g's best snapshot WAS its last, so sp_n268g must reproduce well 54's n268g exactly (same end score 267, identical warm.json), ~95%. Mean end below well 54's 267.75, ~70% (i.e. the best-snapshot choice was worth something). Mean end above well 53's 265.75, ~60% (i.e. the short heat alone was worth something too).
- (H) 150M hot, best snapshot, same starts and seeds: mean end at least well 54's 267.75, ~40%; median hot low above well 54's 262.5, ~70%; any climb past start, ~35%.
- (R) The 270 itself, 300M hot + best snapshot, 2 trips: any beats 270, ~8%; both end at 269+, ~45%; any ends at 270 in a NEW 270 family, ~15%.
- (F) tripstats v0.1 reports last and coolfrom for every trip with those lines, 10 of 10, ~95%. Known-bad (a log without a cooled-from line) gives None, checked before this file.

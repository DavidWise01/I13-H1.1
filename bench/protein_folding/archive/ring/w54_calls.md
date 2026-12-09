# Calls for well 54 (2026-12-09), committed before any run
Same four starts and seeds as well 53; hot leg 300M tries at 0.28 (a quarter of well 53's), 20 snapshots (was 10), cool from the BEST snapshot (latest among ties; was the last); cool 120M, warm 900M; pinned; checkpointed.
Baseline, computed by archive/ring/tripstats.py from well 53's logs (archive/ring/w54/baseline_w53.txt), not from memory:
    {'trip': 'n267e', 'well': 'w53', 'start': 267, 'low': 261, 'hotbest': 266, 'cooled': 266, 'end': 266}
    {'trip': 'n268f', 'well': 'w53', 'start': 268, 'low': 261, 'hotbest': 267, 'cooled': 264, 'end': 264}
    {'trip': 'n268g', 'well': 'w53', 'start': 268, 'low': 260, 'hotbest': 267, 'cooled': 263, 'end': 265}
    {'trip': 's269d', 'well': 'w53', 'start': 269, 'low': 267, 'hotbest': 269, 'cooled': 268, 'end': 268}
    low: n=4 median=261.0 mean=262.25
    hotbest: n=4 median=267.0 mean=267.25
    cooled: n=4 median=265.0 mean=265.25
    end: n=4 median=265.5 mean=265.75
    end-start: n=4 median=-2.0 mean=-2.25 climbs=0
- (A) Mean end beats well 53's 265.75, ~75%; at least one trip climbs past its start (well 53: 0 of 4), ~35%; any beats 270, ~5%.
- (B) The shorter hot leg goes less low: median hot low above well 53's 261.0, ~85%.
- (C) Cooling from the best snapshot: mean cooled score above well 53's 265.25, ~80%.
- (D) In at least 2 of 4 trips the best snapshot is not the last one (so the fix changes what is cooled), ~70%.

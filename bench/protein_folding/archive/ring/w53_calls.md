# Calls for well 53 (2026-12-09), committed before any run
Long trips with a doubled hot leg: hot 1.2B tries at 0.28 (was 600M), cool 120M, warm 900M; pinned one per core; checkpoint every 100M tries.
Starts: 269-D (the stranger-made 269), 268-F, 268-G, 267-E (well 52's NEW ends).
- (A) Any trip beats 270, ~12%; any reaches 270, ~25%; at least 2 of 4 reach 269+, ~45%.
- (B) The longer hot leg goes lower: median hot-snapshot low across the 4 trips is below well 52's stranger median (262.5), ~65%.
- (C) At least 2 of 4 end in a NEW family, ~60%.
- (D) Not calls (built and tested before this file): runner v0+33 --ckpt (a run killed at 8M of 20M tries and resumed gave the same final fold and the same 10 snapshots as an uninterrupted run; a tampered checkpoint was refused); watchdog.sh v0.1 (4 cases; v0 failed case 1 and was fixed).

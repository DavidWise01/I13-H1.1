# BOUND_t_ns_close: the closing status page's bound rows (2026-12-10). Evidence: status4.out (counts and sums in I-13) and status_check.out.
<!-- ROWS -->
NC1 | ns_close ns_review bound rows | ../ns_close/status4.out | ROWS_NS | dg | 144 | LIT | ns_close v0
NC2 | ns_close ns_review LIT rows | ../ns_close/status4.out | LIT_NS | dg | 134 | LIT | ns_close v0
NC3 | ns_close ns_review DEAD rows | ../ns_close/status4.out | DEAD_NS | dg | 10 | LIT | ns_close v0
NC4 | ns_close ns_review measured I-13 steps (ledgers) | ../ns_close/status4.out | MEAS_NS | dg | 3254169 | LIT | ns_close v0
NC5 | ns_close leak_scale bound rows | ../ns_close/status4.out | ROWS_LS | dg | 16 | LIT | ns_close v0
NC6 | ns_close leak_scale LIT rows | ../ns_close/status4.out | LIT_LS | dg | 13 | LIT | ns_close v0
NC7 | ns_close leak_scale DEAD rows | ../ns_close/status4.out | DEAD_LS | dg | 3 | LIT | ns_close v0
NC8 | ns_close leak_scale measured I-13 steps (ledgers less replays) | ../ns_close/status4.out | MEAS_LS | dg | 6613226 | LIT | ns_close v0
NC9 | ns_close leak_scale replayed charges (gate tests good.json and kb.json) | ../ns_close/status4.out | REPLAY_LS | dg | 1051905 | LIT | ns_close v0
NC10 | ns_close upwind_order bound rows | ../ns_close/status4.out | ROWS_UO | dg | 77 | LIT | ns_close v0
NC11 | ns_close upwind_order LIT rows | ../ns_close/status4.out | LIT_UO | dg | 73 | LIT | ns_close v0
NC12 | ns_close upwind_order DEAD rows | ../ns_close/status4.out | DEAD_UO | dg | 4 | LIT | ns_close v0
NC13 | ns_close upwind_order measured I-13 steps (charged less estimates) | ../ns_close/status4.out | MEAS_UO | dg | 16732006 | LIT | ns_close v0
NC14 | ns_close upwind_order estimated charges (g2 unmeasured 178000 and uo2 crash 175000) | ../ns_close/status4.out | EST_UO | dg | 353000 | LIT | ns_close v0
NC15 | ns_close upwind_order ledger total less its closing line 16907004 (g2.json missed) | ../ns_close/status4.out | UO_GAP | dg | 178002 | LIT | ns_close v0
NC16 | ns_close wide_limiter bound rows | ../ns_close/status4.out | ROWS_WL | dg | 23 | LIT | ns_close v0
NC17 | ns_close wide_limiter LIT rows | ../ns_close/status4.out | LIT_WL | dg | 22 | LIT | ns_close v0
NC18 | ns_close wide_limiter DEAD rows | ../ns_close/status4.out | DEAD_WL | dg | 1 | LIT | ns_close v0
NC19 | ns_close wide_limiter measured I-13 steps (ledgers) | ../ns_close/status4.out | MEAS_WL | dg | 10254201 | LIT | ns_close v0
NC20 | ns_close runner_steps bound rows | ../ns_close/status4.out | ROWS_RS | dg | 8 | LIT | ns_close v0
NC21 | ns_close runner_steps LIT rows | ../ns_close/status4.out | LIT_RS | dg | 7 | LIT | ns_close v0
NC22 | ns_close runner_steps DEAD rows | ../ns_close/status4.out | DEAD_RS | dg | 1 | LIT | ns_close v0
NC23 | ns_close runner_steps measured I-13 steps (s5.json) | ../ns_close/status4.out | MEAS_RS | dg | 1023 | LIT | ns_close v0
NC24 | ns_close C5 review rows over 5 threads (called 268) | ../ns_close/status4.out | ROWS_ALL | dg | 268 | LIT | ns_close v0
NC25 | ns_close C5 review LIT rows (called 249) | ../ns_close/status4.out | LIT_ALL | dg | 249 | LIT | ns_close v0
NC26 | ns_close C5 review AMBER rows (called 0) | ../ns_close/status4.out | AMBER_ALL | dg | 0 | LIT | ns_close v0
NC27 | ns_close C3 review DEAD rows (called 19) | ../ns_close/status4.out | DEAD_ALL | dg | 19 | LIT | ns_close v0
NC28 | ns_close rows with no LIT AMBER or DEAD stamp (must be 0) | ../ns_close/status4.out | CHECK_ROWS | dg | 0 | LIT | ns_close v0
NC29 | ns_close ledger total of spent fields over 5 threads | ../ns_close/status4.out | SPEND_ALL | dg | 38259530 | LIT | ns_close v0
NC30 | ns_close replayed charges over 5 threads | ../ns_close/status4.out | REPLAY_ALL | dg | 1051905 | LIT | ns_close v0
NC31 | ns_close charged steps (ledger total less replays) | ../ns_close/status4.out | REAL_ALL | dg | 37207625 | LIT | ns_close v0
NC32 | ns_close estimated charges over 5 threads | ../ns_close/status4.out | EST_ALL | dg | 353000 | LIT | ns_close v0
NC33 | ns_close measured I-13 steps over 5 threads | ../ns_close/status4.out | MEAS_ALL | dg | 36854625 | LIT | ns_close v0
NC34 | ns_close C2 total spend as pre-registered (called 37029619 from the name-only glob) | ../ns_close/status4.out | SPEND_ALL | dg | 38259530 | DEAD | ns_close v0
NC35 | ns_close C2 miss: ledger total less the called 37029619 | ../ns_close/status4.out | C2_MISS | dg | 1229911 | LIT | ns_close v0
NC36 | ns_close earlier NS threads (9) bound rows | ../ns_close/status4.out | ROWS_PRE | dg | 94 | LIT | ns_close v0
NC37 | ns_close earlier NS threads LIT rows | ../ns_close/status4.out | LIT_PRE | dg | 93 | LIT | ns_close v0
NC38 | ns_close earlier NS threads AMBER rows | ../ns_close/status4.out | AMBER_PRE | dg | 1 | LIT | ns_close v0
NC39 | ns_close C1 thread names listed in the table (of 5) | ../ns_close/status_check.out | THREADS_LISTED | dg | 5 | LIT | ns_close v0
NC40 | ns_close C3 DEAD rows listed with a reason (of 19) | ../ns_close/status_check.out | DEAD_LISTED | dg | 19 | LIT | ns_close v0
NC41 | ns_close C5 cited numbers that mismatch their row (must be 0) | ../ns_close/status_check.out | MISMATCHES | dg | 0 | LIT | ns_close v0
NC42 | ns_close cited numbers checked | ../ns_close/status_check.out | NUMBERS_CHECKED | dg | 38 | LIT | ns_close v0
NC43 | ns_close C4 known-bad: planted upwind_order spend 16723006 mismatches (must be 1) | ../ns_close/kb_check.out | MISMATCHES | dg | 1 | LIT | ns_close v0
NC44 | ns_close known-bad 2: UO16 reason stripped leaves DEAD listed at (must be 18) | ../ns_close/kb2_check.out | DEAD_LISTED | dg | 18 | LIT | ns_close v0
NC45 | ns_close v0+1 F1 Ledger(test=True) writes the test flag | ../ns_close/f1.out | F1_TEST_FLAG | dg | 1 | LIT | ns_close v0+1
NC46 | ns_close v0+1 F1 default Ledger writes no test key (must be 0) | ../ns_close/f1.out | F1_PLAIN_HAS_KEY | dg | 0 | LIT | ns_close v0+1
NC47 | ns_close v0+1 F2 non-test ledgers byte-identical (called 25 of 25) | ../ns_close/f2.out | F2_SAME | dg | 24 | DEAD | ns_close v0+1
NC48 | ns_close v0+1 F2 the one changed ledger is ns_close close_ledger.json (this turn appends to it) | ../ns_close/f2.out | F2_CHANGED_IS_CLOSE | dg | 1 | LIT | ns_close v0+1
NC49 | ns_close v0+1 F2 close_ledger.json old runs kept as a prefix (append-only) | ../ns_close/f2.out | F2_PREFIX_KEPT | dg | 1 | LIT | ns_close v0+1
NC50 | ns_close v0+1 F3 real charged spend from the flag alone (called 37028596) | ../ns_close/flag_a.out | REALCH | dg | 37028596 | LIT | ns_close v0+1
NC51 | ns_close v0+1 real-side estimate still read from a note (uo2 crash before PR 67) | ../ns_close/flag_a.out | EST_REAL | dg | 175000 | LIT | ns_close v0+1
NC52 | ns_close v0+1 real measured spend (called 36853596) | ../ns_close/flag_a.out | MEAS_REAL | dg | 36853596 | LIT | ns_close v0+1
NC53 | ns_close v0+1 F4 test ledgers charged (called 1230934) | ../ns_close/flag_a.out | TESTCH | dg | 1230934 | LIT | ns_close v0+1
NC54 | ns_close v0+1 F4 test ledgers measured steps (called 1029) | ../ns_close/flag_a.out | TESTMEAS | dg | 1029 | LIT | ns_close v0+1
NC55 | ns_close v0+1 F4 grand measured (called 36854625 as v0) | ../ns_close/flag_a.out | MEAS_GRAND | dg | 36854625 | LIT | ns_close v0+1
NC56 | ns_close v0+1 F4 grand measured less v0 measured (must be 0) | ../ns_close/flag_a.out | DIFF_V0 | dg | 0 | LIT | ns_close v0+1
NC57 | ns_close v0+1 F5 known-bad real charged with kb.json unflagged | ../ns_close/flag_kb.out | REALCH | dg | 37790503 | LIT | ns_close v0+1
NC58 | ns_close v0+1 F5 known-bad grand measured drift from v0 (must be nonzero) | ../ns_close/flag_kb.out | DIFF_V0 | dg | 761905 | LIT | ns_close v0+1
NC59 | ns_close v0+2 G1 ledgers scanned in the repo | ../ns_close/g1.out | LEDGERS | dg | 29 | LIT | ns_close v0+2
NC60 | ns_close v0+2 G1 ledgers refused in the repo (must be 0) | ../ns_close/g1.out | REFUSED | dg | 0 | LIT | ns_close v0+2
NC61 | ns_close v0+2 G2 known-bad good.json copy without its flag refused | ../ns_close/g2.out | REFUSED | dg | 1 | LIT | ns_close v0+2
NC62 | ns_close v0+2 G3 known-bad new ledger with a replayed entry and no flag refused | ../ns_close/g3.out | REFUSED | dg | 1 | LIT | ns_close v0+2
NC63 | ns_close v0+2 G4 known-good real ledger with an unmeasured entry refused (must be 0) | ../ns_close/g4.out | REFUSED | dg | 0 | LIT | ns_close v0+2
NC64 | ns_close v0+2 G4 estimates reported in real ledgers | ../ns_close/g4.out | ESTIMATES_REAL | dg | 1 | LIT | ns_close v0+2
NC65 | ns_close v0+2 G5 git commit exit with the bad ledger staged (must be 1) | ../ns_close/g5.out | COMMIT_EXIT | dg | 1 | LIT | ns_close v0+2
NC66 | ns_close v0+2 G5 HEAD unchanged after the refused commit | ../ns_close/g5.out | HEAD_UNCHANGED | dg | 1 | LIT | ns_close v0+2
NC67 | ns_close v0+2 G5 hook exit with a good ledger staged (must be 0) | ../ns_close/g5.out | HOOK_GOOD_EXIT | dg | 0 | LIT | ns_close v0+2
NC68 | ns_close v0+2 G5 full guard runs on a ledger-only commit (must be 0) | ../ns_close/g5.out | FULL_GUARD_RAN | dg | 0 | LIT | ns_close v0+2
NC69 | ns_close v0+2 bound_guard4 step 8 refuse path exercised (not yet; the hook path is) | ../ns_close/g5.out | GUARD4_REFUSE_TESTED | dg | 0 | AMBER | ns_close v0+2
NC70 | ns_close v0+3 H1 known-bad guard4 run with an unflagged replay ledger planted: exit (must be 1) | ../ns_close/h.out | H1_EXIT | dg | 1 | LIT | ns_close v0+3
NC71 | ns_close v0+3 H1 guard4 LEDGER REFUSE lines naming the planted file (resolves NC69 AMBER) | ../ns_close/h.out | H1_LEDGER_REFUSE_LINES | dg | 1 | LIT | ns_close v0+3
NC72 | ns_close v0+3 H2 guard4 run after removing the plant: exit (must be 0) | ../ns_close/h.out | H2_EXIT | dg | 0 | LIT | ns_close v0+3
NC73 | ns_close v0+3 H1 guard4 steps with no new rows (called at most 1.8M) | ../ns_close/h.out | H1_STEPS | dg | 51146 | LIT | ns_close v0+3
NC74 | ns_close v0+3 H2 guard4 steps with no new rows | ../ns_close/h.out | H2_STEPS | dg | 51146 | LIT | ns_close v0+3
<!-- /ROWS -->

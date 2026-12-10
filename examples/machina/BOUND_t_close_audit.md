# BOUND_t_close_audit: the close_audit thread's bound rows (2026-12-10). Evidence: closing_check and scan outputs under ../close_audit/.
<!-- ROWS -->
CA1 | close_audit A1 wide_limiter closing section found (called 0) | ../close_audit/cc_wide_limiter.out | SECTION_FOUND | dg | 0 | LIT | close_audit v0
CA2 | close_audit A1 runner_steps closing section found (called 0) | ../close_audit/cc_runner_steps.out | SECTION_FOUND | dg | 0 | LIT | close_audit v0
CA3 | close_audit A2 ns_review closing section found (called 1 failing on counts; its table is under a ### heading) | ../close_audit/cc_ns_review.out | SECTION_FOUND | dg | 0 | DEAD | close_audit v0
CA4 | close_audit A2 leak_scale closing section found (called 1 failing on counts; ### heading) | ../close_audit/cc_leak_scale.out | SECTION_FOUND | dg | 0 | DEAD | close_audit v0
CA5 | close_audit A2 upwind_order counts line matches (called 0: no Stamps line) | ../close_audit/cc_upwind_order.out | COUNTS_MATCH | dg | 0 | LIT | close_audit v0
CA6 | close_audit A2 ns_close counts line matches (called 0: no Stamps line) | ../close_audit/cc_ns_close.out | COUNTS_MATCH | dg | 0 | LIT | close_audit v0
CA7 | close_audit A3 DEAD ids mentioned by id outside bound rows (called 21 of 21) | ../close_audit/union.out | ID_SCAN_MENTIONED | dg | 9 | DEAD | close_audit v0
CA8 | close_audit call-label scan: DEAD rows with a DEAD line in their version block | ../close_audit/union.out | LABEL_SCAN_FOUND | dg | 19 | LIT | close_audit v0
CA9 | close_audit DEAD rows with a written reason by either scan (of 21) | ../close_audit/union.out | UNION_FOUND | dg | 21 | LIT | close_audit v0
CA10 | close_audit A4 known-good fine_step closing_check exit (must be 0) | ../close_audit/cc_fine_step.out | EXIT | dg | 0 | LIT | close_audit v0
CA11 | close_audit v0+1 B1 fine_step passes after the checker reads the last section | ../close_audit/b1_after.out | EXIT | dg | 0 | LIT | close_audit v0+1
CA12 | close_audit v0+1 B2 threads passing closing_check after the standard blocks (of 7) | ../close_audit/b2.out | B2_PASS | dg | 7 | LIT | close_audit v0+1
CA13 | close_audit v0+1 B3 lines deleted from the six READMEs (must be 0) | ../close_audit/b3.out | B3_DELETED | dg | 0 | LIT | close_audit v0+1
CA14 | close_audit v0+1 B3 lines added to the six READMEs | ../close_audit/b3.out | B3_ADDED | dg | 63 | LIT | close_audit v0+1
CA15 | close_audit v0+1 B4 known-bad NR44 reason removed: DEAD rows still listed (of 10) | ../close_audit/b4_kb.out | DEAD_LISTED | dg | 9 | LIT | close_audit v0+1
CA16 | close_audit v0+1 B4 known-bad checker exit (must be 1) | ../close_audit/b4_kb.out | EXIT | dg | 1 | LIT | close_audit v0+1
CA17 | close_audit v0+1 B5 appended reason lines equal to the extracted scan lines (of 21) | ../close_audit/b5.out | B5_VERBATIM | dg | 21 | LIT | close_audit v0+1
CA18 | close_audit v0+1 B5 source lines present whole in the README before this turn (of 21) | ../close_audit/b5.out | B5_SOURCE_IN_HEAD | dg | 21 | LIT | close_audit v0+1
CA19 | close_audit v0+2 D1 closed threads triggered by the line-start heading | ../close_audit/d1.out | TRIGGERED | dg | 7 | LIT | close_audit v0+2
CA20 | close_audit v0+2 D1 closed threads passing at the gate | ../close_audit/d1.out | PASSED | dg | 7 | LIT | close_audit v0+2
CA21 | close_audit v0+2 D2 real git commit exit with NR44 reason removed (must be 1) | ../close_audit/d2.out | COMMIT_EXIT | dg | 1 | LIT | close_audit v0+2
CA22 | close_audit v0+2 D2 HEAD unchanged after the refused commit | ../close_audit/d2.out | HEAD_UNCHANGED | dg | 1 | LIT | close_audit v0+2
CA23 | close_audit v0+2 D2 refusal names ns_review | ../close_audit/d2.out | NAMES_NS_REVIEW | dg | 1 | LIT | close_audit v0+2
CA24 | close_audit v0+2 D3 open close_audit README staged: threads triggered (must be 0) | ../close_audit/d3.out | TRIGGERED | dg | 0 | LIT | close_audit v0+2
CA25 | close_audit v0+2 D3 hook exit with an open thread staged (must be 0) | ../close_audit/d3.out | HOOK_EXIT | dg | 0 | LIT | close_audit v0+2
CA26 | close_audit v0+2 D4 inspection CLOSING refusal lines for ns_review | ../close_audit/d4.out | CLOSING_LINES | dg | 1 | LIT | close_audit v0+2
CA27 | close_audit v0+2 D4 inspection failures other than the closing one (must be 0) | ../close_audit/d4.out | OTHER_FAIL_LINES | dg | 0 | LIT | close_audit v0+2
CA28 | close_audit v0+2 D5 clean inspection exit (must be 0) | ../close_audit/d5.out | GUARD4_EXIT | dg | 0 | LIT | close_audit v0+2
CA29 | close_audit v0+2 direct inspection steps (called about 51k from ns_close v0+3) | ../close_audit/d4.out | STEPS | dg | 237273 | LIT | close_audit v0+2
CA30 | close_audit v0+3 E1 staged-mode gate: closed threads triggered from the index | ../close_audit/e1.out | TRIGGERED | dg | 7 | LIT | close_audit v0+3
CA31 | close_audit v0+3 E1 staged-mode gate: closed threads passing from the index | ../close_audit/e1.out | PASSED | dg | 7 | LIT | close_audit v0+3
CA32 | close_audit v0+3 E2 the gap: old working-tree mode exit with a bad copy staged and a good working tree (called 0) | ../close_audit/e2.out | OLD_MODE_EXIT | dg | 0 | LIT | close_audit v0+3
CA33 | close_audit v0+3 E3 real git commit exit in the same state with the staged-mode hook (must be 1) | ../close_audit/e3.out | COMMIT_EXIT | dg | 1 | LIT | close_audit v0+3
CA34 | close_audit v0+3 E3 HEAD unchanged after the refused commit | ../close_audit/e3.out | HEAD_UNCHANGED | dg | 1 | LIT | close_audit v0+3
CA35 | close_audit v0+3 E3 refusal names ns_review | ../close_audit/e3.out | NAMES_NS_REVIEW | dg | 1 | LIT | close_audit v0+3
CA36 | close_audit v0+3 E4 ns_review README changes left after the test (must be 0) | ../close_audit/e3.out | NS_REVIEW_CHANGES_AFTER | dg | 0 | LIT | close_audit v0+3
CA37 | close_audit v0+3 E5 closed threads passing at the gate after close_audit closes (called 8) | ../close_audit/e5.out | PASSED | dg | 8 | LIT | close_audit v0+3
<!-- /ROWS -->

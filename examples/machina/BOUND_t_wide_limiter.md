# BOUND_t_wide_limiter: the wide_limiter thread's bound rows (2026-12-10). Evidence: Python text checks and I-13 comparisons under ../wide_limiter/.
<!-- ROWS -->
WL1 | wide_limiter W1 default lib() text identical to pre-change (of 4 argument sets) | ../wide_limiter/w14.out | W1_IDENTICAL | dg | 4 | LIT | wide_limiter v0
WL2 | wide_limiter W4 known-bad bad arguments that raised ValueError (of 2) | ../wide_limiter/w14.out | W4_RAISED | dg | 2 | LIT | wide_limiter v0
WL3 | wide_limiter W2 flag off: max abs R difference from swC_stA | ../wide_limiter/wl_off_cmp.out | DR | dg | 0 | LIT | wide_limiter v0
WL4 | wide_limiter W2 flag off: max abs N difference from swC_stA | ../wide_limiter/wl_off_cmp.out | DN | dg | 0 | LIT | wide_limiter v0
WL5 | wide_limiter W3 flag on: max abs R difference from swM_stA | ../wide_limiter/wl_on_cmp.out | DR | dg | 0 | LIT | wide_limiter v0
WL6 | wide_limiter W3 flag on: max abs N difference from swM_stA | ../wide_limiter/wl_on_cmp.out | DN | dg | 0 | LIT | wide_limiter v0
<!-- /ROWS -->

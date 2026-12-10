# BOUND_t_wide_limiter: the wide_limiter thread's bound rows (2026-12-10). Evidence: Python text checks and I-13 comparisons under ../wide_limiter/.
<!-- ROWS -->
WL1 | wide_limiter W1 default lib() text identical to pre-change (of 4 argument sets) | ../wide_limiter/w14.out | W1_IDENTICAL | dg | 4 | LIT | wide_limiter v0
WL2 | wide_limiter W4 known-bad bad arguments that raised ValueError (of 2) | ../wide_limiter/w14.out | W4_RAISED | dg | 2 | LIT | wide_limiter v0
WL3 | wide_limiter W2 flag off: max abs R difference from swC_stA | ../wide_limiter/wl_off_cmp.out | DR | dg | 0 | LIT | wide_limiter v0
WL4 | wide_limiter W2 flag off: max abs N difference from swC_stA | ../wide_limiter/wl_off_cmp.out | DN | dg | 0 | LIT | wide_limiter v0
WL5 | wide_limiter W3 flag on: max abs R difference from swM_stA | ../wide_limiter/wl_on_cmp.out | DR | dg | 0 | LIT | wide_limiter v0
WL6 | wide_limiter W3 flag on: max abs N difference from swM_stA | ../wide_limiter/wl_on_cmp.out | DN | dg | 0 | LIT | wide_limiter v0
WL7 | wide_limiter F1 control fine central negatives | ../wide_limiter/fine_lim.out | NC | dg | 12 | LIT | wide_limiter v0+1
WL8 | wide_limiter F1 control fine central min G | ../wide_limiter/fine_lim.out | MINC | dg | -0.000429848 | LIT | wide_limiter v0+1
WL9 | wide_limiter F2 fine minmod negatives | ../wide_limiter/fine_lim.out | NM | dg | 0 | LIT | wide_limiter v0+1
WL10 | wide_limiter F2 fine minmod min G | ../wide_limiter/fine_lim.out | MINM | dg | 0 | LIT | wide_limiter v0+1
WL11 | wide_limiter F3 fine minmod sufficient margin (called above 0, about 0.05) | ../wide_limiter/fine_lim.out | MARGM | dg | -0.201299 | DEAD | wide_limiter v0+1
WL12 | wide_limiter F4 known-bad fine Fromm negatives | ../wide_limiter/fine_lim.out | NF | dg | 16 | LIT | wide_limiter v0+1
WL13 | wide_limiter F5 minmod value at central's deepest node | ../wide_limiter/fine_lim.out | GM_AT_KMIN | dg | 0 | LIT | wide_limiter v0+1
WL14 | wide_limiter fine largest Courant sum | ../wide_limiter/fine_lim.out | CMAX | dg | 0.641577 | LIT | wide_limiter v0+1
WL15 | wide_limiter fine largest viscous coefficient (double the coarse grid's) | ../wide_limiter/fine_lim.out | VMAX | dg | 0.238933 | LIT | wide_limiter v0+1
WL16 | wide_limiter fine time step restoring the sufficient margin (bound from the worst values) | ../wide_limiter/fine_dt.out | DTSAFE | dg | 0.0166486 | LIT | wide_limiter v0+1
WL17 | wide_limiter M1 central lib text identical after the margin change (of 4) | ../wide_limiter/m15.out | M1_IDENTICAL | dg | 4 | LIT | wide_limiter v0+2
WL18 | wide_limiter M2 fine minmod margin at DT 0.0166 (called 0.0028 to 0.0030) | ../wide_limiter/marg2_a.out | MARG | dg | 0.00292159 | LIT | wide_limiter v0+2
WL19 | wide_limiter M3 fine minmod negatives at DT 0.0166 | ../wide_limiter/marg2_a.out | NNEG | dg | 0 | LIT | wide_limiter v0+2
WL20 | wide_limiter M4 known-bad fine minmod margin at DT 0.02 (must equal v0+1) | ../wide_limiter/marg2_b.out | MARG | dg | -0.201299 | LIT | wide_limiter v0+2
WL21 | wide_limiter M4 fine minmod negatives at DT 0.02 | ../wide_limiter/marg2_b.out | NNEG | dg | 0 | LIT | wide_limiter v0+2
WL22 | wide_limiter M5 tiny-grid Sim minmod stage reports a margin | ../wide_limiter/marg2_smokeB_2.out | MARG | dg | 0.759158 | LIT | wide_limiter v0+2
WL23 | wide_limiter M5 central Sim program text contains marg (must be 0) | ../wide_limiter/m15.out | M5_CENTRAL_HAS_MARG | dg | 0 | LIT | wide_limiter v0+2
<!-- /ROWS -->

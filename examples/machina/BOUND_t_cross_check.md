# BOUND_t_cross_check: the cross_check thread's bound rows (2026-12-11). Evidence: I-13 runner outputs under ../cross_check/.
<!-- ROWS -->
CX1 | cross_check 2D solver N 8: Taylor-Green one-step amplitude ratio | ../cross_check/cx_ns8.out | RAT | dg | 0.990549 | LIT | cross_check v0
CX2 | cross_check 2D solver N 8: Heun factor F from the 5-point eigenvalue | ../cross_check/cx_ns8.out | F | dg | 0.990549 | LIT | cross_check v0
CX3 | cross_check Q1 2D N 8: abs(ratio - F) x 1e18 | ../cross_check/cx_scaled.out | M8_E18 | dg | 111.022 | LIT | cross_check v0
CX4 | cross_check 2D solver N 16: one-step amplitude ratio | ../cross_check/cx_ns16.out | RAT | dg | 0.990177 | LIT | cross_check v0
CX5 | cross_check 2D solver N 16: Heun factor F | ../cross_check/cx_ns16.out | F | dg | 0.990177 | LIT | cross_check v0
CX6 | cross_check Q2 2D N 16: abs(ratio - F) x 1e18 | ../cross_check/cx_scaled.out | M16_E18 | dg | 1110.22 | LIT | cross_check v0
CX7 | cross_check Q6 known-bad 2D N 8, nu x 1.01 in the program: abs(ratio - F) (must be > 1e-6) | ../cross_check/cx_ns8kb.out | MABS | dg | 9.40578e-05 | LIT | cross_check v0
CX8 | cross_check swirl solver: lowest radial eigenvalue of the swirl diffusion operator (inverse iteration) | ../cross_check/cx_swB.out | LS | dg | -14.6119 | LIT | cross_check v0
CX9 | cross_check Q3 swirl eigen-residual x 1e18 | ../cross_check/cx_scaled.out | RS_E18 | dg | 65725.2 | LIT | cross_check v0
CX10 | cross_check swirl: axial eigenvalue of the lowest sin mode | ../cross_check/cx_swA.out | LZ | dg | -2.46542 | LIT | cross_check v0
CX11 | cross_check swirl: Heun factor F | ../cross_check/cx_swB.out | F | dg | 0.997169 | LIT | cross_check v0
CX12 | cross_check Q4 swirl worst miss x 1e18 | ../cross_check/cx_scaled.out | MS_E18 | dg | 165.436 | LIT | cross_check v0
CX13 | cross_check Q5 known-bad swirl, nu x 1.01 in the program: worst miss (must be > 1e-6) | ../cross_check/cx_swkbB.out | MISS | dg | 2.82676e-05 | LIT | cross_check v0
CX14 | cross_check swirl: eigenvector component at i = 7 (max-normalized) | ../cross_check/cx_swB.out | V7 | dg | 0.891209 | LIT | cross_check v0
CX15 | cross_check Q1 2D N 8: abs(ratio - F) under 1e-12 (1 = yes) | ../cross_check/cx_scaled.out | OK_M8 | dg | 1 | LIT | cross_check v0
CX16 | cross_check Q2 2D N 16: under 1e-12 (1 = yes) | ../cross_check/cx_scaled.out | OK_M16 | dg | 1 | LIT | cross_check v0
CX17 | cross_check Q3 swirl eigen-residual under 1e-10 (1 = yes) | ../cross_check/cx_scaled.out | OK_RS | dg | 1 | LIT | cross_check v0
CX18 | cross_check Q4 swirl worst miss under 1e-12 (1 = yes) | ../cross_check/cx_scaled.out | OK_MS | dg | 1 | LIT | cross_check v0
<!-- /ROWS -->

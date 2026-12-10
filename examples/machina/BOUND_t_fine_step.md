# BOUND_t_fine_step: the fine_step thread's bound rows (2026-12-10). Evidence: I-13 runner outputs under ../fine_step/.
<!-- ROWS -->
FS1 | fine_step S1 stage-1 margin at DT 0.0166 (called equal to wide_limiter M2) | ../fine_step/stA.out | MARG | dg | 0.00292159 | LIT | fine_step v0
FS2 | fine_step S3 negatives after stage 1 | ../fine_step/stA.out | NNEG | dg | 0 | LIT | fine_step v0
FS3 | fine_step S3 min G after stage 1 | ../fine_step/stA.out | NMIN | dg | 0 | LIT | fine_step v0
FS4 | fine_step S2 stage-2 margin with the fresh psi at X1 (called 0 to 0.01) | ../fine_step/stB.out | MARG | dg | 0.00528624 | LIT | fine_step v0
FS5 | fine_step S3 negatives after the full step | ../fine_step/stB.out | NNEG | dg | 0 | LIT | fine_step v0
FS6 | fine_step S3 min G after the full step | ../fine_step/stB.out | NMIN | dg | 0 | LIT | fine_step v0
FS7 | fine_step energy at the start (stored psi) | ../fine_step/stA.out | E | dg | 0.558354 | LIT | fine_step v0
FS8 | fine_step energy after the step (fresh psi at X2) | ../fine_step/efin.out | E2 | dg | 0.551915 | LIT | fine_step v0
FS9 | fine_step S4 energy change in percent (called within 0.5 either way) | ../fine_step/diag.out | DE_PCT | dg | -1.15327 | DEAD | fine_step v0
FS10 | fine_step viscous energy loss in percent from the solver's own DIS (trapezoid over the step) | ../fine_step/diag2.out | VISC_PCT | dg | 1.09564 | LIT | fine_step v0
FS11 | fine_step non-viscous (scheme) energy change in percent | ../fine_step/diag3.out | NUM_PCT | dg | -0.0576295 | LIT | fine_step v0
FS12 | fine_step share of the loss that is viscous | ../fine_step/diag3.out | VISC_SHARE_POS | dg | 0.95003 | LIT | fine_step v0
FS13 | fine_step swirl-part (G squared over s) energy change in percent | ../fine_step/diag.out | DG_PCT | dg | -0.315657 | LIT | fine_step v0
FS14 | fine_step meridional-part energy change in percent | ../fine_step/diag.out | DM_PCT | dg | -0.837613 | LIT | fine_step v0
FS15 | fine_step S5 known-bad margin at DT 0.02 from the stored psi (must equal WL20) | ../fine_step/kb_dt02.out | MARG | dg | -0.201299 | LIT | fine_step v0
FS16 | fine_step v0+1 C1 stored lib texts still identical (of 4) | ../fine_step/c1.out | C1A_IDENTICAL | dg | 4 | LIT | fine_step v0+1
FS17 | fine_step v0+1 C1 fine lib default equals lim central | ../fine_step/c1.out | C1B_SAME | dg | 1 | LIT | fine_step v0+1
FS18 | fine_step v0+1 C1 madv calls in the central fine text (must be 0) | ../fine_step/c1.out | C1C_MADV | dg | 0 | LIT | fine_step v0+1
FS19 | fine_step v0+1 C1 marg calls in the central fine text (must be 0) | ../fine_step/c1.out | C1C_MARG | dg | 0 | LIT | fine_step v0+1
FS20 | fine_step v0+1 C2 central negatives after stage 1 at DT 0.0166 (called 1 to 12) | ../fine_step/c_stA.out | NNEG | dg | 12 | LIT | fine_step v0+1
FS21 | fine_step v0+1 central min G after stage 1 | ../fine_step/c_stA.out | NMIN | dg | -0.000356774 | LIT | fine_step v0+1
FS22 | fine_step v0+1 C2 central negatives after the full step (called more than stage 1) | ../fine_step/c_stB.out | NNEG | dg | 20 | LIT | fine_step v0+1
FS23 | fine_step v0+1 central min G after the full step | ../fine_step/c_stB.out | NMIN | dg | -0.000291078 | LIT | fine_step v0+1
FS24 | fine_step v0+1 C3 central energy at the start (must equal the minmod run) | ../fine_step/c_stA.out | E | dg | 0.558354 | LIT | fine_step v0+1
FS25 | fine_step v0+1 central energy after the step | ../fine_step/c_efin.out | E2 | dg | 0.552231 | LIT | fine_step v0+1
FS26 | fine_step v0+1 central energy change in percent | ../fine_step/c_diag.out | DE_PCT | dg | -1.09675 | LIT | fine_step v0+1
FS27 | fine_step v0+1 central viscous loss in percent from dsm | ../fine_step/c_diag.out | VISC_PCT | dg | 1.09698 | LIT | fine_step v0+1
FS28 | fine_step v0+1 C4 central non-viscous change in percent (called 0 to 0.01) | ../fine_step/c_diag.out | NUM_PCT | dg | 0.000234409 | LIT | fine_step v0+1
FS29 | fine_step v0+1 C5 central viscous share (called 0.90 to 1.00) | ../fine_step/c_diag.out | VISC_SHARE | dg | 1.00021 | DEAD | fine_step v0+1
FS30 | fine_step v0+1 the limiter own energy cost per step in percent (minmod residual less central) | ../fine_step/c_diag.out | LIMITER_PCT | dg | -0.0578639 | LIT | fine_step v0+1
FS31 | fine_step v0+1 stage-1 central negatives on G0 = 0 nodes (negative at any DT) | ../fine_step/c_zero.out | NEG_G0_ZERO | dg | 12 | LIT | fine_step v0+1
FS32 | fine_step v0+1 stage-1 central negatives on G0 > 0 nodes (must be 0 for the claim) | ../fine_step/c_zero.out | NEG_G0_POS | dg | 0 | LIT | fine_step v0+1
FS33 | fine_step v0+2 K2 DEAD rows listed with a reason in the closing table (of 2) | ../fine_step/fs_close.out | DEAD_LISTED | dg | 2 | LIT | fine_step v0+2
FS34 | fine_step v0+2 K1 closing table stamp counts match the page | ../fine_step/fs_close.out | COUNTS_MATCH | dg | 1 | LIT | fine_step v0+2
FS35 | fine_step v0+2 K4 known-bad FS29 reason removed: DEAD rows still listed (must be 1) | ../fine_step/fs_close_kb.out | DEAD_LISTED | dg | 1 | LIT | fine_step v0+2
FS36 | fine_step v0+2 K4 known-bad checker exit (must be 1) | ../fine_step/fs_close_kb.out | EXIT | dg | 1 | LIT | fine_step v0+2
FS37 | fine_step v0+2 K3 thread spend summed in I-13 before the sum ran (called 32963191) | ../fine_step/spend_sum.out | SPEND | dg | 32963191 | LIT | fine_step v0+2
<!-- /ROWS -->

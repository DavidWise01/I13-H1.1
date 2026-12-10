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
<!-- /ROWS -->

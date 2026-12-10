# BOUND_t_fine_run: the fine_run thread's bound rows (2026-12-10). Evidence: I-13 runner outputs under ../fine_run/.
<!-- ROWS -->
FR1 | fine_run R1 step 2 stage A margin (called 0.002 to 0.02) | ../fine_run/st2A.out | MARG | dg | 0.00547035 | LIT | fine_run v0
FR2 | fine_run R1 step 2 stage B margin (called 0.002 to 0.02) | ../fine_run/st2B.out | MARG | dg | 0.00822709 | LIT | fine_run v0
FR3 | fine_run R1 step 3 stage A margin (called 0.002 to 0.02) | ../fine_run/st3A.out | MARG | dg | 0.00843056 | LIT | fine_run v0
FR4 | fine_run R1 step 3 stage B margin (called 0.002 to 0.02) | ../fine_run/st3B.out | MARG | dg | 0.0116051 | LIT | fine_run v0
FR5 | fine_run R1 step 4 stage A margin (called 0.002 to 0.02) | ../fine_run/st4A.out | MARG | dg | 0.0118142 | LIT | fine_run v0
FR6 | fine_run R1 step 4 stage B margin (called 0.002 to 0.02) | ../fine_run/st4B.out | MARG | dg | 0.015407 | LIT | fine_run v0
FR7 | fine_run R1 step 5 stage A margin (called 0.002 to 0.02) | ../fine_run/st5A.out | MARG | dg | 0.0156118 | LIT | fine_run v0
FR8 | fine_run R1 step 5 stage B margin (called 0.002 to 0.02) | ../fine_run/st5B.out | MARG | dg | 0.019607 | LIT | fine_run v0
FR9 | fine_run R2 step 2 stage A negatives (must be 0) | ../fine_run/st2A.out | NNEG | dg | 0 | LIT | fine_run v0
FR10 | fine_run R2 step 2 stage B negatives (must be 0) | ../fine_run/st2B.out | NNEG | dg | 0 | LIT | fine_run v0
FR11 | fine_run R2 step 3 stage A negatives (must be 0) | ../fine_run/st3A.out | NNEG | dg | 0 | LIT | fine_run v0
FR12 | fine_run R2 step 3 stage B negatives (must be 0) | ../fine_run/st3B.out | NNEG | dg | 0 | LIT | fine_run v0
FR13 | fine_run R2 step 4 stage A negatives (must be 0) | ../fine_run/st4A.out | NNEG | dg | 0 | LIT | fine_run v0
FR14 | fine_run R2 step 4 stage B negatives (must be 0) | ../fine_run/st4B.out | NNEG | dg | 0 | LIT | fine_run v0
FR15 | fine_run R2 step 5 stage A negatives (must be 0) | ../fine_run/st5A.out | NNEG | dg | 0 | LIT | fine_run v0
FR16 | fine_run R2 step 5 stage B negatives (must be 0) | ../fine_run/st5B.out | NNEG | dg | 0 | LIT | fine_run v0
FR17 | fine_run R3 step 2 non-viscous energy residual in percent (called within 0.1 either way) | ../fine_run/diag.out | NUM_PCT_2 | dg | -0.052509 | LIT | fine_run v0
FR18 | fine_run R3 step 3 non-viscous energy residual in percent (called within 0.1 either way) | ../fine_run/diag.out | NUM_PCT_3 | dg | -0.049006 | LIT | fine_run v0
FR19 | fine_run R3 step 4 non-viscous energy residual in percent (called within 0.1 either way) | ../fine_run/diag.out | NUM_PCT_4 | dg | -0.0461099 | LIT | fine_run v0
FR20 | fine_run R3 step 5 non-viscous energy residual in percent (called within 0.1 either way) | ../fine_run/diag.out | NUM_PCT_5 | dg | -0.0437034 | LIT | fine_run v0
FR21 | fine_run largest residual magnitude over steps 2 to 5 | ../fine_run/diag.out | NUM_MAX_ABS | dg | 0.052509 | LIT | fine_run v0
FR22 | fine_run R4 known-bad margin at DT 0.02 from the step-5 psi (must be negative) | ../fine_run/kb_dt02.out | MARG | dg | -0.180962 | LIT | fine_run v0
FR23 | fine_run energy at the start of step 2 recomputed in diag | ../fine_run/diag.out | E0 | dg | 0.551915 | LIT | fine_run v0
FR24 | fine_run energy at the end of step 2 recomputed in diag | ../fine_run/diag.out | E1 | dg | 0.545698 | LIT | fine_run v0
FR25 | fine_run energy at the start of step 3 from stage 3A | ../fine_run/st3A.out | E | dg | 0.545698 | LIT | fine_run v0
FR26 | fine_run v0+1 G1 sealed evidence files re-checksummed from copies | ../fine_run/g12.out | G1_FILES | dg | 18 | LIT | fine_run v0+1
FR27 | fine_run v0+1 G1 I-13 programs seal_batch used for them | ../fine_run/g12.out | G1_PROGRAMS | dg | 4 | LIT | fine_run v0+1
FR28 | fine_run v0+1 G1 batched checksums equal to the recorded seals S337-S354 (of 18) | ../fine_run/g12.out | G1_MATCH | dg | 18 | LIT | fine_run v0+1
FR29 | fine_run v0+1 G1 total bytes checksummed | ../fine_run/g12.out | G1_BYTES | dg | 563959 | LIT | fine_run v0+1
FR30 | fine_run v0+1 G2 known-bad the same files in one program fail (must be 1) | ../fine_run/g12.out | G2_FAILED | dg | 1 | LIT | fine_run v0+1
FR31 | fine_run v0+1 G2 the failure is the 8M-step cap | ../fine_run/g12.out | G2_CAP_ERROR | dg | 1 | LIT | fine_run v0+1
<!-- /ROWS -->

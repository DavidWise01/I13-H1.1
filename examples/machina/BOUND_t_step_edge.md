# BOUND_t_step_edge: the step_edge thread's bound rows (2026-12-10). Evidence: I-13 runner outputs under ../step_edge/.
<!-- ROWS -->
SE1 | step_edge speed multiple at c = 1.25 | ../step_edge/fsA_c125.out | LAM | dg | 9.47333 | LIT | step_edge v0
SE2 | step_edge stage A at c = 1.25: negatives in X1 | ../step_edge/fsA_c125.out | NNEG | dg | 18 | LIT | step_edge v0
SE3 | step_edge E1 final X_next at c = 1.25: negatives (called 0) | ../step_edge/feB_c125.out | NNEG | dg | 0 | LIT | step_edge v0
SE4 | step_edge speed multiple at c = 1.5 | ../step_edge/fsA_c150.out | LAM | dg | 11.368 | LIT | step_edge v0
SE5 | step_edge stage A at c = 1.5: negatives in X1 | ../step_edge/fsA_c150.out | NNEG | dg | 30 | LIT | step_edge v0
SE6 | step_edge stage A at c = 1.5: most negative G in X1 | ../step_edge/fsA_c150.out | NMIN | dg | -0.0115001 | LIT | step_edge v0
SE7 | step_edge E2 final X_next at c = 1.5: negatives (called >= 1; also E3, no bracket) | ../step_edge/feB_c150.out | NNEG | dg | 0 | DEAD | step_edge v0
SE8 | step_edge E4 known-bad: scan-free stage B on faster_step c = 1.05 inputs, final negatives (must be 0) | ../step_edge/feB_kb.out | NNEG | dg | 0 | LIT | step_edge v0
SE9 | step_edge E4 known-bad: final most negative (must be 0) | ../step_edge/feB_kb.out | NMIN | dg | 0 | LIT | step_edge v0
SE10 | step_edge E4 known-bad: stage-B coefficient margin (must equal faster_step fsB_hi) | ../step_edge/feB_kb.out | MARG | dg | -5.94419 | LIT | step_edge v0
SE11 | step_edge lambda*(8A) in the c = 1.25 program | ../step_edge/fsA_c125.out | LSA | dg | 7.57866 | LIT | step_edge v0
SE12 | step_edge lambda*(8A) in the c = 1.5 program | ../step_edge/fsA_c150.out | LSA | dg | 7.57866 | LIT | step_edge v0
SE13 | step_edge stage A at c = 1.25: most negative G in X1 | ../step_edge/fsA_c125.out | NMIN | dg | -0.00365254 | LIT | step_edge v0
SE14 | step_edge final X_next at c = 1.5: most negative (0 = none) | ../step_edge/feB_c150.out | NMIN | dg | 0 | LIT | step_edge v0
<!-- /ROWS -->

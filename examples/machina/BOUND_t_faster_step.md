# BOUND_t_faster_step: the faster_step thread's bound rows (2026-12-10). Evidence: I-13 runner outputs under ../faster_step/.
<!-- ROWS -->
FT1 | faster_step lambda*(8A) recomputed inside the c = 0.95 stage-A program (headroom HD13) | ../faster_step/fsA_lo.out | LSA | dg | 7.57866 | LIT | faster_step v0
FT2 | faster_step F1 stage A at c = 0.95: negatives in X1 (called 0) | ../faster_step/fsA_lo.out | NNEG | dg | 0 | LIT | faster_step v0
FT3 | faster_step F2 stage A at c = 1.05: negatives in X1 (called >= 1) | ../faster_step/fsA_hi.out | NNEG | dg | 3 | LIT | faster_step v0
FT4 | faster_step F2 stage A at c = 1.05: most negative G in X1 | ../faster_step/fsA_hi.out | NMIN | dg | -0.000621811 | LIT | faster_step v0
FT5 | faster_step F3 stage B input at c = 0.95: its own headroom lambda*_B (called < 1) | ../faster_step/fsB_lo.out | LSB | dg | 0.899147 | LIT | faster_step v0
FT6 | faster_step F3 stage B at c = 0.95: min E/G of its Euler stage at lambda = 1 | ../faster_step/fsB_lo.out | VMB | dg | -0.113506 | LIT | faster_step v0
FT7 | faster_step F3 stage B at c = 0.95: node index of lambda*_B (i*64 + j) | ../faster_step/fsB_lo.out | KB | dg | 331 | LIT | faster_step v0
FT8 | faster_step F4 final X_next at c = 0.95: negatives (called >= 1) | ../faster_step/fsB_lo.out | NNEG | dg | 0 | DEAD | faster_step v0
FT9 | faster_step stage B input at c = 1.05: its own headroom lambda*_B | ../faster_step/fsB_hi.out | LSB | dg | 0.646842 | LIT | faster_step v0
FT10 | faster_step stage B at c = 1.05: min E/G of its Euler stage at lambda = 1 | ../faster_step/fsB_hi.out | VMB | dg | -0.656109 | LIT | faster_step v0
FT11 | faster_step final X_next at c = 1.05: negatives | ../faster_step/fsB_hi.out | NNEG | dg | 0 | LIT | faster_step v0
FT12 | faster_step speed multiple used at c = 0.95 | ../faster_step/fsA_lo.out | LAM | dg | 7.19973 | LIT | faster_step v0
FT13 | faster_step speed multiple used at c = 1.05 | ../faster_step/fsA_hi.out | LAM | dg | 7.9576 | LIT | faster_step v0
FT14 | faster_step lambda*(8A) recomputed inside the c = 1.05 stage-A program | ../faster_step/fsA_hi.out | LSA | dg | 7.57866 | LIT | faster_step v0
FT15 | faster_step old coefficient margin at the c = 0.95 stage-A state | ../faster_step/fsA_lo.out | MARG | dg | -5.02397 | LIT | faster_step v0
<!-- /ROWS -->

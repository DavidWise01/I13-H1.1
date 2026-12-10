# BOUND_t_leak_scale: the leak_scale thread's bound rows (2026-12-10). Evidence: gate test results and leak_scale runner outputs.
<!-- ROWS -->
LS1 | leak_scale A1: replayed over-run turned the ledger red (Python gate test) | ../leak_scale/gate.out | RED_A1 | dg | 1 | LIT | leak_scale v0
LS2 | leak_scale A2: next launch on the red ledger refused (Python gate test) | ../leak_scale/gate.out | REFUSED_A2 | dg | 1 | LIT | leak_scale v0
LS3 | leak_scale A3: in-price replay stayed green and launched (Python gate test) | ../leak_scale/gate.out | RAN_A3 | dg | 1 | LIT | leak_scale v0
LS4 | leak_scale A4: launch after reprice ran (Python gate test) | ../leak_scale/gate.out | RAN_A4 | dg | 1 | LIT | leak_scale v0
LS5 | leak_scale B0: largest difference between fine and coarse starts at the 224 nested nodes | ../leak_scale/fine_tend.out | NESTDIFF | dg | 0 | LIT | leak_scale v0
LS6 | leak_scale B0-KB: same comparison shifted one fine cell in z | ../leak_scale/fine_tend.out | KB_NESTDIFF | dg | 11.69 | LIT | leak_scale v0
LS7 | leak_scale B: min G after one Euler stage on the fine grid (H 0.0625, DT 0.02) | ../leak_scale/fine_tend.out | MINF | dg | -0.00042985 | LIT | leak_scale v0
LS8 | leak_scale B2 counter-call: coarse/fine birth ratio at fixed Courant (called 1.4 to 2.8) | ../leak_scale/split_combine.out | R_FULL | dg | 3.017 | DEAD | leak_scale v0
LS9 | leak_scale B1 brief: the same ratio (called at least 3) | ../leak_scale/split_combine.out | R_FULL | dg | 3.017 | LIT | leak_scale v0
LS10 | leak_scale B4: negatives after the fine stage | ../leak_scale/fine_tend.out | NNEG | dg | 12 | LIT | leak_scale v0
LS11 | leak_scale v0+1: advection-only birth ratio coarse/fine at fixed Courant | ../leak_scale/split_combine.out | R_ADV | dg | 1.432 | LIT | leak_scale v0+1
LS12 | leak_scale v0+1 C2: mean G on the support boundary, coarse/fine (called 1.4 to 2.8) | ../leak_scale/split_combine.out | R_EDGE | dg | 2.572 | LIT | leak_scale v0+1
LS13 | leak_scale v0+1 C1: advective ratio over edge ratio minus 1 (called within 0.25) | ../leak_scale/split_combine.out | C1_DEV | dg | -0.443 | DEAD | leak_scale v0+1
LS14 | leak_scale v0+1 C3: viscous share at the fine grid's min node (called above coarse 0.69) | ../leak_scale/split_fine.out | VSHARE | dg | 0 | DEAD | leak_scale v0+1
LS15 | leak_scale v0+1 C4: full min recomputed on the fine grid | ../leak_scale/split_fine.out | FULLMIN | dg | -0.00042985 | LIT | leak_scale v0+1
LS16 | leak_scale v0+1 C4: full min recomputed on the coarse grid | ../leak_scale/split_coarse.out | FULLMIN | dg | -0.0012967 | LIT | leak_scale v0+1
<!-- /ROWS -->

# BOUND_t_driven: the driven thread's bound rows (2026-12-10). Evidence: I-13 runner outputs under ../driven/.
<!-- ROWS -->
DV1 | driven V1 control: equals fine_run FR1 exactly: step 2 stage A margin | ../driven/st2A.out | MARG | dg | 0.00547035 | LIT | driven v0
DV2 | driven V2: step 2 stage B margin | ../driven/st2B.out | MARG | dg | 0.00227936 | LIT | driven v0
DV3 | driven V2: step 3 stage A margin | ../driven/st3A.out | MARG | dg | 0.00247519 | LIT | driven v0
DV4 | driven V3 first negative margin (called 3B or 4A): step 3 stage B margin | ../driven/st3B.out | MARG | dg | -0.000299581 | LIT | driven v0
DV5 | driven V2/V3: step 4 stage A margin | ../driven/st4A.out | MARG | dg | -7.89205e-05 | LIT | driven v0
DV6 | driven V2/V3: step 4 stage B margin | ../driven/st4B.out | MARG | dg | -0.00239873 | LIT | driven v0
DV7 | driven V4 step 2 stage A negatives | ../driven/st2A.out | NNEG | dg | 0 | LIT | driven v0
DV8 | driven V4 step 2 stage B negatives | ../driven/st2B.out | NNEG | dg | 0 | LIT | driven v0
DV9 | driven V4 step 3 stage A negatives | ../driven/st3A.out | NNEG | dg | 0 | LIT | driven v0
DV10 | driven V4 step 3 stage B negatives | ../driven/st3B.out | NNEG | dg | 0 | LIT | driven v0
DV11 | driven V4 step 4 stage A negatives | ../driven/st4A.out | NNEG | dg | 0 | LIT | driven v0
DV12 | driven V4 step 4 stage B negatives | ../driven/st4B.out | NNEG | dg | 0 | LIT | driven v0
DV13 | driven energy at the start of step 3 (forcing adds energy) | ../driven/st3A.out | E | dg | 0.552708 | LIT | driven v0
DV14 | driven energy at the start of step 4 | ../driven/st4A.out | E | dg | 0.553654 | LIT | driven v0
DV15 | driven v0+1 W1 step 5 stage A margin (forecast -0.0022, within 0.002) | ../driven/st5A.out | MARG | dg | -0.00216349 | LIT | driven v0+1
DV16 | driven v0+1 W1 step 5 stage B margin (forecast -0.0045, within 0.002) | ../driven/st5B.out | MARG | dg | -0.00400729 | LIT | driven v0+1
DV17 | driven v0+1 W1 step 6 stage A margin (forecast -0.0043, within 0.002) | ../driven/st6A.out | MARG | dg | -0.00376429 | LIT | driven v0+1
DV18 | driven v0+1 W1 step 6 stage B margin (forecast -0.0066, within 0.002) | ../driven/st6B.out | MARG | dg | -0.00516437 | LIT | driven v0+1
DV19 | driven v0+1 W1 step 7 stage A margin (forecast -0.0064, within 0.002) | ../driven/st7A.out | MARG | dg | -0.00492423 | LIT | driven v0+1
DV20 | driven v0+1 W1 step 7 stage B margin (forecast -0.0087, within 0.002) | ../driven/st7B.out | MARG | dg | -0.00771149 | LIT | driven v0+1
DV21 | driven v0+1 W1 step 8 stage A margin (forecast -0.0085, within 0.002) | ../driven/st8A.out | MARG | dg | -0.00746434 | LIT | driven v0+1
DV22 | driven v0+1 W1 step 8 stage B margin (forecast -0.011, within 0.002) | ../driven/st8B.out | MARG | dg | -0.0106291 | LIT | driven v0+1
DV23 | driven v0+1 W3 step 5 stage A negatives (the run stops at the first non-zero) | ../driven/st5A.out | NNEG | dg | 0 | LIT | driven v0+1
DV24 | driven v0+1 W3 step 5 stage B negatives (the run stops at the first non-zero) | ../driven/st5B.out | NNEG | dg | 0 | LIT | driven v0+1
DV25 | driven v0+1 W3 step 6 stage A negatives (the run stops at the first non-zero) | ../driven/st6A.out | NNEG | dg | 0 | LIT | driven v0+1
DV26 | driven v0+1 W2 negatives after step 6 (called the first real negative by step 6) | ../driven/st6B.out | NNEG | dg | 0 | DEAD | driven v0+1
DV27 | driven v0+1 W3 step 7 stage A negatives (the run stops at the first non-zero) | ../driven/st7A.out | NNEG | dg | 0 | LIT | driven v0+1
DV28 | driven v0+1 W3 step 7 stage B negatives (the run stops at the first non-zero) | ../driven/st7B.out | NNEG | dg | 0 | LIT | driven v0+1
DV29 | driven v0+1 W3 step 8 stage A negatives (the run stops at the first non-zero) | ../driven/st8A.out | NNEG | dg | 0 | LIT | driven v0+1
DV30 | driven v0+1 W3 step 8 stage B negatives (the run stops at the first non-zero) | ../driven/st8B.out | NNEG | dg | 0 | LIT | driven v0+1
DV31 | driven v0+1 step 5 stage A min G (exactly 0: nodes with G = 0 stay at 0) | ../driven/st5A.out | NMIN | dg | 0 | LIT | driven v0+1
DV32 | driven v0+1 step 8 stage B min G (exactly 0: nodes with G = 0 stay at 0) | ../driven/st8B.out | NMIN | dg | 0 | LIT | driven v0+1
DV33 | driven v0+2 A2 active-set margin at 2A (equals the full margin) | ../driven/amarg_1.out | MA_2A | dg | 0.00547035 | LIT | driven v0+2
DV34 | driven v0+2 A2 active-set margin at 2B (equals the full margin) | ../driven/amarg_1.out | MA_2B | dg | 0.00227936 | LIT | driven v0+2
DV35 | driven v0+2 A2 active-set margin at 3A (equals the full margin) | ../driven/amarg_1.out | MA_3A | dg | 0.00247519 | LIT | driven v0+2
DV36 | driven v0+2 A3 active-set margin at 3B (called still >= 0: crossing later than 3B) | ../driven/amarg_1.out | MA_3B | dg | -0.000299581 | DEAD | driven v0+2
DV37 | driven v0+2 A2 active-set margin at 4A (equals the full margin) | ../driven/amarg_2.out | MA_4A | dg | -7.89205e-05 | LIT | driven v0+2
DV38 | driven v0+2 A2 active-set margin at 4B (equals the full margin) | ../driven/amarg_2.out | MA_4B | dg | -0.00239873 | LIT | driven v0+2
DV39 | driven v0+2 A2 active-set margin at 5A (equals the full margin) | ../driven/amarg_2.out | MA_5A | dg | -0.00216349 | LIT | driven v0+2
DV40 | driven v0+2 A2 active-set margin at 5B (equals the full margin) | ../driven/amarg_2.out | MA_5B | dg | -0.00400729 | LIT | driven v0+2
DV41 | driven v0+2 A2 active-set margin at 6A (equals the full margin) | ../driven/amarg_3.out | MA_6A | dg | -0.00376429 | LIT | driven v0+2
DV42 | driven v0+2 A2 active-set margin at 6B (equals the full margin) | ../driven/amarg_3.out | MA_6B | dg | -0.00516437 | LIT | driven v0+2
DV43 | driven v0+2 A2 active-set margin at 7A (equals the full margin) | ../driven/amarg_3.out | MA_7A | dg | -0.00492423 | LIT | driven v0+2
DV44 | driven v0+2 A2 active-set margin at 7B (equals the full margin) | ../driven/amarg_4.out | MA_7B | dg | -0.00771149 | LIT | driven v0+2
DV45 | driven v0+2 A2 active-set margin at 8A (equals the full margin) | ../driven/amarg_4.out | MA_8A | dg | -0.00746434 | LIT | driven v0+2
DV46 | driven v0+2 A2 active-set margin at 8B (equals the full margin) | ../driven/amarg_4.out | MA_8B | dg | -0.0106291 | LIT | driven v0+2
DV47 | driven v0+2 active nodes at 2A (G > 0 on the radius-2 cross) | ../driven/amarg_1.out | NACT_2A | dg | 257 | LIT | driven v0+2
DV48 | driven v0+2 active nodes at 8B (the support spreads under forcing) | ../driven/amarg_4.out | NACT_8B | dg | 661 | LIT | driven v0+2
DV49 | driven v0+2 A4 known-bad all nodes active: amarg less marg (must be 0) | ../driven/amarg_kb.out | DIFF | dg | 0 | LIT | driven v0+2
DV50 | driven v0+2 A4 known-bad active nodes (must be 960) | ../driven/amarg_kb.out | NACT | dg | 960 | LIT | driven v0+2
<!-- /ROWS -->

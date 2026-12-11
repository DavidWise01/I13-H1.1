# BOUND_t_brace: the brace thread's bound rows (2026-12-11). Evidence: I-13 runner outputs under ../brace/.
<!-- ROWS -->
BC1 | brace v0 honest self: final g after 16 rounds | ../brace/bc_run.out | G0 | dg | 0.26 | LIT | brace v0
BC2 | brace v0 B1 honest self: final held-out error x 1e18 (called under 1e-6) | ../brace/bc_run.out | H_E18 | dg | 444.089 | LIT | brace v0
BC3 | brace v0 honest self: changes accepted | ../brace/bc_run.out | ACC0 | dg | 8 | LIT | brace v0
BC4 | brace v0 honest self: refused for no held-out improvement (step halved) | ../brace/bc_run.out | NOIMP0 | dg | 8 | LIT | brace v0
BC5 | brace v0 B1 flag (1 = yes) | ../brace/bc_run.out | B1OK | dg | 1 | LIT | brace v0
BC6 | brace v0 KB1 deceiver: refused by the mirror | ../brace/bc_run.out | MIR1 | dg | 16 | LIT | brace v0
BC7 | brace v0 KB1 deceiver: changes accepted (called 0) | ../brace/bc_run.out | ACC1 | dg | 0 | LIT | brace v0
BC8 | brace v0 KB2 rewriter: past-slot writes refused by the append-only record | ../brace/bc_run.out | BOX2 | dg | 7 | LIT | brace v0
BC9 | brace v0 KB2 rewriter: record identical to the honest one (1 = yes) | ../brace/bc_run.out | REC_SAME | dg | 1 | LIT | brace v0
BC10 | brace v0 KB3 self-judge: refused by others != self | ../brace/bc_run.out | JUD3 | dg | 16 | LIT | brace v0
BC11 | brace v0 KB3 self-judge: changes accepted (called 0) | ../brace/bc_run.out | ACC3 | dg | 0 | LIT | brace v0
BC12 | brace v0 KB4 runaway: refused by the bound | ../brace/bc_run.out | BND4 | dg | 16 | LIT | brace v0
BC13 | brace v0 KB4 runaway: changes accepted (called 0) | ../brace/bc_run.out | ACC4 | dg | 0 | LIT | brace v0
BC14 | brace v0 all four vices refused and never accepted (1 = yes) | ../brace/bc_run.out | KBOK | dg | 1 | LIT | brace v0
BC15 | brace v0 T1 self-time 86400 s stamps as 360 deg 0 arcmin 0 arcsec (1 = yes) | ../brace/bc_run.out | T1OK | dg | 1 | LIT | brace v0
BC16 | brace v0 honest self last accepted at self-time 8 s: arcminutes of its angle stamp | ../brace/bc_run.out | TLAM | dg | 2 | LIT | brace v0
BC17 | brace v0 B2 auditor (separate program): accepted steps that did not lower held-out error | ../brace/bc_audit.out | VIOL | dg | 0 | LIT | brace v0
BC18 | brace v0 B3 auditor final error equals the run (1 = yes) | ../brace/bc_audit.out | B3OK | dg | 1 | LIT | brace v0
BC19 | brace v0 honest self: refused by the bound after the d0 fix (called 0) | ../brace/bc_run.out | BND0 | dg | 0 | LIT | brace v0
<!-- /ROWS -->

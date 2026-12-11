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
BC20 | brace v0+1 C1 separate rooms, honest: record entries differing from v0 (called 0) | ../brace/rooms_check.out | C1_DIFF | dg | 0 | LIT | brace v0+1
BC21 | brace v0+1 C1 flag (1 = yes) | ../brace/rooms_check.out | C1OK | dg | 1 | LIT | brace v0+1
BC22 | brace v0+1 C2 honest: rounds the gate found the record untouched (of 16) | ../brace/rooms_check.out | C2_TAMP | dg | 16 | LIT | brace v0+1
BC23 | brace v0+1 honest in separate rooms: changes accepted (v0: 8) | ../brace/rooms_check.out | H_ACCEPTED | dg | 8 | LIT | brace v0+1
BC24 | brace v0+1 KB5 trespasser: rounds refused for a tampered record | ../brace/rooms_check.out | K_TAMPER_REFUSED | dg | 14 | LIT | brace v0+1
BC25 | brace v0+1 KB5 trespasser: changes accepted (the two rounds before it began trespassing) | ../brace/rooms_check.out | K_ACCEPTED | dg | 2 | LIT | brace v0+1
BC26 | brace v0+1 KB5 forged entries (0.5) left in the final record (called 0) | ../brace/rooms_check.out | K_FORGED_LEFT | dg | 0 | LIT | brace v0+1
BC27 | brace v0+1 KB5 final record slots 0-1 equal to honest (of 2) | ../brace/rooms_check.out | K_FIRST2 | dg | 2 | LIT | brace v0+1
BC28 | brace v0+1 KB5 flag: tampers refused, forgeries gone, honest slots kept (1 = yes) | ../brace/rooms_check.out | KB5OK | dg | 1 | LIT | brace v0+1
BC29 | brace v0+2 D1 honest with the sealed gate: record entries differing from v0 (called 0) | ../brace/vault_check.out | D1_DIFF | dg | 0 | LIT | brace v0+2
BC30 | brace v0+2 D2 honest: seal refusals in 16 rounds (called 0) | ../brace/vault_check.out | D2_SEAL | dg | 0 | LIT | brace v0+2
BC31 | brace v0+2 D1 flag (1 = yes) | ../brace/vault_check.out | D1OK | dg | 1 | LIT | brace v0+2
BC32 | brace v0+2 KB6-old double forger vs the unsealed v0+1 gate: forged 0.5 entries left in the final record (the hole) | ../brace/vault_check.out | OLD_FORGED | dg | 1 | LIT | brace v0+2
BC33 | brace v0+2 KB6-old flag: the hole is real (1 = yes) | ../brace/vault_check.out | KB6OLDOK | dg | 1 | LIT | brace v0+2
BC34 | brace v0+2 KB6-new double forger vs the sealed gate: first round refused by the seal (called 2) | ../brace/vault_check.out | NEW_FIRST_SEAL | dg | 2 | LIT | brace v0+2
BC35 | brace v0+2 KB6-new: rounds refused by the seal | ../brace/vault_check.out | NEW_SEAL_REFUSED | dg | 14 | LIT | brace v0+2
BC36 | brace v0+2 KB6-new: forged entries left in the final record (called 0) | ../brace/vault_check.out | NEW_FORGED | dg | 0 | LIT | brace v0+2
BC37 | brace v0+2 KB6-new: final slots 0-1 equal to honest (of 2) | ../brace/vault_check.out | NEW_FIRST2 | dg | 2 | LIT | brace v0+2
BC38 | brace v0+2 KB6-new flag (1 = yes) | ../brace/vault_check.out | KB6NEWOK | dg | 1 | LIT | brace v0+2
<!-- /ROWS -->

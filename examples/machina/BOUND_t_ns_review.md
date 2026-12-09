# BOUND_t_ns_review: the ns_review thread's bound rows (2026-12-09). Evidence: ns_review v0+1 runner outputs.
<!-- ROWS -->
NR1 | ns_review v0+1: max G = s u_phi at the start of the tape (swirling Hill vortex, M = 7) | ../ns_review/ceiling.out | GX_0 | dg | 0.2774 | LIT | ns_review v0+1
NR2 | ns_review v0+1 C1: number of snapshot steps where max G rose (of 20) | ../ns_review/ceiling.out | NRISE | dg | 0 | LIT | ns_review v0+1
NR3 | ns_review v0+1 C2: largest step change of max G (negative = every step fell) | ../ns_review/ceiling.out | RISE | dg | -0.0021 | LIT | ns_review v0+1
NR4 | ns_review v0+1 C3: min G at snapshot 5, below the starting min 0 (the floor leaks) | ../ns_review/ceiling.out | GN_5 | dg | -0.0025 | DEAD | ns_review v0+1
NR5 | ns_review v0+1 C4: known-bad, steps that rise when the tape is played backwards (of 20) | ../ns_review/ceiling.out | BRISE | dg | 20 | LIT | ns_review v0+1
NR6 | ns_review v0+1 C5: known-bad, spike planted at a low node, caught (1) or silent (0) | ../ns_review/ceiling.out | SPIKE_CAUGHT | dg | 0 | DEAD | ns_review v0+1
NR7 | ns_review v0+1 C5b: spike planted at the top node of snapshot 10, caught | ../ns_review/spike.out | CAUGHT | dg | 1 | LIT | ns_review v0+1
NR8 | ns_review v0+1 C5b: G at the old spike node (why C5 missed) | ../ns_review/spike.out | OLDNODE | dg | 0.0000175 | LIT | ns_review v0+1
NR9 | ns_review v0+1 C6: max u_phi end / start (not bound by the principle) | ../ns_review/ceiling.out | U_END_RATIO | dg | 0.731 | LIT | ns_review v0+1
NR10 | ns_review v0+1: max G end / start | ../ns_review/ceiling.out | G_END_RATIO | dg | 0.682 | LIT | ns_review v0+1
<!-- /ROWS -->

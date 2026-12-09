# BOUND_t_psi_mms: the psi_mms thread's bound rows (2026-12-09). Evidence: psi_mms v0 and v1 runner outputs.
<!-- ROWS -->
PM1 | psi_mms v1: psi solve max-error convergence order, smooth manufactured field, M 15 to 31 | ../psi_mms/orders2.out | O_MAX_15_31 | dg | 2.00 | LIT | psi_mms v1
PM2 | psi_mms v1: mean-square-error order (as RMS), M 15 to 31 | ../psi_mms/orders2.out | O_RMS_15_31 | dg | 2.03 | LIT | psi_mms v1
PM3 | psi_mms v0: max-error order, M 7 to 15 | ../psi_mms/orders2.out | O_MAX_7_15 | dg | 1.95 | LIT | psi_mms v0
PM4 | psi_mms v1: the two pairs' orders differ by (asymptotic check, call within 0.3) | ../psi_mms/orders2.out | Q3_GAP | dg | 0.06 | LIT | psi_mms v1
PM5 | psi_mms v0: known-bad (psi ~ s at the axis) max-error order, M 7 to 15 | ../psi_mms/orders2.out | O_MAX_KB | dg | 0.71 | LIT | psi_mms v0
PM6 | psi_mms v0: smooth minus known-bad order, M 7 to 15 | ../psi_mms/orders2.out | KB_GAP | dg | 1.24 | LIT | psi_mms v0
PM7 | psi_mms v1: tabulated field reproduces v0's 7x16 max error bitwise (DEFINITIONAL, gates the rebuild) | ../psi_mms/mms2B_7.out | EMAX | dg | 0.00436070670133448 | LIT | psi_mms v1
PM8 | psi_mms v1: where the 31x64 max error sits (s), interior as on the coarser grids | ../psi_mms/mms2B_31.out | EARG_S | dg | 0.625 | LIT | psi_mms v1
<!-- /ROWS -->

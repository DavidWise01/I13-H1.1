# BOUND_t_helicity: the helicity thread's bound rows (2026-12-09). Evidence: helicity v0 runner outputs.
<!-- ROWS -->
HL1 | helicity v0: Arakawa helicity-rate cancellation ratio at nu = 0, tape snapshot 10 (M = 7) | ../helicity/hel_rate.out | HR_RATIO | dg | 0.00000000000000 | LIT | helicity v0
HL2 | helicity v0: known-bad, J++ swirl advection, helicity-rate ratio | ../helicity/hel_rate.out | HR_JPP_RATIO | dg | 0.0048 | LIT | helicity v0
HL3 | helicity v0: relative change of Hd = sum s G eta over the lone-ring run t = 0 to 0.8 | ../helicity/hel_series.out | DH | dg | -0.460 | LIT | helicity v0
HL4 | helicity v0: relative change of circulation over the same run (matches the circulation thread's 15.78%) | ../helicity/hel_series.out | DGAM | dg | -0.1578 | LIT | helicity v0
HL5 | helicity v0: relative change of angular momentum sum s G (control, near zero) | ../helicity/hel_series.out | DL | dg | 0.0001 | LIT | helicity v0
HL6 | helicity v0: relative change of swirl squared sum s G^2 | ../helicity/hel_series.out | DC2 | dg | -0.448 | LIT | helicity v0
<!-- /ROWS -->
<!-- ROWS -->
HL7 | helicity v1: swirl-squared budget residual (measured - Simpson viscous) / loss | ../helicity/combine.out | R_C2 | dg | -0.0004 | LIT | helicity v1
HL8 | helicity v1: helicity budget residual / loss | ../helicity/combine.out | R_HD | dg | -0.0006 | LIT | helicity v1
HL9 | helicity v1: quadrature uncertainty (Simpson - trapezoid) / loss, swirl squared | ../helicity/combine.out | Q_C2 | dg | 0.012 | LIT | helicity v1
HL10 | helicity v1: quadrature uncertainty / loss, helicity | ../helicity/combine.out | Q_HD | dg | 0.008 | LIT | helicity v1
HL11 | helicity v1: known-bad, eta channel dropped, helicity budget miss / loss (exactly half by self-adjointness) | ../helicity/combine.out | KB_MISS | dg | -0.500 | LIT | helicity v1
HL12 | helicity v1: the two helicity dissipation channels differ by (worst snapshot, relative) | ../helicity/combine.out | CHAN_WORST | dg | 0.000000000000000 | LIT | helicity v1
<!-- /ROWS -->
<!-- ROWS -->
HL13 | helicity v2: 21-point Simpson quadrature uncertainty (Richardson) / loss, swirl squared | ../helicity/clock_combine.out | Q21_C2 | dg | 0.000001 | LIT | helicity v2
HL14 | helicity v2: clock's share, swirl squared (measured - 21-point Simpson friction) / loss | ../helicity/clock_combine.out | R_C2 | dg | -0.00104 | LIT | helicity v2
HL15 | helicity v2: clock's share, helicity | ../helicity/clock_combine.out | R_HD | dg | -0.00107 | LIT | helicity v2
HL16 | helicity v2: e2-only helicity rate at snapshot 0 (v1 identity, equals v1's two-operator rate) | ../helicity/clock_probe.out | RHD_0 | dg | -18.62245002731509 | LIT | helicity v2
<!-- /ROWS -->
<!-- ROWS -->
HL17 | helicity v3: spin-squared Z = sum s eta^2, relative change over the run | ../helicity/zbud_combine.out | DZ_REL | dg | -0.459 | LIT | helicity v3
HL18 | helicity v3: tilting's share of the Z loss (tilting removes spin-squared) | ../helicity/zbud_combine.out | SHARE_T | dg | 0.033 | LIT | helicity v3
HL19 | helicity v3: friction's share of the Z loss | ../helicity/zbud_combine.out | SHARE_F | dg | 0.967 | LIT | helicity v3
HL20 | helicity v3: Z budget residual / loss (inside the quadrature haze) | ../helicity/zbud_combine.out | RES | dg | 0.0003 | LIT | helicity v3
HL21 | helicity v3: quadrature uncertainty (Simpson - trapezoid, 5 points) / loss | ../helicity/zbud_combine.out | Q | dg | 0.011 | LIT | helicity v3
HL22 | helicity v3: tilting rate at the z-symmetric start (zero by symmetry) | ../helicity/zbud_probe.out | T_0 | dg | 0.0000000000000 | LIT | helicity v3
<!-- /ROWS -->
<!-- ROWS -->
HL23 | helicity v4: relative helicity rho = Hd/sqrt(C2 Z), largest deviation from its start over 21 moments | ../helicity/rho.out | DEV | dg | 0.0123 | LIT | helicity v4
HL24 | helicity v4: rho at the end / rho at the start | ../helicity/rho.out | END_RATIO | dg | 0.988 | LIT | helicity v4
HL25 | helicity v4: relative helicity at the start (swirl and spin 87% aligned) | ../helicity/rho.out | RHO_0 | dg | 0.867 | LIT | helicity v4
HL26 | helicity v4: known-bad, misaligned pairing (n vs 20 - n), spread / rho_0 | ../helicity/rho.out | KB_SPREAD | dg | 0.42 | LIT | helicity v4
HL27 | helicity v4: misaligned pairing at n = 10 equals the aligned value (built-in check) | ../helicity/rho.out | KB10_CHECK | dg | 0 | LIT | helicity v4
<!-- /ROWS -->

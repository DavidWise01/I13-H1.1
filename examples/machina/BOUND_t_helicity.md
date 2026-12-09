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

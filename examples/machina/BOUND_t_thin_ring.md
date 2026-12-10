# BOUND_t_thin_ring: the thin_ring thread's bound rows (2026-12-10). Evidence: I-13 runner outputs under ../thin_ring/.
<!-- ROWS -->
TN1 | thin_ring grid circulation of the Gaussian ring (set 1) | ../thin_ring/tr_stage.out | GAM | dg | 0.999885 | LIT | thin_ring v0
TN2 | thin_ring K1 largest absolute vorticity on the axis row (called exactly 0) | ../thin_ring/tr_stage.out | AXW | dg | 0 | LIT | thin_ring v0
TN3 | thin_ring K5 axial velocity through the hole at the ring plane (sign sets the travel direction) | ../thin_ring/tr_stage.out | UZAX | dg | 1.04246 | LIT | thin_ring v0
TN4 | thin_ring impulse centroid before the stage | ../thin_ring/tr_stage.out | ZB0 | dg | 1 | LIT | thin_ring v0
TN5 | thin_ring impulse centroid after one stage | ../thin_ring/tr_stage.out | ZB1 | dg | 1.00616 | LIT | thin_ring v0
TN6 | thin_ring K5 ring speed U (positive = +z, same sign as the flow through the hole) | ../thin_ring/tr_stage.out | U | dg | 0.371339 | LIT | thin_ring v0
TN7 | thin_ring measured U / Gamma | ../thin_ring/tr_stage.out | UG | dg | 0.371382 | LIT | thin_ring v0
TN8 | thin_ring ln(8R/a) in I-13 | ../thin_ring/tr_cmp.out | LN8 | dg | 3.48821 | LIT | thin_ring v0
TN9 | thin_ring Kelvin-Saffman Gaussian-core U/Gamma | ../thin_ring/tr_cmp.out | KG | dg | 0.518175 | LIT | thin_ring v0
TN10 | thin_ring Kelvin uniform-core U/Gamma | ../thin_ring/tr_cmp.out | KU | dg | 0.572641 | LIT | thin_ring v0
TN11 | thin_ring 2D vortex-pair U/Gamma (known-bad) | ../thin_ring/tr_cmp.out | KP | dg | 0.176839 | LIT | thin_ring v0
TN12 | thin_ring measured over Gaussian Kelvin | ../thin_ring/tr_cmp.out | RG | dg | 0.716711 | LIT | thin_ring v0
TN13 | thin_ring K2 within 25% of Gaussian Kelvin (1 = yes; called 1) | ../thin_ring/tr_cmp.out | K2 | dg | 0 | DEAD | thin_ring v0
TN14 | thin_ring K3 slower than Gaussian Kelvin (1 = yes; called 1) | ../thin_ring/tr_cmp.out | K3 | dg | 1 | LIT | thin_ring v0
TN15 | thin_ring K4 known-bad: the 2D pair formula misses by more than 25% (1 = yes) | ../thin_ring/tr_cmp.out | K4 | dg | 1 | LIT | thin_ring v0
TN16 | thin_ring measured over the 2D pair formula | ../thin_ring/tr_cmp.out | RP | dg | 2.10011 | LIT | thin_ring v0
TN17 | thin_ring exponential helper at -1 (true 0.36787944) | ../thin_ring/tr_psi.out | EX1 | dg | 0.367879 | LIT | thin_ring v0
<!-- /ROWS -->

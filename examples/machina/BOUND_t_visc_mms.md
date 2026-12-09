# BOUND_t_visc_mms: the visc_mms thread's bound rows (2026-12-09). Evidence: visc_mms v0 runner outputs.
<!-- ROWS -->
VS1 | visc_mms v0: viscous stencil e2w interior max-error order, smooth eta, M 15 to 31 | ../visc_mms/orders.out | O_INT_15_31 | dg | 1.99 | LIT | visc_mms v0
VS2 | visc_mms v0: axis circulation flux (-2 nu h sum eta) error order, eta even at the axis, M 15 to 31 | ../visc_mms/orders.out | O_AX_15_31 | dg | 2.00 | LIT | visc_mms v0
VS3 | visc_mms v0: wall face flux error order (face at s = 1 - h/2), M 15 to 31 | ../visc_mms/orders.out | O_WL_15_31 | dg | 0.98 | LIT | visc_mms v0
VS4 | visc_mms v0: known-bad (nonzero axis slope) axis flux error order, M 7 to 15 | ../visc_mms/orders.out | O_AX_KB | dg | 1.00 | LIT | visc_mms v0
VS5 | visc_mms v0: smooth minus known-bad axis order | ../visc_mms/orders.out | KB_GAP | dg | 1.00 | LIT | visc_mms v0
VS6 | visc_mms v0: identity, h^2 sum of the real e2w / s minus the two face terms, worst grid | ../visc_mms/orders.out | IDENT_WORST | dg | 0.0000000000000 | LIT | visc_mms v0
VS7 | visc_mms v0: wall flux error relative to the continuum wall flux at 31x64 | ../visc_mms/orders.out | WL_REL_31 | dg | 0.062 | LIT | visc_mms v0
<!-- /ROWS -->

# BOUND_t_axial_flow: the axial_flow thread's bound rows (2026-12-11). Evidence: I-13 runner outputs under ../axial_flow/.
<!-- ROWS -->
AF1 | axial_flow v0 puck: axis u_z at z0 + 0.25 after one stage (negative = toward the midplane) | ../axial_flow/af_psi_puck.out | UZU | dg | -0.00484124 | LIT | axial_flow v0
AF2 | axial_flow v0 puck: axis u_z at z0 - 0.25 (positive = toward the midplane) | ../axial_flow/af_psi_puck.out | UZD | dg | 0.00484124 | LIT | axial_flow v0
AF3 | axial_flow v0 A1 flag: puck gives axial inflow (1 = yes) | ../axial_flow/af_psi_puck.out | INFLOW | dg | 1 | LIT | axial_flow v0
AF4 | axial_flow v0 A2 puck mirror asymmetry, relative, x 1e18 (called under 1e-9, i.e. 1e9 here) | ../axial_flow/af_sym.out | SYM_E18 | dg | 358.322 | LIT | axial_flow v0
AF5 | axial_flow v0 inverted puck: axis u_z at z0 + 0.25 (positive = away from the midplane) | ../axial_flow/af_psi_inv.out | UZU | dg | 0.00470179 | LIT | axial_flow v0
AF6 | axial_flow v0 inverted puck: axis u_z at z0 - 0.25 | ../axial_flow/af_psi_inv.out | UZD | dg | -0.00470179 | LIT | axial_flow v0
AF7 | axial_flow v0 KB flag: inverted puck gives axial outflow (1 = yes) | ../axial_flow/af_psi_inv.out | OUTFLOW | dg | 1 | LIT | axial_flow v0
AF8 | axial_flow v0 puck: largest spin made by one stage from swirl alone | ../axial_flow/af_stage_puck.out | EMAX | dg | 0.297154 | LIT | axial_flow v0
AF9 | axial_flow v0 A3 puck: largest change in G over the stage (viscous only by code; size set by the wall, AMBER) | ../axial_flow/af_stage_puck.out | DGMAX | dg | 0.00711984 | AMBER | axial_flow v0
AF10 | axial_flow v0 inverted puck mirror asymmetry, relative, x 1e18 | ../axial_flow/af_sym.out | SYMI_E18 | dg | 184.475 | LIT | axial_flow v0
AF11 | axial_flow v0 both mirrors under 1e-9 (1 = yes) | ../axial_flow/af_sym.out | SYMOK | dg | 1 | LIT | axial_flow v0
<!-- /ROWS -->

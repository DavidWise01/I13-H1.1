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
TN18 | thin_ring v0+1 ring A (R 0.35, a 0.11): grid circulation | ../thin_ring/tr_stage_A.out | GAM | dg | 0.999879 | LIT | thin_ring v0+1
TN19 | thin_ring v0+1 ring A (R 0.35, a 0.11): speed U, +z | ../thin_ring/tr_stage_A.out | U | dg | 0.474649 | LIT | thin_ring v0+1
TN20 | thin_ring v0+1 ring A (R 0.35, a 0.11): U / Gamma | ../thin_ring/tr_stage_A.out | UG | dg | 0.474707 | LIT | thin_ring v0+1
TN21 | thin_ring v0+1 ring A (R 0.35, a 0.11): Kelvin-Saffman U/Gamma in-program | ../thin_ring/tr_stage_A.out | KG | dg | 0.609085 | LIT | thin_ring v0+1
TN22 | thin_ring v0+1 ring A (R 0.35, a 0.11): measured over Kelvin-Saffman | ../thin_ring/tr_stage_A.out | RG | dg | 0.779377 | LIT | thin_ring v0+1
TN23 | thin_ring v0+1 ring A (R 0.35, a 0.11): axis-row vorticity over the peak (W5 called < 0.001) | ../thin_ring/tr_stage_A.out | AXR | dg | 0.00113691 | DEAD | thin_ring v0+1
TN24 | thin_ring v0+1 ring B (R 0.45, a 0.16): grid circulation | ../thin_ring/tr_stage_B.out | GAM | dg | 0.9998 | LIT | thin_ring v0+1
TN25 | thin_ring v0+1 ring B (R 0.45, a 0.16): speed U, +z | ../thin_ring/tr_stage_B.out | U | dg | 0.289422 | LIT | thin_ring v0+1
TN26 | thin_ring v0+1 ring B (R 0.45, a 0.16): U / Gamma | ../thin_ring/tr_stage_B.out | UG | dg | 0.28948 | LIT | thin_ring v0+1
TN27 | thin_ring v0+1 ring B (R 0.45, a 0.16): Kelvin-Saffman U/Gamma in-program | ../thin_ring/tr_stage_B.out | KG | dg | 0.451914 | LIT | thin_ring v0+1
TN28 | thin_ring v0+1 ring B (R 0.45, a 0.16): measured over Kelvin-Saffman (W1 called B > A; W2 called B > 0.717) | ../thin_ring/tr_stage_B.out | RG | dg | 0.640563 | DEAD | thin_ring v0+1
TN29 | thin_ring v0+1 ring B (R 0.45, a 0.16): axis-row vorticity over the peak (W3 called < 0.001) | ../thin_ring/tr_stage_B.out | AXR | dg | 0.00285303 | DEAD | thin_ring v0+1
TN30 | thin_ring v0+2 v0 ring, wall at M = 20: grid circulation (C5 equal to v0) | ../thin_ring/tr_stage_M20.out | GAM | dg | 0.999885 | LIT | thin_ring v0+2
TN31 | thin_ring v0+2 v0 ring, wall at M = 20: speed U, +z | ../thin_ring/tr_stage_M20.out | U | dg | 0.429109 | LIT | thin_ring v0+2
TN32 | thin_ring v0+2 v0 ring, wall at M = 20: U / Gamma | ../thin_ring/tr_stage_M20.out | UG | dg | 0.429158 | LIT | thin_ring v0+2
TN33 | thin_ring v0+2 v0 ring, wall at M = 20: Kelvin-Saffman U/Gamma in-program | ../thin_ring/tr_stage_M20.out | KG | dg | 0.518175 | LIT | thin_ring v0+2
TN34 | thin_ring v0+2 v0 ring, wall at M = 20: measured over Kelvin-Saffman (C1 called > 0.717) | ../thin_ring/tr_stage_M20.out | RG | dg | 0.828211 | LIT | thin_ring v0+2
TN35 | thin_ring v0+2 v0 ring, wall at M = 20: axis-row vorticity over the peak | ../thin_ring/tr_stage_M20.out | AXR | dg | 0 | LIT | thin_ring v0+2
TN36 | thin_ring v0+2 v0 ring, wall at M = 24: grid circulation (C5 equal to v0) | ../thin_ring/tr_stage_M24.out | GAM | dg | 0.999885 | LIT | thin_ring v0+2
TN37 | thin_ring v0+2 v0 ring, wall at M = 24: speed U, +z | ../thin_ring/tr_stage_M24.out | U | dg | 0.446252 | LIT | thin_ring v0+2
TN38 | thin_ring v0+2 v0 ring, wall at M = 24: U / Gamma | ../thin_ring/tr_stage_M24.out | UG | dg | 0.446303 | LIT | thin_ring v0+2
TN39 | thin_ring v0+2 v0 ring, wall at M = 24: Kelvin-Saffman U/Gamma in-program | ../thin_ring/tr_stage_M24.out | KG | dg | 0.518175 | LIT | thin_ring v0+2
TN40 | thin_ring v0+2 v0 ring, wall at M = 24: measured over Kelvin-Saffman (C2 called > M20; C3 called >= 0.85) | ../thin_ring/tr_stage_M24.out | RG | dg | 0.861299 | LIT | thin_ring v0+2
TN41 | thin_ring v0+2 v0 ring, wall at M = 24: axis-row vorticity over the peak | ../thin_ring/tr_stage_M24.out | AXR | dg | 0 | LIT | thin_ring v0+2
TN42 | thin_ring v0+2 wall trend fit ratio = RINF - C wall^-PW, exponent (3 points, 3 parameters) | ../thin_ring/tr_fit.out | PW | dg | 3.36149 | AMBER | thin_ring v0+2
TN43 | thin_ring v0+2 wall trend fit: ratio with the wall at infinity | ../thin_ring/tr_fit.out | RINF | dg | 0.902817 | AMBER | thin_ring v0+2
TN44 | thin_ring v0+2 wall trend fit: wall share C, v0 ratio to the asymptote | ../thin_ring/tr_fit.out | C | dg | 0.186105 | AMBER | thin_ring v0+2
TN45 | thin_ring v0+4 P1 Legendre relation at k^2 = 1/2, abs miss x 1e18 (called < 1e-12) | ../thin_ring/rq_leg.out | LEG_E18 | dg | 444.089 | LIT | thin_ring v0+4
TN46 | thin_ring v0+4 P1 Legendre miss under 1e-12 (1 = yes) | ../thin_ring/rq_leg.out | LEG_OK | dg | 1 | LIT | thin_ring v0+4
TN47 | thin_ring v0+4 P2 known-bad AGM without 2^n weights: Legendre miss (called > 1e-3) | ../thin_ring/rq_legkb.out | LEG | dg | 0.000275352 | DEAD | thin_ring v0+4
TN48 | thin_ring v0+4 continuum psi of the Gaussian ring at T1, node (6,16), 4 x 4 sub-points | ../thin_ring/rq_T1.out | PSI | dg | 0.125443 | LIT | thin_ring v0+4
TN49 | thin_ring v0+4 continuum psi at T2, node (0,16), 4 x 4 | ../thin_ring/rq_T2.out | PSI | dg | 0.00215185 | LIT | thin_ring v0+4
TN50 | thin_ring v0+4 P5 continuum psi at T2 with 2 x 2 sub-points (called within 1e-3 relative of 4 x 4) | ../thin_ring/rq_T2s2.out | PSI | dg | 0.00215187 | LIT | thin_ring v0+4
TN51 | thin_ring v0+4 unregistered: continuum psi at T1 with 2 x 2 sub-points | ../thin_ring/rq_T1s2.out | PSI | dg | 0.124978 | LIT | thin_ring v0+4
TN52 | thin_ring v0+4 grid psi at T1 extrapolated to no wall (fit, 3 points) | ../thin_ring/rq_fit.out | PINF1 | dg | 0.128363 | AMBER | thin_ring v0+4
TN53 | thin_ring v0+4 P3 grid psi (no wall) over continuum psi at T1 (called 0.85 to 0.95) | ../thin_ring/rq_fit.out | RT1 | dg | 1.02328 | DEAD | thin_ring v0+4
TN54 | thin_ring v0+4 grid psi at T2 extrapolated to no wall (fit) | ../thin_ring/rq_fit.out | PINF2 | dg | 0.00215758 | AMBER | thin_ring v0+4
TN55 | thin_ring v0+4 P4 grid psi (no wall) over continuum psi at T2 (reported) | ../thin_ring/rq_fit.out | RT2 | dg | 1.00266 | AMBER | thin_ring v0+4
TN56 | thin_ring v0+4 grid psi at T1 with the wall at 1.5625 over continuum psi (no fit) | ../thin_ring/rq_fit.out | RT1M24 | dg | 1.00679 | LIT | thin_ring v0+4
TN57 | thin_ring v0+4 quadrature convergence at T1: (4x4 - 2x2) / 4x4 | ../thin_ring/rq_fit.out | CONV1 | dg | 0.00370808 | LIT | thin_ring v0+4
TN58 | thin_ring v0+5 exact u_z at T1 (6,16), central difference of the exact psi, step H/8 | ../thin_ring/rv_cmp.out | UX1 | dg | 0.747754 | LIT | thin_ring v0+5
TN59 | thin_ring v0+5 exact u_z at T2 (0,16), step H/8 | ../thin_ring/rv_cmp.out | UX2 | dg | 1.10985 | LIT | thin_ring v0+5
TN60 | thin_ring v0+5 exact u_z at T2, step H/16 | ../thin_ring/rv_cmp.out | UX2H | dg | 1.10966 | LIT | thin_ring v0+5
TN61 | thin_ring v0+5 V4 step-size check at T2: (H/8 - H/16) / H/8 (called within 1e-3) | ../thin_ring/rv_cmp.out | CONVD | dg | 0.00017163 | LIT | thin_ring v0+5
TN62 | thin_ring v0+5 grid u_z at T1, wall 1.0 (solver stencil) | ../thin_ring/rv_cmp.out | G1A | dg | 0.612427 | LIT | thin_ring v0+5
TN63 | thin_ring v0+5 grid u_z at T1, wall 1.5625 | ../thin_ring/rv_cmp.out | G1C | dg | 0.68415 | LIT | thin_ring v0+5
TN64 | thin_ring v0+5 grid u_z at T1, wall removed (fit) | ../thin_ring/rv_cmp.out | UG1 | dg | 0.705526 | AMBER | thin_ring v0+5
TN65 | thin_ring v0+5 V1 grid u_z (no wall) over exact u_z at T1 (called <= 0.95) | ../thin_ring/rv_cmp.out | RV1 | dg | 0.943527 | LIT | thin_ring v0+5
TN66 | thin_ring v0+5 grid u_z at T1 with the wall at 1.5625 over exact (no fit) | ../thin_ring/rv_cmp.out | RV1M24 | dg | 0.91494 | LIT | thin_ring v0+5
TN67 | thin_ring v0+5 grid u_z at T2, wall removed (fit) | ../thin_ring/rv_cmp.out | UG2 | dg | 1.12904 | AMBER | thin_ring v0+5
TN68 | thin_ring v0+5 V2 grid u_z (no wall) over exact u_z at T2 (called within 1% of 1) | ../thin_ring/rv_cmp.out | RV2 | dg | 1.01729 | DEAD | thin_ring v0+5
TN69 | thin_ring v0+5 V3 exact u_z at T2 points +z (1 = yes) | ../thin_ring/rv_cmp.out | SGOOD | dg | 1 | LIT | thin_ring v0+5
TN70 | thin_ring v0+5 V3 known-bad, sign flipped: points +z (1 = yes; must be 0) | ../thin_ring/rv_cmp.out | SBAD | dg | 0 | LIT | thin_ring v0+5
TN71 | thin_ring v0+6 S1 known-bad: stage-A speed at t = 0 through the new two-program path (must equal TN31) | ../thin_ring/ts_cmp.out | UA0 | dg | 0.429109 | LIT | thin_ring v0+6
TN72 | thin_ring v0+6 Kelvin-Saffman U/Gamma at t = 0, a = 0.11 | ../thin_ring/ts_cmp.out | K0 | dg | 0.518175 | LIT | thin_ring v0+6
TN73 | thin_ring v0+6 Kelvin-Saffman U/Gamma at t = DT with a^2 = a0^2 + 4 nu t | ../thin_ring/ts_cmp.out | K1 | dg | 0.513451 | LIT | thin_ring v0+6
TN74 | thin_ring v0+6 circulation after one full step | ../thin_ring/ts_cmp.out | G2 | dg | 0.999885 | LIT | thin_ring v0+6
TN75 | thin_ring v0+6 stage-A speed over Kelvin at t = 0 | ../thin_ring/ts_cmp.out | RA0 | dg | 0.828211 | LIT | thin_ring v0+6
TN76 | thin_ring v0+6 full-step speed over Kelvin at the mid-step core size | ../thin_ring/ts_cmp.out | RST | dg | 0.827379 | LIT | thin_ring v0+6
TN77 | thin_ring v0+6 stage-A speed over Kelvin at t = DT, from the stepped ring | ../thin_ring/ts_cmp.out | RA1 | dg | 0.826702 | LIT | thin_ring v0+6
TN78 | thin_ring v0+6 change in speed-over-Kelvin over one step (S2 called under 0.01 in size) | ../thin_ring/ts_cmp.out | DR | dg | -0.00150956 | LIT | thin_ring v0+6
TN79 | thin_ring v0+6 S2 flag: size of the change under 0.01 (1 = yes) | ../thin_ring/ts_cmp.out | S2OK | dg | 1 | LIT | thin_ring v0+6
TN80 | thin_ring v0+6 S3 flag: full-step ratio between the two stage-A ratios within 0.005 (1 = yes) | ../thin_ring/ts_cmp.out | S3OK | dg | 1 | LIT | thin_ring v0+6
TN81 | thin_ring v0+7 K1 kernel against psi differences: summed relative error at two pairs, x 1e9 (called under 1e-6 each) | ../thin_ring/rk_chk.out | E_E9 | dg | 794.849 | LIT | thin_ring v0+7
TN82 | thin_ring v0+7 K1 flag: both pairs under 1e-6 (1 = yes) | ../thin_ring/rk_chk.out | K1OK | dg | 1 | LIT | thin_ring v0+7
TN83 | thin_ring v0+7 Kelvin-Saffman U/Gamma at a 0.11 recomputed in the kernel library (equal to TN33) | ../thin_ring/rk_chk.out | KS11 | dg | 0.518175 | LIT | thin_ring v0+7
TN84 | thin_ring v0+7 Gaussian-core constant -1/2 + (gamma - ln 2)/2 from the energy formula (Kelvin-Saffman uses -0.558) | ../thin_ring/rk_const.out | C_GAUSS | dg | -0.557966 | LIT | thin_ring v0+7
TN85 | thin_ring v0+7 continuum centroid speed over Kelvin-Saffman, v0 ring (a/R 0.24), (4, 8) pieces | ../thin_ring/rk_cmb.out | RAT_M48 | dg | 0.900683 | LIT | thin_ring v0+7
TN86 | thin_ring v0+7 continuum over Kelvin-Saffman, v0 ring, (6, 12) pieces | ../thin_ring/rk_cmb.out | RAT_M612 | dg | 0.923071 | LIT | thin_ring v0+7
TN87 | thin_ring v0+7 continuum over Kelvin-Saffman, v0 ring, (8, 12) pieces | ../thin_ring/rk_cmb.out | RAT_M812 | dg | 0.927169 | LIT | thin_ring v0+7
TN88 | thin_ring v0+7 continuum over Kelvin-Saffman, thin ring (a/R 0.05), (4, 8) pieces | ../thin_ring/rk_cmb.out | RAT_T48 | dg | 0.957627 | LIT | thin_ring v0+7
TN89 | thin_ring v0+7 continuum over Kelvin-Saffman, thin ring, (6, 12) pieces | ../thin_ring/rk_cmb.out | RAT_T612 | dg | 0.97934 | LIT | thin_ring v0+7
TN90 | thin_ring v0+7 F0 known-good thin ring off 1 (called under 0.01) | ../thin_ring/rk_cmb.out | F0D | dg | 0.02066 | DEAD | thin_ring v0+7
TN91 | thin_ring v0+7 F1 relative change (6, 12) to (8, 12), v0 ring (called under 0.005) | ../thin_ring/rk_cmb.out | F1D | dg | 0.00441938 | LIT | thin_ring v0+7
TN92 | thin_ring v0+7 F1 flag (1 = yes) | ../thin_ring/rk_cmb.out | F1OK | dg | 1 | LIT | thin_ring v0+7
TN93 | thin_ring v0+7 F2 v0 ring continuum off 1 (called under 0.03) | ../thin_ring/rk_cmb.out | F2D | dg | 0.072831 | DEAD | thin_ring v0+7
TN94 | thin_ring v0+7 KB known-bad: the u_z term alone over Kelvin-Saffman, v0 ring (8, 12) | ../thin_ring/rk_cmb.out | RATZ_M812 | dg | 0.6299 | LIT | thin_ring v0+7
TN95 | thin_ring v0+7 KB relative move from dropping the u_s term (called over 0.01) | ../thin_ring/rk_cmb.out | KBD | dg | 0.32062 | LIT | thin_ring v0+7
TN96 | thin_ring v0+7 KB flag (1 = yes) | ../thin_ring/rk_cmb.out | KBOK | dg | 1 | LIT | thin_ring v0+7
TN97 | thin_ring v0+7 v0 ring continuum over Kelvin-Saffman extrapolated in n_u assuming 1/n^2 | ../thin_ring/rk_cmb.out | EXT_M | dg | 0.932437 | AMBER | thin_ring v0+7
TN98 | thin_ring v0+7 grid (wall 1.3125) over continuum (8, 12): TN34 over TN87 | ../thin_ring/rk_cmb.out | GRIDW | dg | 0.893269 | AMBER | thin_ring v0+7
TN99 | thin_ring v0+8 thin ring (a/R 0.05) continuum over Kelvin-Saffman at (8, 12) pieces | ../thin_ring/rk_cmb8.out | RAT_T812 | dg | 0.983658 | LIT | thin_ring v0+8
TN100 | thin_ring v0+8 G1 thin ring (8, 12) off 1 (called under 0.01, method clean) | ../thin_ring/rk_cmb8.out | G1D | dg | 0.0163419 | DEAD | thin_ring v0+8
TN101 | thin_ring v0+8 G2 thin ring rise (6, 12) to (8, 12) (called 0.002 to 0.006) | ../thin_ring/rk_cmb8.out | G2D | dg | 0.00431804 | LIT | thin_ring v0+8
TN102 | thin_ring v0+8 G2 flag (1 = yes) | ../thin_ring/rk_cmb8.out | G2OK | dg | 1 | LIT | thin_ring v0+8
TN103 | thin_ring v0+8 G3 formula share at a/R 0.24: v0 ring over thin ring, both (8, 12); assumes an equal method floor | ../thin_ring/rk_cmb8.out | SHARE | dg | 0.942572 | AMBER | thin_ring v0+8
TN104 | thin_ring v0+8 KB known-bad: thin ring u_z term alone over Kelvin-Saffman (8, 12) | ../thin_ring/rk_cmb8.out | RATZ_T812 | dg | 0.766356 | LIT | thin_ring v0+8
TN105 | thin_ring v0+8 KB relative move from dropping u_s, thin ring (called over 0.01) | ../thin_ring/rk_cmb8.out | KBD | dg | 0.220912 | LIT | thin_ring v0+8
TN106 | thin_ring v0+8 KB flag (1 = yes) | ../thin_ring/rk_cmb8.out | KBOK | dg | 1 | LIT | thin_ring v0+8
TN107 | thin_ring v0+8 R thin ring (6, 12) recomputed from stored parts (equal to TN89) | ../thin_ring/rk_cmb8.out | RAT_T612 | dg | 0.97934 | LIT | thin_ring v0+8
TN108 | thin_ring v0+9 thin ring with each piece's self-push added, (6, 12), over Kelvin-Saffman | ../thin_ring/rs_cmb.out | RATC_T612 | dg | 0.998934 | LIT | thin_ring v0+9
TN109 | thin_ring v0+9 thin ring with self-push added, (8, 12), over Kelvin-Saffman | ../thin_ring/rs_cmb.out | RATC_T812 | dg | 0.998739 | LIT | thin_ring v0+9
TN110 | thin_ring v0+9 H1 thin ring corrected: relative difference (6, 12) to (8, 12) (called under 0.005) | ../thin_ring/rs_cmb.out | H1D | dg | 0.000195541 | LIT | thin_ring v0+9
TN111 | thin_ring v0+9 H1 flag (1 = yes) | ../thin_ring/rs_cmb.out | H1OK | dg | 1 | LIT | thin_ring v0+9
TN112 | thin_ring v0+9 H2 thin ring corrected (8, 12) off 1 (called under 0.01) | ../thin_ring/rs_cmb.out | H2D | dg | 0.00126142 | LIT | thin_ring v0+9
TN113 | thin_ring v0+9 H2 flag (1 = yes) | ../thin_ring/rs_cmb.out | H2OK | dg | 1 | LIT | thin_ring v0+9
TN114 | thin_ring v0+9 v0 ring with self-push added, (6, 12), over Kelvin-Saffman | ../thin_ring/rs_cmb.out | RATC_M612 | dg | 0.945231 | LIT | thin_ring v0+9
TN115 | thin_ring v0+9 v0 ring with self-push added, (8, 12), over Kelvin-Saffman | ../thin_ring/rs_cmb.out | RATC_M812 | dg | 0.944361 | LIT | thin_ring v0+9
TN116 | thin_ring v0+9 v0 ring corrected: relative difference (6, 12) to (8, 12) | ../thin_ring/rs_cmb.out | M1D | dg | 0.000921372 | LIT | thin_ring v0+9
TN117 | thin_ring v0+9 formula share with the floor removed: v0 ring over thin ring, both corrected (8, 12) | ../thin_ring/rs_cmb.out | SHAREC | dg | 0.945554 | LIT | thin_ring v0+9
TN118 | thin_ring v0+9 H3 corrected share minus v0+8 cancelled share (called under 0.005) | ../thin_ring/rs_cmb.out | H3D | dg | 0.00298132 | LIT | thin_ring v0+9
TN119 | thin_ring v0+9 H3 flag (1 = yes) | ../thin_ring/rs_cmb.out | H3OK | dg | 1 | LIT | thin_ring v0+9
TN120 | thin_ring v0+9 KB known-bad: thin ring with the self-push sign flipped, (8, 12), over Kelvin-Saffman | ../thin_ring/rs_cmb.out | RATF_T812 | dg | 0.968578 | LIT | thin_ring v0+9
TN121 | thin_ring v0+9 KB flag: flipped lands further from 1 than uncorrected (1 = yes) | ../thin_ring/rs_cmb.out | KBOK | dg | 1 | LIT | thin_ring v0+9
TN122 | thin_ring v0+9 self-push sum, v0 ring (6, 12), by the rewritten cheap program | ../thin_ring/rs_m612b.out | SC | dg | 0.00119507 | LIT | thin_ring v0+9
TN123 | thin_ring v0+9 self-push sum, v0 ring (6, 12), by the first program (must equal TN122) | ../thin_ring/rs_m612.out | SC | dg | 0.00119507 | LIT | thin_ring v0+9
TN124 | thin_ring v0+10 middle ring (a/R 0.12) raw continuum over Kelvin-Saffman, (6, 12) | ../thin_ring/rs_cmb10.out | RAT_Q612 | dg | 0.966153 | LIT | thin_ring v0+10
TN125 | thin_ring v0+10 middle ring with self-drift added, (6, 12), over Kelvin-Saffman | ../thin_ring/rs_cmb10.out | RATC_Q612 | dg | 0.987016 | LIT | thin_ring v0+10
TN126 | thin_ring v0+10 J1 middle ring corrected minus the (a/R)^2 prediction 0.986 (called under 0.005) | ../thin_ring/rs_cmb10.out | J1D | dg | 0.00101591 | LIT | thin_ring v0+10
TN127 | thin_ring v0+10 J1 flag (1 = yes) | ../thin_ring/rs_cmb10.out | J1OK | dg | 1 | LIT | thin_ring v0+10
TN128 | thin_ring v0+10 formula error at a/R 0.12, 1 minus TN125 | ../thin_ring/rs_cmb10.out | E12 | dg | 0.0129841 | LIT | thin_ring v0+10
TN129 | thin_ring v0+10 J2 exponent p = ln(e(0.24)/e(0.12))/ln 2 (2 pure square law; 1.73 with the log) | ../thin_ring/rs_cmb10.out | PEXP | dg | 2.09935 | AMBER | thin_ring v0+10
TN130 | thin_ring v0+10 KB known-bad: middle ring with self-drift sign flipped, over Kelvin-Saffman | ../thin_ring/rs_cmb10.out | RATF_Q612 | dg | 0.94529 | LIT | thin_ring v0+10
TN131 | thin_ring v0+10 KB flag: flipped off 1 by more than 0.01 (1 = yes) | ../thin_ring/rs_cmb10.out | KBOK | dg | 1 | LIT | thin_ring v0+10
TN132 | thin_ring v0+10 R v0 ring corrected (6, 12) recomputed from stored parts (equal to TN114) | ../thin_ring/rs_cmb10.out | RATC_M612 | dg | 0.945231 | LIT | thin_ring v0+10
TN133 | thin_ring v0+10 pure-square prediction at a/R 0.12: 1 - e(0.24)/4 | ../thin_ring/rs_cmb10.out | PRED2 | dg | 0.98609 | LIT | thin_ring v0+10
TN134 | thin_ring v0+10 square-with-log prediction at a/R 0.12 | ../thin_ring/rs_cmb10.out | PREDL | dg | 0.983253 | LIT | thin_ring v0+10
TN135 | thin_ring v0+11 v0 ring, wall at M = 26 (s 1.6875): measured over Kelvin-Saffman | ../thin_ring/tr_stage_M26.out | RG | dg | 0.87097 | LIT | thin_ring v0+11
TN136 | thin_ring v0+11 three-point wall fit (v0+2) evaluated at wall 1.6875 before the run | ../thin_ring/tr_pred26.out | PRED | dg | 0.870763 | LIT | thin_ring v0+11
TN137 | thin_ring v0+11 W1 relative miss of the M = 26 ratio against the prediction (called under 0.005) | ../thin_ring/tr_refit.out | W1D | dg | 0.000238454 | LIT | thin_ring v0+11
TN138 | thin_ring v0+11 W1 flag (1 = yes) | ../thin_ring/tr_refit.out | W1OK | dg | 1 | LIT | thin_ring v0+11
TN139 | thin_ring v0+11 W2 flag: circulation at M = 26 equal to M = 20 within 1e-12 (1 = yes) | ../thin_ring/tr_refit.out | W2OK | dg | 1 | LIT | thin_ring v0+11
TN140 | thin_ring v0+11 refit on the three widest walls: exponent | ../thin_ring/tr_refit.out | PW3 | dg | 3.19745 | AMBER | thin_ring v0+11
TN141 | thin_ring v0+11 refit on the three widest walls: no-wall limit of speed over Kelvin-Saffman | ../thin_ring/tr_refit.out | RINF3 | dg | 0.905635 | AMBER | thin_ring v0+11
TN142 | thin_ring v0+11 grid factor: no-wall limit over the continuum 0.9444 (TN115) | ../thin_ring/tr_refit.out | GF | dg | 0.958993 | AMBER | thin_ring v0+11
TN143 | thin_ring v0+11 W3 flag: grid factor between 0.94 and 0.98 (1 = yes) | ../thin_ring/tr_refit.out | W3OK | dg | 1 | LIT | thin_ring v0+11
TN144 | thin_ring v0+11 refit predicts the wall-1 point (v0) high by this much | ../thin_ring/tr_refit.out | R0MISS | dg | 0.00421335 | LIT | thin_ring v0+11
TN145 | thin_ring v0+11 v0 ring, wall at M = 26: grid circulation | ../thin_ring/tr_stage_M26.out | GAM | dg | 0.999885 | LIT | thin_ring v0+11
<!-- /ROWS -->

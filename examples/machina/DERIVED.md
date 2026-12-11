# DERIVED: provenance of derived rows (2026-12-09)
Every bound row that is computed from other numbers, with its inputs and its hazard. Hazard tags:
- CIRCULAR: built from the number it is later compared with;
- ROUNDED: built from factors typed with fewer digits than their sources;
- HANDCOPY: a source value typed into a program instead of read;
- DEFINITIONAL: an agreement that holds by the definition of the quantities;
- CONSTRUCTION: an agreement built in (the same formula on both sides).

Checked by `chain_tool.py` (specs in `ball_line/`, `link_audit/`).

| row | derived from | hazard | link check |
|---|---|---|---|
| BS18 grid factor 0.907 | BS20 / BS17 | **CIRCULAR** if compared with BS20 | ball_line L4 (retired as a check) |
| BS24 budget 0.5636 | U_FREE_SPACE × 0.84 × 0.98 | **ROUNDED**: superseded by BL1 0.5631 | ball_line L3 |
| BL1 budget 0.5631 | U_FREE_SPACE × BS20/BS21 × BS22/BS23 | none | ball_line L3 |
| T7 A(0.5) | (T5 + T6)/2 − V_LONE_PEAK | none | link_audit K1 |
| T8 A(0.5)/A(1.2) | T7 / A(1.2), A(1.2) typed in peak75.i13 | **HANDCOPY** ×3 (exact) | K2a–c, K4 |
| peak75 LONE_PEAK_VS_CENTROID (unbound) | V_LONE_PEAK, 0.44171969528 typed | **HANDCOPY** (11 digits, 2.5 × 10⁻¹²) | K3 |
| T12–T15 centroid gap rates | the same as H7511, H7521, H1211, H1221 (ruler 1) | duplicate binding (identical by design) | K5a–d |
| T32 pair circulation, fixed | 2 × T31; T31's value typed in fix29.i13 | **HANDCOPY** (exact) | K6a–b |
| T16 lone change between halves | (CVL2 − CVL1)/CVL1 | none | K7 |
| T29 predicted/measured split | SPLIT_PREDICTED / ((V_BACK − V_FRONT)/mean) | none | K8 |
| CB1–CB4 | budget.out and axis.out components | none | C1–C4 |
| XR1 exact rate | 2ν/a²·I0/I2 | none | C5 |
| XR2 grid/exact rate | flux ratio / Γ ratio | **DEFINITIONAL**: "two under-counts cancel" is this identity | C6 |
| XR3 formula vs tape cell | the same formula as the solver's init | **CONSTRUCTION**: a transcription check, not physics | none needed |
| circulation GAMMA_GRID (unbound) | = ball_speed G3_H (same field, same sum) | cross-thread identity | C7a–b |
| SW6 wake Γ drop | = 1 − CB3 (same tape) | cross-thread identity | ball_line L8 |
| WB2 tail growth | WB3 + FLUX_T | none | ball_line L9 |
| CS1 leak integral | combine.i13: Simpson over leak_00..20.out L_IN (copied by program) | none | casimir C7 |
| CS2 leak / residual | CS1 over circulation/budget.out DG_MEASURED - DG_PREDICTED | none | casimir C1 |
| CS3, CS4 closure with / without leak | budget.out DG_MEASURED, combine.out IVAX + IVWL, CS1 | none | casimir C2, C3 |
| CS5 leak share | CS1 / DG_MEASURED | none | casimir C4 |
| CS7 2nu ratio | same snapshot, nu doubled in one line | DEFINITIONAL (the leak has no nu in it) | none |
| CS9–CS16 fold-back ratios | casimir v0's own programs + fold pass, same run (no copies) | none | casimir C8–C12 |
| CS17–CS23 leak orders | conv_combine.i13 from conv_K_M.out (copied by program), ln in I-13 | none | casimir C13–C17 |
| PM1–PM6 orders | orders2.i13 from mmsB_*.out and mms2B_*.out (copied by program, PSIMAX included after a hand-typed copy was caught), ln in I-13 | none | psi_mms P1–P5 |
| VS1–VS7 orders | orders.i13 from visc_K_M.out (copied by program), ln in I-13 | none | visc_mms V1–V5 |
| HL1–HL6 helicity | hel_rate.i13 (casimir/leak_10.i13 X, psi copied by program) and hel_series.i13 (tape snapshots copied by program) | none | helicity H1–H4 |
| HL7–HL12 budgets | helicity/combine.i13 from budget_NN.out (copied by program) | none | helicity H5–H8 |
| HL13–HL16 clock share | helicity/clock_combine.i13 from clock_*.out and budget_NN.out (copied by program) | none | helicity H9–H13 |
| HL17–HL22 spin-squared budget | helicity/zbud_combine.i13 from zbud_probe.out, zbud_rest.out (copied by program) | none | helicity H14–H17 |
| HL23–HL27 relative helicity | helicity/rho.i13 (tape snapshots copied by program) | none | helicity H18–H21 (H21 cross-version) |
| NR1–NR10 swirl ceiling | ns_review/ceiling.i13 and spike.i13 (tape snapshots copied by program; the spike is planted inside I-13) | none | ns_review N1–N5 |
| NR11–NR18 sign map | ns_review/signmap.i13 (tape snapshots 0 and 5 copied by program; the planted node is set inside I-13) | none | ns_review N6–N10 |
| NR19–NR28 origin of the negatives | ns_review/origin.i13 (tape snapshots 0..5 copied by program) | none | ns_review N11–N15 |
| NR29–NR38 outflow vs inflow | ns_review/psi0 (solver's own Poisson, two programs) and outflow.i13 (snapshots 0, 1 and psi copied by program) | none | ns_review N16–N20 |
| NR39–NR47 central / upwind / downwind | ns_review/upwind.i13 (snapshots 0, 1 and psi0 copied by program) | none | ns_review N21–N25 |
| NR48–NR55 page audit | ns_review/audit.out (headless-browser run of the mayhem pages, written by Python) and cunningham.i13 (constants typed from the page and first principles) | none | ns_review N26–N29 |
| NR56–NR63 page fixes | ns_review/fix.out (Node sweep of the patched page functions plus headless reruns, written by script) | none | ns_review N30–N31 |
| NR64–NR70 index lag | ns_review/check.out and check_kb.out (index_check.py over THE INDEX, world5/i13.json, page and seal lists; Python tooling) | none | ns_review N32–N35 |
| NR71–NR78 index rebuild | ns_review/rebuild.out, check_rebuilt*.out (generator, checker and headless load; tooling) | none | ns_review N36–N38 |
| NR79–NR86 seal registration | ns_review/register.out and check_reg.out (counts from _w5_register_seals.py runs incl. the tampered-seal copy, the checker and a headless load; tooling) | none | ns_review N39–N41 |
| LS1–LS16 leak scaling | leak_scale: gate.out (Python gate test), fine_*.i13 (init in I-13; arrays copied between programs), split_*.i13 (saved arrays copied by program) | none | leak_scale L1–L4 |

## Hand copies by program (2026-12-09, from `handcopy.py --report`; guard v4 refuses new unlisted ones)
Every typed decimal of 10+ digits on a scalar line of an evidence program, traced to a printed output. π, e, ln 2, √2 are exempt.
**Limit:** the scan can't see short rounded factors (BS24's 0.84, 0.98), which look like ordinary constants.
**Totals:** 111 typed values in 20 programs: 102 exact (one of them a regression target equal to its own output), 7 exact up to sign, **2 truncated** (frame5.i13 at the 17th significant digit, error ~2 × 10⁻¹⁸; peak75.i13 at 11 digits, error 2.5 × 10⁻¹²), 0 untraced.

| program | line | typed | traced to | status |
|---|---|---|---|---|
| `frac3_run.i13` (ball_speed) | 40 | 0.9291318779305948 | ball_speed/tape.out EP3 | exact |
| `frac3_run.i13` (ball_speed) | 41 | 2.348657225433704 | ball_speed/count_run.out EG3 | exact |
| `frame.i13` (ball_speed) | 56 | 0.6846107927679497 | ball_speed/speed.out U_FREE_SPACE | exact |
| `frame4.i13` (ball_speed) | 48 | 0.6846107927679497 | ball_speed/speed.out U_FREE_SPACE | exact |
| `frame4.i13` (ball_speed) | 49 | 0.6846107927679497 | ball_speed/speed.out U_FREE_SPACE | exact |
| `frame5.i13` (ball_speed) | 38 | 0.0080609733675733 | ball_speed/count_shift.out dP0_SHIFT | TRUNCATED (0.0080609733675733 vs -0.008060973367573276) |
| `frame5.i13` (ball_speed) | 38 | 0.1316854221524033 | ball_speed/count_run.out dP0_H | exact (as 0 − x) |
| `frame6.i13` (ball_speed) | 33 | 0.0197637257752598 | ball_speed/frac_run.out dP_FRAC8 | exact |
| `frame7.i13` (ball_speed) | 37 | 0.0078903222857372 | ball_speed/frac3_run.out dP3_RIM8 | exact (as 0 − x) |
| `frame7.i13` (ball_speed) | 37 | 0.0871749228509038 | ball_speed/frac3_run.out dP3_KB_CENTRE | exact (as 0 − x) |
| `tape.i13` (ball_speed) | 47 | 0.9291318779305948 | ball_speed/frac3_run.out EP3 | exact |
| `tape.i13` (ball_speed) | 94 | 0.6846107927679497 | ball_speed/speed.out U_FREE_SPACE | exact |
| `tape.i13` (ball_speed) | 95 | 0.5124372146509185 | ball_speed/frame.out V_K3_WALL1 | exact |
| `tape.i13` (ball_speed) | 95 | 0.5650260896007322 | ball_speed/frame7.out V_RIM | exact |
| `axis.i13` (circulation) | 41 | 0.9946727739430371 | circulation/budget.out AXIS_SHARE | exact |
| `axis.i13` (circulation) | 45 | 0.3035468567207591 | keep_spinning/core12.out SIGMA_BACK_0 | exact |
| `axis.i13` (circulation) | 45 | 0.4091823085979506 | keep_spinning/pair_anal.out R_BACK_0 | exact |
| `axis.i13` (circulation) | 46 | 0.2859464188393953 | keep_spinning/law.out SIGMA_20 | exact |
| `axis.i13` (circulation) | 46 | 0.4665704919417058 | keep_spinning/pair_anal.out R_LONE_END | exact |
| `axis.i13` (circulation) | 47 | 0.3035468567207591 | keep_spinning/core12.out SIGMA_BACK_0 | exact |
| `axis.i13` (circulation) | 47 | 0.4191574388288359 | keep_spinning/law.out R_CORE_0 | exact |
| `axis.i13` (circulation) | 48 | 0.2859464188393953 | keep_spinning/law.out SIGMA_20 | exact |
| `axis.i13` (circulation) | 48 | 0.403945340347695 | keep_spinning/law.out R_CORE_20 | exact |
| `budget.i13` (circulation) | 51 | 0.8421815574227769 | keep_spinning/rad12.out G_LONE_20_VS_0 | exact |
| `core12.i13` (keep_spinning) | 91 | 0.0004433953472781 | keep_spinning/rad12.out DRIFT_SE1 | exact |
| `core12.i13` (keep_spinning) | 92 | 0.0001956052837051 | keep_spinning/reg12.out FULL_SE2 | exact |
| `core12.i13` (keep_spinning) | 93 | 0.9583680523338424 | keep_spinning/reg12.out FULL_G_RATIO_20 | exact |
| `core75.i13` (keep_spinning) | 95 | 0.0000556153737234 | keep_spinning/heart75a.out P1_SE1 | exact |
| `core75.i13` (keep_spinning) | 96 | 0.0000606748866501 | keep_spinning/heart75a.out P1_SE2 | exact |
| `core75.i13` (keep_spinning) | 97 | 0.9910376317258048 | keep_spinning/rad75.out G_RATIO_20 | exact |
| `fix29.i13` (keep_spinning) | 3 | 0.4213882814626012 | keep_spinning/rad75.out G_PAIR_20_VS_0 | exact |
| `fix29.i13` (keep_spinning) | 4 | 0.4222427117853431 | keep_spinning/rad12.out G_PAIR_20_VS_0 | exact |
| `fix29.i13` (keep_spinning) | 7 | 0.8421815574227769 | circulation/budget.out GAMMA_20_VS_0 | exact |
| `heart12a.i13` (keep_spinning) | 89 | 0.0049606577629888 | keep_spinning/reg12.out FULL_DRIFT1 | exact |
| `heart12a.i13` (keep_spinning) | 90 | 0.0095704004679962 | keep_spinning/reg12.out FULL_DRIFT2 | exact |
| `heart12a.i13` (keep_spinning) | 92 | 9.427159189275901 | keep_spinning/reg12.out KB_MOVE2_IN_SE | exact |
| `heart75a.i13` (keep_spinning) | 88 | 0.0006097696553086 | keep_spinning/cen75.out CGR1 | exact |
| `heart75a.i13` (keep_spinning) | 89 | 0.0007781933679416 | keep_spinning/cen75.out CGR2 | exact |
| `heart_combine.i13` (keep_spinning) | 7 | 0.0001335457690589 | keep_spinning/heart75a.out P2_SE1 | exact |
| `heart_combine.i13` (keep_spinning) | 7 | 0.0002173847543657 | keep_spinning/heart75b.out P4_SE1 | exact |
| `heart_combine.i13` (keep_spinning) | 7 | 0.0019221287724297 | keep_spinning/heart75a.out P2_D1 | exact |
| `heart_combine.i13` (keep_spinning) | 7 | 0.0019738087095051 | keep_spinning/heart75b.out P4_D1 | exact |
| `heart_combine.i13` (keep_spinning) | 8 | 0.0001335457690589 | keep_spinning/heart75a.out P2_SE1 | exact |
| `heart_combine.i13` (keep_spinning) | 8 | 0.0002173847543657 | keep_spinning/heart75b.out P4_SE1 | exact |
| `heart_combine.i13` (keep_spinning) | 8 | 0.0019221287724297 | keep_spinning/heart75a.out P2_D1 | exact |
| `heart_combine.i13` (keep_spinning) | 8 | 0.0019738087095051 | keep_spinning/heart75b.out P4_D1 | exact |
| `heart_combine.i13` (keep_spinning) | 9 | 0.0000556153737234 | keep_spinning/heart75a.out P1_SE1 | exact |
| `heart_combine.i13` (keep_spinning) | 9 | 0.0002173847543657 | keep_spinning/heart75b.out P4_SE1 | exact |
| `heart_combine.i13` (keep_spinning) | 9 | 0.0006097696553086 | keep_spinning/heart75a.out P1_D1 | exact |
| `heart_combine.i13` (keep_spinning) | 9 | 0.0019738087095051 | keep_spinning/heart75b.out P4_D1 | exact |
| `heart_combine.i13` (keep_spinning) | 10 | 0.0002173847543657 | keep_spinning/heart75b.out P4_SE1 | exact |
| `heart_combine.i13` (keep_spinning) | 10 | 0.0019738087095051 | keep_spinning/heart75b.out P4_D1 | exact |
| `heart_combine.i13` (keep_spinning) | 11 | 0.0001335457690589 | keep_spinning/heart75a.out P2_SE1 | exact |
| `heart_combine.i13` (keep_spinning) | 11 | 0.0019221287724297 | keep_spinning/heart75a.out P2_D1 | exact |
| `heart_combine.i13` (keep_spinning) | 12 | 0.0000545799861247 | keep_spinning/heart75a.out P2_SE2 | exact |
| `heart_combine.i13` (keep_spinning) | 12 | 0.0001164177209320 | keep_spinning/heart75b.out P4_SE2 | exact |
| `heart_combine.i13` (keep_spinning) | 12 | 0.0036778088060050 | keep_spinning/heart75a.out P2_D2 | exact |
| `heart_combine.i13` (keep_spinning) | 12 | 0.0058579285655245 | keep_spinning/heart75b.out P4_D2 | exact |
| `heart_combine.i13` (keep_spinning) | 13 | 0.0000545799861247 | keep_spinning/heart75a.out P2_SE2 | exact |
| `heart_combine.i13` (keep_spinning) | 13 | 0.0001164177209320 | keep_spinning/heart75b.out P4_SE2 | exact |
| `heart_combine.i13` (keep_spinning) | 13 | 0.0036778088060050 | keep_spinning/heart75a.out P2_D2 | exact |
| `heart_combine.i13` (keep_spinning) | 13 | 0.0058579285655245 | keep_spinning/heart75b.out P4_D2 | exact |
| `heart_combine.i13` (keep_spinning) | 14 | 0.0000606748866501 | keep_spinning/heart75a.out P1_SE2 | exact |
| `heart_combine.i13` (keep_spinning) | 14 | 0.0001164177209320 | keep_spinning/heart75b.out P4_SE2 | exact |
| `heart_combine.i13` (keep_spinning) | 14 | 0.0007781933679416 | keep_spinning/heart75a.out P1_D2 | exact |
| `heart_combine.i13` (keep_spinning) | 14 | 0.0058579285655245 | keep_spinning/heart75b.out P4_D2 | exact |
| `heart_combine.i13` (keep_spinning) | 15 | 0.0001164177209320 | keep_spinning/heart75b.out P4_SE2 | exact |
| `heart_combine.i13` (keep_spinning) | 15 | 0.0058579285655245 | keep_spinning/heart75b.out P4_D2 | exact |
| `heart_combine.i13` (keep_spinning) | 16 | 0.0000545799861247 | keep_spinning/heart75a.out P2_SE2 | exact |
| `heart_combine.i13` (keep_spinning) | 16 | 0.0036778088060050 | keep_spinning/heart75a.out P2_D2 | exact |
| `heart_combine.i13` (keep_spinning) | 17 | 0.0012267510627926 | keep_spinning/heart12a.out P2_SE1 | exact |
| `heart_combine.i13` (keep_spinning) | 17 | 0.0018272286305958 | keep_spinning/heart12b.out P4_SE1 | exact |
| `heart_combine.i13` (keep_spinning) | 17 | 0.0021678880671259 | keep_spinning/heart12b.out P4_D1 | exact (as 0 − x) |
| `heart_combine.i13` (keep_spinning) | 17 | 0.0069280287702989 | keep_spinning/heart12a.out P2_D1 | exact |
| `heart_combine.i13` (keep_spinning) | 18 | 0.0012267510627926 | keep_spinning/heart12a.out P2_SE1 | exact |
| `heart_combine.i13` (keep_spinning) | 18 | 0.0018272286305958 | keep_spinning/heart12b.out P4_SE1 | exact |
| `heart_combine.i13` (keep_spinning) | 18 | 0.0021678880671259 | keep_spinning/heart12b.out P4_D1 | exact (as 0 − x) |
| `heart_combine.i13` (keep_spinning) | 18 | 0.0069280287702989 | keep_spinning/heart12a.out P2_D1 | exact |
| `heart_combine.i13` (keep_spinning) | 19 | 0.0004433953472781 | keep_spinning/rad12.out DRIFT_SE1 | exact |
| `heart_combine.i13` (keep_spinning) | 19 | 0.0018272286305958 | keep_spinning/heart12b.out P4_SE1 | exact |
| `heart_combine.i13` (keep_spinning) | 19 | 0.0021678880671259 | keep_spinning/heart12b.out P4_D1 | exact (as 0 − x) |
| `heart_combine.i13` (keep_spinning) | 19 | 0.0049606577629888 | keep_spinning/reg12.out FULL_DRIFT1 | exact |
| `heart_combine.i13` (keep_spinning) | 20 | 0.0018272286305958 | keep_spinning/heart12b.out P4_SE1 | exact |
| `heart_combine.i13` (keep_spinning) | 20 | 0.0021678880671259 | keep_spinning/heart12b.out P4_D1 | exact (as 0 − x) |
| `heart_combine.i13` (keep_spinning) | 21 | 0.0012267510627926 | keep_spinning/heart12a.out P2_SE1 | exact |
| `heart_combine.i13` (keep_spinning) | 21 | 0.0069280287702989 | keep_spinning/heart12a.out P2_D1 | exact |
| `heart_combine.i13` (keep_spinning) | 22 | 0.0005231313666308 | keep_spinning/heart12a.out P2_SE2 | exact |
| `heart_combine.i13` (keep_spinning) | 22 | 0.0011684417811973 | keep_spinning/heart12b.out P4_SE2 | exact |
| `heart_combine.i13` (keep_spinning) | 22 | 0.0246231930271075 | keep_spinning/heart12a.out P2_D2 | exact |
| `heart_combine.i13` (keep_spinning) | 22 | 0.0315013692320542 | keep_spinning/heart12b.out P4_D2 | exact |
| `heart_combine.i13` (keep_spinning) | 23 | 0.0005231313666308 | keep_spinning/heart12a.out P2_SE2 | exact |
| `heart_combine.i13` (keep_spinning) | 23 | 0.0011684417811973 | keep_spinning/heart12b.out P4_SE2 | exact |
| `heart_combine.i13` (keep_spinning) | 23 | 0.0246231930271075 | keep_spinning/heart12a.out P2_D2 | exact |
| `heart_combine.i13` (keep_spinning) | 23 | 0.0315013692320542 | keep_spinning/heart12b.out P4_D2 | exact |
| `heart_combine.i13` (keep_spinning) | 24 | 0.0001956052837051 | keep_spinning/reg12.out FULL_SE2 | exact |
| `heart_combine.i13` (keep_spinning) | 24 | 0.0011684417811973 | keep_spinning/heart12b.out P4_SE2 | exact |
| `heart_combine.i13` (keep_spinning) | 24 | 0.0095704004679962 | keep_spinning/reg12.out FULL_DRIFT2 | exact |
| `heart_combine.i13` (keep_spinning) | 24 | 0.0315013692320542 | keep_spinning/heart12b.out P4_D2 | exact |
| `heart_combine.i13` (keep_spinning) | 25 | 0.0011684417811973 | keep_spinning/heart12b.out P4_SE2 | exact |
| `heart_combine.i13` (keep_spinning) | 25 | 0.0315013692320542 | keep_spinning/heart12b.out P4_D2 | exact |
| `heart_combine.i13` (keep_spinning) | 26 | 0.0005231313666308 | keep_spinning/heart12a.out P2_SE2 | exact |
| `heart_combine.i13` (keep_spinning) | 26 | 0.0246231930271075 | keep_spinning/heart12a.out P2_D2 | exact |
| `laws.i13` (keep_spinning) | 6 | 0.5196572085423928 | keep_spinning/laws.out E0 | exact: equals its own printed E0 (a regression target from an earlier run) |
| `peak75.i13` (keep_spinning) | 42 | 0.44171969528 | keep_spinning/pair_anal.out V_LONE | TRUNCATED (0.44171969528 vs 0.4417196952824948) |
| `peak75.i13` (keep_spinning) | 53 | 0.5602965452108362 | keep_spinning/peak.out V_BACK_PEAK | exact |
| `peak75.i13` (keep_spinning) | 53 | 0.5701899628934595 | keep_spinning/peak.out V_FRONT_PEAK | exact |
| `peak75.i13` (keep_spinning) | 53 | 0.5870666853577073 | keep_spinning/even_anal.out V_LONE_PEAK | exact |
| `reg12.i13` (keep_spinning) | 63 | 0.0095704004679962 | keep_spinning/rad12.out DRIFT2 | exact |
| `reg12.i13` (keep_spinning) | 64 | 0.0001956052837051 | keep_spinning/rad12.out DRIFT_SE2 | exact |
| `soft2.i13` (keep_spinning) | 76 | 0.5870666853577073 | keep_spinning/even_anal.out V_LONE_PEAK | exact |
| `lean_run.i13` (sawtooth) | 77 | 0.6329457273693091 | sawtooth/phase.out LEAD_TREND_END_H | exact |
| `split_combine.i13` (leak_scale) | 1 | -0.0012966722178497686 | leak_scale/split_coarse.out FULLMIN | exact |
| `split_combine.i13` (leak_scale) | 2 | -0.000429847594800615 | leak_scale/split_fine.out FULLMIN | exact |
| `split_combine.i13` (leak_scale) | 3 | -0.005241619501341992 | leak_scale/split_coarse.out ADVMIN | exact |
| `split_combine.i13` (leak_scale) | 4 | -0.0036593452976401903 | leak_scale/split_fine.out ADVMIN | exact |
| `split_combine.i13` (leak_scale) | 5 | 0.09179819701764007 | leak_scale/split_coarse.out EDGEMEAN | exact |
| `split_combine.i13` (leak_scale) | 6 | 0.035693560165670504 | leak_scale/split_fine.out EDGEMEAN | exact |
| `split_combine.i13` (leak_scale) | 7 | 0.68966077609288 | leak_scale/split_coarse.out VSHARE | exact |
| `split_combine.i13` (leak_scale) | 8 | 0 | leak_scale/split_fine.out VSHARE | exact |
| NR87–NR94 front-door count | ns_review/frontdoor.out (counts from scratch runs of build.py unpatched, patched and known-bad, a one-span diff of the live index.html and a headless load; tooling) | none | ns_review N42–N44 |
| NR95–NR103 build drift | ns_review/drift.out (counts from scratch builds of build.py with and without its inputs, a template patch and a known-bad, _build_check.py exits, GitHub tree sizes; tooling) | none | ns_review N45–N47 |
| NR104–NR112 keeper pages | ns_review/keepers.out (counts from _build_check.py runs on ud0 main: clean, one changed character, one stray page; a fetch of the published front door; tooling) | none | ns_review N48–N52 |
| NR113–NR123 two totals | ns_review/counts.out (slug lists: build.py's ALL dumped by a scratch copy stopped after NS; the-index.html parsed by section; set differences; tooling) | none | ns_review N53–N56 |
| NR124–NR130 index links | ns_review/links.out (counts from _index_links_check.py on ud0 main: link resolution against git ls-tree names, plus a planted known-bad; tooling) | none | ns_review N57–N59 |
| NR131–NR144 repeated names | ns_review/shared.out (counts from grouping THE INDEX entries by name, section, title and resolved page; stewards separated; a planted known-bad; tooling) | none | ns_review N60–N66 |
| UO1–UO14 upwind accuracy | upwind_order: uo_*.i13 (manufactured solution, Heun, all arithmetic in I-13), combine.i13 (ratios of copied runner outputs) | none | upwind_order U1–U4 |
| `combine.i13` (upwind_order) | 2 | 0.027954994045304053 | upwind_order/uo_t0_64.out TRUNC | exact |
| `combine.i13` (upwind_order) | 3 | 0.007030214757175164 | upwind_order/uo_t0_128.out TRUNC | exact |
| `combine.i13` (upwind_order) | 4 | 0.5294544059390133 | upwind_order/uo_t1_64.out TRUNC | exact |
| `combine.i13` (upwind_order) | 5 | 0.2679269202345474 | upwind_order/uo_t1_128.out TRUNC | exact |
| `combine.i13` (upwind_order) | 6 | 0.2600819728101687 | upwind_order/uo_t2_64.out TRUNC | exact |
| `combine.i13` (upwind_order) | 7 | 0.13281162920765385 | upwind_order/uo_t2_128.out TRUNC | exact |
| `combine.i13` (upwind_order) | 8 | 0.08013244522926527 | upwind_order/uo_0_16c.out EMAX | exact |
| `combine.i13` (upwind_order) | 9 | 0.016905893892637025 | upwind_order/uo_0_32.out EMAX | exact |
| `combine.i13` (upwind_order) | 10 | 0.20498919697549414 | upwind_order/uo_1_16.out EMAX | exact |
| `combine.i13` (upwind_order) | 11 | 0.1264467483685261 | upwind_order/uo_1_32.out EMAX | exact |
| UO15–UO21 limiter | upwind_order v0+5: uo2_*.i13 (minmod MUSCL and Fromm, positivity mode; all arithmetic in I-13), combine2.i13 (ratios of copied runner outputs) | none | upwind_order U5–U6 |
| `combine2.i13` (upwind_order) | 2 | 0.4794322668903308 | upwind_order/uo2_m3_64_0.out TRUNC | exact |
| `combine2.i13` (upwind_order) | 3 | 0.20634593955548652 | upwind_order/uo2_m3_128_0.out TRUNC | exact |
| `combine2.i13` (upwind_order) | 4 | 0.005532999596987134 | upwind_order/uo2_m3_64_0.out TMS | exact |
| `combine2.i13` (upwind_order) | 5 | 0.0006305755666454607 | upwind_order/uo2_m3_128_0.out TMS | exact |
| `combine2.i13` (upwind_order) | 6 | 0.01398545409118736 | upwind_order/uo2_m4_64_0.out TRUNC | exact |
| `combine2.i13` (upwind_order) | 7 | 0.003493814795460526 | upwind_order/uo2_m4_128_0.out TRUNC | exact |
| UO22–UO29 launcher v0+2 | upwind_order/gate2_test.py (Python tooling test of launch.py's run classifier; four small I-13 programs, child processes), gate2_summary.out written from gate2.json; G5 reran leak_scale/gate_test.py | none | upwind_order U7 |
| UO30–UO40 2-D limiter stage | upwind_order/mm2d.i13 (one Euler stage of G from snapshot 0 with central, upwind, minmod and Fromm; snapshot and ψ copied as literals from keep_spinning/q_pair_L.json and ns_review/psi0.json, as in ns_review v0+5) | none | upwind_order U8–U10 |
| UO41–UO52 full swirl step | upwind_order/swirl1.py (wide.Sim's ψ solve and Heun stages copied; G advection central or minmod; snapshot 0 of keep_spinning/q_pair_L.json and stage arrays copied between programs), swirl1_e.py (ψ + esum of the minmod state) | none | upwind_order U11–U13 |
| `swE_e.i13` (upwind_order) | 81 | 0.504613579139483 | keep_spinning/q_pair_L.json E[1] | exact |
| UO53–UO66 three-step run | upwind_order/swirl3.py (steps 2–3 from v0+8's step-1 state; wide.Sim machinery copied; ψ of 2A reused from its first, aborted pass), sw3_scan.i13 (central's 21 stored snapshots copied as literals), sw3_egap.i13 (energies copied) | none | upwind_order U14–U16 |
| `sw3_egap.i13` (upwind_order) | 4 | 0.504613579139483 | keep_spinning/q_pair_L.json E[1] | exact |
| `sw3_egap.i13` (upwind_order) | 5 | 0.4916679522163659 | keep_spinning/q_pair_L.json E[2] | exact |
| `sw3_egap.i13` (upwind_order) | 6 | 0.4792952587128665 | keep_spinning/q_pair_L.json E[3] | exact |
| `sw3_egap.i13` (upwind_order) | 7 | 0.5025207159832409 | upwind_order/swE_e.out EM | exact |
| `sw3_egap.i13` (upwind_order) | 8 | 9.93754151230066 | upwind_order/sw3_st3A.out E | exact |
| `sw3_egap.i13` (upwind_order) | 9 | 0.4739396829073348 | upwind_order/sw3_efin.out EM | exact |
| UO67–UO74 ring under the limiter | upwind_order/ring3.i13 (keep_spinning/pair_anal.i13's sums/track copied unchanged; η of central snapshots 0–3 and of minmod states 0, 1, 3 copied as literal arrays) | none | upwind_order U17–U20 |
| UO75–UO77 closing check | upwind_order/summary_check.py (Python: each number in SUMMARY.md compared with the bound row it cites, at printed precision; three planted errors) | none | none |
| WL1–WL6 limiter switch | wide_limiter: w14.out (Python sha256 of wide.lib text against lib_hash_before.json; argument guards), wl.py (wide.Sim stage A off/on through launch.py; R, N copied into wl_*_cmp.i13 with upwind_order's stored arrays) | none | wide_limiter L1 |
| RS1–RS8 runner crash count | runner_steps: cargo build/test in a worktree off i13-h1.1 main, byte comparison against an unchanged main build, `i13 trace` of crash.i13, launch.py v0+3 classify with the new binary (s5.json); s.out written from those outputs | none | runner_steps L1–L2 |
| WL7–WL16 limiter on the fine grid | wide_limiter/fine_lim.i13 (leak_scale's stored fine start state and ψ copied as literals; central, minmod and Fromm in one stage), fine_dt.i13 (CMAX and VMAX copied) | none | wide_limiter L2–L6 |
| `fine_dt.i13` (wide_limiter) | 2 | 0.641577302843995 | wide_limiter/fine_lim.out CMAX | exact |
| `fine_dt.i13` (wide_limiter) | 3 | 0.2389333333333333 | wide_limiter/fine_lim.out VMAX | exact |
| WL17–WL23 margin in the switch | wide_limiter: m15.out (Python text checks), marg2.py (wide.lib(lim='minmod')'s marg() on leak_scale's stored fine state and ψ at DT 0.0166 and 0.02; a 3 × 8 Sim smoke stage through launch.py) | none | wide_limiter L7–L8 |
| NC1–NC44 closing status page | ns_close: status_build.py reads the five review threads' BOUND pages and every ledger .json in their folders (spent, replayed, unmeasured and estimate-leaving corrections) into status.i13 as literals; totals, splits and gaps summed in I-13 (status4.out); status_check.py checks STATUS.md's 38 citations | none | ns_close N1–N7 |
| `status.i13` (ns_close) | 61 | 16907004 | upwind_order/README.md line 374 (closing spend line) | exact |
| `status.i13` (ns_close) | 62 | 37029619 | ns_close/README.md v0 pre-registration, call C2 | exact |
| NC45–NC58 test-ledger flag | ns_close v0+1: launch.py v0+4 test=True tried on two throwaway ledgers (f1.out); sha256 of the 25 non-test ledgers before/after (f2.out); status_flag.py reads every ledger in the five review threads, splits by its "test" flag, sums in I-13 (flag_a.out; flag_kb.out with kb.json read as unflagged) | none | ns_close N8–N12 |
| `flag_a.i13` (ns_close) | 8 | 36854625 | ns_close/status4.out MEAS_ALL | exact |
| `flag_kb.i13` (ns_close) | 8 | 36854625 | ns_close/status4.out MEAS_ALL | exact |
| NC59–NC69 ledger rule | ns_close v0+2: ledger_guard.py (structural lint, no numbers computed) over the repo (g1) and over temp copies with one planted ledger each (g2 unflagged good.json copy, g3 new replayed ledger, g4 real crash estimate); g5 the real pre-commit hook end to end | none | ns_close N13–N15 |
| NC70–NC74 guard step 8 refusal | ns_close v0+3: bound_guard4.py run directly against HEAD 3d03c34, once with G3's ledger planted unstaged in wide_limiter/, once after removing it; printed lines and step counts copied into h.out | none | ns_close N16–N17 |
| FS1–FS15 full fine step | fine_step: fine_step.py (wide.lib(15, 64, lim='minmod') at DT 0.0166; stage A from leak_scale's stored fine_init/fine_inv; fresh psi at X1 and X2), kb_dt02 (marg at DT 0.02), diag/diag2/diag3 (energy split, viscous share, sign-corrected residual) | none | fine_step F1–F5 |
| `diag.i13` (fine_step) | 97 | 0.5583544251787753 | fine_step/stA.out E | exact |
| `diag.i13` (fine_step) | 98 | 0.5519150865649819 | fine_step/efin.out E2 | exact |
| `diag2.i13` (fine_step) | 96 | 0.5583544251787753 | fine_step/stA.out E | exact |
| `diag2.i13` (fine_step) | 97 | 0.5519150865649819 | fine_step/efin.out E2 | exact |
| `diag3.i13` (fine_step) | 3 | -1.1532708121246926 | fine_step/diag.out DE_PCT | exact |
| `diag3.i13` (fine_step) | 4 | 1.0956413083709922 | fine_step/diag2.out VISC_PCT | exact |
| `diag3.i13` (fine_step) | 7 | -0.8376133853993089 | fine_step/diag.out DM_PCT | exact |
| `diag3.i13` (fine_step) | 8 | -0.3156574267253863 | fine_step/diag.out DG_PCT | exact |
| FS16–FS30 central control | fine_step v0+1: c1_text.py (text checks); fine_central.py (wide.lib(15, 64, lim='central') full Heun step at DT 0.0166 from the stored start; fresh psi at X1 and X2; c_diag: energy change, dsm viscous share, residual, limiter cost) | none | fine_step F6–F10 |
| `c_diag.i13` (fine_step) | 81 | 0.5583544251787753 | fine_step/c_stA.out E | exact |
| `c_diag.i13` (fine_step) | 82 | 0.5522306907803407 | fine_step/c_efin.out E2 | exact |
| `c_diag.i13` (fine_step) | 83 | -0.05762950375370046 | fine_step/diag3.out NUM_PCT | exact |
| FS33–FS37 fine_step closing | fine_step v0+2: machina/closing_check.py (text check of the closing table against BOUND_t_fine_step.md; known-bad copy without FS29's reason); spend_sum.i13 (ledger totals summed in I-13) | none | fine_step F12 |
| `spend_sum.i13` (fine_step) | 2 | 16893446 | fine_step/fs_ledger.json spent | exact |
| `spend_sum.i13` (fine_step) | 3 | 16069745 | fine_step/fc_ledger.json spent (before the sum ran) | exact |
| SK1–SK36 exact self-coefficient | slope_k: sk.py (k and SC from the solver's own slopes at the 14 stored driven stage inputs; identity check at 8B; synthetic stencils); sk_id_scaled.i13 (SK3 scaled ×1e18 so a one-digit forgery is visible) | none | slope_k K1L–K3L |
| `sk_id_scaled.i13` (slope_k) | 2 | 0.000000000000000007806255641895632 | slope_k/sk_id.out MAXDIFF | exact |
| VM1–VM80 value margin | value_margin: vm.py (E/G of each Euler stage from the 14 stored driven stage inputs, before stepping; reproduction against stored X1 and 2·X_next − X; known-bad at 8B with ψ × 2 and the axial upwind cell zeroed); vm_tally.i13 (VM71: the 14 EDGE flags, 0/1, copied by script from vm_1..7.out) | HANDCOPY (VM71's 14 flags; tied back to the bound flags by link V1L). The scan programs vm_1.i13, vm_2.i13, vm_3.i13, vm_4.i13, vm_5.i13, vm_6.i13, vm_7.i13 pass the stored stage values (X1, or X_next and X) inline in the scan call; they are copied by script from ../driven/step*.json, as the X and P arrays are | value_margin V1L–V3L |
| HD1–HD61 headroom | headroom: hr.py (per node E(λ) = (G + DT·ν·e2) + λ·DT·madv from the 14 stored driven stage inputs; λ* the first zero; λ_c from the coefficient margin; 8B bracket at 1.01 and 0.99·λ* computed in the same program as λ*, no number copied) | DEFINITIONAL (HD15–HD28 equal value_margin's VM by the same arithmetic grouped differently; checked by links H1L–H14L) | headroom H1L–H16L |
| FT1–FT15 faster step | faster_step: fs.py (driven's library and stage text plus the slope_k, value_margin and headroom scan defs; ω and ψ of the 8A input scaled in-program by c·λ*(8A), λ* from hscan in the same program; ψ(X1) through driven's psi(); stage B with its own hscan) | none | faster_step T1L–T4L |
| SE1–SE14 step edge | step_edge: fe.py (faster_step's fs.py with stage B's scan removed; ω and ψ of the 8A input scaled in-program by c·λ*(8A); known-bad reruns stage B on faster_step's c = 1.05 stage-A output and ψ) | none | step_edge E1L–E5L |
| TN1–TN17 thin ring | thin_ring: tr.py (Gaussian ring set-up, ψ solve and one stage in I-13, minmod library, unforced); cmp.py writes tr_cmp.i13 (formula constants and comparisons in I-13; UG copied by script from tr_stage.out) | HANDCOPY (tr_cmp.i13's UG, from TN7; tied back by link R1L) | thin_ring R1L–R3L |
| TN18–TN29 thin ring, two more rings | thin_ring v0+1: tr.py with R, a and a tag from the command line; the Kelvin–Saffman value and RG computed in each stage program (no copy) | none | thin_ring R4L–R5L |
| TN30–TN44 thin ring, wall moved | thin_ring v0+2: tr.py with M as a 5th argument (same ring, same H); tr_fit.i13 fits ratio = RINF − C·wall^(−PW) through three points by bisection in I-13 | HANDCOPY (tr_fit.i13's three ratios, copied by script from tr_cmp.out and tr_stage_M20/M24.out; tied back by link R11L) | thin_ring R6L–R11L |
| CX1–CX18 cross check | cross_check: cx.py (2D: ns.lib unchanged, one Heun step of Taylor–Green and F in one program; swirl: wide.lib, radial eigenvector by inverse iteration in I-13, one Heun step split into stage A and stage B with ψ held at 0); cx_scaled.i13 scales four tiny values ×1e18 | HANDCOPY (cx_scaled.i13's four values, copied by script from cx_ns8, cx_ns16, cx_swB; tied back by links Q1L, Q5L–Q7L). The swirl stage-B programs cx_swB.i13, cx_swkbB.i13 read stage A's R1 and X1 as literals | cross_check Q1L–Q7L |
| TN45–TN57 thin ring ψ check | thin_ring v0+4: rq.py (filament-kernel quadrature of the Gaussian ring, 4 × 4 and 2 × 2 sub-points per cell, sc_shift's AGM with a convergence stop, tr.py's exponential; Legendre check and its known-bad); rq_fit.i13 fits the grid ψ at two nodes over three walls | HANDCOPY (rq_fit.i13's grid ψ values from tr_psi*.out p400/p16 and the quadrature values from rq_T1/T1s2/T2.out, copied by script; tied back by links R13L–R15L) | thin_ring R12L–R15L |
| TN58–TN70 thin ring u_z check | thin_ring v0+5: rv.py (rq.py's quadrature at T1 ± H/8, 4 × 4, and T2 ± H/8, ± H/16, 2 × 2); rv_cmp.i13 forms exact and grid u_z and fits the grid's over three walls | HANDCOPY (rv_cmp.i13's ψ values from rv_T1p/T1m/T2a/T2b.out and tr_psi*.out p464/p336/p80, copied by script; tied back by links R16L–R19L) | thin_ring R16L–R19L |
| TN71–TN80 thin ring unsettled start | thin_ring v0+6: ts.py drives ring_wide Sim (one minmod Heun step, then stage A) with every program on tr5_ledger; ts_cmp.i13 forms centroids, Γ and Kelvin–Saffman at a² = a₀² + 4νt | HANDCOPY (ts_cmp.i13's states from ts_X1/X2/X3.json, written by script from the stage outputs; tied back by links R20L–R21L) | thin_ring R20L–R21L |
| TN81–TN98 thin ring continuum speed | thin_ring v0+7: rk.py builds the filament-ring velocity kernel (K, E by rq.py's AGM), equal-mass core pieces, and the impulse-centroid speed per target range; rk_cmb.i13 sums the parts and forms the calls | HANDCOPY (rk_cmb.i13's NUM, NUMZ, DEN from rk_m*/rk_t*.out, copied by script; tied back by links R22L–R24L) | thin_ring R22L–R24L |
| TN84 Gaussian-core constant | thin_ring v0+7: rk_const.i13 forms −1/2 + (γ − ln 2)/2 with ln 2 computed in I-13 | TYPED CONSTANT (Euler–Mascheroni γ = 0.5772156649015329, typed; a mathematical constant, not a measured value) | thin_ring TN84 |
| TN99–TN107 thin ring calibration | thin_ring v0+8: rk.py parts t812a–e (thin ring, (8, 12)); rk_cmb8.i13 sums them with v0+7's stored parts and forms G1–G3, KB, R | HANDCOPY (rk_cmb8.i13's NUM, NUMZ, DEN from rk_m812*/rk_t612*/rk_t812*.out, copied by script; tied back by links R25L–R27L) | thin_ring R25L–R27L |
| TN108–TN123 self-push correction | thin_ring v0+9: rs.py sums each piece's thin-ring self-push m/(4πs)(ln(8s/r_p) − 1/4) per ring and cut; rs_cmb.i13 adds it to v0+7/v0+8's stored parts | HANDCOPY (rs_cmb.i13's NUM, DEN from rk_*.out and SC from rs_*.out, copied by script; tied back by links R28L–R30L) | thin_ring R28L–R30L |
| `rs_m612.i13` (thin_ring) | 43 | 0.00012340980408667962 | rk.py/rs.py generator: UL = 1/e⁹ computed in Python (the cut at 3a, u = e^(−9)); not re-derived in I-13 | GENERATOR CONSTANT |
| `rs_m612b.i13` (thin_ring) | 43 | 0.00012340980408667962 | same as rs_m612.i13 | GENERATOR CONSTANT |
| TN124–TN134 middle ring a/R 0.12 | thin_ring v0+10: rk.py parts q612a–c and rs.py sc q612 (a = 0.054); rs_cmb10.i13 combines them with v0+7/v0+9's stored parts | HANDCOPY (rs_cmb10.i13's NUM, DEN, SC from rk_q612*/rk_m*/rs_*.out, copied by script; tied back by links R31L–R33L) | thin_ring R31L–R33L |
| `rs_cmb10.i13` (thin_ring) | J1 line | 0.986 | v0+10 pre-registration: the prediction 1 − 0.0556/4, rounded, typed as the call | CALL CONSTANT |
| `rk_q612a.i13`, `rk_q612b.i13`, `rk_q612c.i13`, `rs_q612.i13`, `rs_cmb10.i13` and every earlier `rk_*`/`rs_*` program (thin_ring) | UL line | 0.00012340980408667962 | rk.py generator: UL = 1/e⁹ computed in Python | GENERATOR CONSTANT |
| TN135–TN145 fourth wall point | thin_ring v0+11: tr.py psi/stage at M = 26; tr_pred26.i13 evaluates v0+2's fit at 1.6875; tr_refit.i13 refits the three widest walls | HANDCOPY (tr_pred26.i13's PW, C, RINF from tr_fit.out; tr_refit.i13's R0–R3, PRED, CONT, G20, G26 from tr_fit/tr_stage_M20/M24/M26/tr_pred26/rs_cmb.out; all copied by script; tied back by links R34L–R36L) | thin_ring R34L–R36L |
| `tr_pred26.i13`, `tr_refit.i13` (thin_ring) | B1–B3 lines | 1.3125, 1.5625, 1.6875 | the walls (M+1)·H with H = 0.0625: exact binary fractions | EXACT |
| AF1–AF9 axial flow | axial_flow v0: af.py builds the swirl (puck or inverted) in I-13, one Euler stage prints the new spin, and the ψ program reads it back | HANDCOPY (af_psi_*.i13's N array from af_stage_*.out, copied by script; the mirror links A1L, A2L tie each pair) | axial_flow A1L–A2L |
| `af_sym.i13` (axial_flow) | 1–4 | UU, UD, VU, VD | af_psi_puck.out and af_psi_inv.out UZU, UZD, copied by script | exact |
| BC17–BC18 brace auditor | brace v0: bc_audit.i13 reads the honest run's record L0–L15 and its final error H0 | HANDCOPY (bc_audit.i13's LOG and HRUN from bc_run.out, copied by script; tied back by BC18, which demands exact equality) | brace BC18 |
| `bc_audit.i13` (brace) | LOG, HRUN lines | L0–L7, H0 | bc_run.out L0–L7, H0, copied by script | exact |
| BC20–BC28 brace separate rooms | brace v0+1: rooms.py runs a self program and a gate program per round; values pass between rooms as the runner printed them; rooms_check.i13 compares the records | HANDCOPY (rooms_check.i13's V0 from bc_run.out, HR/KR and reason/tamper logs from honest/ and kb5/gate_state.json, all copied by script; tied back by B6L, B7L) | brace B6L–B7L |
| `rooms_check.i13`, `honest/gate_*.i13`, `kb5/gate_*.i13`, `*/self_*.i13` (brace) | value lines | g, d, best, proposals, record entries | the previous room's output file, copied as text by rooms.py | exact |
| BC29–BC38 brace vault | brace v0+2: vault.py runs self and gate programs per round with the keeper's copy sealed in a separate git vault; vault_check.i13 compares the three runs' records and reason logs | HANDCOPY (vault_check.i13's V0 from bc_run.out and the records/logs from v2_*/gate_state.json, copied by script; tied back by B8L, B9L) | brace B8L–B9L |
| `vault_check.i13`, `v2_*/gate_*.i13`, `v2_*/self_*.i13` (brace) | value lines | records, g, d, best, proposals, sealed checksums | the previous room's output or the vault's seal.txt, copied as text by vault.py | exact |
| `reobserve/baseline.json` (reobserve) | baseline fingerprints | C6 blob d7ce2cc0…, C6 I-13 hash 215728729, C7 blob 1297e1e8… | typed from c6_record/obs_hash.txt and c6_record, c7_record observed.txt (this week's records); today's blobs typed from the GitHub connector's reply into observations.json | exact (string compare) |
| `reobserve/today/*.json`, `today/*.md` (reobserve) | fetched texts | the C6 record, the C7 README | written to disk from the connector's output, so whitespace is a transcription; RO1 matching 215728729 shows yesterday's and today's transcriptions agree, not that either is byte-exact to the blob | blob SHA is the primary check |
| `reobserve/today/c6_record_forged.json` (reobserve v0+2) | forged text | today's C6 record with byte 19 +4 ('0'→'4') and byte 79 -1 ('7'→'6') | decoded by script from fg_old.out FIRST = 9141 (pair 9 = digits 0 and 9; code 141 = +4/-1) and written by Python; FG4 confirms its old checksum in I-13 | exact |
| `reobserve/baseline_v2_poly.json` (reobserve v0+2) | poly baselines | C6 750264690 | copied from ph_files.out PH0; carried over as last week's value because `cmp` found today's text byte-identical to c6_record/record_fetched.json (a text check, not an I-13 run) | exact |
| `reobserve` run with POLYOUT=ph_files.out | poly fingerprints | PH0–PH2 | read from an earlier I-13 output instead of hashing again (saves ~0.26M); same texts, same order | exact |
| `reobserve/planted/chain_v1_planted.out` (reobserve v0+4) | planted text | close_audit/chain_v1.out with byte 11 +7 and byte 83 -1 | decoded by plant.py from sd_plant.out FIRST = 196171 and written by Python; SD5–SD8 check it in I-13 | exact |
| `SEAL_POLY.md` (reobserve v0+4) | polynomial seal values | S322, M04, M16, M45 | written by sd_emit.py from sd_emit.out (PH_ lines); checked back by sd_check.out DUALOK 4 | exact |
| `reobserve/Dual.lean` (reobserve v0+4) | typed constants | 21696425, 634578944, 851055887 | copied from sd_check.out (CK_X322, PH_X322) and sd_emit.out (PH_S322) | exact |
| `reobserve/sd_d3_oldcheck.out` (reobserve v0+4) | frozen checker output | CONFIRMED 1 | copied from machina/SEAL_check.out after `seal_check.py SEAL.md --only S322 --swap S322 planted` | exact |
| `precision/pa_src_sites.json` (precision v0) | factor bounds per product site | 321 residue-bounded sites, 7 RU | Python's residue analysis (scan_src.py) decides which factor is a residue and its bound; this is a judgment by a parser, not an I-13 computation. I-13 only multiplies the bounds and compares with 2^53 | AMBER for the classification, LIT for the comparison |
| `precision/Ceiling.lean` (precision v0) | typed constants | 94906266, 1000000006, 32767 | 94906266 from the pre-registration's arithmetic; each bound is checked inside Lean by `decide` | exact |
| `reobserve/baseline_v3_exact.json`, `baseline_next_exact.json` (reobserve v0+6) | exact baselines | C6 651558959, C7 801526543 | C6 copied from sd_polynew2.out PH_c6 (SD1); C7 from ro_classify_v3exact_hash.out PH_x2 (EX5), copied by script | exact |
| `reobserve/NoCancel.lean` (reobserve v0+6) | typed constant | 426376738 | copied from ex_sweep.out CHK60 (EX8); Lean recomputes it by `decide` | exact |
| `bkm/bkm.py` input states (bkm v0) | the 8 driven states | driven/step2A.json X, driven/step2..8.json X2 | read from JSON by Python and written into the I-13 program; the 7 joins were checked identical by a text comparison (each X2 = the next X) before pre-registration | exact |
| `bkm/bk2_cmp.i13` (bkm v0+2) | three peak values | WC 7.492196173617309, WF 7.667100615386269, WN 7.412668120883648 | copied by grids.py from bk2_coarse2.out and bk2_fine.out into the comparison program | exact |
| `bkm/bk3_cmp.i13` (bkm v0+4) | seven maxima | coarse and fine MS, MP, MZ; coarse KMZ | copied by comps.py from bk3_coarse.out and bk3_fine.out into the comparison program | exact |
| `bkm/bk3_unbound.json` (bkm v0+4) | three unbound values | coarse MS, GMS, GMZ | not bound as rows: 17 significant digits, whose last digit a one-digit forgery can't change (BK6's lesson); they stay in their .out files, which are sealed | n/a |
| `bkm/bk4_cmp.i13` (bkm v0+6) | maxima and r values | O/S MS, MP, MZ; ORS, ORZ (both grids) | copied by seam.py from bk4_coarse.out and bk4_fine.out into the comparison program | exact |
| `bkm/axis.py` (bkm v0+8) | two grid values | 5.806127019760168, 7.058457780066215 | typed from bk3_coarse.out MZ and bk3_fine.out MZ for the X0 check; X0C = X0F = 0 confirms the copy | exact |
| `bkm/bk5_ratio.i13` (bkm v0+8) | five values | ERRC, ERRF, AXF, WCOARSE, WFINEIN | copied by script from bk5_axis.out | exact |
| `bkm/bk5_axis.i13` (bkm v0+8) | two long decimals | 5.806127019760168, 7.058457780066215 | written by axis.py from bk3_coarse.out MZ and bk3_fine.out MZ (X0 check; X0C = X0F = 0) | exact |
| `bkm/bk5_permille.i13` (bkm v0+8) | four values | RATIO, UNDERC, UNDERF, GAPKB | copied by script from bk5_ratio.out and bk5_axis.out, floored to per mille in I-13 so the bound rows are integers the guard can forge | exact |
| `bkm/bk6_axis.i13` (bkm v0+10) | two long decimals | 7.492196173617309, 7.667100615386269 | written by axislimit.py from bk2_coarse2.out W and bk2_fine.out W (the grids' total peaks, for A2b) | exact |
| `bkm/bk6_ratio.i13` (bkm v0+10) | six values | EONEC_PPM, EONEF_PPM, ETWOC_PPM, ETWOF_PPM, ONEC, INF | copied by script from bk6_axis.out | exact |
| `bkm/bk7_refine.i13` (bkm v0+12) | typed values | 7.667100615386269 (bk2_fine.out W); PEAKKB 7.448481497610767, PS1 0.5700000000000001, PZ1 1 (bk7_scan.out) | written by peak.py: the grid's fine total peak for C1/C2, the known-bad's peak, and the refine window's centre | exact |
| `bkm/bk8_corr.i13` (bkm v0+14) | eight typed peaks | W0–W7 | copied by corrected.py from bk_run.out (bkm v0, the same 8 states and formula) | exact |
| `bkm/corrected.py` three-node coefficients (bkm v0+14) | 3/2, −3/20, 1/90 | a·H² from G at H, 2H, 3H | derived by Cramer's rule in exact fractions (Python, a formula derivation); checked in I-13 by exact recovery of a from a polynomial (T = 1, TESTERR = 0) | exact |
| `toolfix/f1.out`, `f2.out`, `f4.out` (toolfix v0+1) | exit codes and counts | DIRECT_EXIT, PIPEFAIL_EXIT, TEE_EXIT_WITHOUT_PIPEFAIL; BODY_IN, AUTO_N, PAGE_SAYS, TAKEN_EXIT; KB_EXIT, PICTURES, PICTURES_REFUSED | written by printf from the shell's $? and loop counters right after each command ran (f2's AUTO_N and TAKEN_EXIT transcribed from mkad's printed file name and REFUSED line in the same session) | exact |
| `SEAL_POLY.md` M16 (toolfix v0+1) | polynomial seal | 176275667 | re-emitted from tf_m16.out PH_M16 (bound_guard4.py changed); tf_dual.out DUALOK 4 checks it | exact |
| `axiswin/aw_pm.i13` (axiswin v0) | ratios, gains, errors | RATIO, GAIN, AXERR for K = 3..6 | copied by script from aw_k3..aw_k6.out, floored to per mille / per million in I-13 | exact |

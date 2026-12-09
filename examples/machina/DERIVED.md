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

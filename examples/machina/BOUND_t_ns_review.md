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
<!-- ROWS -->
NR11 | ns_review v0+2: nodes with G < 0 at snapshot 5 (of 224) | ../ns_review/signmap.out | NNEG | dg | 38 | LIT | ns_review v0+2
NR12 | ns_review v0+2 E1: of those, nodes farther than 2 cells from the ball (inside = G > 1e-3 max) | ../ns_review/signmap.out | NOUT | dg | 24 | DEAD | ns_review v0+2
NR13 | ns_review v0+2 E2: G < 0 nodes on the wall row | ../ns_review/signmap.out | NWALL | dg | 7 | DEAD | ns_review v0+2
NR14 | ns_review v0+2 E3: distance of the most negative node from the ball (cells) | ../ns_review/signmap.out | DMIN | dg | 1 | LIT | ns_review v0+2
NR15 | ns_review v0+2 E4: periodic j offset of the most negative node from max G (negative = behind) | ../ns_review/signmap.out | DJ | dg | -5 | DEAD | ns_review v0+2
NR16 | ns_review v0+2 E5: G < 0 nodes at snapshot 0 (control) | ../ns_review/signmap.out | NNEG0 | dg | 0 | LIT | ns_review v0+2
NR17 | ns_review v0+2 E6: eta relative undershoot min/max at snapshot 5 (G's is -0.0099) | ../ns_review/signmap.out | REL_E | dg | -0.0405 | LIT | ns_review v0+2
NR18 | ns_review v0+2 E7: known-bad, planted axis node, outside-band count | ../ns_review/signmap.out | KB_NOUT | dg | 25 | LIT | ns_review v0+2
<!-- /ROWS -->
<!-- ROWS -->
NR19 | ns_review v0+3 D5: rows whose snapshot-0 support is one unbroken run of j (or empty), of 7 | ../ns_review/origin.out | CONTIG | dg | 7 | LIT | ns_review v0+3
NR20 | ns_review v0+3 D0: nonzero-G nodes beyond Chebyshev 2n of the snapshot-0 support, snapshot 5 | ../ns_review/origin.out | VIOL_5 | dg | 0 | LIT | ns_review v0+3
NR21 | ns_review v0+3 D0b: farthest nonzero-G node at snapshot 5 (cells; 2n = 10) | ../ns_review/origin.out | DMAX_5 | dg | 10 | LIT | ns_review v0+3
NR22 | ns_review v0+3 D1: G < 0 nodes at snapshot 1 that no edge can reach (reach 2) | ../ns_review/origin.out | NE_1 | dg | 0 | LIT | ns_review v0+3
NR23 | ns_review v0+3 D2: first snapshot with a front-only negative | ../ns_review/origin.out | FIRST_F | dg | 2 | LIT | ns_review v0+3
NR24 | ns_review v0+3 D2: first snapshot with a rear-only negative | ../ns_review/origin.out | FIRST_R | dg | 1 | LIT | ns_review v0+3
NR25 | ns_review v0+3 D3: rear-only negatives at snapshot 5 (called 37) | ../ns_review/origin.out | RO_5 | dg | 34 | DEAD | ns_review v0+3
NR26 | ns_review v0+3 D3: front-only negatives at snapshot 5 (called 1) | ../ns_review/origin.out | FO_5 | dg | 1 | LIT | ns_review v0+3
NR27 | ns_review v0+3 D4: known-bad, reach n instead of 2n, unreachable negatives at snapshot 3 | ../ns_review/origin.out | KNE_3 | dg | 13 | LIT | ns_review v0+3
NR28 | ns_review v0+3: negatives at snapshot 5 reachable from both edges | ../ns_review/origin.out | BO_5 | dg | 3 | LIT | ns_review v0+3
<!-- /ROWS -->
<!-- ROWS -->
NR29 | ns_review v0+4: velocity sign calibration (1 = psi_s/s points along travel on the axis inside the ball) | ../ns_review/outflow.out | SGN | dg | 1 | LIT | ns_review v0+4
NR30 | ns_review v0+4 O3: share of support-edge nodes with lab-frame outflow (u.n > 0) | ../ns_review/outflow.out | OUTSHARE | dg | 0.545 | LIT | ns_review v0+4
NR31 | ns_review v0+4 O6: share of front-half edge nodes with outflow (material surface check) | ../ns_review/outflow.out | FRONTOUT | dg | 1 | LIT | ns_review v0+4
NR32 | ns_review v0+4 O1: step-1 negatives adjacent to an outflow edge node (brief: all 11) | ../ns_review/outflow.out | ADJOUT | dg | 0 | DEAD | ns_review v0+4
NR33 | ns_review v0+4 O1b: step-1 negatives whose nearest edge is outflow only (brief: all 11) | ../ns_review/outflow.out | OUTONLY | dg | 0 | DEAD | ns_review v0+4
NR34 | ns_review v0+4 O4: step-1 negatives whose nearest edge is inflow only (counter-call: at least 9) | ../ns_review/outflow.out | INONLY | dg | 11 | LIT | ns_review v0+4
NR35 | ns_review v0+4 O2: the step-1 'both' node adjacent to outflow (brief: 1) | ../ns_review/outflow.out | BOTHNODE_ADJOUT | dg | 0 | DEAD | ns_review v0+4
NR36 | ns_review v0+4 O5: distance-1 negatives whose stage-1 advective push is negative and beats viscosity | ../ns_review/outflow.out | ADVWIN | dg | 7 | LIT | ns_review v0+4
NR37 | ns_review v0+4 KB: sign of u flipped, outflow-only count (must equal the true inflow-only count) | ../ns_review/outflow.out | KB_OUTONLY | dg | 11 | LIT | ns_review v0+4
NR38 | ns_review v0+4: step-1 negatives found | ../ns_review/outflow.out | NNEG1 | dg | 11 | LIT | ns_review v0+4
<!-- /ROWS -->
<!-- ROWS -->
NR39 | ns_review v0+5 U1: negatives after one central (Arakawa) Euler stage from snapshot 0 | ../ns_review/upwind.out | NC | dg | 7 | LIT | ns_review v0+5
NR40 | ns_review v0+5 U1: of those, members of the tape's distance-1 step-1 negative set (7) | ../ns_review/upwind.out | MATCH | dg | 7 | LIT | ns_review v0+5
NR41 | ns_review v0+5 U2: negatives after one upwind Euler stage | ../ns_review/upwind.out | NU | dg | 0 | LIT | ns_review v0+5
NR42 | ns_review v0+5 U2m: smallest upwind centre weight over all nodes (>= 0 guarantees positivity) | ../ns_review/upwind.out | MARGIN | dg | 0.3255 | LIT | ns_review v0+5
NR43 | ns_review v0+5: largest Courant number, (abs u_s + abs u_z) DT / H | ../ns_review/upwind.out | CMAX | dg | 0.555 | LIT | ns_review v0+5
NR44 | ns_review v0+5 U3 (brief): negatives after one downwind Euler stage (called more than 7) | ../ns_review/upwind.out | ND | dg | 6 | DEAD | ns_review v0+5
NR45 | ns_review v0+5 U3d: deepest G after one downwind stage (central's is -0.0013) | ../ns_review/upwind.out | MIND | dg | -0.00643 | LIT | ns_review v0+5
NR46 | ns_review v0+5 U4: central negatives touching the ball only diagonally | ../ns_review/upwind.out | DIAG | dg | 3 | LIT | ns_review v0+5
NR47 | ns_review v0+5: downwind negatives that central does not make | ../ns_review/upwind.out | DOWN_NEW | dg | 2 | LIT | ns_review v0+5
<!-- /ROWS -->
<!-- ROWS -->
NR48 | ns_review v0+6 M1: Navier-Stokes sheets whose self-check passed as written (headless browser) | ../ns_review/audit.out | NS_PASS | dg | 14 | LIT | ns_review v0+6
NR49 | ns_review v0+6 M2: Stokes pages (24 + index) whose fact check passed as written (headless browser) | ../ns_review/audit.out | ST_PASS | dg | 25 | LIT | ns_review v0+6
NR50 | ns_review v0+6 M4: tampered Taylor-Green claim (rate 1) fails visibly | ../ns_review/audit.out | KB_NS_FAIL | dg | 1 | LIT | ns_review v0+6
NR51 | ns_review v0+6 M4: tampered Stokes drag value fails visibly | ../ns_review/audit.out | KB_ST_FAIL | dg | 1 | LIT | ns_review v0+6
NR52 | ns_review v0+6 M3: Millikan page terminal speed reproduced, plain Stokes drag (um/s) | ../ns_review/cunningham.out | VT_PAGE | dg | 108.40 | LIT | ns_review v0+6
NR53 | ns_review v0+6 M3: slip (Cunningham) factor at R = 1 um in air, not on the page | ../ns_review/cunningham.out | CUNN | dg | 1.0855 | LIT | ns_review v0+6
NR54 | ns_review v0+6 M3: slip-corrected terminal speed (um/s) | ../ns_review/cunningham.out | VT_CORR | dg | 117.66 | LIT | ns_review v0+6
NR55 | ns_review v0+6: control, the exponential series gives e | ../ns_review/cunningham.out | E1 | dg | 2.718281828459 | LIT | ns_review v0+6
<!-- /ROWS -->
<!-- ROWS -->
NR56 | ns_review v0+7 P1: false alarms in the patched pipe page over all slider settings (Node sweep) | ../ns_review/fix.out | FALSE_ALARMS | dg | 0 | LIT | ns_review v0+7
NR57 | ns_review v0+7 P1: slider settings swept | ../ns_review/fix.out | SWEEP_N | dg | 20280 | LIT | ns_review v0+7
NR58 | ns_review v0+7 P2: largest tolerance over the sliders over the smallest tampered residual | ../ns_review/fix.out | TOL_OVER_MIN_TAMPER | dg | 0.00000008 | LIT | ns_review v0+7
NR59 | ns_review v0+7 P3: original page at mu 0.15, G 3.4, H 1.4 shows the false alarm (headless) | ../ns_review/fix.out | ORIG_WORST_SETTING_ALARM | dg | 1 | LIT | ns_review v0+7
NR60 | ns_review v0+7 P3: patched page at the same setting (headless) | ../ns_review/fix.out | PATCHED_WORST_SETTING_ALARM | dg | 0 | LIT | ns_review v0+7
NR61 | ns_review v0+7 P3: patched page tamper turns the witness red (headless) | ../ns_review/fix.out | PATCHED_TAMPER_RED | dg | 1 | LIT | ns_review v0+7
NR62 | ns_review v0+7 P4/P6: patched Millikan page passes with its seal recomputed (headless) | ../ns_review/fix.out | MILLIKAN_PATCHED_LIT | dg | 1 | LIT | ns_review v0+7
NR63 | ns_review v0+7 P5: Millikan copy expecting C = 1.10 fails (headless) | ../ns_review/fix.out | MILLIKAN_KB_FAIL | dg | 1 | LIT | ns_review v0+7
<!-- /ROWS -->
<!-- ROWS -->
NR64 | ns_review v0+8 I1: share of World V registry spheres that THE INDEX lists, percent (checker) | ../ns_review/check.out | LISTED_SHARE_PCT | dg | 4.85 | LIT | ns_review v0+8
NR65 | ns_review v0+8: World V registry spheres not listed in THE INDEX (checker) | ../ns_review/check.out | REG_UNLISTED | dg | 608 | LIT | ns_review v0+8
NR66 | ns_review v0+8 I2: Stokes-set pages present in the World V registry, of 14 (checker) | ../ns_review/check.out | STOKES_IN_REG | dg | 0 | LIT | ns_review v0+8
NR67 | ns_review v0+8 I3: the registry's own counts.spheres field (its list has 639) | ../ns_review/check.out | REGISTRY_COUNTS_SPHERES | dg | 163 | LIT | ns_review v0+8
NR68 | ns_review v0+8 I4 known-bad: unlisted count after removing one listed entry from a copy (checker) | ../ns_review/check_kb.out | REG_UNLISTED | dg | 609 | LIT | ns_review v0+8
NR69 | ns_review v0+8 I5: THE INDEX World V entries absent from the registry (checker) | ../ns_review/check.out | LISTED_NOT_IN_REG | dg | 0 | LIT | ns_review v0+8
NR70 | ns_review v0+8: World V pages not in the registry (checker) | ../ns_review/check.out | PAGES_NOT_IN_REG | dg | 446 | LIT | ns_review v0+8
<!-- /ROWS -->
<!-- ROWS -->
NR71 | ns_review v0+9 X1: generator fed the first 31 register entries reproduces the old index byte for byte | ../ns_review/rebuild.out | CONTROL_BYTE_EXACT | dg | 1 | LIT | ns_review v0+9
NR72 | ns_review v0+9 X2: registered but unlisted after the rebuild (checker) | ../ns_review/check_rebuilt.out | REG_UNLISTED | dg | 0 | LIT | ns_review v0+9
NR73 | ns_review v0+9 X2: strays after the rebuild (checker) | ../ns_review/check_rebuilt.out | LISTED_NOT_IN_REG | dg | 0 | LIT | ns_review v0+9
NR74 | ns_review v0+9 X3 known-bad: unlisted in a rebuilt copy with one entry removed (checker) | ../ns_review/check_rebuilt_kb.out | REG_UNLISTED | dg | 1 | LIT | ns_review v0+9
NR75 | ns_review v0+9 X4: live item count of the rebuilt index, headless (spheres + 8 stewards) | ../ns_review/rebuild.out | LIVE_ITEMS_REBUILT | dg | 4797 | LIT | ns_review v0+9
NR76 | ns_review v0+9 X4: live item count of the old index, headless | ../ns_review/rebuild.out | LIVE_ITEMS_ORIGINAL | dg | 4189 | LIT | ns_review v0+9
NR77 | ns_review v0+9 X5: World V pages still outside the register (unchanged) | ../ns_review/check_rebuilt.out | PAGES_NOT_IN_REG | dg | 446 | LIT | ns_review v0+9
NR78 | ns_review v0+9: rerun of the generator on the rebuilt index changes nothing | ../ns_review/rebuild.out | RERUN_IDEMPOTENT | dg | 1 | LIT | ns_review v0+9
<!-- /ROWS -->
<!-- ROWS -->
NR79 | ns_review v0+10 R1 control: World V seals that reproduce as sha256 of name, slug and blurb, of 444 (run before the block, disclosed) | ../ns_review/register.out | SEALS_REPRODUCED | dg | 444 | LIT | ns_review v0+10
NR80 | ns_review v0+10 R2 known-bad: tampered seals excluded by the registration script | ../ns_review/register.out | KB_TAMPERED_EXCLUDED | dg | 1 | LIT | ns_review v0+10
NR81 | ns_review v0+10 R7: existing register entries unchanged field by field, of 639 | ../ns_review/register.out | EXISTING_UNCHANGED | dg | 639 | LIT | ns_review v0+10
NR82 | ns_review v0+10 R3: registered but unlisted after the rebuild (checker) | ../ns_review/check_reg.out | REG_UNLISTED | dg | 0 | LIT | ns_review v0+10
NR83 | ns_review v0+10 R3: World V pages still unregistered (no seal) | ../ns_review/check_reg.out | PAGES_NOT_IN_REG | dg | 2 | LIT | ns_review v0+10
NR84 | ns_review v0+10 R4: Navier-Stokes pages now in THE INDEX, of 14 | ../ns_review/check_reg.out | STOKES_IN_INDEX | dg | 14 | LIT | ns_review v0+10
NR85 | ns_review v0+10 R6: live item count of the rebuilt index, headless | ../ns_review/register.out | LIVE_ITEMS | dg | 5241 | LIT | ns_review v0+10
NR86 | ns_review v0+10 R5: generator control still byte-exact after the new-room extension | ../ns_review/register.out | CONTROL_BYTE_EXACT | dg | 1 | LIT | ns_review v0+10
NR87 | ns_review v0+11 F1: spans changed in the live front door | ../ns_review/frontdoor.out | FD_SPANS_CHANGED | dg | 1 | LIT | ns_review v0+11
NR88 | ns_review v0+11 F1: front-door count after the edit | ../ns_review/frontdoor.out | FD_NEW | dg | 5233 | LIT | ns_review v0+11
NR89 | ns_review v0+11 F1: THE INDEX total it must equal | ../ns_review/frontdoor.out | INDEX_TOTAL | dg | 5233 | LIT | ns_review v0+11
NR90 | ns_review v0+11 F2: patched build.py equals the unpatched build except the one span | ../ns_review/frontdoor.out | PATCHED_BUILD_EQ_EXCEPT_SPAN | dg | 1 | LIT | ns_review v0+11
NR91 | ns_review v0+11 F3 known-bad: exit code of build.py with the total line removed | ../ns_review/frontdoor.out | KB_EXIT | dg | 1 | LIT | ns_review v0+11
NR92 | ns_review v0+11 F3 known-bad: index.html files written by the failing build | ../ns_review/frontdoor.out | KB_INDEX_WRITTEN | dg | 0 | LIT | ns_review v0+11
NR93 | ns_review v0+11 F4: page errors on a headless load of the edited front door | ../ns_review/frontdoor.out | PAGE_ERRORS | dg | 0 | LIT | ns_review v0+11
NR94 | ns_review v0+11 found while pricing: key-row links on the live page that build.py does not write | ../ns_review/frontdoor.out | BUILD_DRIFT_LINKS | dg | 5 | LIT | ns_review v0+11
NR95 | ns_review v0+12 correction: unified-diff lines between a scratch build without inputs and the live page | ../ns_review/drift.out | DIFF_LINES_NO_INPUTS | dg | 1018 | LIT | ns_review v0+12
NR96 | ns_review v0+12 inputs the build needs at the repo root (from tree sizes) | ../ns_review/drift.out | INPUT_FILES | dg | 42 | LIT | ns_review v0+12
NR97 | ns_review v0+12 D1: differences left with inputs present (5 links and the date) | ../ns_review/drift.out | D1_HUNKS | dg | 2 | LIT | ns_review v0+12
NR98 | ns_review v0+12 D2: differences left after the template patch (the date only) | ../ns_review/drift.out | D2_HUNKS | dg | 1 | LIT | ns_review v0+12
NR99 | ns_review v0+12 D3 known-bad: differences with one link dropped from the template | ../ns_review/drift.out | KB_HUNKS | dg | 2 | LIT | ns_review v0+12
NR100 | ns_review v0+12 D3 known-bad: exit of _build_check.py with one link dropped | ../ns_review/drift.out | KB_CHECK_EXIT | dg | 1 | LIT | ns_review v0+12
NR101 | ns_review v0+12 _build_check.py exit on the patched template | ../ns_review/drift.out | GOOD_CHECK_EXIT | dg | 0 | LIT | ns_review v0+12
NR102 | ns_review v0+12 D4: keepers.html differences (the date only) | ../ns_review/drift.out | KEEPERS_HUNKS | dg | 1 | LIT | ns_review v0+12
NR103 | ns_review v0+12 D4: corpus.json differences | ../ns_review/drift.out | CORPUS_HUNKS | dg | 0 | LIT | ns_review v0+12
NR104 | ns_review v0+13 K1: outputs that match a scratch rebuild on main | ../ns_review/keepers.out | OUTPUTS_MATCH | dg | 67 | LIT | ns_review v0+13
NR105 | ns_review v0+13 K1: outputs compared (3 root pages + 64 keeper pages) | ../ns_review/keepers.out | OUTPUTS_COMPARED | dg | 67 | LIT | ns_review v0+13
NR106 | ns_review v0+13 K1: checker exit on main | ../ns_review/keepers.out | K1_EXIT | dg | 0 | LIT | ns_review v0+13
NR107 | ns_review v0+13 K4: keeper pages live in d/ | ../ns_review/keepers.out | LIVE_D | dg | 64 | LIT | ns_review v0+13
NR108 | ns_review v0+13 K4: keeper pages the build writes | ../ns_review/keepers.out | BUILT_D | dg | 64 | LIT | ns_review v0+13
NR109 | ns_review v0+13 K3 known-bad: checker exit with one character changed in one keeper page | ../ns_review/keepers.out | K3_EXIT | dg | 1 | LIT | ns_review v0+13
NR110 | ns_review v0+13 K3 known-bad: outputs still matching (one named page fails) | ../ns_review/keepers.out | K3_MATCH | dg | 66 | LIT | ns_review v0+13
NR111 | ns_review v0+13 K4 known-bad: checker exit with a stray page in d/ | ../ns_review/keepers.out | ORPHAN_EXIT | dg | 1 | LIT | ns_review v0+13
NR112 | ns_review v0+13 the published front door after the merges shows this INDEX count | ../ns_review/keepers.out | PAGES_INDEX_COUNT | dg | 5233 | LIT | ns_review v0+13
NR113 | ns_review v0+14 build.py NS: slugs in ALL | ../ns_review/counts.out | ALL_SLUGS | dg | 2049 | LIT | ns_review v0+14
NR114 | ns_review v0+14 THE INDEX section THE CORPUS (World I) spheres | ../ns_review/counts.out | CORPUS | dg | 2049 | LIT | ns_review v0+14
NR115 | ns_review v0+14 THE INDEX section THE FOLD spheres | ../ns_review/counts.out | FOLD | dg | 2048 | LIT | ns_review v0+14
NR116 | ns_review v0+14 THE INDEX section THE HALLWAY spheres (stewards excluded) | ../ns_review/counts.out | HALLWAY | dg | 0 | LIT | ns_review v0+14
NR117 | ns_review v0+14 THE INDEX section SONIA spheres | ../ns_review/counts.out | SONIA | dg | 53 | LIT | ns_review v0+14
NR118 | ns_review v0+14 THE INDEX section SONNY 5 spheres | ../ns_review/counts.out | SONNY5 | dg | 1083 | LIT | ns_review v0+14
NR119 | ns_review v0+14 THE INDEX stewards | ../ns_review/counts.out | STEWARDS | dg | 8 | LIT | ns_review v0+14
NR120 | ns_review v0+14 C1 exact case: build slugs not in THE INDEX (Akasha, The-Garden) | ../ns_review/counts.out | BUILD_ONLY_EXACT | dg | 2 | LIT | ns_review v0+14
NR121 | ns_review v0+14 C1 case-folded: build slugs not in THE INDEX | ../ns_review/counts.out | BUILD_ONLY_FOLDED | dg | 0 | LIT | ns_review v0+14
NR122 | ns_review v0+14 THE INDEX data-s strings with any uppercase | ../ns_review/counts.out | UPPER_DATA_S | dg | 0 | LIT | ns_review v0+14
NR123 | ns_review v0+14 C4 known-bad: build-only slugs with one made-up slug added | ../ns_review/counts.out | KB_BUILD_ONLY | dg | 1 | LIT | ns_review v0+14
NR124 | ns_review v0+15 THE INDEX links in total | ../ns_review/links.out | LINKS_TOTAL | dg | 5389 | LIT | ns_review v0+15
NR125 | ns_review v0+15 links into this site (checked) | ../ns_review/links.out | LINKS_SITE | dg | 3340 | LIT | ns_review v0+15
NR126 | ns_review v0+15 links to other repos (counted not checked) | ../ns_review/links.out | LINKS_ELSEWHERE | dg | 2049 | LIT | ns_review v0+15
NR127 | ns_review v0+15 L1: site links that name no file in the main tree | ../ns_review/links.out | UNRESOLVED | dg | 0 | LIT | ns_review v0+15
NR128 | ns_review v0+15 L2: the two flagged entries that resolve to real pages | ../ns_review/links.out | FLAGGED_RESOLVED | dg | 2 | LIT | ns_review v0+15
NR129 | ns_review v0+15 L3 known-bad: unresolved with one planted world2/../x.html link | ../ns_review/links.out | KB_UNRESOLVED | dg | 1 | LIT | ns_review v0+15
NR130 | ns_review v0+15 L3 known-bad: checker exit | ../ns_review/links.out | KB_EXIT | dg | 1 | LIT | ns_review v0+15
NR131 | ns_review v0+16 names THE INDEX lists more than once (incl. the stewards' word 'the') | ../ns_review/shared.out | REP_NAMES_ALL | dg | 414 | LIT | ns_review v0+16
NR132 | ns_review v0+16 repeated names among spheres only | ../ns_review/shared.out | REP_SPHERE_NAMES | dg | 413 | LIT | ns_review v0+16
NR133 | ns_review v0+16 entries carrying those sphere names | ../ns_review/shared.out | REP_SPHERE_ENTRIES | dg | 867 | LIT | ns_review v0+16
NR134 | ns_review v0+16 T1 sphere names listed exactly twice | ../ns_review/shared.out | SPHERE_PAIRS | dg | 372 | LIT | ns_review v0+16
NR135 | ns_review v0+16 T1 sphere names listed three times (I x FOLD x V) | ../ns_review/shared.out | SPHERE_TRIPLES | dg | 41 | LIT | ns_review v0+16
NR136 | ns_review v0+16 T2 names shared by World I and THE FOLD only | ../ns_review/shared.out | I_X_FOLD_ONLY | dg | 90 | LIT | ns_review v0+16
NR137 | ns_review v0+16 T2 names shared by SONNY 5 and World I only | ../ns_review/shared.out | V_X_I_ONLY | dg | 233 | LIT | ns_review v0+16
NR138 | ns_review v0+16 T2 names shared by SONNY 5 and THE FOLD only | ../ns_review/shared.out | V_X_FOLD_ONLY | dg | 49 | LIT | ns_review v0+16
NR139 | ns_review v0+16 T3 as registered: sphere names whose titles match ignoring case and spacing | ../ns_review/shared.out | TWIN_STRICT | dg | 60 | LIT | ns_review v0+16
NR140 | ns_review v0+16 T3 post hoc (hyphen read as space): matching titles | ../ns_review/shared.out | TWIN_POSTHOC | dg | 373 | LIT | ns_review v0+16
NR141 | ns_review v0+16 T3 post hoc: titles still differing | ../ns_review/shared.out | COLL_POSTHOC | dg | 40 | LIT | ns_review v0+16
NR142 | ns_review v0+16 T4 sphere names whose entries open the same page | ../ns_review/shared.out | SAME_PAGE_SPHERES | dg | 0 | LIT | ns_review v0+16
NR143 | ns_review v0+16 T5 known-bad: same-page names (all entries) after the planted pair | ../ns_review/shared.out | KB_SAME_PAGE_ALL | dg | 2 | LIT | ns_review v0+16
NR144 | ns_review v0+16 T5 known-bad: differing-title names (all entries) after the planted pair | ../ns_review/shared.out | KB_COLL_ALL | dg | 355 | LIT | ns_review v0+16
<!-- /ROWS -->

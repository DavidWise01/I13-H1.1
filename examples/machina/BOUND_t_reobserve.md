# BOUND reobserve
<!-- ROWS -->
RO1 | reobserve v0 C6 record today: status code (0 gone 1 changed 2 same 3 new; called SAME) | ../reobserve/ro_classify.out | S0 | dg | 2 | LIT | reobserve v0
RO2 | reobserve v0 C7 README today: status code (called SAME by blob) | ../reobserve/ro_classify.out | S1 | dg | 2 | LIT | reobserve v0
RO3 | reobserve v0 C6 syndicated referent today: status code (called GONE) | ../reobserve/ro_classify.out | S2 | dg | 0 | LIT | reobserve v0
RO4 | reobserve v0 known-bad one-character copy of the C6 record: status code (must be CHANGED) | ../reobserve/ro_classify.out | S3 | dg | 1 | LIT | reobserve v0
RO5 | reobserve v0 C7 README I-13 hash: new baseline set today | ../reobserve/ro_classify.out | H1NOW | dg | 257557977 | LIT | reobserve v0
RO6 | reobserve v0 known-bad I-13 hash: differs from the C6 baseline | ../reobserve/ro_classify.out | H3NOW | dg | 215728809 | LIT | reobserve v0
FG1 | reobserve v0+2 old checksum: first cancelling digit pair found (pair index times 1000 plus code; pair 9; +4 at weight 20 and -1 at weight 80) | ../reobserve/fg_old.out | FIRST | dg | 9141 | LIT | reobserve v0+2
FG2 | reobserve v0+2 old checksum: cancelling digit pairs in the whole C6 record | ../reobserve/fg_old.out | HITS | dg | 1 | LIT | reobserve v0+2
FG3 | reobserve v0+2 digit pairs searched in the C6 record | ../reobserve/fg_old.out | PAIRS | dg | 1035 | LIT | reobserve v0+2
FG4 | reobserve v0+2 forged copy: old seal checksum (equals the original) | ../reobserve/ro_classify_v2old.out | H1NOW | dg | 215728729 | LIT | reobserve v0+2
FG5 | reobserve v0+2 forged copy under the old checksum: status code (2 = SAME; the known-bad making noise) | ../reobserve/ro_classify_v2old.out | S1 | dg | 2 | LIT | reobserve v0+2
FG6 | reobserve v0+2 polynomial hash probe of the two-byte text ab (97 times 131 plus 98) | ../reobserve/ph_probe.out | PH0 | dg | 12805 | LIT | reobserve v0+2
FG7 | reobserve v0+2 polynomial hash of the C6 record | ../reobserve/ph_files.out | PH0 | dg | 750264690 | LIT | reobserve v0+2
FG8 | reobserve v0+2 polynomial hash of the forged copy | ../reobserve/ph_files.out | PH1 | dg | 993145612 | LIT | reobserve v0+2
FG9 | reobserve v0+2 polynomial hash of the C7 README (new baseline) | ../reobserve/ph_files.out | PH2 | dg | 711561488 | LIT | reobserve v0+2
FG10 | reobserve v0+2 forged copy under the polynomial hash: status code (1 = CHANGED) | ../reobserve/ro_classify_v2poly.out | S1 | dg | 1 | LIT | reobserve v0+2
FG11 | reobserve v0+2 C6 record under the polynomial hash: status code (2 = SAME) | ../reobserve/ro_classify_v2poly.out | S0 | dg | 2 | LIT | reobserve v0+2
FG12 | reobserve v0+2 polynomial hash: cancelling digit pairs over all pairs and 9 values (exhaustive) | ../reobserve/fg_poly.out | PHITS | dg | 0 | LIT | reobserve v0+2
FG13 | reobserve v0+2 polynomial sweep: tries (1035 pairs times 9) | ../reobserve/fg_poly.out | PTRIES | dg | 9315 | LIT | reobserve v0+2
SD1 | reobserve v0+4 exact polynomial hash of the C6 record (seal_dual route; replaces the inexact v0+2 value) | ../reobserve/sd_polynew2.out | PH_c6 | dg | 651558959 | LIT | reobserve v0+4
SD2 | reobserve v0+4 exact polynomial hash probe of ab (97 times 131 plus 98) | ../reobserve/sd_polynew2.out | PH_ab | dg | 12805 | LIT | reobserve v0+4
SD3 | reobserve v0+4 plant search in close_audit chain_v1.out: first cancelling pair (index 196; +7 at weight 12 and -1 at weight 84) | ../reobserve/sd_plant.out | FIRST | dg | 196171 | LIT | reobserve v0+4
SD4 | reobserve v0+4 digit pairs available in that file | ../reobserve/sd_plant.out | PAIRS | dg | 17578 | LIT | reobserve v0+4
SD5 | reobserve v0+4 the frozen seal_check on the planted copy: rows confirmed (1 = passes) | ../reobserve/sd_d3_oldcheck.out | CONFIRMED | dg | 1 | LIT | reobserve v0+4
SD6 | reobserve v0+4 dual seal on the planted copy: old half matches (1) | ../reobserve/sd_check.out | OKC_X322 | dg | 1 | LIT | reobserve v0+4
SD7 | reobserve v0+4 dual seal on the planted copy: polynomial half matches (0) | ../reobserve/sd_check.out | OKP_X322 | dg | 0 | LIT | reobserve v0+4
SD8 | reobserve v0+4 dual seal verdict on the planted copy (0 = refused) | ../reobserve/sd_check.out | DUAL_X322 | dg | 0 | LIT | reobserve v0+4
SD9 | reobserve v0+4 dual seal: real dual-sealed files passing both halves | ../reobserve/sd_check.out | DUALOK | dg | 4 | LIT | reobserve v0+4
SD10 | reobserve v0+4 polynomial value of the planted copy | ../reobserve/sd_check.out | PH_X322 | dg | 634578944 | LIT | reobserve v0+4
SD11 | reobserve v0+4 stored polynomial value of S322 (SEAL_POLY) | ../reobserve/sd_emit.out | PH_S322 | dg | 851055887 | LIT | reobserve v0+4
EX1 | reobserve v0+6 exact mode: C6 record status code (2 = SAME) | ../reobserve/ro_classify_v3exact.out | S0 | dg | 2 | LIT | reobserve v0+6
EX2 | reobserve v0+6 exact polynomial hash of the C6 record today (equals SD1) | ../reobserve/ro_classify_v3exact.out | H0NOW | dg | 651558959 | LIT | reobserve v0+6
EX3 | reobserve v0+6 exact mode: forged copy status code (1 = CHANGED; the known-bad) | ../reobserve/ro_classify_v3exact.out | S1 | dg | 1 | LIT | reobserve v0+6
EX4 | reobserve v0+6 exact polynomial hash of the forged copy | ../reobserve/ro_classify_v3exact.out | H1NOW | dg | 372462380 | LIT | reobserve v0+6
EX5 | reobserve v0+6 exact polynomial hash of the C7 README (new exact baseline) | ../reobserve/ro_classify_v3exact.out | H2NOW | dg | 801526543 | LIT | reobserve v0+6
EX6 | reobserve v0+6 exact sweep: cancelling digit pairs in the C6 record (settles v0+2 F4) | ../reobserve/ex_sweep.out | XHITS | dg | 0 | LIT | reobserve v0+6
EX7 | reobserve v0+6 exact sweep: tries (1035 pairs times 9) | ../reobserve/ex_sweep.out | XTRIES | dg | 9315 | LIT | reobserve v0+6
EX8 | reobserve v0+6 exact 131^60 mod p (also proved in NoCancel.lean) | ../reobserve/ex_sweep.out | CHK60 | dg | 426376738 | LIT | reobserve v0+6
EX9 | reobserve v0+6 precision scan of this turn's programs: flagged sites | ../reobserve/ex_scan.out | FLAGGED | dg | 0 | LIT | reobserve v0+6
<!-- /ROWS -->

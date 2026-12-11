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
<!-- /ROWS -->

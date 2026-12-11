# BOUND reobserve
<!-- ROWS -->
RO1 | reobserve v0 C6 record today: status code (0 gone 1 changed 2 same 3 new; called SAME) | ../reobserve/ro_classify.out | S0 | dg | 2 | LIT | reobserve v0
RO2 | reobserve v0 C7 README today: status code (called SAME by blob) | ../reobserve/ro_classify.out | S1 | dg | 2 | LIT | reobserve v0
RO3 | reobserve v0 C6 syndicated referent today: status code (called GONE) | ../reobserve/ro_classify.out | S2 | dg | 0 | LIT | reobserve v0
RO4 | reobserve v0 known-bad one-character copy of the C6 record: status code (must be CHANGED) | ../reobserve/ro_classify.out | S3 | dg | 1 | LIT | reobserve v0
RO5 | reobserve v0 C7 README I-13 hash: new baseline set today | ../reobserve/ro_classify.out | H1NOW | dg | 257557977 | LIT | reobserve v0
RO6 | reobserve v0 known-bad I-13 hash: differs from the C6 baseline | ../reobserve/ro_classify.out | H3NOW | dg | 215728809 | LIT | reobserve v0
<!-- /ROWS -->

# BOUND toolfix
<!-- ROWS -->
TF1 | toolfix F1 shot.js on a short-ELI5 page, run directly: exit code | ../toolfix/f1.out | DIRECT_EXIT | dg | 1 | LIT | toolfix v0+1
TF2 | toolfix F1 the same through tee with pipefail: exit code | ../toolfix/f1.out | PIPEFAIL_EXIT | dg | 1 | LIT | toolfix v0+1
TF3 | toolfix F1 the same through plain tee (the old pipeline): exit code | ../toolfix/f1.out | TEE_EXIT_WITHOUT_PIPEFAIL | dg | 0 | LIT | toolfix v0+1
TF4 | toolfix F2 mkad auto: issue number in the stale body | ../toolfix/f2.out | BODY_IN | dg | 0 | LIT | toolfix v0+1
TF5 | toolfix F2 mkad auto: issue number on the written page | ../toolfix/f2.out | PAGE_SAYS | dg | 474 | LIT | toolfix v0+1
TF6 | toolfix F2 mkad with a taken explicit number: exit code | ../toolfix/f2.out | TAKEN_EXIT | dg | 1 | LIT | toolfix v0+1
TF7 | toolfix F3 known-bad 17-digit row: refused at bind (count) | ../toolfix/f3_kb.out | BIND_REFUSED | dg | 1 | LIT | toolfix v0+1
TF8 | toolfix F3 known-bad run: exit code | ../toolfix/f3_kb.out | EXIT | dg | 1 | LIT | toolfix v0+1
TF9 | toolfix F3 clean tree after reseal: bind refusals | ../toolfix/f3_clean.out | BIND_REFUSED | dg | 0 | LIT | toolfix v0+1
TF10 | toolfix F3 clean tree: exit code | ../toolfix/f3_clean.out | EXIT | dg | 0 | LIT | toolfix v0+1
TF11 | toolfix F3 existing bound rows scanned | ../toolfix/f3_existing.out | ROWS | dg | 1398 | LIT | toolfix v0+1
TF12 | toolfix F3 existing rows failing the resolution test | ../toolfix/f3_existing.out | UNGUARDABLE | dg | 0 | LIT | toolfix v0+1
TF13 | toolfix F4 picture declaring top at top level: lint exit code | ../toolfix/f4.out | KB_EXIT | dg | 1 | LIT | toolfix v0+1
TF14 | toolfix F4 existing pictures linted | ../toolfix/f4.out | PICTURES | dg | 43 | LIT | toolfix v0+1
TF15 | toolfix F4 existing pictures refused | ../toolfix/f4.out | PICTURES_REFUSED | dg | 0 | LIT | toolfix v0+1
TF16 | toolfix F4 top-level declarations that throw in Chromium (of 56 probed) | ../toolfix/f4_probe.out | THROWS | dg | 6 | LIT | toolfix v0+1
TF17 | toolfix dual seal after M16 re-emit: files passing both halves | ../toolfix/tf_dual.out | DUALOK | dg | 4 | LIT | toolfix v0+1
TF18 | toolfix dual seal: refused | ../toolfix/tf_dual.out | REFUSED | dg | 0 | LIT | toolfix v0+1
<!-- /ROWS -->

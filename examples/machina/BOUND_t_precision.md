# BOUND precision
<!-- ROWS -->
PA1 | precision v0 part one: .out files scanned (every SEAL.md-cited .out plus the known-bad big.out) | ../precision/pa_out.out | FILES | dg | 614 | LIT | precision v0
PA2 | precision v0 part one: files holding any integer of 16 or more digits | ../precision/pa_out.out | WITHTOK | dg | 1 | LIT | precision v0
PA3 | precision v0 part one: files with a value at or past 2^53 (only the known-bad big.out) | ../precision/pa_out.out | FLAGGED | dg | 1 | LIT | precision v0
PA4 | precision v0 part one: values past 2^53 in the known-bad big.out | ../precision/pa_out.out | N0 | dg | 4 | LIT | precision v0
PA5 | precision v0 part two: programs holding a literal at or above 94906266 | ../precision/pa_src.out | PROGRAMS | dg | 421 | LIT | precision v0
PA6 | precision v0 part two: product sites with a residue factor and both bounds known | ../precision/pa_src.out | SITES | dg | 321 | LIT | precision v0
PA7 | precision v0 part two: those sites whose bound product reaches 2^53 (flagged; all in reobserve) | ../precision/pa_src.out | FLAGGED | dg | 29 | LIT | precision v0
PA8 | precision v0 part two: sites with a residue factor and an unknown factor (counted, not cleared) | ../precision/pa_src.out | RU | dg | 7 | LIT | precision v0
<!-- /ROWS -->

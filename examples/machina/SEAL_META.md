# The seal, sealed (2026-12-08, v0+34)
Seals the results page, the evidence seal page and the checkers themselves. Same checksum and checker as SEAL.md.
- **A page cannot hold its own checksum:** writing the number changes the bytes. So this page seals SEAL.md and BOUND.md, and **this page itself is covered only by the git commit hash.** The regress stops here, on purpose.
- **Re-seal** after any intended change to a listed file: `python3 reseal_meta.py`. A forger can run it too; that is the stated limit of a checksum.

<!-- SEAL -->
M01 | BOUND.md | ck | 380106536 | v0+34
M02 | SEAL.md | ck | 860288208 | v0+34
M03 | bound_check2.py | ck | 486929432 | v0+34
M04 | seal_check.py | ck | 222431702 | v0+34
M05 | bound_guard2.py | ck | 516590264 | v0+34
M06 | bound_sweep2.py | ck | 155550230 | v0+34
M07 | bound_pair.py | ck | 63487671 | v0+34
M08 | seal_sweep.py | ck | 283307513 | v0+34
M09 | bound_guard3.py | ck | 739265162 | v0+45
M10 | BOUND_t_wake.md | ck | 35919362 | v0+45
M11 | BOUND_t_ball_line.md | ck | 84959032 | ball_line v0
<!-- /SEAL -->

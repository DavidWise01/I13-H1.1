# precision — where did I-13's doubles round an "exact integer"?

## v0 · 2026-12-11 · pre-registration (before any scan; frozen, later material appended as v0+n)

**prior.py, count lines verbatim:**
- "2^53": `PRIOR: 0 hit(s) outside any own thread`;
- "precision": `PRIOR: 4 hit(s) outside any own thread` (ball_line, navier_stokes, ring_tilt: float precision of physics values, a related but different sense).

**Why:** reobserve v0+4 found that I-13 numbers are IEEE-754 doubles. `9007199254740992 + 1` returns 9007199254740992. Any integer result whose value, or any intermediate, passed 2⁵³ was rounded silently.

**Survey (read before pre-registering):** 66 thread directories, 1,139 `.i13` programs, 1,343 `.out` files. The large modulus 1,000,000,007 appears in programs in machina (seal checks), machina/model, machina/adapt, machina/wait, machina/sweep3 (rolling hashes such as `(h * 37 + S[k]) % 1000000007`) and reobserve.

**Ambiguity flags, best guesses (CONTINUANCE):**
1. **"Every sealed .out"** = every `.out` file cited by a SEAL.md row. Plus one **known-bad**: `precision/big.out`, the output of last turn's `/tmp/big.i13` (`2^53 + 1`, `679148832²`), rerun into this thread. It holds values past 2⁵³ and must be flagged.
2. **Part one's prefilter:** Python lists only integer tokens with **16 or more digits**. Any integer of 15 digits or fewer is below 10¹⁵ < 2⁵³ (9.007×10¹⁵) and can't be past the ceiling. I-13 then compares each listed token with 9007199254740992. A value the machine printed can't exceed the true value by much, so ≥ 2⁵³ is a sound test for "already past the ceiling".
3. **Part two can't be decided by a text pattern alone.** The old seal's `(acc + (i + 1) * A[i]) % P` multiplies inside a large modulus, but its factors are an index and a byte, not residues. Best guess: a **residue analysis**. A value counts as a residue if it is:
   - an expression whose last operation is `% M` with M ≥ 94,906,266;
   - a variable assigned from a residue;
   - a call to a function all of whose returns are residues (or small literals);
   - a parameter that some call site fills with a residue (an over-approximation, which flags more rather than less).

   For each `*` in a program that has a large modulus, Python gives each factor's bound: M for a residue, the literal's value for a literal, **unknown** otherwise. **I-13** then multiplies the bounds and compares the product with 2⁵³: FLAG if ≥ 2⁵³. Products with an unknown factor are counted separately as UNKNOWN, not flagged and not cleared. That keeps the scan honest about what it can't see.
4. **Out of scope, said now:** physics programs that multiply large floats are floats by design. Part one still catches any of their printed integers past 2⁵³.

**First principles (Lean target):** if r < m and m ≤ 94,906,266, then r ≤ 94,906,265, so r² ≤ 9,007,199,136,250,225 < 2⁵³ = 9,007,199,254,740,992. At m = 94,906,267 a residue can be 94,906,266, and 94,906,266² = 9,007,199,326,062,756 > 2⁵³. So **94,906,266 is the largest modulus whose residues square exactly.**

| call | pass if |
|---|---|
| P1 | part one: `precision/big.out` flagged (the known-bad); count of sealed `.out` files with any value ≥ 2⁵³ reported, each named |
| P2 | part two: poly_batch's `ph_files.i13` / `ph_probe.i13` and forge's `fg_poly.i13` flagged (residue × residue mod 1,000,000,007) |
| P3 | part two: the old seal's programs and seal_dual's programs **not** flagged (old seal: UNKNOWN index × byte; seal_dual: residue × at most 32,767, and residue × 131) |
| P4 | every other flagged program listed with its thread and what to re-check |
| Lean | `Ceiling.lean`: r < m ≤ 94,906,266 → r·r < 2⁵³. Known-bad: m = 94,906,267 claimed safe must fail |

**Price:** the I-13 comparisons are cheap (a few thousand tokens and sites, under 0.2M). Guard about 2.9M. About **3.1M**, against the brief's 3.5M. Ledger `pa_ledger.json`, stop 0.4M. Rows PA.

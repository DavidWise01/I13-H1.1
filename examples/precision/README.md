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

## v0+1 · 2026-12-11 · results (appended)

**Part one: values past 2⁵³ in sealed outputs** (`pa_out.out`, 180 steps). Of 614 files (613 sealed `.out` plus big.out), **only 1** holds any integer of 16+ digits: the known-bad big.out, with **4** values past 2⁵³. **0 sealed outputs** hold such a value. A probe showed I-13 always prints every digit and never uses exponent form (`123456789012345678901234` prints as `123456789012345690000000`). A separate text check found no exponent ≥ 16 in any sealed `.out`, so the 16-digit filter misses nothing.

**Part two: residue products** (`pa_src.out`, 3,597 steps). 421 programs hold a literal ≥ 94,906,266. They contain 4,369 product sites: 698 with both bounds known, 7 residue × unknown (RU), 2,553 literal × unknown, 1,111 unknown × unknown. **321** sites have a residue factor and both bounds known. **29 reach 2⁵³, all in reobserve:**

| program | flagged functions | what it is |
|---|---|---|
| `reobserve/ph_files.i13`, `ph_probe.i13` | phPow, phH | v0+2's poly_batch (already tombstoned) |
| `reobserve/fg_poly.i13` | fgPow | v0+2's polynomial sweep (F4, already retracted to AMBER) |
| `reobserve/sd_polyold.i13` | phPow, phH | v0+4's rerun of the old route, run on purpose as the comparison |
| `reobserve/sd_polynew.i13` | sdPow, sdH, the table squarings | **v0+4's first seal_dual run, before the split multiply.** Its output (852218136) was never bound, but it's committed, so it gets a note now |

**The other 292** residue sites are safe. The largest bound is **0.36% of 2⁵³**: machina/model 124, machina/wait 56, machina 52, machina/adapt 44, reobserve (seal_dual) 16. They are rolling hashes of the form `(h * 37 + S[k]) % 1000000007`, a residue times a small literal.

| call | result | stamp |
|---|---|---|
| P1 known-bad big.out flagged; sealed outputs past 2⁵³ named | flagged (4 values); **0 sealed outputs** | LIT |
| P2 poly_batch and forge programs flagged | ph_files, ph_probe, fg_poly flagged | LIT |
| P3 old seal and seal_dual not flagged | SEAL_check: one unknown × unknown (index × byte), not flagged. seal_dual's exact runs (sd_polynew2, sd_check, sd_emit): no flags | LIT |
| P4 other flagged threads listed | **none outside reobserve**; sd_polynew listed above | LIT |
| Lean `Ceiling.lean` | exit 0, 0 `sorry`. `square_below`: m ≤ 94,906,266 → r² < 2⁵³ (propext, Quot.sound). `tight`, `p_too_big`: no axioms. `split_safe`: seal_dual's residue × 15-bit half is below 2⁵³. Known-bad (m = 94,906,267) exit 1 | LIT |

**What the audit can't see (AMBER):**
1. The classification is a **parser's judgment** (scan_src.py); only the final comparison is I-13. It is recorded in DERIVED.md.
2. **3,664 product sites have an unknown factor** (2,553 literal × unknown, 1,111 unknown × unknown). The analysis neither flags nor clears them. Part one shows that none of their *printed* results passed 2⁵³. An intermediate that passed and then shrank (for example, divided or taken mod) would not show.
3. **Programs with no literal ≥ 94,906,266** were not parsed. A modulus passed in from outside wouldn't be seen.
4. **Floats by design** (physics) are out of scope. Their rounding is the ordinary float kind, already handled by tolerances.

**Price:** I-13 3,777 steps on the ledger, plus about 30 off-ledger probe steps (big.i13, fmt.i13); guard 2.65M; close and reseals. About **2.7M**, against the 3.5M brief.

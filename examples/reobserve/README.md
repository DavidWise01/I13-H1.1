# reobserve — records drift; measure it

## v0 · 2026-12-11 · pre-registration (before any fetch or run; frozen, later material appended as v0+n)

**prior.py, count lines verbatim:**
- "re-observ": `PRIOR: 9 hit(s) outside any own thread` (c6_record, c7_record and ns_map: the re-observations this tool automates);
- "blob": `PRIOR: 2 hit(s) outside any own thread` (circulation, thin_ring: a different sense, a vorticity blob);
- "drift": `PRIOR: 102 hit(s) outside any own thread` (casimir onward: mostly numerical drift, a different sense).

**Ambiguity flag, best guess:** "hash each in I-13 and compare with this week's hashes" assumes a stored I-13 hash for every source. Only one exists: the C6 record, 215728729. The C7 README and the sources were recorded by **GitHub blob SHA** (C6 record `d7ce2cc0…`, C7 README `1297e1e8…`) or not at all. Best guess: both fingerprints, kept separate.
- **Git's blob SHA is the primary drift signal** wherever the connector gives one: it is the store's own content address.
- **The I-13 hash** is ours, computed on the text as returned.
- Where a baseline is missing, today's run **sets** it and says so; it can't claim "same" without one.

**Design.** Fetching happens through tools (GitHub connector, web fetch), and Python can't call them, so the tool splits:
- I fetch and save each returned text with its blob SHA into `reobserve/today/`, recording failures as failures;
- `reobserve.py` reads `baseline.json` and today's observations, hashes each text in I-13 (seal_batch), and lets **one I-13 program classify** every source from three facts: fetched (0/1), blob equal (0/1, or −1 if no baseline), I-13 hash equal (0/1, or −1 if no baseline);
- status: GONE if not fetched; CHANGED if any available fingerprint differs; SAME if all available fingerprints match; NEW if fetched with no baseline at all.

| call | source | pass if |
|---|---|---|
| R1 | C6 record (toph-cortex) | SAME: blob `d7ce2cc0…` and I-13 hash 215728729 both match |
| R2 | C7 README (tristanbuckmaster/navier-stokes) | SAME by blob `1297e1e8…`; its I-13 hash is set as a new baseline |
| R3 | C6's syndicated referent | GONE (stays gone) |
| KB | a copy of the C6 record with one character changed | CHANGED (its I-13 hash must differ) |
| Lean | `Status.lean`: the classifier is total, and exactly one status holds for every input | exit 0, no `sorry`; known-bad: a classifier that skips the GONE case is caught |

**A caveat stated now:** the C6 record's I-13 baseline came from text I wrote to disk from the connector's output yesterday. Today's text is written the same way. If R1's hash differs but its blob doesn't, the copying changed, not the record. The tool prints both, so that case is visible rather than mislabelled.

**Price:** 3 or 4 reads, 1 seal_batch hash program, 1 classify program (a few k steps), 3 Lean runs. Ledger ro_ledger.json, stop 0.1M, guard 0.02M. Rows RO.

## v0+1 · 2026-12-11 · results (appended)

Fetched: C6 record via the GitHub connector (toph-cortex main 2faa2742, blob `d7ce2cc0…`); C7 README via the connector (at ad53419d, blob `1297e1e8…`); the syndicated referent via web fetch, which "failed at its site (client_error), nothing retrieved".

`report.txt`, verbatim (I-13 classifier, 123 steps):
```
c6_record: SAME · fetched 1 · blob = · i13 now 215728729 base 215728729
c7_readme: SAME · fetched 1 · blob = · i13 now 257557977 base None
c6_syndicated: GONE · fetched 0 · blob n/a · i13 now None base None
c6_record_kb: CHANGED · fetched 1 · blob n/a · i13 now 215728809 base 215728729
```

| call | result | stamp |
|---|---|---|
| R1 C6 record SAME on both fingerprints | SAME; blob and I-13 hash both match | LIT |
| R2 C7 README SAME by blob; I-13 baseline set | SAME; baseline 257557977 written to `baseline_next.json` | LIT |
| R3 syndicated referent GONE | GONE | LIT |
| KB one character changed (2026-10-27 → 2026-10-28) | CHANGED; 215728809 ≠ 215728729 | LIT |
| Lean `Status.lean` | exit 0; 0 `sorry`; all five theorems depend on **no axioms**; known-bad (GONE branch dropped) exit 1 | LIT |

**What it says:** nothing on the map moved since it was last read. The one source that left (the syndicated copy) is still gone, and the tool says "gone", not "changed".

**What it can't see (AMBER):** the known-bad hash differs from the baseline by exactly 80 (215728809 − 215728729). Changing '7' to '8' adds 1 to one character code, so the I-13 hash looks like a weighted sum. That's fine for catching accidental drift, but a deliberate edit that keeps the sum can pass it. **The blob SHA is the guard that holds against a deliberate edit; the I-13 hash only catches accidents.** For sources with no blob, such as web pages, today's tool has only the weak check.

## v0+2 · 2026-12-11 · break our own checksum, then replace it. Pre-registration (before any run)

**prior.py, count lines verbatim:**
- "collision": `PRIOR: 4 hit(s) outside any own thread` (kelvin, ns_review: name collisions, a different sense);
- "checksum": `PRIOR: 20 hit(s) outside any own thread` (brace, fine_run, machina, slope_k: the seal machinery itself).

**The owner's own record, read first:** machina README v0+33 (2026-12-08) already derived that the seal checksum is **C = Σ (i+1)·b_i mod 1,000,000,007**. It proved that one changed byte and any swap of two different bytes always move C, and said that **"two compensating edits can fool it"**. That has never been demonstrated, and this turn demonstrates it. Last turn's "+80" is now explained: the changed '7' sits at index 79, weight 80, δ = +1.

**Ambiguity flag, best guess:** "two edits whose effects cancel" could mean any bytes. Best guess: **digit-for-digit edits** (each changed character is still a digit, |δ| ≤ 9). They're the forgery a reader wouldn't notice (dates, numbers), and they keep the search small. The record has 46 digits, so there are 1,035 pairs. Byte-level edits (|δ| ≤ 255) are named as uncovered, not claimed.

**First principles:**
1. **Old checksum, pair (i < j) with deltas (a, b):** ΔC = (i+1)·a + (j+1)·b. All terms are under 30,000, far below p, so ΔC ≡ 0 only when it's exactly 0, i.e. (j+1)·b = −(i+1)·a. A hit needs (j+1) to divide (i+1)·a with |b| ≤ 9, and both new characters must still be digits. With 46 digit positions spread over 2,330 bytes, weight ratios of 2, 3, … between digit positions are common. **Predicted:** a hit within the first few hundred pairs (in the order i, then j, then a).
2. **New hash: polynomial (Horner), H = Σ b_i·B^(n−1−i) mod p, with B = 131 and p = 1,000,000,007.** ΔH = B^(n−1−j)·(a·B^k + b), where k = j − i. B is invertible mod the prime p, so ΔH ≡ 0 ⟺ a·B^k ≡ −b (mod p).
   - **k ≤ 4:** 131 ≤ |a·B^k| ≤ 9·131⁴ = 2.65e9. If a·B^k + b were a nonzero multiple of p, the leftover |b| ≤ 9 would have to equal the distance from a·B^k to that multiple. That's ruled out only by computation, so the I-13 sweep checks every k anyway.
   - **k ≥ 5:** B^k mod p behaves like a random residue, and the chance that a·B^k lands within ±9 of 0 is about 18/p ≈ 1.8e-8 per (k, a). Over 1,035 × 9 tries that's about 1.7e-4.
   - **Predicted:** 0 cancelling digit pairs, checked exhaustively in I-13.
3. **STOP · FLAG · INFORM, ahead of the result:** the polynomial hash is **still linear**. A forger who solves a small lattice problem can find 3- or 4-byte edits that cancel. It raises the bar from "anyone with a calculator" to "anyone with a lattice library". It is **not a seal**. The seal is still git's SHA content address, and the commit hash held outside the repo.

| call | pass if |
|---|---|
| F1 | the I-13 sweep finds a cancelling digit pair for the old checksum within the first 300 pairs tried |
| F2 | the forged copy built from F1's pair has old checksum **215728729**, and reobserve's old classifier prints **SAME** (the known-bad that has to make noise) |
| F3 | the polynomial hash of the forged copy differs from the original's, so the classifier prints **CHANGED** |
| F4 | an exhaustive I-13 sweep over all 1,035 digit pairs × 9 values of a: cancelling pairs under the polynomial hash = **0** |
| F5 | C6 and C7 baselines re-set under the polynomial hash; today's readings classify **SAME** under it |
| Lean | `Collide.lean`: a weighted sum changes by exactly w_i·a + w_j·b under a two-entry edit (general proof), so it is blind when that's 0. Known-bad: the found forgery claimed to change the sum must fail. |

**Price:** the old-checksum sweep is under 0.1M; the polynomial sweep about 0.15M; hashing 4 texts twice about 0.1M. Ledger stop 0.4M, guard 0.05M. Rows FG.

## v0+3 · 2026-12-11 · results of v0+2 (appended)

**The forgery (I-13 search, `fg_old.out`):** of the 1,035 digit pairs in the C6 record, **exactly 1** cancels under the old checksum, and it was the **9th** tried: `"schema": "root0…"` becomes `"root4…"` (byte 19, weight 20, +4), and `"captured_utc_date": "2026-10-27"` becomes `"2026-10-26"` (byte 79, weight 80, −1). 20·4 − 80·1 = 0.

| call | result | stamp |
|---|---|---|
| F1 hit within the first 300 pairs | pair 9 of 1,035; only 1 hit in the record | LIT |
| F2 forged copy, old checksum 215728729, classifier says SAME | 215728729; **SAME** (`report_v2old.txt`) | LIT: the known-bad made noise |
| F3 polynomial hash differs, classifier says CHANGED | 993145612 vs 750264690; **CHANGED** (`report_v2poly.txt`) | LIT |
| F4 exhaustive polynomial sweep | **0** cancelling pairs in 9,315 tries | LIT |
| F5 baselines re-set under the polynomial hash | C6: SAME, carried over because the bytes are identical to last week's (`cmp`). C7: SAME by blob; its polynomial baseline 711561488 is **set today**, so only the next pass can test it | C6 LIT · C7 **AMBER** |
| Lean `Collide.lean` | exit 0, 0 `sorry`. `blind`: any edit with weighted sum 0 is invisible, for every text. `found_pair_cancels`. `poly_sees_it`: 4·131⁶⁰ − 1 ≢ 0 (mod p), axiom-free. Known-bad (`kb_pair_moves`) exit 1. Axioms: `wsum_add` and `blind` use propext, Classical.choice and Quot.sound (from omega/simp); `found_pair_cancels` uses propext | LIT |
| price | promised ~0.3M; **spent 1.21M** in I-13 (fg 951,258 + ph 262,244 + classifier 258), plus guard 2.62M. Both ledgers went red (4.96× and 2.91×) for the same reason: arrays are copied on every recursive call, ~110–140 steps a call. A second ledger was opened, and both reprices are recorded | **over, flagged** |

**What it means beyond this tool:** `machina/seal_check.py` uses the same weighted checksum, so **every S-row seal in this repo is blind to a matched pair of edits**. That's exactly what v0+33 said, and now there's a worked example. The commit hash held outside the repo remains the real seal. The polynomial hash is better against careless or hand edits, but it is still linear (see v0+2 flag 3).

## v0+4 · 2026-12-11 · harden the workshop's own seal. Pre-registration (before any run)

**prior.py, count lines verbatim:**
- "seal_check": `PRIOR: 2 hit(s) outside any own thread` (fine_run v0+1 batching; reobserve v0+3: this thread's own finding);
- "dual": `PRIOR: 87 hit(s) outside any own thread` (ball_speed, sawtooth, helicity, …: dual/adjoint in the physics sense, a different sense).

**Correction to v0+3, appended rather than edited:** the reprice note and the reply said the polynomial hash cost "~110 steps per byte". **That was my arithmetic error.** ph_files hashed 7,054 bytes (2,330 + 2,330 + 2,394) in 262,164 steps, which is **37.2 steps/byte**. The red ledger came from my projection (12/byte), not from a slow hash. So the brief's "below 40" call is already met by the unoptimised hash. The real question this turn is how much the per-split power costs, measured against the old sum on the same bytes.

**Ambiguity flags, best guesses (CONTINUANCE):**
1. **"All 44 existing seals"** are SEAL_META's M01–M44 (the seal of seals). SEAL.md holds 675 S-rows over 5.39 MB. Dual-sealing all of it would cost about 37 × 5.39M ≈ 200M steps, which is out of reach, so it isn't attempted. SEAL_META covers about 0.33 MB. Its old-sum check runs every close anyway (reseal_meta verifies that unchanged files reproduce their values), and that check stands as "the 44 still check".
2. **Price.** Poly-sealing all 44 meta files would cost about 0.33 MB × (the measured rate) ≈ 8–12M. That's far past the 1.5M brief. Best guess: dual-seal **the seal machinery's own code** (the checker and guard scripts in M03–M09 and M15–M17, plus the new checker), and the one planted evidence file. Price the full 44 as a number for you to decide on.
3. **"Add it beside the old sum in seal_check.py."** seal_check.py is frozen at v0+33 and sealed as M04. Under FREEZE-AT-v0, the dual check goes in a **new file, `seal_dual.py`**, which writes the same program shape plus the polynomial hash. Verdicts are recorded in a new page, **SEAL_POLY.md**, keyed by the same row ids. seal_check.py stays byte-identical, so M04 keeps checking.

**First principles:**
- **Cut the per-split power.** Hash 32-byte blocks by Horner. Combine blocks by divide and conquer, making the **right part's block count a power of two** (mid = hi − 2^d, where 2^d is the largest power of two below hi − lo). Then the multiplier is always B^(32·2^d), read from a table of about 17 squarings computed once. Depth is about 2·log₂(blocks). The last, short block is folded in last with its own B^len.
- **Expected effect:** the old version computes a power (~12 levels) at each of about n/24 splits, roughly 4–6 steps/byte. Removing that should save about that much, so predict **25–33 steps/byte**.
- **The plant:** pick a small digit-bearing S-row evidence file. The I-13 digit-pair search (as forge.py) finds a cancelling pair. If none exists, try the next file, and report how many tries it took.
- **Expected:** old checksum is equal, so seal_check (old) says OK. Polynomial value differs (no cancelling digit pair exists for the polynomial hash on that structure, same argument as v0+2), so seal_dual refuses.

| call | pass if |
|---|---|
| D1 | seal_dual's polynomial value matches poly_batch on the C6 record (750264690) and on "ab" (12805): same function, new route |
| D2 | measured steps/byte of the new hash on the same file: below 37.2 (the old route) and below 40 |
| D3 | the old sum alone passes the planted file (seal_check `--swap`, OK = 1) |
| D4 | seal_dual refuses the planted file, and names it (old OK, poly not OK, DUAL = 0) |
| D5 | all 44 SEAL_META rows still check under the old sum, and every dual-sealed file passes both |
| Lean | `Dual.lean`: the dual verdict accepts ⟺ both components match, so a mismatch in either is refused. Instance: the planted file. Known-bad: an "either matches" seal claimed to refuse the plant must fail |

**Price:** measurement on the C6 record (2 × about 75k), the plant search (under 0.3M), dual-sealing about 30 KB of code (about 1M), checks, then guard 2.6M. About **4.5M with guard**. The brief's 1.5M "with guard" couldn't hold the guard alone (2.6M last turn); flagged here, not discovered afterwards. Ledger `sd_ledger.json`, stop 2.0M (excluding guard). Rows SD.

## v0+5 · 2026-12-11 · results of v0+4 (appended)

**First, a finding none of the calls predicted: I-13 numbers are IEEE doubles.** `9007199254740992 + 1` returns 9007199254740992, and `679148832 * 679148832` returns …964200 instead of …964224 (`/tmp/big.i13`, reproduced in the reply). Consequences:
- **The old seal sum is exact.** Its largest intermediate is about 1.2×10¹⁰.
- **v0+2's polynomial hash (poly_batch) was not.** Its values (FG7 750264690, FG8 993145612, FG9 711561488) are true outputs of a **rounded function**, not of the polynomial. Tombstone: `graveyard/poly_batch_inexact.md`.
- **Retracted LIT → AMBER: v0+2 F4** ("0 of 9,315 cancelling pairs under the polynomial hash"). The sweep's powers of 131 were rounded, so it didn't test the polynomial it named. The FG rows stand as bound, as outputs of the programs that made them, and this note qualifies them.
- **v0+2 F3 stands** as a measurement: the rounded function did change on the forgery. **Collide.lean's `poly_sees_it`** stands too: it's about the exact polynomial, which seal_dual now implements.

| call | result | stamp |
|---|---|---|
| D1 as written: match poly_batch's 750264690 | **does not match, correctly**: the exact hash of the C6 record is **651558959**; "ab" = 12805; all 10 test lengths match a test-only reference | written call **DEAD**; exact route LIT |
| D2 below 37.2 and below 40 steps/byte | exact route **27.8/byte** on C6 (64,750 steps), **27.3/byte** over 14,640 bytes (sd_emit). Old inexact route 37.3; old seal sum 28.0 on the same bytes | LIT |
| D3 the frozen seal_check passes the plant | CONFIRMED **1**. The plant (+7 at weight 12, −1 at weight 84) changes `714 step(s)` to `784` and `OK_CA1 = 1` to `0`: a passing check made to read as failing | LIT |
| D4 the dual seal refuses the plant, and names it | OKC 1, OKP **0**, DUAL_X322 **0**; PH 634578944 against the stored 851055887 | LIT |
| D5 the 44 still check; dual-sealed files pass both | reseal_meta: 45 rows, only the new M45 changed, so all 44 reproduced; DUALOK **4/4** (S322, M04, M16, M45) | LIT |
| Lean `Dual.lean` | exit 0, 0 `sorry`; accept ⟺ both halves match; refused if either differs; the plant refused; the edit cancels. Known-bad (either-matches seal) exit 1. The instance theorems need no axioms; `accept_iff` and `refuse_either` use propext, Classical.choice and Quot.sound (simp/omega) | LIT |
| price | pre-registered about 4.5M with guard. I-13: sd ledger 1.59M (measure 0.28M, plant 0.06M, emit 0.40M, check 0.83M), D3 0.02M booked by hand, about 0.2M of off-ledger debug booked by hand; guard 2.84M; plus close and reseals | within the stated 4.5M; **3× the brief's 1.5M** |

**What this does and doesn't do:** four files now carry a second, exact, non-linear-in-position fingerprint, and a forgery of the type that beat the old sum is refused. 671 of the 675 S-row files are still old-sum only: dual-sealing all of SEAL.md would be about 5.39 MB × 27.3 ≈ 147M steps. The polynomial hash with public base 131 is still linear in the bytes, and git's SHA plus the outside lock code is still the real seal.

**Correction to the price row above, appended:** 1,568,357 + 23,674 + about 200,000 + 2,843,151 = **about 4.64M**, plus close and reseals. That is **just over** the pre-registered 4.5M, not "within" it.

## v0+6 · 2026-12-11 · close the loose ends: exact mode, exact baselines, exact sweep. Pre-registration (before any run)

**prior.py, count lines verbatim:**
- "baseline": `PRIOR: 10 hit(s) outside any own thread` (9 in this thread's own earlier blocks, 1 in keep_spinning: a different sense);
- "exact": `PRIOR: 488 hit(s) outside any own thread` (machina, ns_review, ball_speed, …: "exact" as in exact solutions and exact integers, the ordinary sense).

**Ambiguity flags, best guesses (CONTINUANCE):**
1. **"Switch the polynomial mode"** without erasing the record: reobserve.py gains **MODE `exact`**, which hashes through seal_dual's exact route. MODE `poly` stays in the file but is marked dead in its docstring and refuses to run unless POLYOUT replays a recorded output. Append-only, not overwritten.
2. **"Re-set the baselines."** C6's exact baseline is **651558959**, bound last turn as SD1, from the same bytes. C7 has no earlier exact value, so today's value is set and **only the next pass tests it**. The forged copy is compared against C6's baseline.
3. **The Lean range.** The brief asks for k ≤ 60. The record's digit pairs span **339 distinct distances, from 1 to 2,269**, of which only 26 are ≤ 60. Best guess: Lean proves the k ≤ 60 statement exactly as asked (all k from 1 to 60, a and b from 1 to 9). **The I-13 sweep covers all 339 distances that occur.** Together they settle the record; Lean alone does not.

**First principles:** with every product through sdMul, B^k mod p is exact. A pair at distance k with deltas a (earlier) and b (later) cancels ⟺ a·B^k + b ≡ 0 (mod p) ⟺ (a·B^k mod p) = p − b for some 1 ≤ b ≤ 9. Also counting the sign-flipped case (a·B^k ≡ +b), a hit is a residue landing in [1, 9] ∪ [p−9, p−1]. For k ≥ 5, B^k mod p behaves like a random residue: expected hits ≈ 1,035 × 9 × 18 / p ≈ 1.7×10⁻⁴. **Predicted: 0.** For k ≤ 4 the products are below p, so exactly 0.

| call | pass if |
|---|---|
| E1 | exact mode: C6 **SAME** at 651558959 |
| E2 | exact mode: the forged copy **CHANGED** (the known-bad) |
| E3 | exact mode: C7 hashed, and its exact baseline set (AMBER until the next pass) |
| E4 | exact sweep over all 1,035 pairs × 9: **0** cancelling pairs, so v0+2's F4 goes AMBER → LIT |
| E5 | precision scan (scan_src's analysis, I-13 comparison) of this turn's new programs: **0 flagged** |
| Lean | `NoCancel.lean`: for k = 1..60 and a, b = 1..9, (a·(131^k mod p)) mod p ∉ {b, p−b}, by `decide`, **no axioms**. Known-bad: a claim that some pair cancels must fail |

**Price:** the exact sweep is about fg_poly's 0.65M × about 1.3 for sdMul, so about 0.85M; exact hashing of 3 texts about 0.2M; the classifier and scan are small. Guard about 2.7M. **About 3.8M**, slightly over the brief's 3.6M because of sdMul's overhead. Ledger `ex_ledger.json`, stop 1.4M. Rows EX.

## v0+7 · 2026-12-11 · results of v0+6 (appended)

`report_v3exact.txt` (exact mode, seal_dual's route; hashing 193,292 steps, classifier 123):
```
c6_record: SAME · fetched 1 · blob = · i13 now 651558959 base 651558959
c6_record_forged: CHANGED · fetched 1 · blob n/a · i13 now 372462380 base 651558959
c7_readme: SAME · fetched 1 · blob = · i13 now 801526543 base None
c6_syndicated: GONE · fetched 0 · blob n/a · i13 now None base None
```

| call | result | stamp |
|---|---|---|
| E1 C6 SAME at 651558959 | SAME; E1L ties it to SD1 | LIT |
| E2 forged copy CHANGED (known-bad) | CHANGED, 372462380 | LIT |
| E3 C7 exact baseline set | 801526543, in `baseline_next_exact.json`; the next pass tests it | AMBER until then |
| E4 exact sweep | **0 of 9,315** (969,956 steps); 131⁶⁰ mod p = 426376738 | LIT. **v0+2 F4 moves AMBER → LIT** |
| E5 precision scan of the new programs | 7 residue sites, **0 flagged**. 1 residue × unknown: `r * a` in exHitA, where a runs 1..9 (the function exits at a > 9), so the bound is 9p ≈ 9×10⁹. That bound is my reading, not the analyser's | LIT (the RU by reading) |
| Lean `NoCancel.lean` | all k = 1..60 and a, b = 1..9 by `decide`, **no axioms**; `pw60` = 426376738; known-bad (`∃` a cancelling pair) exit 1; 0 `sorry` | LIT |
| dead mode | `reobserve.py … poly` without POLYOUT now refuses: "MODE poly is dead (rounds past 2^53)" | LIT |

**Retraction ledger for this thread:**
- v0+2 F4: LIT → AMBER (v0+5) → **LIT** (v0+7, exact).
- v0+4 D1 as written: DEAD.
- v0+2 FG7–FG9: outputs of a rounded function (tombstone stands).

**Price:** ex ledger 1,163,331 (exact hashing 193,292; sweep 969,956; classifier and scan about 200); guard 2.81M; close and reseals; Lean about 25 seconds of wall time across 3 runs. **About 3.98M**, over the brief's 3.6M and my pre-registered 3.8M: the sweep ran 1.14× its projection.

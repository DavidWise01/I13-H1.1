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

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

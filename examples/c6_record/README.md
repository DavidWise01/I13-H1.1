# c6_record — the ns_map item C6, re-observed: a provenance record that keeps four claims apart

## v0 · 2026-12-11 · pre-registration (written after one connector read that located the record; before any source fetch or run)

**What C6 is:** the owner's record `navier-stokes-scientificamerican-20261027.json` in toph-cortex (captured 2026-10-27). It keeps four claims about news coverage of an outside Navier–Stokes announcement apart: PUBLIC_REPORT, ATTRIBUTED_ALLEGATION, ATTRIBUTED_DENIAL, and NOT_ESTABLISHED for "a content hash, network timestamp, or public Git commit proves priority or ownership". By design it sets `content_sha256: null`.

**Disclosed before the calls:** one connector read already happened, to find the record. **It has moved.** ns_review v0 cites it at `research/…`; on toph-cortex `main` (2faa2742) the connector resolved it to `memory/corpus-spine/research/navier-stokes-scientificamerican-20261027.json`. That is a drift finding in our own citation, recorded now rather than as a call.

**prior.py, count lines verbatim:**
- "provenance": `PRIOR: 2 hit(s) outside any own thread`;
- "digest": `PRIOR: 3 hit(s) outside any own thread` (ns_review L26, this record; soa's loop digests, a different sense);
- "allegation": `PRIOR: 1 hit(s) outside any own thread` (ns_review's line);
- "Scientific American": `PRIOR: 0 hit(s) outside any own thread`.

**Ambiguity flag, best guess:** "re-observe the four claims" could mean judging whether the allegation or the denial is true. It can't, and the record says so. Best guess: check that each **referent** the record lists still resolves, and that what it says is still the kind of statement the record classifies it as (report, party statement). Truth of the allegation stays out of scope.

| call | test | pass if |
|---|---|---|
| P1 | the record's four claims and bases are as ns_review describes | 4 claims; bases exactly PUBLIC_REPORT, ATTRIBUTED_ALLEGATION, ATTRIBUTED_DENIAL, NOT_ESTABLISHED |
| P2 | it still refuses to fake a digest | `content_sha256` is null |
| P3 (my guess) | each of the 3 corroborating referents, fetched, still reads as its classification | the OpenAI page reads as a party statement on a Navier–Stokes result; both Scientific American pieces read as reporting; any unreachable is recorded as such, not guessed |
| KB | the matcher must flag a planted falsehood | a fetch asked whether a referent says "OpenAI conceded the priority dispute" must come back not-found / no |
| H | I-13 observation hash of the record text as fetched (**ours**, labelled as ours; it is not the record's digest and fills no null) | computed; becomes the anchor for the next re-observation |

**Lean + I-13 leg: claims kept apart can't combine into more than their weakest.** Evidential strength: NOT_ESTABLISHED 0, ATTRIBUTED_ALLEGATION 1, ATTRIBUTED_DENIAL 1, PUBLIC_REPORT 2. A conjunction of claims gets the minimum.
- **Lean:** the combination is ≤ each input; NOT_ESTABLISHED absorbs everything; combining is commutative.
- **Known-bad:** "NOT_ESTABLISHED combined with PUBLIC_REPORT is PUBLIC_REPORT" must fail.
- **I-13:** the same 4 × 4 table, checked against the absorb and ≤ properties.

**Price:** about 3 web fetches, 1 I-13 hash (seal machinery), 1 I-13 table program (about 5k steps), 3 Lean runs. Ledger pv_ledger.json, stop 0.1M, guard 0.02M. Rows PV.

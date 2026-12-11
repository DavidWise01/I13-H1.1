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

## v0 result · 2026-12-11 · the record holds; one referent is gone; a careful reader would note a fifth statement

| call | test | result | stamp |
|---|---|---|---|
| P1 | four claims, bases as described | 4; PUBLIC_REPORT, ATTRIBUTED_ALLEGATION, ATTRIBUTED_DENIAL, NOT_ESTABLISHED | **LIT** |
| P2 | still refuses a fake digest | `content_sha256: null` | **LIT** |
| P3 (my guess) | 3 referents still read as classified | OpenAI page: dated September 8, 2026, OpenAI speaking: PARTY_STATEMENT ✓. Scientific American 09-08: reports the allegation and "OpenAI did not immediately respond": REPORTED ✓. Syndicated 10-22 copy: **unreachable** (fetch failed at its site, not found by search) | **AMBER**: 2 of 3 re-checked, both through search-result text (direct fetches weren't sent while an approval request was pending); 1 gone |
| KB | planted "OpenAI conceded the priority dispute" | not supported: a related Scientific American piece says "OpenAI has denied the allegations" | **LIT** |
| H | our I-13 observation hash of the record as fetched | **215728729** (ours, labelled ours; the record's `content_sha256` stays null) | **LIT** |
| L1 | I-13: all 16 basis pairs, min-bound, commutativity, absorption | 0 violations | **LIT** |
| L2 | Lean `Basis.lean`: ≤ each input, commutative, NOT_ESTABLISHED absorbs, allegation + denial < public report | exit 0; axioms propext only (two theorems use none); 0 `sorry` | **LIT** |
| L3 known-bad | Lean: NOT_ESTABLISHED + PUBLIC_REPORT reaches PUBLIC_REPORT | `decide` proved it false; exit 1 | **LIT** |

**Reading:**
1. **The record does what it says.** Four claims, kept apart, and no digest faked. Our own observation hash is the anchor for the next re-observation, and it doesn't pretend to be the record's.
2. **Drift, twice:**
   - the record moved paths in toph-cortex, so ns_review's citation is stale;
   - its first corroborating referent, the syndicated 10-22 copy, no longer resolves. Records rot from the outside.
3. **A nuance the record doesn't keep:** OpenAI's page, by search snippet, says "We recognize the priority of their work on forced Euler". That is OpenAI recognizing priority on **a different result**, not conceding the Navier–Stokes dispute. A careless matcher would misfire on it, which is why the KB was planted. If the owner wants it kept, it is a fifth separate claim: PARTY_STATEMENT, "priority recognized on forced Euler", and nothing more.
4. **The lattice says what the record's design already does.** Combining a hash-type NOT_ESTABLISHED with a public report can't produce a public report, and an allegation plus a denial is not a report. Separate claims stay as weak as their weakest.

**Spend:** pv 5,189 I-13 steps, plus one seal_batch hash (outside the ledger, about the size of a seal); 2 connector reads; 3 web fetch attempts (1 failed at its site, 2 not sent), 2 web searches; 3 Lean runs.

## Closing table · c6_record · 2026-12-11 (thread closed)

| block | question | answer | stamps |
|---|---|---|---|
| v0 | does the C6 record still keep its four claims apart, and do its referents still hold? | yes on the record (4 claims, null digest, our hash 215728729); 2 of 3 referents re-read as classified (AMBER, via search text), the syndicated copy unreachable; the record moved paths | 5 LIT |

**Stamps:** 5 rows, 5 LIT, 0 AMBER, 0 DEAD

**What the board can't see:** the referents' full text (search snippets only); the syndicated copy; whether the allegation or the denial is true (out of scope by design); P3, AMBER, outside the bound rows.

Bound: PV1–PV5, link V1L.

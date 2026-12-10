# ns_map · the 15 closed threads, mapped back to the owner's Navier–Stokes material

Opened 2026-12-10, after the positivity line closed. The topic began with "review my full git history … and 0root.ai for any and all things navier stokes". ns_review v0 made the inventory (11 items). Fifteen threads later, this map says which of those items the work has settled, which it has weakened, and which it hasn't touched.

## v0 · 2026-12-10 · pre-registration (before the map is written)

**What a row is.** One row for each of ns_review's 11 inventory items, plus one for each concept flag ns_review raised about the owner's words ("six terms", "solved", "ring/torroid"). The "six terms" flag belongs to inventory item 9's row; the other two get their own rows.

Each row cites bound rows as `ID:STAMP`. Its status is one of:
- **settled**: cited findings, all LIT;
- **settled with a failure**: cites at least one DEAD;
- **untouched**: no closed thread tested it; no citations.

**The check (`map_check.py`, a text check like closing_check, no machine steps):**
- every cited ID exists on a bound page with the cited stamp;
- a row is "untouched" if and only if it cites nothing;
- every inventory item 1–11 has a row.

**prior.py "claim"** (read before writing): 39 hits; the shown ones are step_edge's closing block and unify L34, a different topic. None is a claims map.

| call | test | pass if |
|---|---|---|
| A1 | inventory coverage | 11 of 11 items have a row |
| A2 | some of the owner's material is untouched by the 15 threads | ≥ 1 untouched row |
| A3 | every citation resolves with its stamp | all |
| A4 known-bad | a planted claim with no citations but status "settled", in a copy | refused, naming the row |
| A5 known-bad | a planted citation with the wrong stamp (NR4:LIT; it's DEAD), in a copy | refused, naming the ID |
| A6 known-bad | a planted invented claim with no citations, status "untouched", in a copy | accepted and counted untouched (not matched to a thread) |

Price: 0 machine programs. One seal program for the evidence; the commit inspection.

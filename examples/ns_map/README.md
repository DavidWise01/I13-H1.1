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

### v0 results · 2026-12-10

The map is `MAP.md`; the check is `map_check.py`.

| call | measured | stamp |
|---|---|---|
| A1 inventory coverage | **11 of 11** items have a row, plus 2 flag rows (m1.out) | LIT |
| A2 ≥ 1 untouched row | **7 untouched**: C2, C4, C6, C7, C10, C12, C13; 5 settled; 1 settled with a failure (C3) | LIT |
| A3 every citation resolves with its stamp | 38 citations, 0 faults (m1.out) | LIT |
| A4 known-bad: "settled" with no citations | refused: `CX: status "settled" with 0 citation(s)` (m4_kb.out) | LIT |
| A5 known-bad: NR4 cited as LIT | refused: `C3: NR4 is DEAD, cited as LIT` (m5_kb.out) | LIT |
| A6 known-bad: an invented claim, no citations | accepted as untouched; the count goes 7 → 8 (m6_kb.out) | LIT |

**Caught by the check, not by me:** my first draft of the map's reading said "6 settled, 6 untouched". The checker counted 5 and 7; I had left C10 and C13 out of my count. The prose was corrected before commit.

**What it means:**
- Everything in your history that makes a **checkable numerical claim** has now been tested. Every fault found is fixed, except the two fixes waiting as open pull requests on your repos: ud0 #1 (the pipe page's false alarms) and mayhem #36 (Millikan's slip).
- The **records** (oasis audits, toph-cortex, convergence) are untouched by design: they make no computation.
- **Two real topics are left untouched:**
  - your 2D periodic solver (C2), never cross-checked against the axisymmetric line;
  - a true **vortex ring with a hole** (C12), which is what your word "torroid" names. Every solver thread ran a swirling ball with no hole.

No bound rows: this is a text map, like close_audit's checks. Evidence sealed below. Spend: 0 machine steps, plus one seal program and the commit inspection.

*Correction, appended after the commit:* A3's "38 citations" was typed, not counted. Counted from MAP.md it is **32**: C1 5, C3 12, C5 7, C8 2, C9 2, C11 4. All 32 resolve; the 0-fault result stands. This is the second number in this block written before it was counted (after the 6/6 prose). Fix proposed: map_check.py should print CITES = n, so the number is never hand-typed.

*Correction, appended:* row C12 misread "torroid". The owner's own brief (toroidal_flow) says "a torroidal flow not a dougnat": the word names the circulation, which Hill's vortex is, not a ring with a hole. The correction is appended to MAP.md. The untouched count drops to 6 in substance. The table is left as written, per the append-only rule.

## v0+1 · 2026-12-11 · close out the Navier–Stokes topic. Pre-registration

**prior.py, count lines verbatim:** "close-out": `PRIOR: 0 hit(s) outside any own thread`; "summary page": `PRIOR: 0 hit(s) outside any own thread`.

**What changes:**
1. **map_check.py reads the LAST map table** (it read the first). This is the same fix closing_check got in its v0+2. It prints `BLOCK = k of n`.
2. **A v0+1 table is appended to MAP.md** (v0's table stays, frozen):
   - C2 moves to settled, citing cross_check;
   - C12 moves to settled, citing C3's Hill-vortex rows (the owner's toroidal flow) plus thin_ring for the ring-with-a-hole;
   - every other row is carried over unchanged.
3. **One close-out page, `ns_map/closeout.html`:** a standalone art-form page in the house pentaptych (five windows, earth to water). Every figure on it is a `<span class="v" data-row="ID">` written by `closeout.py` from the bound pages, never typed.
4. **`trace_check.py`** reads the page:
   - every `.v` span's text must equal its bound row's value;
   - every number inside a figures block (`.fig`) must sit in a `.v` span.

| call | test | pass if |
|---|---|---|
| Z1 | map_check on the v0+1 table | BLOCK = 2 of 2, UNTOUCHED = 5, FAULTS = 0 |
| Z2 known-bad | v0+1 table copy citing CX13 as DEAD (it is LIT) | refused, naming the row |
| Z3 | trace_check on closeout.html | FAULTS = 0, TRACED = the count of spans (the tool's line, pasted) |
| Z4 known-bad | page copy with one traced number hand-altered | refused, naming its row ID |
| Z5 known-bad | page copy with a bare typed number inside a figures block | refused as untraced |

Price: 0 machine programs; one seal program; the commit inspection.

### v0+1 results · 2026-12-11

| call | measured | stamp |
|---|---|---|
| Z1 map_check on the v0+1 table | **BLOCK = 2 of 2, ROWS = 13, CITES = 42, SETTLED = 7, SETTLED_FAIL = 1, UNTOUCHED = 5, FAULTS = 0** (z1.out) | LIT |
| Z2 known-bad: CX13 cited as DEAD | refused: `C2: CX13 is LIT, cited as DEAD` (z2_kb.out) | LIT |
| Z3 trace_check on closeout.html | **TRACED = 28, DATA = 28, FIGS = 4, FAULTS = 0** (z3.out) | LIT |
| Z4 known-bad: HD14 hand-altered on a copy | refused: `HD14: page shows 8.31563, bound row says 8.21563` (z4_kb.out) | LIT |
| Z5 known-bad: a typed number in a figures block | refused: `fig 1: untraced number "13)"` (z5_kb.out) | LIT |

**Caught by the check, on its first run:** my own first draft of the page typed five labels with numbers into a figures block: the wall positions 1.0, 1.31, 1.56, "× 1e18" and "1%". trace_check refused all five, so the labels became words. The rule works on its author.

**The topic, closed out:**
- Of the owner's 11 inventory items plus 2 word-flags: 7 settled, 1 settled with a failure (the swirling solver's leaky floor, fixed), and 5 untouched (three records, the home page, "solved").
- Every checkable numerical claim in the owner's Navier–Stokes material has been tested.
- The close-out page is `ns_map/closeout.html`.

**What the board can't see:** the thin ring's last ~10% (core resolution); advection in the cross-check; any blowup question.

## v0+2 · 2026-12-11 · close-out, second edition: the map after thin_ring v0+4–v0+12, axial_flow, c7_record and c6_record. Pre-registration (before any run)

**prior.py, count lines verbatim:** "closeout": `PRIOR: 4 hit(s) outside any own thread`; "trace_check": `PRIOR: 4 hit(s) outside any own thread`. Both are this map's own v0+1 and its uses.

**Ambiguity flag, best guess:** "close out" could mean editing v0+1's page or writing a new one. Best guess: **a new page**, `closeout2.html`, from a new generator, `closeout2.py`. v0+1's page and script stay frozen (append-only). The new page carries what changed:
- thin_ring's full answer: formula × grid × wall, with the grid AMBER;
- axial_flow's in/out pair;
- the two records re-observed;
- the brace thread, marked **[nobody asked]**: it isn't Navier–Stokes, but it ran in the same session.

Every figure is a traced span. The house's 3-D toroid canvas sits in W5, filled from traced rows.

| call | test | pass if |
|---|---|---|
| Z6 | map_check on the v0+4 table | 13 rows; 10 settled, 1 settled with a failure, 2 untouched; 0 faults |
| Z7 | trace_check on closeout2.html | 0 faults; every figure traced |
| Z8 known-bad | a copy with one hand-typed digit inside a figures block | trace_check reports a fault |
| Z9 | closing_gate --all | every triggered thread passes |
| Lean | `NSMap.lean`, written by the generator from Z6's output: settled + failed + untouched = rows, and untouched = rows − 11 | exit 0, no `sorry`; known-bad off-by-one fails |

Price: no I-13 steps beyond the commit inspection; 4 text checks; 3 Lean runs.

### v0+2 results · 2026-12-11

| call | measured | stamp |
|---|---|---|
| Z6 map_check, v0+4 table | 13 rows; 10 settled, 1 settled with a failure, 2 untouched; 46 citations; 0 faults (z6.out) | **LIT** |
| Z7 trace_check, closeout2.html | 23 traced spans in 5 figure blocks; 0 faults (z7.out) | **LIT** |
| Z8 known-bad: a hand-typed 0.944 in W3's figure | `// fig 3: untraced number "0.944"`, exit 1 (z8_kb.out) | **LIT** |
| Z9 closing_gate --all | **21 triggered, 21 passed** (z9.out) | **LIT** |
| Lean NSMap.lean (written by closeout2.py from z6.out) | counts add up (10 + 1 + 2 = 13), untouched = rows − 11, word flags = 2; exit 0; no axioms; 0 `sorry` (lean_map.out) | **LIT** |
| Lean known-bad: off by one | `decide` proved it false; exit 1 (lean_map_kb.out) | **LIT** |

**Faults caught on the way, by the control (trace_check), before the page shipped:** the first build had 15 untraced digits in figure labels ("C7:", "(1 = yes)", "20-row", "a/R 0.05" and so on). Labels inside a figure block may not carry digits, so they were reworded ("flag", "twenty-row", "thin/middle/fat core"). The core sizes moved to prose outside the figures. Also caught by me: the Lean file first lacked the pre-registered theorem `untouched = rows − 11`; added before the run counted.

**The page:** `ns_map/closeout2.html`. Five windows:
- W1: the map's counts;
- W2: the records and the axial pair;
- W3: the ring's three brakes;
- W4: core size, interactive;
- W5: a 3-D torus whose sectors are the three brakes' costs, read live from the traced spans, plus the governor thread marked [nobody asked].

v0+1's `closeout.html` and `closeout.py` are unchanged.

## Closing · ns_map · 2026-12-11, second edition

- **The owner's Navier–Stokes material, 11 inventory items plus 2 word flags:** 10 settled, 1 settled with a failure (the swirl solver's leaky floor, fixed), 2 untouched: the home page (no fluid content) and "solved" (no axisymmetric grid reaches it).
- **Every record has been re-observed at least once:** C4 by axial_flow; C6 and C7 by their own threads.
- **The open threads' answers are on one traced page,** with 21 of 21 closed threads passing the gate.

**What the board can't see:** any 3-D blowup; the outside mathematics (UNKNOWN); the thin ring's grid factor except by extrapolation (AMBER); records drifting after today.

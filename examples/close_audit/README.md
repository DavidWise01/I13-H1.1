# close_audit: run closing_check.py over the earlier closed threads (read-only)

## v0 · 2026-12-10 · pre-registration (before any run; frozen, later material appended as v0+n)

**Question.** Do the closing tables written before `closing_check.py` existed meet its rule: every DEAD row with a reason, and the counts matching the record? Where they fail on format alone, is each DEAD row's reason still present somewhere in the thread's text?

**Threads.** ns_review, leak_scale, upwind_order, ns_close (each has a closing table); wide_limiter and runner_steps (none). fine_step is the known-good: it must still pass.

**Method.**
- `closing_check.py` is run unchanged on each thread.
- A second, looser read-only scan (`reason_scan.py`) counts, for each DEAD row id, the README lines that mention the id outside the bound-row tables. An id with zero mentions has no written reason anywhere.
- Text checks only: no I-13 programs.

**Calls.**
- A1: wide_limiter and runner_steps fail with `SECTION_FOUND = 0`.
- A2: ns_review, leak_scale and upwind_order fail on format (no `**Stamps:**` line, so `COUNTS_MATCH = 0`). ns_close fails the same way: its table predates the rule.
- A3: reason_scan finds every DEAD id of the 6 threads mentioned at least once: **21 of 21** (ns_review 10, leak_scale 3, upwind_order 4, wide_limiter 1, runner_steps 1, ns_close 2).
- A4 (known-good): fine_step passes (exit 0).
- No fixes this turn. Any fix comes later, appended.

**Ambiguity, best guess committed.** "Mentioned" is a weaker test than "has a reason". An id may appear only in a row list (like "NR1–NR47"), which a scan for the literal id won't count. So a 0 means *no* reason for certain, while a 1 or more means only *possibly* one. Each hit is therefore printed with its line, so it can be read.

**prior.py "closing_check":** hits fine_step v0+2 only.

**Price:** 0 machine steps, about 8 calls.

### v0 results · 2026-12-10

| call | measured | stamp |
|---|---|---|
| A1 wide_limiter and runner_steps have no closing table | `SECTION_FOUND = 0` for both (CA1, CA2) | LIT |
| A2 the four older tables fail on format only | upwind_order and ns_close: section found, counts line missing (CA5, CA6). **ns_review and leak_scale: section not found** (CA3, CA4). Their tables sit under `### Closing table`, and the check looks only for `## Closing table` | **DEAD** (2 of 4) |
| A3 every DEAD id mentioned in its thread's text, 21 of 21 | **9 of 21** by row id (CA7). Older threads write their reasons under call labels (C3, E1, O1b …), not row ids | **DEAD** |
| (the real question) is every DEAD reason written down? | **21 of 21** (CA9, link A1L). 19 by the call-label scan, which maps each row to its label through the row's own description and searches that version's block for a DEAD line (CA8). UO4 and UO5 were written up in a later block, after three reprices, and the id scan finds them (link A2L) | LIT |
| A4 known-good fine_step passes | exit 0 (CA10) | LIT |

**What the audit says.** No reason is missing: every one of the 21 DEAD calls across the six threads is written up beside its measured value. What fails is the *format* the new check expects:
- two threads have no closing table at all (wide_limiter, runner_steps);
- two have one under a `###` heading the check can't see (ns_review, leak_scale);
- none has a `**Stamps:**` line;
- none lists its DEAD rows as `- ID: reason`.

**Two ways to fix it, for a later turn (nothing edited here):**
- (a) Teach `closing_check.py` the older forms: accept `###` headings, and accept a reason found by call label.
- (b) Append a short standard closing block (a stamps line and `- ID: reason` lines) to each of the six threads, without touching their frozen tables.

(b) is the house rule's way: append, don't edit. (a) would make the check accept looser evidence.

Spend: 0 machine steps. Bound: CA1–CA10 (3 DEAD), links A1L–A2L, seals S307–S316.

## v0+1 · 2026-12-10 · standard closing blocks for the six older threads. Pre-registration (before any change)

**Change 1: the check.** `closing_check.py` v0+1 reads the **last** `## Closing table` section (`rfind`), not the first. An appended standard block then wins over an older table above it. Nothing else in the check changes.

**Change 2: the blocks.** `append_blocks.py` appends one block to the end of each of the six READMEs: ns_review, leak_scale, upwind_order, ns_close, wide_limiter, runner_steps. Each block has:
- the heading `## Closing table (standard form) · <thread> · 2026-12-10`;
- one line saying the block is appended and the original closing text above is unchanged;
- the stamps line, with counts read from the thread's bound page;
- one `- ID: reason` line per DEAD row. The reason is the line this audit's scans found (v0), with table pipes and bold marks removed and the call label kept. Nothing is paraphrased.

**First-principles note.** Appending under `## Closing table` makes these blocks the "last section" the check reads. For upwind_order and ns_close, whose old tables are also under `##`, that's exactly why change 1 must land first. If it didn't, the check would read the old table and fail.

**Calls.**
- B1: before change 1, fine_step passes. After it, fine_step still passes.
- B2: after the blocks, `closing_check.py` passes on all 7 threads (6 + fine_step).
- B3: the blocks only add text. `git diff --numstat` shows 0 deleted lines in all six READMEs.
- B4 (known-bad): a copy of ns_review's README with one appended reason line removed (NR44) fails, naming NR44.
- B5: the reasons are copied, not written by me. Each appended reason line, with its `- ID: ` prefix dropped, appears verbatim in `reasons.json`, the extracted scan lines (21 of 21).

**prior.py "closing block":** 2 hits, both in closing tables I wrote earlier.

**Price:** 0 machine steps, about 14 calls.

### v0+1 results · 2026-12-10

| call | measured | stamp |
|---|---|---|
| B1 fine_step passes before and after the checker change | exit 0, then exit 0 (CA11), after one fix (below) | LIT |
| B2 all 7 threads pass | **7 of 7** (CA12) | LIT |
| B3 append-only | 63 lines added, **0 deleted** across the six READMEs (CA13, CA14) | LIT |
| B4 known-bad: NR44's appended reason removed | exit 1, `MISSING reason for NR44`, 9 of 10 listed (CA15, CA16) | LIT |
| B5 reasons copied, not written | 21 of 21 appended lines equal the extracted lines (CA17). All 21 source lines were already in the READMEs, whole, before this turn (CA18) | LIT |

**Caught by B1, fixed before any block was appended:** my first edit to `closing_check.py` put an inline `#` comment in the middle of a line. It swallowed `sec = …` after it, and the check crashed. That's the same mistake wide_limiter v0+2 recorded (RULEBOOK v0+90). The comment now has its own line.

**The six threads' closing records now meet the standard form, and nothing that was frozen was edited:**
- every DEAD row has its reason in the thread's own words;
- every stamps line matches its bound page;
- the check that enforces this reads the last closing section, so later threads can do the same.

Spend: 0 machine steps. Bound: CA11–CA18, links A3L–A6L, seals S317–S323.

## v0+2 · 2026-12-10 · the closing check at the commit door. Pre-registration (after listing which threads would trigger, before any change)

**Change.**
- New `machina/closing_gate.py`. For each thread it's given, if the thread's README has a line *starting* with `## Closing table` and the thread has a bound page, it runs `closing_check.py` and reports a refusal naming the thread on failure.
- The pre-commit hook runs it on every staged `examples/<thread>/README.md`.
- `bound_guard4.py` gains step 9, which runs it on all threads. That's the second copy of the rule, so it gets its own refusal test (RULEBOOK v0+94).

**First-principles correction to last turn's trigger.** I recommended triggering on a README that "contains `(thread closed)` or `## Closing table`". A substring trigger catches close_audit, whose pre-registration *mentions* the heading in prose (line 56) without being closed. Run on close_audit, the check would refuse a thread that is still open. The trigger is therefore the line-start heading the check itself reads. Measured before any change:
- exactly 7 READMEs have it (fine_step, leak_scale, ns_close, ns_review, runner_steps, upwind_order, wide_limiter);
- all 7 pass today;
- close_audit has 0.

**Calls.**
- D1: `closing_gate.py` over every thread: 7 triggered, 7 pass, 0 refused; close_audit is not triggered.
- D2 (known-bad, end to end): stage ns_review's README with NR44's appended reason line removed, then `git commit`. It is refused, the message names ns_review, and HEAD is unchanged. The working tree is restored from HEAD afterwards.
- D3 (known-good): stage close_audit's README (open thread, with the heading only in prose) and run the hook. Exit 0, and no closing check runs on it.
- D4 (known-bad, the inspection's own copy): with the same NR44 removal unstaged in the working tree, run `bound_guard4.py`: `GUARD4 FAIL` with a `CLOSING:` line naming ns_review.
- D5: after restoring, `bound_guard4.py` passes.

**prior.py "thread closed":** many hits, all in the closing lines themselves. The door rule is new.

**Price:** 2 direct guard runs at about 51k steps each (the matching run: close_audit… ns_close v0+3 H1/H2). No I-13 programs of my own. About 14 calls.

### v0+2 results · 2026-12-10

| call | measured | stamp |
|---|---|---|
| D1 gate over every thread | 7 triggered, 7 passed, 0 refused; close_audit is not triggered (d1.out) | LIT |
| D2 known-bad through the real hook | `git commit` with NR44's reason removed: exit 1, `REFUSE ns_review … MISSING reason for NR44`, HEAD unchanged (d2.out) | LIT |
| D3 open thread at the door | close_audit's README staged, hook exit 0, `TRIGGERED = 0` (d3.out) | LIT |
| D4 known-bad through the inspection's own copy | `GUARD4 FAIL`, one failure only: `CLOSING: REFUSE ns_review` (d4.out) | LIT |
| D5 clean inspection | `GUARD4 PASS` (d5.out) | LIT |
| price | **237,273** steps per direct run, not the 51k I copied from ns_close v0+3. Those runs had an unchanged `bound_guard4.py`; this one re-checks the inspection's own seal, because the inspection file itself changed | priced low, under the stop |

**Disclosed:**
- D4 was first run before `reseal_meta.py`, so it also failed on the inspection's own stale seal (M16). I resealed and re-ran it, and d4.out is the clean re-run: one failure, the closing one.
- The gate reads each thread's working-tree README, not the staged copy. In every test above the two were identical. A commit that stages one version while the working tree holds another would be checked against the working tree. It's a known limit, not tested.
- The ns_review README was restored from HEAD after D2 and D4; `git status` shows no change to it.

## v0+3 · 2026-12-10 · the door reads the staged copy; then close this thread. Pre-registration (before any change)

**Change.**
- `closing_check.py` v0+2 takes an optional third argument, the bound-page path (default unchanged).
- `closing_gate.py --staged` reads each thread's README and bound page from the **index** (`git show :path`) into a temporary folder, and checks those files.
- The hook passes `--staged`. `bound_guard4.py` step 9 keeps reading the working tree, because it checks the tree as it stands.

**First principles.** A pre-commit hook runs while the index holds exactly the bytes the commit will record. The working tree can differ: unstaged edits, or a file fixed after staging. Checking the working tree is a time-of-check/time-of-use gap. The trigger, the README and the bound page all have to come from the index.

**Calls.**
- E1: `closing_gate.py --staged --all`, with nothing staged (index = HEAD): 7 triggered, 7 pass.
- E2 (the gap, shown before it's fixed): stage ns_review's README with NR44's reason removed, then restore the working tree to the good version. The **old** gate mode (working tree) passes it, exit 0. That's the gap.
- E3 (TOCTOU known-bad, the fix): in the same state, the **real** `git commit` through the new hook is refused, naming ns_review, and HEAD is unchanged.
- E4: the index is restored, and `git status` shows ns_review unchanged.
- E5 (closing): append close_audit's standard closing block. Its DEAD rows are CA3, CA4 and CA7. Their reasons are quoted from this README's own result lines, cleaned as in v0+1. The block is committed through the door: 8 triggered, 8 pass.

**prior.py "staged copy":** 1 hit, the v0+2 disclosure this fixes.

**Price:** no I-13 programs. The binding commit runs the inspection (about 1M steps). About 14 calls.

## Closing table · close_audit · 2026-12-10 (thread closed)

| block | question | answer | stamps |
|---|---|---|---|
| v0 | do the older closing tables meet the new check, and is every DEAD reason written? | every one of the 21 reasons is written (19 by call label, 2 by row id); every failure was format only | 7 LIT, 3 DEAD |
| v0+1 | tidy them without editing frozen text | standard blocks appended to six threads: 63 lines added, 0 deleted, 21 reasons verbatim; 7 of 7 pass | 8 LIT |
| v0+2 | enforce it at the commit door | closing_gate.py wakes on the line-start heading; a real commit missing a reason is refused; the inspection's own copy refuses too | 11 LIT |
| v0+3 | check the staged copy, not the working tree | the old mode passed a bad staged copy (the gap); the staged-mode door refused the real commit | 8 LIT |

**Stamps:** 37 rows, 34 LIT, 0 AMBER, 3 DEAD

**The DEAD rows, each reason quoted from this README's own v0 result-table lines** (a first extraction took CA7's reason from the pre-registered call line, which also contains "DEAD"; corrected to the result line before this block was committed):
- CA3: A2 the four older tables fail on format only — upwind_order and ns_close: section found, counts line missing (CA5, CA6). ns_review and leak_scale: section not found (CA3, CA4). Their tables sit under `### Closing table`, and the check looks only for `## Closing table` — DEAD (2 of 4)
- CA4: A2 the four older tables fail on format only — upwind_order and ns_close: section found, counts line missing (CA5, CA6). ns_review and leak_scale: section not found (CA3, CA4). Their tables sit under `### Closing table`, and the check looks only for `## Closing table` — DEAD (2 of 4)
- CA7: A3 every DEAD id mentioned in its thread's text, 21 of 21 — 9 of 21 by row id (CA7). Older threads write their reasons under call labels (C3, E1, O1b …), not row ids — DEAD

**What the board can't see:** whether other clones have installed the hook (the inspection enforces the closing rule everywhere regardless); threads closed before any of this that never had a bound page; tool calls and wall-clock time.

Bound: CA1–CA37, links A1L–A10L. RULEBOOK v0+98 to v0+101.

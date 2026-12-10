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

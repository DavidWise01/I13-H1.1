# ns_close: one closing status page for the whole Navier–Stokes review

## v0 · 2026-12-10 · the closing page. Pre-registration (written after counting the inputs, before writing the page or the checker)

**Question.** Where does every thread of the Navier–Stokes review stand: question, answer, LIT/AMBER/DEAD, spend, open items and who owns them?

**Scope (ambiguity flagged, best guess committed).** The review began with `ns_review` v0 (2026-12-09 21:39 UTC). The threads it opened, each with its own bound page, are `ns_review`, `leak_scale`, `upwind_order`, `wide_limiter` and `runner_steps`: **five threads**. The NS-flavoured threads written earlier the same day (`psi_mms`, `visc_mms`, `helicity`, `wake`, `circulation`, `casimir`, `ball_line`, `two_ring`, `runners`) were *inventoried* by the review (ns_review v0, row 3), not run by it. They get one line of stamp counts and no spend.

**First-principles corrections, made before writing.**
1. Last turn's reply said "six threads, including the site checks". The site checks are ns_review v0+6 to v0+16, so they are in ns_review's bound page. That makes **5** threads, not 6.
2. "Spend" here means I-13 machine steps written to ledgers. Tool calls are not in any ledger, so the page does not sum them. ns_review v0 (the inventory) ran no VM and has no ledger.
3. A ledger is **any .json in the thread folder with `spent` and `runs`**, not only files named `*ledger*`. The name-only glob misses `runner_steps/s5.json` (1,023 steps: the charged crash).
4. Open items come from the live GitHub API, not from memory. ud0 #6, which memory still listed as open, is **merged**.

**Test.** `status_build.py` writes `status.out` (one KEY per number: rows, stamp counts and ledger spend per thread, plus totals). `STATUS.md` is written by hand and cites each number as `(NCn)`. `status_check.py` checks every cited number against its bound row, and re-derives each bound value from the BOUND pages and ledgers.

**Calls.**
- C1: all 5 threads appear on the page (5 of 5).
- C2: total spend = the sum of the ledgers. Predicted **37,029,619** (3,254,169 + 6,613,222 + 16,907,004 + 10,254,201 + 1,023).
- C3: every DEAD row is listed with a one-line reason. Predicted **19 of 19** (ns_review 10, leak_scale 3, upwind_order 4, wide_limiter 1, runner_steps 1).
- C4 (known-bad): a copy of STATUS.md with one spend figure changed (upwind_order 16,907,004 → 16,970,004) must fail the checker (exit 1, 1 mismatch).
- C5: the real page checks clean (0 mismatches). Stamps predicted at 249 LIT, 0 AMBER, 19 DEAD over 268 rows.

**prior.py "closing table":** it hits ns_review v0+5/v0+6 and upwind_order's closing table. A page across threads is new.

**Price:** no VM. About 12 calls.

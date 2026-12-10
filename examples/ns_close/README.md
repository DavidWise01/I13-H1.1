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

### v0 results · 2026-12-10

| call | measured | stamp |
|---|---|---|
| C1 all 5 threads listed | 5 of 5 (NC39) | LIT |
| C2 total spend 37,029,619 | ledger total **38,259,530** (NC34), off by 1,229,911 (NC35) | **DEAD** |
| C3 every DEAD listed with a reason | 19 of 19 (NC40); the known-bad with one reason stripped drops to 18 and fails (NC44) | LIT |
| C4 known-bad planted spend | 16,732,006 → 16,723,006 caught: 1 mismatch, exit 1 (NC43) | LIT |
| C5 real page clean; stamps 249 / 0 / 19 over 268 | 0 mismatches over 38 citations (NC41, NC42); 249 LIT, 0 AMBER, 19 DEAD over 268 rows (NC24–NC27) | LIT |

**Why C2 died.** I predicted 37,029,619 from the name-only glob plus s5.json. I then counted under correction 3's rule, "any .json with `spent` and `runs`", which also picks up three gate-test ledgers:
- leak_scale's `good.json` and `kb.json`, holding 1,051,905 of **replays** (re-bills of ns_review's real 761,905 run and of a made-up 290,000 run);
- upwind_order's `g2.json`, holding 178,002, of which 178,000 is **estimates** charged at projection.

The miss is exactly replays + g2 + two 2-step tests (link N7).

**What the page now reports for spend.**

| measure | steps |
|---|---|
| ledger total | 38,259,530 |
| minus replays | 1,051,905 |
| = charged | 37,207,625 |
| of which estimates | 353,000 (g2's 178,000 plus uo2's 175,000 crash estimate) |
| = **measured** | **36,854,625** |

**Correction to upwind_order's closing line (appended here; that README stays frozen):** its 16,907,004 missed `g2.json`. Its ledgers hold 17,085,006, of which 16,732,006 were measured (NC13, NC15).

**Open items, from the live API:**
- I13-H1.1 #67: open.
- ud0 #7: open.
- mayhem #36: open.
- ud0 #6: **merged** (memory had it as open).

Thread spend: 680 VM steps (close_ledger.json: 4 builds of status.i13).

Bound: NC1–NC44 (1 DEAD), links N1–N7 (7/7), known-bad caught (OK_NC40, OK_L_N4), seals S253–S258. RULEBOOK v0+91. The page is `STATUS.md`.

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

## v0+1 · 2026-12-10 · test ledgers carry their own flag. Pre-registration (written after listing the ledgers, before any change or run)

**Question.** Can spend totals tell test ledgers from real ones by a flag the ledger carries, instead of by reading words inside its entries?

**Change.** `launch.py` v0+4 adds `Ledger(..., test=True)`, which writes `"test": true` into the ledger file. The default, `test=False`, writes no new key, so ordinary ledgers are unchanged. The ledgers built to test the gate get the flag added by hand, and this block records that edit.

**Which ledgers are tests (ambiguity flagged, best guess committed).** There are 29 ledger files in the repo. Four were built to test the launcher, not to compute anything:
- leak_scale `good.json` and `kb.json` (gate replays);
- upwind_order `g2.json` (error-charging tests);
- runner_steps `s5.json` (the crash-billing test).

`s5.json` is a judgement call. Its 1,023 steps were really measured, but its purpose was testing the launcher, so I flag it. That does not change the grand measured total; it only moves 1,023 steps to the test side.

**First-principles corrections to last turn's recommendation, made before running.**
1. Last turn called "measured total unchanged at 36,854,625" under the flag-only rule. That is wrong as stated. Excluding the four test ledgers whole also drops the real steps they measured: 2 + 2 (leak_scale tiny runs) + 2 (g2_G3) + 0 (g2_G1) + 1,023 (s5) = **1,029**. The correct calls are:
   - real ledgers: charged **37,028,596**; uo2's crash estimate of 175,000 is still in there; measured **36,853,596**;
   - test ledgers: charged **1,230,934**, of which measured **1,029**;
   - grand measured = 36,853,596 + 1,029 = **36,854,625**, unchanged.
2. Last turn's known-bad said "removing the flag must make the total jump by exactly 1,229,907". No single ledger holds that. Removing the flag from one ledger moves exactly that ledger's `spent`. I'll unflag `kb.json`, so the predicted jump is **761,907**.

**What still reads a note.** uo2's 175,000 is a crash estimate written as a correction entry before the runner printed steps on error. That one figure still comes from reading the note. New crashes can't create more of these once pull request #67 is merged.

**Calls.**
- F1: `Ledger(test=True)` writes `"test": true`; the default writes no `test` key. Tried on two throwaway ledgers.
- F2: all 25 non-test ledgers are byte-identical before and after (sha256, 25 of 25).
- F3: the flag-only real charged total is 37,028,596. That is also C2's dead forecast (37,029,619) minus s5's 1,023, because the name-only glob happened to pick exactly the non-test ledgers plus s5.
- F4: test charged 1,230,934, of which measured 1,029. Grand measured 36,854,625, the same as v0.
- F5 (known-bad): with `kb.json` read as unflagged, the real charged total jumps by exactly 761,907.

**prior.py "test ledger":** the only hit is this thread's v0. The flag is new.

**Price:** three tiny I-13 programs, about 900 steps in total; stop 3,000.

### v0+1 results · 2026-12-10

| call | measured | stamp |
|---|---|---|
| F1 `test=True` writes the flag; the default writes no key | 1 / 0 (NC45, NC46) | LIT |
| F2 25 of 25 non-test ledgers byte-identical | **24 of 25** (NC47). The one change is this thread's own `close_ledger.json`, which gained the 2 runs of this check, with old runs kept as a prefix (NC48, NC49) | **DEAD** as called, append-only in fact |
| F3 real charged from the flag alone, 37,028,596 | 37,028,596 (NC50) = C2's dead forecast − 1,023 (link N12) | LIT |
| F4 test charged 1,230,934, measured 1,029; grand measured 36,854,625 | exact on all three (NC53–NC56); real measured 36,853,596 (NC52) | LIT |
| F5 known-bad: `kb.json` read as unflagged | real charged jumps exactly 761,907 (link N8); grand measured drifts 761,905 from v0, so it makes noise (NC58) | LIT |

**The edits:** `launch.py` v0+4 gains `test=` (default off). Four ledgers gained one key each, `"test": true`, and nothing else in them changed (git diff: 1 line per file plus the comma). F1's throwaway ledgers were deleted after the run; f1.out keeps the result. STATUS.md has a v0+1 section, and its checker still passes (45 cited numbers, 0 mismatches, status_check_v1.out).

**Still read from a note:** uo2's 175,000 crash estimate (NC51). It disappears from future totals only in the sense that no new ones arise once pull request #67 is merged.

Thread spend this block: 60 VM steps (f1 4 + 4, flag_a 26, flag_kb 26).

Bound: NC45–NC58 (1 DEAD), links N8–N12 (12/12 in the chain), known-bad caught (OK_NC50, OK_L_N8, OK_L_N11, OK_L_N12), seals S259–S264. RULEBOOK v0+92.

## v0+2 · 2026-12-10 · the commit check refuses unflagged test ledgers. Pre-registration (after reading the hook and the guard, before any change)

**Question.** Can the commit-time check make the test flag a rule, so that the next thread can't build an unflagged test ledger?

**First-principles corrections to last turn's recommendation, made before any change.**
1. **The hook would never see a ledger.** `pre-commit` runs `bound_guard4.py` only when `BOUND.md`, `SEAL.md` or `SEAL_META.md` is staged. A commit that adds only a ledger .json would skip the check entirely, so the rule would never fire. The fix is a new, cheap `ledger_guard.py` that the hook runs whenever any `examples/**/*.json` is staged, and that `bound_guard4.py` also runs as its step 8.
2. **"unmeasured implies test" is wrong.** Under launch.py v0+2, a *real* run that crashes without a printed count is charged its projection as kind `unmeasured`. That is an estimate in a real ledger, not a test. Only `replayed` means "not real spend": a replay re-bills an old run without running it. The rule is: **a ledger with any `replayed` entry must carry `"test": true`**. Estimates in real ledgers are counted and reported, never refused.
3. **uo2 needs no exemption.** Its 175,000 estimate is a correction note, not a replayed entry, so the corrected rule passes it as written. There is no named exemption, and so no list that someone has to keep up to date.

**Calls.**
- G1: today's repo passes: 29 ledgers, 0 refused.
- G2 (known-bad): a copy of `good.json` with its flag removed is refused, naming the file.
- G3 (known-bad): a new ledger with one `replayed` entry and no flag is refused, naming the file.
- G4 (known-good, guarding against my original over-broad rule): a real ledger with one `unmeasured` entry and no flag passes, and is reported as 1 estimate.
- G5 (end to end): through the real hook, staging G3's file and running `git commit` is refused, with HEAD unchanged. Staging a good ledger only (no BOUND files) passes, and the full guard does not run.

**prior.py "hook":** it hits visc_mms v1 and others where the word "hook" appears; none is about ledgers. The ledger rule is new.

**Price:** no I-13 programs for the rule; it is a structural lint like the guard's step 3. The binding commit runs the full guard once, about 1.5M steps, as every binding commit does. About 14 calls.

### v0+2 results · 2026-12-10

| call | measured | stamp |
|---|---|---|
| G1 the repo passes | 29 ledgers, 0 refused, 0 estimates in real ledgers (NC59, NC60) | LIT |
| G2 known-bad: good.json copy with the flag removed | refused, naming `leak_scale/good_copy.json` (NC61) | LIT |
| G3 known-bad: new ledger, one replayed entry, no flag | refused, naming `wide_limiter/new_ledger.json` (NC62) | LIT |
| G4 known-good: real crash estimate, no flag | passes; 1 estimate reported (NC63, NC64) | LIT |
| G5 the real hook, end to end | `git commit` with G3's file staged exits 1 and HEAD is unchanged (NC65, NC66). With a good ledger staged the hook exits 0, and the full guard does not run (NC67, NC68) | LIT |
| guard4 step 8 refuse path | wired, and passes clean trees; its refusal has not been exercised (the hook's has) | AMBER (NC69) |

**The changes:**
- `machina/ledger_guard.py` (new).
- `machina/hooks/pre-commit` runs it on any staged `examples/**/*.json`. It is installed in this clone; other clones need the one-line `cp` from the hook's header.
- `bound_guard4.py` gains step 8, which runs the same rule.

The G2–G4 planted files lived only in `/tmp` copies. G5's planted files were unstaged and deleted after the run, and `git status` was clean apart from this block's own files.

Thread spend this block: 0 VM steps. Bound: NC59–NC69 (1 AMBER), links N13–N15 (15/15 in the chain), known-bad caught (OK_NC59, OK_L_N14), seals S265–S271. RULEBOOK v0+93.

## v0+3 · 2026-12-10 · the inspection's own refusal, then close. Pre-registration (before any run)

**Question.** Does `bound_guard4.py` step 8 refuse an unflagged replay ledger by itself, without the hook? This resolves NC69 (AMBER). Then the thread gets its closing table.

**Method.**
1. Plant G3's ledger (one `replayed` entry, no flag) at `examples/wide_limiter/new_ledger.json` in the working tree, unstaged.
2. Run `bound_guard4.py` directly from `machina/`.
3. Remove the file and run it again.

Both runs go against HEAD with nothing else changed, so only the full-page checks run.

**Calls.**
- H1 (known-bad): the planted run prints `GUARD4 FAIL` with the line `LEDGER: REFUSE wide_limiter/new_ledger.json` and exits 1.
- H2: the clean run prints `GUARD4 PASS` and exits 0.
- H3: NC69 stays as written (AMBER); a new row records the refusal as LIT.
- H4: the closing table lists every block (v0 to v0+3) and both DEAD rows (C2 = NC34, F2 = NC47), each with its one-line reason.

**Ambiguity, best guess committed.** The price assumed about 1.8M steps per run, the size of the binding-commit runs. Those runs also forged new rows. A run with no new rows should cost less, so I take 1.8M as the ceiling. The run's printed step count is the measurement.

**prior.py "closing table":** hits ns_review, upwind_order and this thread's v0. Closing tables are the house form.

**Price:** two guard runs, at most about 3.6M steps; stop 4.5M. No I-13 programs of my own.

### v0+3 results · 2026-12-10

| call | measured | stamp |
|---|---|---|
| H1 known-bad: the inspection run with an unflagged replay ledger planted | `GUARD4 FAIL`, `LEDGER: REFUSE wide_limiter/new_ledger.json`, exit 1 (NC70, NC71) | LIT |
| H2 the clean run after removing it | `GUARD4 PASS`, exit 0 (NC72) | LIT |
| H3 NC69 kept as AMBER; the refusal recorded as new row NC71 | done | LIT |
| price | 51,146 steps per run (NC73, NC74). The 1.8M ceiling was 35× too high: binding commits cost more because they forge every new row, and these runs forged none | (priced high, not over) |

`git status` was clean after the runs, and the planted file never reached the index.

## Closing table · ns_close · 2026-12-10 (thread closed)

| block | question | answer | stamps |
|---|---|---|---|
| v0 | one page for the whole NS review | `STATUS.md`: 5 threads, 268 rows (249 LIT, 0 AMBER, 19 DEAD), 38 cited numbers checked against their rows, the planted wrong spend caught. Measured spend 36,854,625 steps, with replays and estimates shown apart. upwind_order's closing total corrected (+178,002) | 43 LIT, **1 DEAD** |
| v0+1 | can ledgers say whether they're tests? | `Ledger(test=True)` writes `"test": true`; 4 ledgers flagged. Real charged 37,028,596 from the flag alone; grand measured unchanged to the step; unflagging one ledger moves exactly its amount | 13 LIT, **1 DEAD** |
| v0+2 | can the commit check enforce it? | `ledger_guard.py`: a replay with no flag is refused, and an estimate in a real ledger is reported. The hook wakes on any staged json; refused a real commit, with history unmoved | 10 LIT, 1 AMBER |
| v0+3 | does the inspection's own copy refuse? | yes: FAIL naming the file, then PASS once it was removed; 51,146 steps a run | 5 LIT |

**The two DEAD rows:**
- NC34 (C2): I forecast the total under one rule for "ledger" and counted it under another. Missed by 1,229,911, explained to the step (link N7).
- NC47 (F2): "25 of 25 ledgers untouched" got 24. The 25th was this thread's own ledger, which the check itself appended to, keeping its old entries.

**The AMBER:** NC69, kept as written. It is resolved by NC71.

**Spend:** 732 I-13 steps in `close_ledger.json`. The guard runs are in no ledger: 3 binding commits at 1.46M, 1.54M and 1.78M, plus this block's 2 × 51,146.

**What the board can't see:**
- Tool calls and wall-clock time.
- Whether other clones have installed the new hook (one `cp` each).
- uo2's 175,000 estimate is still read from a note until runner pull request #67 is merged.

Bound: NC1–NC74 (2 DEAD, 1 AMBER), links N1–N17, seals S253–S274. RULEBOOK v0+91 to v0+94. **The Navier–Stokes review is closed.**

## Closing table (standard form) · ns_close · 2026-12-10

*Appended by close_audit v0+1. The original closing text above is unchanged; this block restates it in the form `machina/closing_check.py` reads. Each reason is the thread's own line, with table cells joined by " — " and bold marks removed.*

**Stamps:** 74 rows, 71 LIT, 1 AMBER, 2 DEAD

- NC34: C2 total spend 37,029,619 — ledger total 38,259,530 (NC34), off by 1,229,911 (NC35) — DEAD
- NC47: F2 25 of 25 non-test ledgers byte-identical — 24 of 25 (NC47). The one change is this thread's own `close_ledger.json`, which gained the 2 runs of this check, with old runs kept as a prefix (NC48, NC49) — DEAD as called, append-only in fact

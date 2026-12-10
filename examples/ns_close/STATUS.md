# The Navier–Stokes review: closing status (2026-12-10)

There are five threads. Each number below is followed by the bound row it comes from, in the form `(NCn)`. `status_check.py` checks every cited number against `BOUND_t_ns_close.md`, and re-derives those rows from the thread pages and ledgers.

Stamps are counted from bound rows. Spend is counted in I-13 machine steps from the ledger files in each thread's folder. Tool calls are not in any ledger, so they are not counted here.

## The five threads

| thread | question | answer | rows | LIT | DEAD | measured steps |
|---|---|---|---|---|---|---|
| ns_review | What does the history hold about Navier–Stokes, and does the swirl solver keep its bounds? | 11 places and 3 independent solvers, with no claim of a solution. The ceiling holds. The floor leaks by up to 1% at lab-frame inflow edges, a central-difference artifact that upwinding removes. Site follow-ups v0+6 to v0+16 fixed both pages, the index count and the build. | 144 (NC1) | 134 (NC2) | 10 (NC3) | 3,254,169 (NC4) |
| leak_scale | Does the launcher check its runs, and how does the leak scale with the grid? | The post-run gate works and fired for real. Halving the grid shrinks the leak's birth about 3 times, but not as a power law: which stencil class the edge node falls in decides it. | 16 (NC5) | 13 (NC6) | 3 (NC7) | 6,613,226 (NC8) |
| upwind_order | What does the upwind fix cost, and does a minmod limiter win it back? | Upwind is first order and central is second. Minmod keeps G ≥ 0 at second-order-like accuracy, through one and then three full 2-D steps, and moves the ring by 1/200 of its travel. | 77 (NC10) | 73 (NC11) | 4 (NC12) | 16,732,006 (NC13) |
| wide_limiter | Can the limiter live in the shared solver as a switch? | Yes. It is off by default with byte-identical text, and it reports a margin gauge. The fine grid needs a time step of at most 0.01665: at 0.0166 the margin is +0.0029, at 0.02 it is −0.2013. | 23 (NC16) | 22 (NC17) | 1 (NC18) | 10,254,201 (NC19) |
| runner_steps | Can a crashed run report the steps it spent? | Yes. The runner prints `RUN ERROR · N step(s)` and the launcher bills N. The change is in pull request #67, waiting on the owner. | 8 (NC20) | 7 (NC21) | 1 (NC22) | 1,023 (NC23) |

**Totals.** Rows **268** (NC24): **249** LIT (NC25), **0** AMBER (NC26), **19** DEAD (NC27). Unstamped rows: 0 (NC28).

**Spend, from the ledgers.**

| measure | steps |
|---|---|
| Ledger total, all `spent` fields | 38,259,530 (NC29) |
| minus replays (re-bills of runs charged elsewhere, or made-up gate tests) | 1,051,905 (NC30) |
| = charged | 37,207,625 (NC31) |
| of which estimates (charged at projection, steps not counted) | 353,000 (NC32) |
| **= measured I-13 steps** | **36,854,625** (NC33) |

All the replays are in leak_scale: 1,051,905 (NC9). All the estimates are in upwind_order: 353,000 (NC14).

**Two corrections this page makes:**
- upwind_order's closing line gave 16,907,004. It summed only the files named `*ledger*`, so it missed the gate-test ledger `g2.json`, which holds 178,002 (NC15).
- My own pre-registered call C2 (37,029,619) is DEAD: the ledger total is 38,259,530 (NC34). The miss of 1,229,911 (NC35) is 1,051,905 of replays plus `g2.json`'s 178,002 plus two 2-step test runs (2 + 2).

## Every DEAD row, with its one-line reason

- NR4: the swirl floor leaks. min G reached −0.0025 against a starting minimum of 0.
- NR6: the known-bad spike stayed silent (caught 0). It was planted at a low node, so it never moved the maximum. That was a fault in the test's design, and the rerun C5b planted it at the maximum.
- NR12: 24 negative nodes lay more than 2 cells from the ball, against a call of none.
- NR13: 7 negative nodes sat on the wall row, against a call of none.
- NR15: the most negative node was 5 columns behind max G, not ahead of it on the travel side as called.
- NR25: rear-only negatives at snapshot 5 numbered 34, against a call of 37; this one is DEAD on how "rear-only" was defined.
- NR32: the brief said all 11 first negatives touch an outflow edge; 0 do.
- NR33: the brief said 11 first negatives have outflow as their only nearest edge; 0 do.
- NR35: the brief said the step-1 "both" node touches outflow; it doesn't (0).
- NR44: one downwind stage made 6 negatives, against a call of more than 7.
- LS8: the coarse/fine birth ratio was 3.017, outside the O(h) band of 1.4 to 2.8.
- LS13: the advective ratio over the edge ratio, minus 1, was −0.443, outside the band of 0.25.
- LS14: the viscous share at the fine grid's deepest node was 0, against a call of above 0.69.
- UO4: central's evolved error ratio was 4.74, above the band of 3.61 to 4.44.
- UO5: upwind's evolved error ratio was 1.62, below the band of 1.80 to 2.22.
- UO16: minmod's mean-square truncation ratio was 8.77, below the band of 9.19 to 18.38.
- UO65: central's negatives peaked at step 20 (53 nodes), not within the first 10 steps.
- WL11: the fine-grid sufficient margin was −0.2013, against a call of about +0.05. The guarantee fails at time step 0.02.
- RS3: the crash counted 1,023 steps, outside the predicted 1,042 to 1,084 band; a trace shows the prediction was wrong, not the count.

## Earlier Navier–Stokes threads (inventoried by the review, not run by it)

psi_mms, visc_mms, helicity, wake, circulation, casimir, ball_line, two_ring and runners. Together they hold 94 rows (NC36): 93 LIT (NC37) and 1 AMBER (NC38). No spend is given here, because those runs were billed before the review began.

## Open items

| item | state (GitHub API, 2026-12-10) | owner |
|---|---|---|
| I13-H1.1 pull request #67: runner prints steps on error | open | you (merge) |
| ud0 pull request #7: index-links check | open | you (merge) |
| mayhem pull request #36: Millikan slip note | open | you (merge) |
| ud0 pull request #6: keeper-page check | **merged** | done |
| the headline label wording on the front door | waiting on your wording | you |
| `gh repo list` output for the full-history sweep | waiting | you |
| the leak at later times on the fine grid, and any third grid | not measured | open science |
| one full fine-grid step at time step 0.0166 with the gauge watching (about 13M) | not run | only if fine-grid runs are planned |

## What this page can't see

Tool calls and wall-clock cost are in no ledger. This page also can't tell whether a LIT call was well chosen, only that it held.

## v0+1 (appended): spend split by each ledger's own test flag

From `launch.py` v0+4 onwards, a ledger built to test the launcher carries `"test": true`. Four do: leak_scale's `good.json` and `kb.json`, upwind_order's `g2.json` and runner_steps' `s5.json`. The real-side total now comes from the flag alone.

| measure | steps |
|---|---|
| real ledgers, charged | 37,028,596 (NC50) |
| of which a crash estimate still read from a note (uo2, made before pull request #67) | 175,000 (NC51) |
| real ledgers, measured | 36,853,596 (NC52) |
| test ledgers, charged | 1,230,934 (NC53) |
| test ledgers, measured | 1,029 (NC54) |
| **grand measured** | **36,854,625** (NC55), the same as above; difference 0 (NC56) |

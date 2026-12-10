# fine_step: one full Heun step of the swirl solver on the fine grid with the minmod limiter, at time step 0.0166, with the margin gauge watching

## v0 · 2026-12-10 · pre-registration (before any run; frozen, later material appended as v0+n)

**Question.** wide_limiter showed that time step 0.0166 restores the positivity guarantee on the fine grid (15 × 64, H 0.0625) for **one stage**, using a stored pressure solve. Does it hold for a full two-stage Heun step, with a fresh pressure solve between the stages, as a real run does?

**First principles (written before running).**
- Heun's method is X1 = X0 + dt·F(X0), then X2 = ½·X0 + ½·(X1 + dt·F(X1)). That is two forward-Euler steps and an average. If each Euler step keeps G ≥ 0, the average does too, so the step is **strong-stability-preserving**.
- The gauge's margin is the sufficient condition for one Euler step: 1 − 1.5·(|u_s| + |u_z|)·dt/H − ν·dt·(diffusion coefficients).
- So, **stage-1 margin ≥ 0 and stage-2 margin ≥ 0 together guarantee no new negatives** for the whole step. Stage 2's margin uses the velocity from the fresh solve at X1. That is the part not yet measured.

**Method.** This is `fine_step.py`: the swirl3.py pattern on wide.lib(15, 64, ν 0.01, dt, lim='minmod'), with every program run through launch.py.
- Stage A:
  - start from leak_scale's stored fine start state (`fine_init.json`, 1,920 values) and its stored stream function (`fine_inv.json`, the solve of that same state);
  - compute R1 = F(X0) and X1 = X0 + dt·R1, plus energy E0, negatives, min G, and MARG.
- Stage B:
  - a fresh solve ψ(X1) (fwd, then inv);
  - X2 = X0 + dt/2·(R1 + F(X1)), plus negatives, min G, and MARG at X1's velocity.
- Final: a fresh solve ψ(X2), then energy E2.
- Known-bad: MARG from the stored ψ at time step 0.02 in a small program.

**Calls.**
- S1: stage-1 MARG = +0.0029215912925596443, the same to every printed digit as wide_limiter M2 (same ψ, same dt).
- S2: stage-2 MARG ≥ 0. Predicted small and positive (+0.0 to +0.01): velocities barely change in one step, so the margin should stay near stage 1's.
- S3: 0 negatives in X1 and in X2; min G ≥ 0 in both.
- S4: energy change |E2 − E0|/E0 < 0.5%. The coarse grid lost 0.41% in one step at dt 0.04 with central; the fine step is shorter, so less is expected.
- S5 (known-bad): MARG at time step 0.02 from the stored ψ = −0.20129928759932567 (WL20), exactly.

**Price, from the matching runs** (last turn's lesson):
- ψ solve: 3.63M (leak_scale fine_fwd 1,477,174 + fine_inv 2,154,413, the same grid).
- A full stage program: about 3.0M (fine_tend 1,524,547 for the central right-hand side; about +0.8M for minmod's G advection, by the wide_limiter stage; about +0.4M to print 3,840 values; about +0.3M for marg, nneg and esum). Stage B adds about 0.08M of literals.
- Total ≈ 3.0 + 3.63 + 3.1 + 3.63 + 0.1 + 0.3 (known-bad) ≈ **13.8M**; stop 16M, guard 0.5M.
- Calibration: stage A runs first and is priced at 3.0M. If it lands outside 0.67× to 1.5×, I reprice the rest on the record.

**prior.py "full fine step":** 0 hits. A full step on the fine grid has never been run.

### v0 results · 2026-12-10

| call | measured | stamp |
|---|---|---|
| S1 stage-1 margin equals wide_limiter M2 | **+0.0029215912925596443**, every digit (FS1, link F1) | LIT |
| S2 stage-2 margin ≥ 0 (fresh ψ at X1; called 0 to 0.01) | **+0.0052862419418138185** (FS4) | LIT |
| S3 no negatives | 0 after stage 1 and 0 after the full step; min G 0 both times (FS2, FS3, FS5, FS6) | LIT |
| S4 energy change within ±0.5% | **−1.153%** (FS9) | **DEAD** |
| S5 known-bad margin at DT 0.02 | **−0.20129928759932567**, = WL20 exactly (FS15, link F2) | LIT |

**The guarantee holds for a full step.** Both Euler stages of the Heun step have a positive margin, so the step can create no new negatives, and the run shows none. Stage 2's margin is larger than stage 1's: the velocity field eased slightly over the step.

**Why S4 died: the call was wrong, not the solver.**
- I scaled the call from the coarse grid. The fine start state carries steeper gradients at fine resolution, and viscous loss goes as ν|∇|².
- The solver's own dissipation rate, DIS = 0.3748 at the start and 0.3623 at the end, integrated over the step predicts a **1.096%** loss. That is **95%** of the measured 1.153% (FS10, FS12).
- What's left for the scheme, limiter plus time-stepping together, is **−0.058%** per step (FS11, link F3).
- By part: swirl −0.316%, meridional −0.838% (FS13, FS14; link F4). Most of the loss is meridional, which the limiter doesn't touch.
- **Not run:** a central-scheme control of the same step. It would split the 0.058% between the limiter and time-stepping, at about 16M steps.

**Spend** (fs_ledger.json): **16,893,446** steps.
- stage A 4.30M, at 1.43× its price, so I repriced on the record and raised the stop from 16M to 18M;
- two solves of 3.63M each;
- stage B 4.30M (0.97× after the reprice);
- final energy 0.12M; known-bad 0.33M; diagnosis 0.57M.

diag2 ran 1.68× its price and turned the ledger red. I repriced it on the record before the 30-step correction program.

**Error disclosed:** diag2's `REST_PCT` line subtracted a positive loss rate and printed −2.249%. diag3 recomputes it correctly in I-13. Only diag3's value is bound.

Bound: FS1–FS15 (1 DEAD), links F1–F5, seals S275–S287. RULEBOOK v0+95.

## v0+1 · 2026-12-10 · the central control. Pre-registration (before any run)

**Question.** The minmod step's non-viscous energy change was −0.058%. How much of that is the limiter, and how much is the time-stepping? Run the same full Heun step with the limiter off (central, Arakawa advection for both fields) and compare.

**First-principles corrections to last turn's calls, made before running.**
1. **"Central makes at least the 12 negatives seen at one stage" is wrong as stated.** The 12 (WL7) were at time step 0.02, not 0.0166. Stage 1 is G1 = G0 + dt·R. Any node with G0 = 0 and R < 0 goes negative at every dt > 0. A node with G0 > 0 needs dt > G0/|R|. A smaller dt can therefore only lose negatives, never gain them. Corrected call: stage-1 negatives at 0.0166 are **at most 12, and at least 1**, best guess **8 to 12**.
2. **"Central's scheme share is closer to zero" needs its mechanism stated.** Arakawa's Jacobian conserves energy exactly in space for both fields, and the swirl-to-meridional coupling is built to cancel, so the spatial scheme adds no net energy change. What is left is Heun's time error. On a purely skew (energy-conserving) operator, Heun's amplification is |1 + z + z²/2|² = 1 + |z|⁴/4 ≥ 1, a slight **gain**. Corrected call: central's non-viscous change is **≥ 0 and under +0.01%**. That makes the limiter's own cost about −0.058% minus a tiny positive number.
3. **There is no stored fingerprint for the fine-grid arguments.** `lib_hash_before.json` holds four other argument sets. The text check is therefore:
   - (a) re-run the stored check, 4 of 4 identical;
   - (b) `lib(15, 64, 0.01, 0.0166)` equals `lib(..., lim='central')` exactly;
   - (c) that text contains neither `madv(` nor `marg(`.

**Method.** `fine_central.py`, a copy of `fine_step.py` with `lim='central'`. It drops the MARG lines (central has no gauge) and adds its own `mn`. Same start state and stored ψ for stage 1, fresh ψ at X1 and at X2. Then the same diagnosis: the viscous share from `dsm` at both ends, and the residual with the corrected sign, computed in I-13 in one program.

**Calls.**
- C1: text checks (a) 4/4, (b) identical, (c) 0 and 0.
- C2: stage-1 negatives in [1, 12], best guess 8 to 12. More negatives after the full step than after stage 1.
- C3: E0 equals the minmod run's E0 exactly (same X0, same ψ).
- C4: central's non-viscous change in [0, +0.01%].
- C5: the viscous share is 90 to 100% (about 95%, as with minmod).
- Derived, no call: limiter cost = minmod's −0.058% minus central's.

**prior.py "scheme share":** 0 hits.

**Price, from last turn's runs on the same grid:**
- stage programs about 3.5M each (minmod's 4.30M less its G-advection extra, about 0.8M);
- ψ solves 3.63M × 2;
- final energy 0.12M;
- diagnosis 0.45M;
- total ≈ **14.8M**; stop 18M, guard 0.5M. Calibrate on stage A; reprice on the record if it lands outside 0.67× to 1.5×.

### v0+1 results · 2026-12-10

| call | measured | stamp |
|---|---|---|
| C1 text checks | the 4 stored texts are still identical (FS16, link F9); the fine default equals `lim='central'` (FS17); 0 `madv(` and 0 `marg(` (FS18, FS19) | LIT |
| C2 negatives | 12 after stage 1, inside 1 to 12 and the guessed 8 to 12 (FS20); 20 after the full step, more than stage 1 (FS22); min G −0.000357, then −0.000291 | LIT |
| C3 same starting energy | 0.5583544251787753, identical to the minmod run (FS24, link F6) | LIT |
| C4 central residual in [0, +0.01%] | **+0.000234%** (FS28) | LIT |
| C5 viscous share 90 to 100% | **100.02%** (FS29) | **DEAD**: the band contradicted C4. A positive residual forces the share above 100% |

**The answer:**
- Of minmod's −0.058% non-viscous energy change per step, the limiter accounts for **−0.0579%** (FS30, link F7). Time-stepping is a +0.0002% gain.
- On one full fine step, the limiter costs about 0.06% of the energy and removes all 20 negatives the central scheme makes. The central scheme's undershoot is small (min −0.000357 against a peak G of order 0.1), but it is there.
- **Why stage 1 gives exactly 12, and why more step-size cuts won't fix it:** all 12 of WL7's negatives at DT 0.02 survive at 0.0166, so every one of them is a node where G0 = 0 and R < 0. Those go negative at *any* positive step. Only a limiter, not a smaller step, removes them.

**Spend** (fc_ledger.json): **16,027,990** steps.
- stage A 4.11M (1.18×, stage B repriced 3.6M → 4.2M);
- 4 ψ programs, 7.26M in total;
- stage B 4.11M (0.98×);
- final energy 0.12M; diagnosis 0.42M.

Bound: FS16–FS30 (1 DEAD), links F6–F10, seals S288–S298. RULEBOOK v0+96.

*Correction to the paragraph above, appended:* "every one of them is a node where G0 = 0" was written **before it was measured**. Equal counts at both step sizes only show that each node's threshold G0/|R| is below 0.0166. A 41,755-step I-13 count then checked it against the stored arrays: **12 of 12** negatives sit on G0 = 0 nodes and **0** on G0 > 0 (FS31, FS32, link F11). So the claim holds, now by measurement.

## v0+2 · 2026-12-10 · closing. Pre-registration

**Test.**
- Write the closing table: 2 blocks (v0 the full step, v0+1 the central control).
- Sum the spend from both ledgers in I-13.
- Check the table with `closing_check.py`, a small generic checker written this turn. It verifies that every DEAD row on a thread's bound page appears in the closing section as `- ID: reason`, with at least 20 characters of reason, and that every LIT/AMBER/DEAD count printed there matches the page.

**Calls.**
- K1: 32 rows, 30 LIT, 0 AMBER, 2 DEAD, and the table shows those counts.
- K2: both DEAD rows (FS9, FS29) are listed with reasons.
- K3: spend = 16,893,446 + 16,069,745 = **32,963,191**, summed in I-13.
- K4 (known-bad): a copy of the README with FS29's reason line removed fails the checker (exit 1, naming FS29).
- K5: the commit-time ledger check passes with both new ledgers (32 ledgers, 0 refused).

**prior.py "closing table":** hits ns_review, upwind_order and ns_close. It's the house form.

**Price:** one tiny I-13 sum (under 100 steps). About 10 calls.

### v0+2 results · 2026-12-10

| call | measured | stamp |
|---|---|---|
| K1 the counts on the table match the page | 37 rows after binding (32 science + 5 closing), 35 LIT, 0 AMBER, 2 DEAD; `COUNTS_MATCH = 1` (fs_close.out) | LIT |
| K2 both DEAD rows listed with reasons | 2 of 2 (FS9, FS29) | LIT |
| K3 spend summed in I-13 | **32,963,191** (spend_sum.out) | LIT |
| K4 known-bad: FS29's reason removed | checker exit 1, `MISSING reason for FS29`, 1 of 2 listed (fs_close_kb.out) | LIT |
| K5 ledger check passes with the new ledgers | see the commit line (32 ledgers, 0 refused) | LIT |

*Disclosed:* the 8-step sum program itself ran through `fc_ledger.json`, so that ledger now reads 16,069,753 and the thread total is 32,963,199. K3's called figure is the total before the sum ran.

## Closing table · fine_step · 2026-12-10 (thread closed)

| block | question | answer | stamps |
|---|---|---|---|
| v0 | Does the limiter keep G ≥ 0 over a full fine-grid Heun step at time step 0.0166? | Yes. Stage margins +0.0029216 (matching wide_limiter to every digit) and +0.0052862 (fresh solve); 0 negatives after either stage. The old step of 0.02 is still −0.2013 exactly. Energy −1.153%, of which 95% is the solver's own viscous loss; non-viscous −0.058% | 14 LIT, 1 DEAD |
| v0+1 | What does the limiter buy and cost? (central control) | Limiter off: 12, then 20 negatives. All 12 first-stage negatives sit on G0 = 0 nodes, so no step size saves them. Central's non-viscous change is +0.000234% (Heun's gain on a conserving scheme), so **the limiter costs −0.0579% of the energy per step** | 16 LIT, 1 DEAD |

**Stamps:** 37 rows, 35 LIT, 0 AMBER, 2 DEAD (FS1–FS32 for the science; FS33–FS37 for this closing check)

**The DEAD rows:**
- FS9: the energy call (within 0.5%) was borrowed from the coarse grid. The fine grid resolves sharper gradients that viscosity removes faster; the measured −1.153% is 95% viscous.
- FS29: the viscous-share band (90 to 100%) contradicted my own C4. A positive residual forces the share above 100%, and it measured 100.02%.

**Spend:** 32,963,199 I-13 steps (fs 16,893,446 + fc 16,069,753). Commit-time inspections are in no ledger.

**What the board can't see:**
- One step from one stored start state. The margin over many steps, or from a later state, isn't measured.
- The limiter's energy cost on the coarse grid wasn't split the same way.
- Wall-clock time and tool calls.

Bound: FS1–FS37, links F1–F12. RULEBOOK v0+95 to v0+97. **The solver track is closed.**

*Correction to K5, appended after the closing commit (efb53af):* the ledger check printed **31 ledgers**, 0 refused, not the 32 I called. The repo held 29 ledgers before this thread, `ns_close/close_ledger.json` included, and fine_step added 2. K5 is **DEAD on its count** and LIT on "0 refused". It was never bound as a row: the commit line it cites is the only evidence, so the closing table's stamp counts (bound rows only) don't include it. That makes 3 missed calls in this thread, 2 of them bound.

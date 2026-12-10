# fine_run: the limiter's floor over several fine-grid steps (steps 2 to 5 after fine_step's step 1)

## v0 · 2026-12-10 · pre-registration (before any run; frozen, later material appended as v0+n)

**Question.** fine_step showed one full Heun step at time step 0.0166 on the fine grid (15 × 64), with the limiter on, keeps G ≥ 0, with both stage margins positive. Does that hold over several steps as the flow moves on, and does the energy keep following viscosity?

**First-principles corrections to last turn's recommendation, made before running.**
1. **Step 1 is already measured** (fine_step FS1–FS15), including the fresh ψ at its end state (`fine_step/p2_inv.out`). Steps 2 to 5 start from `fine_step/stB.json` X2 and that ψ. That is 4 new steps, not 5.
2. **The central known-bad is already on disk** (FS20: 12 negatives at stage 1). Re-running it would cost 15M and tell nothing new. The new known-bad tests the *gauge*, not the scheme: at the end of step 5, the margin computed at the unsafe time step 0.02 from the final ψ must be **negative**. That shows the gauge still makes noise on a later state.
3. **The energy call uses the residual, not the loss.** Per step, residual = ΔE% + viscous loss% (trapezoid of the solver's own DIS at the step's two ends), as in fine_step diag3. The call is |residual| ≤ 0.1 percentage points each step, around fine_step's −0.058.

**Method.** `fine_run.py` is fine_step.py's stage, ψ and go, unchanged, run through launch.py. For each step n = 2..5:
- stage A from (X, ψ), with energy E and MARG;
- ψ(X1);
- stage B, with MARG;
- ψ(X2), which is reused as the next step's stage-A ψ.

Then `diag.i13`, one program for all four steps: DIS at the five states, the per-step ΔE%, viscous% and residual. Then the known-bad: MARG at time step 0.02 from the final ψ.

**Calls.**
- R1: all 8 new stage margins ≥ 0. Predicted between +0.002 and +0.02: step 1's were +0.0029 and +0.0053, and the flow eases.
- R2: 0 negatives after every stage, 8 of 8.
- R3: each step's non-viscous residual within ±0.1 percentage points, 4 of 4.
- R4 (known-bad): MARG at time step 0.02 from step 5's final ψ < 0.

**prior.py "five steps":** 0 hits.

**Price** (from fine_step's measured runs on the same grid and programs):
- per step: stage A 4.30M + ψ 3.63M + stage B 4.30M + ψ 3.63M = 15.9M, so 4 steps = 63.5M;
- diagnosis about 1.0M (5 dsm loops at about 0.2M each); known-bad 0.33M;
- total ≈ **64.9M**; stop 72M, guard 1M.
- Calibrate on step 2's stage A. Reprice on the record if it lands outside 0.67× to 1.5×.

### v0 results · 2026-12-10

| call | measured | stamp |
|---|---|---|
| R1 8 new stage margins ≥ 0 (called +0.002 to +0.02) | step 2: +0.00547, +0.00823 · step 3: +0.00843, +0.01161 · step 4: +0.01181, +0.01541 · step 5: +0.01561, +0.01961 (FR1–FR8) | LIT |
| R2 no negatives | 0 after every stage, 8 of 8 (FR9–FR16) | LIT |
| R3 residual within ±0.1 percentage points each step | −0.0525, −0.0490, −0.0461, −0.0437 (FR17–FR20); largest magnitude 0.0525 (FR21, link R3L) | LIT |
| R4 known-bad: the gauge at DT 0.02 on step 5's state | **−0.1810** (FR22). The unsafe step still shows as unsafe | LIT |

**What the five steps say** (step 1 from fine_step, steps 2 to 5 here):
- **The floor holds.** The guarantee holds for every stage of all five steps, and the margin **grows** steadily by about +0.0035 per stage: +0.0029 at step 1's first stage, +0.0196 at step 5's last. As the ring's swirl decays, velocities ease, and the limiter gets more room.
- **The energy follows viscosity.** The per-step loss falls from 1.126% to 1.073%. The scheme's own share shrinks from −0.0525 to −0.0437 percentage points per step, against fine_step's −0.058 at step 1.
- **Consistency checks:**
  - step 2's starting energy equals fine_step's step-1 end exactly (link R1L);
  - the diagnosis's recomputed energies equal each stage's own (link R2L).

**Spend** (fr_ledger.json): **65,155,020** steps against a price of 64.9M (1.004×). Every program ran at 0.94× to 1.01× its price.

**Sealing, disclosed.** One seal program over the 12 evidence files exceeded the VM's 8M-step cap, because each stage output holds about 54 KB of printed values. The program crashed before writing anything (SEAL.md was unchanged). The files were then sealed in four batches, S337–S354, each with its own chain re-run and tamper test.

Bound: FR1–FR25, links R1L–R3L. RULEBOOK v0+102.

## v0+1 · 2026-12-10 · automatic seal batching, then close. Pre-registration (before any change)

**Change.** New `machina/seal_batch.py`, with `checksums(paths, limit=200_000)`. It groups files so that each I-13 checksum program carries at most `limit` bytes (a single larger file goes alone), runs `seal_check.py` once per group, and returns every file's checksum. `close_thread.py` v1 calls it instead of building one program.

**Why 200 KB.** Byte literals cost about 20 VM steps each plus the checksum work, and the cap is 8M steps per program. The four manual batches that passed held at most about 220 KB. 200 KB leaves headroom. This is a measured bound, not a derived one, so it stays a parameter.

**Calls.**
- G1: batched checksums of temporary copies of this thread's 12 sealed evidence files (st2A … st5B, kb_dt02, diag, and the chain outputs sealed with them) equal the 18 values already recorded at S337–S354, row for row, for every file both sets cover (the comparison is by file content).
- G2 (known-bad): the same files in one program (`limit = ∞`) still fail with `E0502 … exceeded 8000000 steps`. That shows the batching, not a changed checker, is what fixes it.
- G3: close fine_run with its standard closing block through the door: 1 triggered, 1 passed; 9 of 9 closed threads pass the gate.
- G4: fine_run's stamps line reads its bound page as it stands at closing (G1 and G2 add rows), with 0 DEAD and so no reason lines.

**prior.py "seal batch":** 0 hits.

**Price:** G1 is about 4 seal programs (the same work as the manual batches, about 5M steps in total). G2 runs to the 8M cap. No physics programs. About 14 calls.

### v0+1 results · 2026-12-10

| call | measured | stamp |
|---|---|---|
| G1 batched checksums reproduce the recorded seals | 18 of 18 files (563,959 bytes) in 4 programs, every value equal to S337–S354 (FR26–FR29, link R4L) | LIT |
| G2 known-bad: one program for all of it | fails with `E0502 … exceeded 8000000 steps` (FR30, FR31) | LIT |
| G3 close through the door | see the closing commit: fine_run is checked at the door, 9 of 9 closed threads pass (g3.out) | LIT |
| G4 stamps line from the page at closing | 31 rows, 31 LIT, 0 AMBER, 0 DEAD | LIT |

`close_thread.py` v1 now seals through `seal_batch.py`; this block's own seals went through it ("sealed S355..S357 in 1 program"). The 200 KB limit is a measured bound, not a derived one: about 20 VM steps per byte literal plus the checksum work.

## Closing table · fine_run · 2026-12-10 (thread closed)

| block | question | answer | stamps |
|---|---|---|---|
| v0 | Does the limiter's floor hold over several fine-grid steps at time step 0.0166? | Yes. All 8 new stage margins are positive and rising (+0.00547 to +0.01961), with 0 negatives. With step 1, the margin climbs about +0.0035 per half-step: the first step is the tightest. The non-viscous energy share shrinks from −0.0525 to −0.0437 percentage points per step. At step 5 the gauge at time step 0.02 still reads −0.181 | 25 LIT |
| v0+1 | Can sealing big evidence stop hitting the 8M cap? | `seal_batch.py` groups files to at most 200 KB per program. It reproduced all 18 recorded seals in 4 programs, and one program still fails | 6 LIT |

**Stamps:** 31 rows, 31 LIT, 0 AMBER, 0 DEAD

No DEAD rows: every call in this thread held.

**Spend:** 65,155,020 I-13 steps for the physics (fr_ledger.json), plus the seal programs. Commit-time inspections are in no ledger.

**What the board can't see:**
- steps past 5;
- any time step other than 0.0166 and 0.02;
- a state where the swirl is growing rather than decaying, where the first step might not be the tightest.

Bound: FR1–FR31, links R1L–R4L. RULEBOOK v0+102 to v0+103.

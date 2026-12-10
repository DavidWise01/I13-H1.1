# faster_step · does a genuinely faster flow spill before the frozen headroom says?

Opened 2026-12-10 from headroom v0, whose λ\* scales the velocities of a frozen state. This thread runs a real faster step and sees what the frozen analysis misses.

## v0 · 2026-12-10 · pre-registration (derivation on paper first; before any run)

**Set-up.** Start from the 8A stage input (step7's X2 and ψ), scale ω by λ and keep G. The ψ solve is linear, so ψ scales by λ exactly, and I scale the stored ψ instead of re-solving. Then run driven's full minmod Heun step, with the same library, the forcing AF = 0.45 and DT = 0.0166:
- stage A;
- ψ of X1;
- stage B.

λ is computed **inside the stage-A program** as c·λ\*(8A), with λ\*(8A) from headroom's own `hscan` on the same input, so no number is copied.

**What the frozen analysis already predicts:** stage A is exactly the frozen problem (G unchanged, velocities × λ). So stage A has 0 negatives at c = 0.95 and at least 1 at c = 1.05.

**What it can't predict:** stage B. Its input X1 has been carried by a flow λ times faster, and ω itself has evolved faster, through the nonlinear Jacobian and the forcing. Stage B's own headroom λ\*_B, measured from X1 and ψ(X1) **in units of that already-faster flow**, says whether the second stage spills: λ\*_B < 1 means it does.

**prior.py "frozen"** (read before writing): 61 hits. The ones shown (ns_review L3 and L557, soa_flay L22, soa_swap L40) use "frozen" in the house sense of a record frozen at v0, not frozen-coefficient analysis. None of the shown hits bears on this.

**λ = 1 check, done before any run, 0 steps:** driven's st8A.i13 regenerates byte-for-byte from driven.py's own code, and the 8A input equals step7's X2. So the pipeline below, at c·λ\* = 1, is the original run. That replaces the λ = 1 rerun from my recommendation, which would have cost 4.3M to show the same thing.

| call | test | pass if |
|---|---|---|
| F1 | stage A at c = 0.95: negatives in X1 | 0 |
| F2 | stage A at c = 1.05: negatives in X1 | ≥ 1 |
| F3 (my guess) | stage B's own headroom at c = 0.95 | λ\*_B < 1, so the reshaped state spills in its second stage |
| F4 | stage B's final value at c = 0.95: negatives in X_next | reported; called ≥ 1 if F3 holds |
| F5 known-bad | the λ = 1 regeneration above | byte-identical (done: yes) |

Price per c: stage A with an hscan about 5.7M, ψ 3.7M, stage B with an hscan about 5.9M; about 15.3M each, 30.6M for both. Ledger stop 36M, guard 1M. The first stage calibrates.

### v0 results · 2026-12-10

| | c = 0.95 (λ = 7.20) | c = 1.05 (λ = 7.96) |
|---|---|---|
| stage A: negatives in X1 | **0** | **3** (most negative −0.00062) |
| stage B input: its own headroom λ\*_B | **0.899** (node (5,11)) | **0.647** |
| stage B Euler stage: min E/G at its speed | **−0.114** | **−0.656** |
| final X_next: negatives | **0** | **0** |
| old coefficient margin (stage A) | −5.02 | −5.64 |

| call | measured | stamp |
|---|---|---|
| F1 stage A at 0.95: 0 negatives | 0 (FT2); λ\*(8A) recomputed in-program equals headroom's to every digit (FT1, link T1L) | LIT |
| F2 stage A at 1.05: ≥ 1 negative | 3 (FT3, FT4) | LIT |
| F3 stage B's own headroom at 0.95 < 1 | **0.899** (FT5): the faster flow reshaped the state so its second Euler stage spills, E/G = −0.114 (FT6) | LIT |
| F4 final X_next at 0.95: ≥ 1 negative | **0** (FT8) | DEAD |
| F5 known-bad: λ = 1 regenerates driven's st8A.i13 byte-for-byte | yes, before any run | LIT |

- FT8: F4 final X_next at c = 0.95 has ≥ 1 negative: 0. Heun's final value is ½·X + ½·E(X1), and the clean first-stage state outweighs the stage-B dip — DEAD

**What it means:**
- **The frozen analysis was right about what it covers and blind to the rest.** Stage A behaved exactly as the line said, 0 negatives below λ\* and some above. Stage B didn't: a flow 7.2 times faster reshapes the state in one stage, and the second Euler stage then spills (λ\*_B = 0.90).
- **But the step as a whole didn't spill, at either speed.** Heun's final value averages the old state with the second Euler stage, and the average stayed non-negative. At c = 1.05 it even healed stage A's three negatives.
- So the per-stage condition (the strong-stability-preserving argument behind value_margin and headroom) is **sufficient, not necessary**, for the step. The true step headroom here is above 1.05·λ\*(8A) = 7.96. These two runs can't say how far above.
- My guess F3 held: the reshaped state can't take a second stage at that speed. My follow-on F4, that the step would therefore spill, was wrong.

Bound: FT1–FT15 (1 DEAD), links T1L–T4L, seals S432–S439. The new IDs were checked free on every bound page before the page was written. Spend: 29,953,330 I-13 steps (fs_ledger.json; stop 36M; every run at 0.96–1.00× its projection). The ψ solves' first halves (p_*_fwd.out) were not sealed; their second halves were.

## Closing table · faster_step · 2026-12-10 (thread closed)

| block | question | answer | stamps |
|---|---|---|---|
| v0 | does a genuinely faster step spill before the frozen headroom? | stage A matches the frozen line exactly (0 negatives at 0.95·λ\*, 3 at 1.05); stage B's own headroom falls to 0.899 and 0.647, so its Euler stage spills; the averaged final value has 0 negatives at both speeds | 14 LIT, 1 DEAD |

**Stamps:** 15 rows, 14 LIT, 0 AMBER, 1 DEAD

**The DEAD row, its reason quoted from the v0 results:**
- FT8: F4 final X_next at c = 0.95 has ≥ 1 negative: 0. Heun's final value is ½·X + ½·E(X1), and the clean first-stage state outweighs the stage-B dip — DEAD

**Spend:** 29,953,330 I-13 steps (fs_ledger.json; stop 36M). Commit-time inspections are in no ledger.

**What the board can't see:** the step's actual edge (pursued in step_edge); more than one step at the faster speed; starting states other than 8A.

Bound: FT1–FT15, links T1L–T4L. RULEBOOK v0+113.

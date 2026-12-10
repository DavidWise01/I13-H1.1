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

# driven: does "the first step is the tightest" survive a flow whose velocity grows?

## v0 · 2026-12-10 · pre-registration (before any run; frozen, later material appended as v0+n)

**Question.** In fine_run the gauge's margin rose every stage, because the ring decays and velocities ease. In a flow whose velocities *grow*, the margin should fall, and the guarantee should eventually fail. Does the gauge see it coming?

**First-principles correction to last turn's recommendation, made before running.** I proposed "a small steady *swirl* source". But the margin is 1 − 1.5·(|u_s| + |u_z|)·dt/H − viscous, which depends on the meridional velocity only. A swirl source reaches velocity only through the G²-coupling, slowly; over three steps of dt 0.0166 it might change nothing. So the forcing goes on the meridional vorticity directly: ω gets **+A·ω** (the first field of the state; G is untouched). That grows velocities at rate A.

**Choosing A from fine_run's own data.**
- fine_run's margins rose about +0.003 per dt (stage times 0, dt, dt, 2dt, 2dt, 3dt).
- With 1.5·Courant ≈ 0.80 (1 − margin − viscous ≈ 1 − 0.003 − 0.198), a relative velocity growth A·t lowers the margin by about 0.8·A·t.
- For a net slope of −0.003 per dt, A·dt ≈ 0.0075, so **A = 0.45**.
- Rough prediction: margins +0.0055, +0.0025, +0.0025, −0.0005, −0.0005, −0.0035 at stages 2A, 2B, 3A, 3B, 4A, 4B. The 0.8 factor is approximate.

**Method.** `driven.py` is fine_run.py with one patched line: the ω line of `rhs` gets `+ AF * X[k]`, with `I AF <- 0.45`. The shared `wide.py` is not changed: the patch is applied to the library text in this script only, and asserted to occur exactly once. Steps 2, 3 and 4 start from the same state as fine_run's step 2 (fine_step's step-1 end and its ψ).

**Calls.**
- V1 (control, exact): stage 2A's margin = **0.005470349893733961**, identical to fine_run FR1. That margin is computed from the stored ψ, before the forcing acts.
- V2: after 2A the margins fall, each stage-A/B pair below the previous pair (fine_run's rose).
- V3 (the gauge's known-bad): a growing flow must make the gauge go **negative** by step 4. Best guess: first negative at 3B or 4A, ±1 stage.
- V4: 0 negatives at every stage whose input margin is ≥ 0, which is guaranteed. Where the margin is < 0, negatives are possible but not certain. They're counted, with no call.

**prior.py "driven" / "growing":** 0 hits.

**Price:** 3 steps × 15.9M = 47.7M (fine_run's measured per-step cost, plus one multiply per node); stop 52M, guard 1M. Calibrate on stage 2A.

*Correction to the prior.py line above, appended before any run:* I wrote "0 hits" before reading the output. The real output:
- "driven": 9 hits outside this thread, mostly keep_spinning v0+1 to v0+10 (2026-12-06), which drove the ring's **swirl** to keep the toroid spinning (dark half vs light half, about 250M steps), and ns_review v0+6;
- "growing": 5 hits, in fine_run's closing table, machina v0+24 and sawtooth v1.

None of them measured the positivity gauge's margin under forcing, so the question here is new. keep_spinning is the nearest prior: it forced the swirl, and this thread forces ω.

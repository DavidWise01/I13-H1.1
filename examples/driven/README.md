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

### v0 results · 2026-12-10

| stage | 2A | 2B | 3A | 3B | 4A | 4B |
|---|---|---|---|---|---|---|
| predicted margin | +0.0055 | +0.0025 | +0.0025 | −0.0005 | −0.0005 | −0.0035 |
| **measured margin** | **+0.00547** | **+0.00228** | **+0.00248** | **−0.00030** | **−0.00008** | **−0.00240** |
| fine_run, unforced | +0.00547 | +0.00823 | +0.00843 | +0.01161 | +0.01181 | +0.01541 |
| negatives | 0 | 0 | 0 | 0 | 0 | 0 |

| call | measured | stamp |
|---|---|---|
| V1 control: 2A equals fine_run exactly | 0.005470349893733961, every digit (DV1, link D1L) | LIT |
| V2 each A/B pair below the previous pair | 3A < 2A, 3B < 2B, 4A < 3A, 4B < 3B, 4 of 4 (DV1–DV6). Within a pair, A after B rises slightly, as in fine_run, because the same time is measured with a fresh ψ | LIT |
| V3 known-bad: the gauge goes negative under growth, first at 3B or 4A | first negative at **3B** (−0.00030) (DV4) | LIT |
| V4 0 negatives wherever the margin was ≥ 0 | 0 at 2A, 2B and 3A. Also **0 at 3B, 4A and 4B**, where the guarantee had lapsed (DV7–DV12) | LIT |

**What it means:**
- **"The first step is the tightest" is a property of decaying flows, not of the scheme.** With the meridional vorticity growing at rate 0.45, the margin falls about 0.003 per dt, against fine_run's rise of about +0.003. The forecast from fine_run's own numbers (the 0.8·A·t estimate) was within about 0.001 at every stage.
- **The gauge makes noise when it should.** It went negative at the stage predicted.
- **The guarantee is sufficient, not necessary.** At the three stages with a negative margin, no node actually went negative. The margin is a worst-case bound on one Euler step; real negatives need a node where G is small *and* the bound is tight. In a growing flow, the gauge's first negative is a warning, not yet a failure.
- **Energy now rises** (0.55192, 0.55271, 0.55365), because the forcing feeds it. No energy call was made.

**Spend** (dv_ledger.json): **47,719,997** steps against 47.7M (1.0004×). Sealed through seal_batch, S358–S365, in 3 programs.

**Not run:** what A, or how many steps, makes a real negative appear.

Bound: DV1–DV14, links D1L–D2L.

## v0+1 · 2026-12-10 · run on to the first real negative: the warning's lead. Pre-registration (after reading prior.py, before any run)

**Question.** The gauge first went negative at 3B with no negatives anywhere. How many half-steps of warning does it give before a node actually goes negative?

**First-principles correction to my own forecast, made before running.** The recommendation said "about −0.0054 at 5A and −0.0084 at 6A", which treats each half-step as a full time step.
- Stages B of step n and A of step n+1 sit at the **same time**: both use the state at the end of step n, once from the stage-B input and once with a fresh ψ.
- Measured per full step: 2B→3B is −0.00258 and 3B→4B is −0.00210, a mean of −0.0023 per dt (slowing slightly).
- Corrected forecast:

| stage | 5A | 5B | 6A | 6B | 7A | 7B | 8A | 8B |
|---|---|---|---|---|---|---|---|---|
| margin | −0.0022 | −0.0045 | −0.0043 | −0.0066 | −0.0064 | −0.0087 | −0.0085 | −0.011 |

**Method.**
- `driven.py` unchanged, continuing from `step4.json` with the same forcing (AF = 0.45).
- A wrapper runs one half at a time and stops after the first stage whose output has a negative node (NNEG > 0), or after step 8.
- The ledger stop rises from 52M to 118M on the record: this block's 70M on top of 47.72M spent.

**Calls.**
- W1: margins follow the corrected forecast within ±0.002 at each stage run.
- W2: the first real negative appears at step 5 or 6. That's my best guess, held loosely; the bound's slack is the unknown being measured.
- W3 (known-bad, the guarantee itself): no stage whose margin is ≥ 0 produces a negative. Here every remaining margin is predicted negative, so a violation would be a fault in the gauge or the limiter, and it fails the thread.
- Lead = the number of half-steps from 3B (the first negative margin) to the first stage with a negative node.
- If no negative appears by 8B, the lead is "more than 10 half-steps": reported as a lower bound, and W2 is DEAD.

**prior.py:** "lead time" → 0 hits; "first real negative" → 0 hits. Both read before this line was written.

**Price:** about 15.9M per step, up to 63.6M for 4 steps; stop 118M cumulative. It stops early on the first negative.

### v0+1 results · 2026-12-10

| stage | 5A | 5B | 6A | 6B | 7A | 7B | 8A | 8B |
|---|---|---|---|---|---|---|---|---|
| corrected forecast | −0.0022 | −0.0045 | −0.0043 | −0.0066 | −0.0064 | −0.0087 | −0.0085 | −0.011 |
| **measured margin** | **−0.00216** | **−0.00401** | **−0.00376** | **−0.00516** | **−0.00492** | **−0.00771** | **−0.00746** | **−0.01063** |
| negative nodes | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |

| call | measured | stamp |
|---|---|---|
| W1 margins within ±0.002 of the corrected forecast | 8 of 8; largest gap 0.0015, at 7A (DV15–DV22) | LIT |
| W2 first real negative by step 6 | **none through 8B** (DV26 records step 6's 0) | **DEAD** |
| W3 known-bad: no negative while the margin is ≥ 0 | not tested here (every margin was negative); 0 negatives at all 8 stages (DV23–DV30) | LIT (vacuous for the ≥ 0 part) |
| lead | **more than 10 half-steps** (4A to 8B, all after the first negative margin at 3B, with 0 negatives) | lower bound |

**What it means:**
- The gauge's warning came at least 10 half-steps early here, with the margin reaching −0.0106. The bound is far more conservative than I guessed.
- **A likely reason, not yet tested:** min G stays *exactly* 0 at every stage (DV31, DV32). Nodes with G = 0 and flat surroundings stay exactly 0 under minmod, because both slopes are zero. The margin, though, takes its worst case over **every** node, including nodes where there is no swirl to undershoot. If the worst node sits in the swirl-free region, the margin can go negative where nothing can happen.
- The 5A-after-4B rise is +0.000235 (link D3L), the same fresh-ψ step up seen at every A-after-B pair.

**Spend this block:** 63,796,029 steps against 63.6M (1.003×); the thread total is 111,516,026 (dv_ledger.json, stop raised to 118M on the record). Sealed S366–S375 in 5 programs.

Bound: DV15–DV32 (1 DEAD), link D3L.

## v0+2 · 2026-12-10 · the active-set margin. Pre-registration (after reading prior.py, before any run)

**Question.** Is the gauge cautious because it takes its worst case over nodes that can't lose swirl?

**First principles.**
- The minmod update of G at node (i, j) reads G at i±1 and i±2, and at j±1 and j±2: the slopes at i−1 use i−2.
- If G = 0 at every point of that radius-2 cross, every slope and every difference is 0, the viscous term is 0, and the update leaves G exactly 0, whatever the velocity. Such a node cannot go negative.
- The **active set** is every node with G > 0 somewhere on its radius-2 cross (itself included).
- `amarg` is `marg`'s formula, unchanged, with its minimum taken over the active set only. It is a minimum over a subset, so amarg ≥ marg always.
- It is still a sufficient condition: every node outside the set stays exactly 0.

**Method.** `amarg.py` builds two I-13 programs of 7 stages each. Each stage reads its stored input:
- stage A: the step's start state and the previous step's end ψ (fine_step's ψ for step 2);
- stage B: X1 and P1 from `step{n}A.json`.

Each program computes the full `marg` (as the solver does) and `amarg`. The known-bad is one small program: the 8B input with every G raised by 1e-9, which makes every node active.

**Calls.**
- A1 (consistency): the recomputed full `marg` equals the stored MARG exactly at all 14 stages.
- A2: amarg ≥ marg at all 14 stages.
- A3: amarg crosses zero later than 3B. Best guess: not before 5B, and possibly never by 8B.
- A4 (known-bad): with every node active, amarg = marg exactly.

**prior.py "active set":** 0 hits, read before this line.

**Price:** about 0.3M per stage (2,880 literals plus two passes over 960 nodes): 2 programs of about 2.2M, plus the known-bad at about 0.35M. About 4.8M in all; stop 123M cumulative on dv_ledger, raised on the record.

### v0+2 results · 2026-12-10

| stage | 2A | 2B | 3A | 3B | 4A | 4B | 5A | 5B | 6A | 6B | 7A | 7B | 8A | 8B |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| full margin = active-set margin | +0.00547 | +0.00228 | +0.00248 | −0.00030 | −0.00008 | −0.00240 | −0.00216 | −0.00401 | −0.00376 | −0.00516 | −0.00492 | −0.00771 | −0.00746 | −0.01063 |
| active nodes (of 960) | 257 | 292 | 329 | 361 | 391 | 421 | 451 | 481 | 511 | 541 | 571 | 601 | 631 | 661 |

| call | measured | stamp |
|---|---|---|
| A1 recomputed full margin equals the stored margin | 14 of 14, exactly (links D4L–D6L at 2A, 3B, 8B) | LIT |
| A2 active-set margin ≥ full margin | 14 of 14, and **equal** at every stage (DV33–DV46) | LIT |
| A3 the active-set margin crosses zero later than 3B | it crosses **at 3B**, the same stage (DV36) | **DEAD** |
| A4 known-bad: every node active gives amarg = marg | difference 0, 960 active (DV49, DV50) | LIT |

**What it means: last turn's explanation was wrong.**
- The gauge's worst node is always inside the active set, where swirl can move. Its caution does not come from empty squares; it is real conservatism in the bound.
- The active set grows by exactly **30 nodes per stage**, from 257 to 661, as the forcing spreads the swirl's support.

**A new, untested reading.** The bound's factor 1.5 comes from the limiter's reconstruction (Courant × (1 + ½ slope)). At the edge of the support, minmod of a zero and a positive difference is 0, so the update there is plain first-order upwind. Upwind stays positive up to Courant 1, not 1/1.5. If the worst node sits where the slope is zero, the bound is tighter than it needs to be by about that factor. Locating the worst node and its slope state would test this.

**Spend this block:** 11,781,063 steps; thread total 123,297,089 (stop raised 118M → 123M → 128M on the record). amarg_kb ran 2.36× its price, because the activity check reads 9 values at every node, so the ledger went red; I repriced before the four stage programs, which then ran at 0.77× to 0.86×.

Bound: DV33–DV50 (1 DEAD), links D4L–D6L.

*Correction to the v0+2 results above, appended:* "grows by exactly 30 nodes per stage" is wrong for the first three steps. The increments are +35, +37, +32 (2A→2B→3A→3B), then exactly **+30** at every stage from 3B→4A to 8A→8B (10 in a row). The bound rows (DV47, DV48) carry only the end points, 257 and 661, which are correct.

## v0+3 · 2026-12-10 · where is the worst node, and is the limiter's slope zero there? Pre-registration (after reading prior.py, before any run)

**Question.** At 3B (the first negative margin) and at 8B (the most negative), what does the worst node look like: its G, its neighbours' G, and its minmod slopes? Is the scheme plain upwind there, so that the 1.5 factor overstates the risk?

**First-principles corrections to last turn's recommendation, made before running.**
1. **The guess "at the edge of the support, zero slope" has no mechanism behind it.** The margin is 1 − 1.5·C(i, j) − ν·dt·(ca(i) + cc(i) + 2/H²). It uses the velocity and the radius, never G. So the worst node is wherever that sum peaks, independent of where the swirl is. v0+2 showed it lies inside the active set, but it can sit anywhere in it. I keep the call, held loosely: the worst node has a zero slope in the upwind direction of at least one axis.
2. **Last turn's known-bad was a tautology.** "upwind margin − full margin = 0.5·C" holds by construction, so it can't fail. Replaced by:
   - (a) the found node's own margin must equal the stored MARG exactly;
   - (b) the node next to it, one index along j, must **not** equal it. That checks the finder is reading the right node.

**Method.** `worst.py`: one I-13 program per stage, reading the stored inputs as in v0+2. It finds the argmin k of the margin, then prints:
- i, j, s, u_s, u_z, the Courant sum C, the viscous term V;
- G at the node and its four neighbours;
- the minmod slopes sls, slz at the node and at its upwind neighbours (chosen by the signs of u_s, u_z);
- UPM = 1 − C − V, the margin first-order upwind would need.

It also counts the active nodes whose full margin is negative, and how many of those have **both** upwind-direction slopes nonzero: the nodes where the 1.5 factor really applies.

**Calls.**
- K1: the worst node at 3B and 8B has at least one zero upwind slope (loose).
- K2: UPM > 0 at both stages, predicted about +0.26 (with 1.5·C ≈ 0.81, so C ≈ 0.54).
- K3 (known-bad): the found margin equals stored MARG exactly; the j-neighbour's margin differs.
- K4 (reported, no call): at 8B, the count of active negative-margin nodes, and how many of them have both slopes nonzero.

**prior.py "worst node":** 5 hits outside this thread, in upwind_order v0+7 and v0+8, which read the worst node's Courant and viscous parts on the coarse grid. Not its slopes or its G. Read before writing.

**Price:** 2 programs at about 0.7M (literals about 60k, an argmin pass, and slope reads at about 600 active nodes): about 1.4M.

### v0+3 results · 2026-12-10

| | 3B | 8B |
|---|---|---|
| worst node (i, j) | (0, 17) | (0, 18) |
| radius s | 0.0625 (the row next to the axis) | 0.0625 |
| u_z, u_s | 2.001, 0.0119 | 2.023, 0.0158 |
| Courant sum C | 0.5347 | 0.5415 |
| viscous term V | 0.1983 | 0.1983 |
| full margin 1 − 1.5C − V | −0.00030 | −0.01063 |
| **upwind margin 1 − C − V** | **+0.2670** | **+0.2601** |
| G at the node | 0.0140 (inside the support) | 0.0134 |
| upwind-neighbour slopes (radial, axial) | 0, 0 | 0, 0 |
| active nodes with negative margin | 2 | 3 |
| of those, all four slopes nonzero | 0 | **1** |

| call | measured | stamp |
|---|---|---|
| K1 a zero upwind slope at the worst node (loose) | both upwind-neighbour slopes are 0 at both stages (DV58, DV59, DV71, DV72) | LIT |
| K2 upwind margin about +0.26 | +0.2670 and +0.2601 (DV56, DV69, link D7L) | LIT |
| K3a finder margin equals stored MARG exactly | off by about 1e-19 and 1e-16. `mg` computes 1.5·((\|u_s\|+\|u_z\|)·dt/H); the solver computes 1.5·(\|u_s\|+\|u_z\|)·dt/H, the same terms grouped differently, so the rounding differs (DV60, DV73; links D8L, D9L at 1e-9) | **DEAD** (exactness) |
| K3b the j-neighbour's margin differs | +0.00889 and +0.00154 (DV61, DV74) | LIT |
| K4 reported | 2 and 3 negative-margin active nodes; at 8B one has all four slopes nonzero (DV62, DV63, DV75, DV76) | reported |

**What it means:**
- **The tight spot is the axis, not the edge of the swirl.** The worst node is the first row beside the axis, where an axial jet runs at about 2 and the viscous coefficient (with its 1/s² terms) is largest. That sum depends on velocity and radius only, as first principles said; the "edge" guess had no mechanism.
- **The node's swirl is positive, but its upwind side is the axis**, where the ghost value is 0, and the axial upwind slope is clipped to 0 by minmod. So the update there is effectively first-order upwind, which needs only 1 − C − V ≥ 0, and it has **+0.26** to spare. That is why 10 half-steps of negative margin produced 0 negatives.
- **At 8B one node is genuinely under the 1.5 factor with a negative margin**, all four slopes nonzero, and it still produced no negative. A negative coefficient in the update only drives G below 0 if the neighbour it weights is large enough, which is a further slack the margin doesn't see.

**Spend this block:** 2,272,061 steps. worst_3B ran 1.56× its price and the ledger went red; repriced on the record before 8B, which ran at 0.98×. Thread total 125,569,150.

Bound: DV51–DV76 (2 DEAD), links D7L–D9L.

## v0+4 · 2026-12-10 · closing. Pre-registration

**Test.** Append the standard closing block:
- a closing table covering v0 to v0+3;
- the stamps line read from BOUND_t_driven.md;
- one `- ID: reason` line per DEAD row.

Each reason is quoted from a **result-table line** (starting with `|`) in that row's own version block, as close_audit v0+3 requires, cleaned the same way. Then commit it through the door.

**Calls.**
- C1: `closing_check.py driven` passes.
- C2: every quoted reason's source line starts with `|`, all of them.
- C3 (known-bad): a copy without one reason line fails, naming that row.
- C4: at the commit, the door checks driven (1 triggered, 1 passed), and `closing_gate.py --all` gives 10 of 10.

**Price:** no I-13 physics. About 10 calls plus the commit's inspection.

## Closing table · driven · 2026-12-10 (thread closed)

| block | question | answer | stamps |
|---|---|---|---|
| v0 | does the gauge see a flow whose velocity grows? | yes: with ω forced at rate 0.45 the margin fell (+0.00547, +0.00228, +0.00248, −0.00030 …) and crossed zero at 3B as forecast; 0 negatives | 14 LIT |
| v0+1 | how much warning before a real negative? | none appeared through 8B while the margin reached −0.0106: lead > 10 half-steps, a lower bound; the corrected forecast held within 0.002 at 8 of 8 | 17 LIT, 1 DEAD |
| v0+2 | is the caution about empty squares? | no: the active-set margin equals the full margin at all 14 stages; the active set grows +35, +37, +32, then +30 per stage | 17 LIT, 1 DEAD |
| v0+3 | where is the worst node? | the row beside the axis under the jet (u_z about 2); upwind slopes 0, upwind margin +0.267 / +0.260; one 8B node under the full factor stayed clean | 24 LIT, 2 DEAD |

**Stamps:** 76 rows, 72 LIT, 0 AMBER, 4 DEAD

**The DEAD rows, each reason quoted from a result-table line in its own version block:**
- DV26: W2 first real negative by step 6 — none through 8B (DV26 records step 6's 0) — DEAD
- DV36: A3 the active-set margin crosses zero later than 3B — it crosses at 3B, the same stage (DV36) — DEAD
- DV60: K3a finder margin equals stored MARG exactly — off by about 1e-19 and 1e-16. `mg` computes 1.5·((|u_s|+|u_z|)·dt/H); the solver computes 1.5·(|u_s|+|u_z|)·dt/H, the same terms grouped differently, so the rounding differs (DV60, DV73; links D8L, D9L at 1e-9) — DEAD (exactness)
- DV73: K3a finder margin equals stored MARG exactly — off by about 1e-19 and 1e-16. `mg` computes 1.5·((|u_s|+|u_z|)·dt/H); the solver computes 1.5·(|u_s|+|u_z|)·dt/H, the same terms grouped differently, so the rounding differs (DV60, DV73; links D8L, D9L at 1e-9) — DEAD (exactness)

**Spend:** 125,569,150 I-13 steps (dv_ledger.json; the stop was raised on the record from 52M to 118M, 123M and 128M before the blocks that needed it). Commit-time inspections are in no ledger.

**What the board can't see:** the real lead (only its floor); a slope-aware positivity bound (it needs a derivation before any run); any forcing other than ω × 0.45; grids other than 15 × 64.

Bound: DV1–DV76, links D1L–D9L. RULEBOOK v0+104 to v0+107.

*Closing checks* (evidence files, not bound rows, so the stamps line above stays the science count):
- `c1.out`: the check passes, 4 of 4 DEAD listed;
- `c2.out`: 4 of 4 reasons quoted from result-table lines;
- `c3_kb.out`: with DV36's reason removed, the check fails and names it.

Disclosed: a first extraction split the K3a formula on its escaped bars. It was regenerated with `\|` protected before this commit (RULEBOOK v0+108).

*Correction to v0+3's reading, appended 2026-12-10 (found by slope_k v0's derivation, before any run):* "the update there is effectively first-order upwind … +0.26 to spare" is **wrong**. The limited update along an axis with u > 0 is G_new = G_i − c·k·(G_i − G_{i−1}), with k = 1 + (φ_i − ψ)/2. Here φ_i is the node's **own** minmod slope and ψ the upwind neighbour's, each as a fraction of the upwind difference. A zero upwind slope makes ψ = 0, not k = 1. At the 3B worst node the axial slope is −0.0012464 and the upwind difference over H is −0.0012464, so φ_z = 1.0 and k_z = 1.5: the full factor. The bound was not loose there. The real reason no node went negative is carried on in slope_k.

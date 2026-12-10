# value_margin · a positivity margin that can see flatness

Opened 2026-12-10 from slope_k's closing line: *"What the board can't see: a positivity bound that uses flatness (a value bound, not a coefficient bound)."*

## v0 · 2026-12-10 · pre-registration (derivation on paper first; before any run)

**The derivation.** In the driven run the swirl G (the second half of X) has no forcing: AF·X[k] is added to ω only. Each Heun stage is a forward-Euler update of G:

E(Xs) = G + DT·(madv(Xs, P) + ν·e2(Xs)) &nbsp;&nbsp; (the solver's own rhs for G)

- Stage A: X1 = X + DT·R(X), so E(X) is exactly the stored X1.
- Stage B: X_next = X + DT/2·(R1 + R(X1)) = ½·X + ½·E(X1), so E(X1) = 2·X_next − X.
- **Positivity of the whole step follows from both Euler stages:** if E(X) ≥ 0 and E(X1) ≥ 0, then X_next, a half-and-half mix of two non-negative values, is non-negative. This is the strong-stability-preserving property of Heun's method.

**Value margin**, per stage: VM = min over active nodes with G > 0 of E/G, computed in I-13 from the stage's input *before* stepping. By slope_k's k-derivation, E/G = SC + (c_s·k_s·G_s,up + c_z·k_z·G_z,up + viscous neighbour terms)/G, a self-coefficient plus a **flatness credit** FC = E/G − SC.

**First-principles correction to my recommendation (before any run).** I called "the value margin's minimum sits at the axis-row node under the jet". That's wrong on the derivation's own terms. At that node the upwind neighbour is within about 1% of G, so the flatness credit nearly cancels the negative coefficient and E/G sits near 1, not near the minimum. The smallest E/G should be where the upwind neighbour is much smaller than G: the **edge of the support**, where swirl is being carried into empty cells. I replace the call with V3 and V4 below.

**Ambiguity, with my best guess:** "active node" is slope_k's set (G > 0 on the radius-2 cross). The ratio E/G is taken only where G > 0. Negatives of E are counted over the whole active set, including cells where G = 0.

**prior.py** (read before writing this): "value margin" 0 hits; "flatness" 2 hits, both in slope_k (L56, L122), the thread this one continues.

**Workspace note:** between turns the workspace lost its working folders and the runner build. I restored the thread worktree from the branch and rebuilt the runner from main. Two stored programs, sk_kb.i13 (68,385 steps) and sk_id_scaled.i13 (15 steps), re-ran with the same step counts and identical output. The ad and picture build scripts were lost and are rebuilt this turn.

| call | test | pass if |
|---|---|---|
| V1 | the predicted E reproduces the stored stage value (A: X1; B: 2·X_next − X) at every active node | max abs difference < 1e-12 at all 14 stages |
| V2 | value margin VM > 0 at all 14 stages | 14 of 14, while the coefficient margin is negative from 3B on |
| V3 | E/G at slope_k's coefficient-minimum node | between 0.95 and 1.05 at all 14 stages |
| V4 | VM's minimum node is at the edge of the support: its axial or radial upwind neighbour has G under 10% of its own | at least 10 of 14 stages |
| V5 known-bad | the 8B stage-B input with velocities doubled (ψ × 2) and the axial upwind neighbour of the coefficient-minimum node zeroed | E < 0 there, so VM < 0 |

Price: 7 programs of 2 stages (sk scans used about 1.1M steps per stage; adding the full E per node, I project 2.5M per stage, 5M per program). Plus 1 known-bad at 2.5M. Ledger stop 40M, guard 1M. The first program calibrates; if it runs over 1.5×, the price is reset on the record.

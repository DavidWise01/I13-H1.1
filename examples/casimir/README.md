# casimir: does the grid keep the quantities that only the flow's shape can change? (I-13)

## v0 call, 2026-12-09, written before any run

### What last issue's brief asked, and why it changed (CONTINUANCE)
- The brief: set ν = 0 and measure energy and enstrophy drift, with a known-bad plain J++.
- First-principles problem: the energy half is **already on disk**. ring_wide's README already holds:
  - inviscid power 1.7e-17 at an asymmetric state;
  - the J++ known-bad, with a gap 3×10¹² times larger;
  - the whole-run gap shrinking ×3.84 at half dt, so the time stepping is O(dt²).
- Re-running it would buy nothing. The brief's call is DEAD as a new measurement and is kept here as a record.
- What has never been measured: the axisymmetric solver's **other** invariants, the ones that follow from the shape of the equations, not from energy.

### First principles: what must be conserved at ν = 0
Equations as built in ring_wide/wide.py, with fields zero outside the interior and z periodic:
- G_t = −(1/s) J(ψ, G)
- η_t = −(1/s) J(ψ, η) + (1/s) J(G, G/s²)

Arakawa's J has two discrete properties: Σ J(a,b) = 0 and Σ b·J(a,b) = 0. Weighting each cell by s (the volume element) gives:

| quantity | grid sum | why it must hold | holds for plain J++? |
|---|---|---|---|
| C1, angular momentum | Σ s·G | Σ s·G_t = −Σ J(ψ,G) = 0 | yes: summation by parts makes Σ J++ = 0 too. **Control: must stay silent in both.** |
| C2, swirl Casimir | Σ s·G² | Σ s·G·G_t = −Σ G·J(ψ,G) = 0 | no. **Known-bad: J++ in swirl advection must make noise.** |
| Γ, meridional circulation | Σ s·η (= Σ ω_φ) | both terms are J sums, each zero | yes |
| Z, η-enstrophy, no-swirl ring only | Σ s·η² | Σ s·η·η_t = −Σ η·J(ψ,η) = 0 | no. Second known-bad: J++ in η advection. |
| Z on the swirling ring | Σ s·η² | tilting J(G,G/s²) is a real source | must be **nonzero**. A planted real change, so the instrument isn't just reading zero everywhere. |

### Measure
- Instantaneous rates only (spatial conservation), each as a cancellation ratio: |Σ w·R| / Σ |w·R|, where w·R is the cell-by-cell contribution. A conserved quantity reads near rounding (≲1e-13); a broken one reads O(1e-3) or more.
- States: the t = 0.8 end states already on disk (ring_wide ns.json swirl, nh.json plain). Both are asymmetric, which ring_wide showed matters: the symmetric start silences every Jacobian.
- ψ comes from wide.py's own solve; all sums are in one I-13 program per state.
- Time-stepping drift of C2 is **not** measured this turn: one Heun step costs ~6.4M VM steps, so a dt-halving pair is ~19M.

### Calls (pre-registered)
- K1: C1 ratio ≤ 1e-12 with Arakawa AND with J++. Stamped LIT if both hold.
- K2: C2 ratio ≤ 1e-12 with Arakawa; ≥ 1e-6 with J++.
- K3: Γ ratio ≤ 1e-12 on both states.
- K4: no-swirl Z ratio ≤ 1e-12 with Arakawa; ≥ 1e-6 with J++.
- K5: swirling Z rate clearly nonzero (ratio ≥ 1e-3), with the tilting term's share reported.
- K6, cross-check against the record: the swirling energy power from these sums agrees with ring_wide's scale (≲1e-15 relative).

### Price
- Old price: 2.6M, built for the redundant plan.
- New price, stated before the run: ψ ≈ 1.0M per state ×2; sums ≈ 2M (swirl) + 1M (plain); guard and seals ≈ 1.5M. **≈ 6.5M total.**
- Hard stop at 9M: if reached, record what's done and stop.

## v0 result, 2026-12-09

States: ring_wide t = 0.8 end states, narrow tube 15 × 32, ν = 0 in the tendencies.
- ns: the swirling ring.
- nh: the plain ring.

All numbers are written by I-13 (casimir.json, ghost.json). The generated programs are sums_ns/nh.i13 and ghost_ns/nh.i13.

### Calls
Ratio = |Σ w·R| / Σ |w·R|.

| call | quantity | Arakawa | plain J++ | stamp |
|---|---|---|---|---|
| K1 | C1 = Σ s·G (angular momentum), ns | **7.57e-5** | 2.45e-17 | **DEAD**: Arakawa leaks, J++ keeps it. My call had them the wrong way round. |
| K2 | C2 = Σ s·G², ns | 3.48e-19 | **4.43e-4** | LIT (known-bad makes noise) |
| K3 | Γ = Σ s·η, ns / nh | **6.31e-4 / 8.35e-4** | not computed | **DEAD** |
| K4 | Z = Σ s·η², nh (no swirl) | 1.85e-17 | **1.55e-3** | LIT (known-bad makes noise) |
| K5 | Z on the swirling ring | ratio 0.0324; tilting term −613.05 against advection −7.7e-15 | n/a | LIT: all of Z's change is tilting |
| K6 | energy power, ns / nh | 1.98e-17 / 4.17e-17 | 5.77e-4 (ns) | LIT; matches ring_wide's scale (1.7e-17; known-bad 5.65e-4 there at a different state) |

### Rethink after K1 and K3 died
- The slip is in the call. Arakawa guarantees Σ a·J(a,b) = 0 and Σ b·J(a,b) = 0, because a and b vanish outside the grid. Σ J alone is the same sum weighted by the constant 1, and 1 does **not** vanish outside, so Arakawa never promised it here.
- The flux forms J+× and J×+ are nonzero on the ghost rows: i = −1 (the axis side) and i = M (the wall). Their face fluxes use the interior ψ rather than the wall's ψ = 0.
- Prediction, written before the next run: interior sum = −(ghost-row sum), exactly.

### Ghost-row test (ghost.json)

| state, field | interior Σ J_arakawa | ghost rows Σ | interior + ghost | axis : wall | J++ on ghost rows | stamp |
|---|---|---|---|---|---|---|
| ns, swirl advection J(ψ, G) | −3.6713e-4 | +3.6713e-4 | 9.4e-17 | 54% : 46% | 0 exactly | LIT |
| nh, η advection J(ψ, η) | −1.02794 | +1.02794 | −2.2e-14 (relative 2e-14) | **98.6% : 1.4%** | 0 exactly | LIT |

- LIT: the leak is exactly the flux the two flux forms push across the axis and the wall. J+× and J×+ carry equal shares, and plain J++ carries none.
- LIT: the quadratic invariants (energy, C2, plain-ring Z) hold to rounding. The linear ones (angular momentum, circulation) leak. On this grid, Arakawa's Jacobian trades exact linear conservation for exact quadratic conservation at the boundaries.
- AMBER, implication: the circulation leak sits almost entirely at the axis (98.6% for the plain ring). Earlier threads booked an axis drain of circulation as viscous (−2ν/H·η). If the ball and wake solver uses the same Arakawa Jacobian, part of that drain may be this inviscid leak. Not measured yet.
- Not measured: C2's time-stepping drift (one Heun step ≈ 6.4M).

### Spend
- ψ solves: 2 × 1.03M.
- Sums: 2 × 2.17M.
- Ghost test: 2 × 0.63M.
- **Total 7.65M**, against 6.5M priced. Over, because I hadn't priced the rethink run (1.26M).
- Hard stop is 9M, so **binding and seals are deferred.** The orchestrators didn't keep the runner's stdout, so there are no `.out` files to bind. Both now save `.out` files. A re-run to produce them costs 5.6M.

## v1 call, 2026-12-09, written before any run

### The free step: does the wake's solver share the leak?
- Yes. The lone-ring tape (keep_spinning q_pair_L.json, the wake and circulation threads' data) was made by keep_spinning/pair.py, which runs ring_wide/wide.py's `lib` with the same `ja`, the same `at()` boundary, M = 7, H = 0.125, ν = 0.01, dt = 0.04. **The question is live.**
- **Correction to my own record.** casimir v0's K1 was a repeat. keep_spinning v0+20 (2026-12-07) had already measured it: ∫G dV drifts 7.7e-3 under Arakawa and 8e-16 under plain central, at ν = 0. It left the cause AMBER ("most likely the wall and axis rows"). v0's ghost-row test is what closes that AMBER: LIT, exact to 9e-17. v0+20 run A also shows Γ falling 2.226 → 2.174 at ν = 0, which is this leak seen over time. RULEBOOK v0+49's "check the record first" applies to me twice now. The grep has to cover every thread, not just the one I'm writing.
- **The record makes a claim this contradicts.** The circulation thread says: "It is not a numerical leak: advection and the time-stepper conserve Γ exactly." By casimir v0, advection does not conserve Γ with this boundary. Its budget left a gap: ΔΓ = −22.484 measured, against −22.406 from the axis and wall fluxes, a residual of −0.078 (0.35%).

### Question
How much of the circulation loss the wake and circulation threads booked as viscous (axis 99.5%, total 15.78%) is really the inviscid ghost-row leak, and does the leak account for the 0.35% residual?

### Measure (I-13, on the saved tape)
- At snapshots n = 0, 5, 10, 15, 20, solve ψ with wide.py's own solve. Then compute:
  - **L**, the inviscid Γ rate. Σ over interior of (−J(ψ,η) + J(G,G/s²)), equal to the ghost-row sums, computed directly on the axis row and the wall row separately.
  - **V_ax** = −2ν/H·Σ_j η(0,j), and **V_wl**, the wall face term, both exactly as written in the circulation thread.
  - **V_ax2** = the same at 2ν: the known-bad.
- Integrate over t = 0 … 0.8 with Simpson's rule on the 5 points (h = 0.2).

### Calls
- W1: the leak is the same sign as the loss and its integral is ≥ 0.01 in Γ units, i.e. visible against the 22.48 loss. I call that it **is** a real share. Best guess: under 1% of the loss, because v0+20's ν = 0 run lost 2.3% of Γ over t = 2.4.
- W2: the leak accounts for the residual. ∫L dt is within ±30% of −0.078. The 30% allows for Simpson on 5 points and the circulation thread's trapezoid.
- W3: the viscous attribution survives. The axis term stays ≥ 95% of the loss after the leak is moved out of it.
- KB (as briefed): at 2ν the axis term doubles to 1e-12 relative, and L is unchanged, because it is computed from the same state with no ν in it. If L moved, the instrument would be mixing the terms.
- KB2: drop L from the budget, and closure must be worse than with L included. If it isn't, W2 is noise.

### Binding
- Re-run casimir v0's four programs with `.out` kept.
- Bind BOUND_t_casimir rows from those `.out` files, plus this v1 result, and write specs/casimir.json and seals.

### Price
- ψ at M = 7: ≈ 0.48M × 5 = 2.4M.
- Leak and viscous sums: ≈ 0.1M × 5.
- v0 re-run: 5.6M.
- Guard and seals: ≈ 1M.
- **≈ 9.5M in total.** This is 1.4M over the brief's 8.1M, because the brief didn't price five ψ solves.
- **Hard stop 10M.** The science runs first; if binding would cross the stop, binding is what gets dropped.

## v1 result, 2026-12-09

The free grep: the tape's solver shares `ja` and `at()`, so the question is live (see the v1 call).

### Per snapshot (leak_NN.out, Γ = Σ s·η units per unit time)

| snapshot n | leak L (interior) | axis ghost row | wall ghost row | interior − ghost | viscous axis term | viscous wall term |
|---|---|---|---|---|---|---|
| 0 | 2.2e-15 | −3.9e-16 | 0 | 2.6e-15 | −30.793 | 0 |
| 5 | −0.22302 | −0.22298 | −4.1e-5 | 8.1e-15 | −29.510 | −0.0071 |
| 10 | −0.15014 | −0.15155 | +0.00141 | −5.5e-15 | −28.056 | −0.0387 |
| 15 | −0.00956 | −0.01489 | +0.00533 | −5.7e-15 | −26.435 | −0.0908 |
| 20 | +0.08134 | +0.07075 | +0.01059 | 1.8e-16 | −24.788 | −0.1558 |

- The start (n = 0) is z-symmetric, so the leak is zero there, as ring_wide warned: a symmetric state silences every Jacobian.
- The leak changes sign by n = 20.

### Over the run (combine.out; Simpson, h = 0.2)

| call | result | stamp |
|---|---|---|
| W1: leak is a real share, same sign, ≥ 0.01; best guess < 1% | ∫L dt = **−0.0766**, **0.34%** of the loss (0.054% of Γ) | LIT |
| W2: leak explains the thread's residual within ±30% | leak / residual = **0.982** (−0.0766 against −0.0780) | LIT |
| W3: viscous axis share stays ≥ 95% | **99.47%** | LIT |
| KB, 2ν | viscous axis term ratio exactly 2; the leak is unchanged because it contains no ν | LIT, but **definitional**: it can only catch a wiring slip, not a physics mix-up |
| KB2: drop the leak | closure **0.343%** without the leak, **0.0022%** with it (156× better) | LIT |
| cross-thread: Simpson on 5 points against the thread's trapezoid on 21 | axis integral agrees to 4.5e-5 | LIT |
| where the leak crosses | axis ghost row 103%, wall −3% | LIT |

### Reading
1. **The viscous attribution stands.** 99.47% of the circulation loss is the viscous axis flux. The wake's 15.78% drain is real friction to three digits.
2. **DEAD (retracting a sentence in the circulation thread):** "It is not a numerical leak: advection and the time-stepper conserve Γ exactly." Advection leaks Γ through the axis ghost row: 0.34% of the loss, which is exactly the thread's 0.35% residual. That residual was not time-step error. The budget now closes to 2e-5.
3. The leak isn't steady. It drains while the ring settles (n = 5–10), then reverses by n = 20. It follows the shape of the flow near the axis, not ν.

### Binding
- BOUND_t_casimir CS1–CS8 bound from v1's `.out` files; specs/casimir.json.
- chain_tool: 8/8 rows, 7/7 links.
- Known-bad: one digit of IL tampered → CS1 refused, links C1, C2, C4 break, C3 (no leak in it) holds.
- Seals S75–S78, M19.
- **v0's rows are still unbound.** Its re-run (5.6M) would have crossed the 10M stop.

### Spend
- ψ: 5 × 0.512M.
- Sums: 5 × 0.644M (I priced 0.1M: the interior Arakawa pass is the cost).
- Total **5.78M**, plus combine, chains and the guard.

## v2 call, 2026-12-09, written before any run

### Cross-thread grep (RULEBOOK v0+50)
`grep -il "fold\|ghost\|boundary flux\|patch" examples/*/README.md`: no thread has patched the Jacobian's boundary. The only ghost-row work is this thread's v0 and v1.

### First principles: the brief described the crack wrongly
- The brief: "make the boundary fluxes use the wall's own ψ = 0". But `at()` **already** returns ψ = 0 on the ghost rows, so every flux already sees the wall's ψ = 0.
- The real crack, from v0's ghost test: Arakawa's J evaluated **on** a ghost row is nonzero, through terms like ψ(M−1)·∂G at M−1. The ghost row's own tendency is computed nowhere, so it is simply lost.
- The patch that "mends" it is therefore a **fold-back**: add each ghost row's J to the adjacent interior row, J′(0,j) = J(0,j) + J(−1,j) and J′(M−1,j) = J(M−1,j) + J(M,j).

### What follows before any run
1. **Linear sums (angular momentum, circulation): kept exactly, by construction.** Σ_interior J′ = Σ_interior J + Σ_ghost J, which v0 showed is 9e-17. This is **DEFINITIONAL**. I'll measure it, but it proves nothing new.
2. **Quadratic sums: the cost is exactly a boundary sum.** For weight b: Σ b·J′ = Σ b·J + Σ_j [ b(0,j)·J(−1,j) + b(M−1,j)·J(M,j) ]. The first term is 0 (Arakawa). The second is zero only if b vanishes on both boundary rows, and G, η and ψ don't vanish there.
3. So "keep all five" needs b = 0 on the boundary rows, which is not this grid. My prediction: the fold-back breaks every square, by an amount set by how big the fields are at the axis and the wall rows.
- The real fork in the design: a scheme could instead keep the ghost row as a **live cell**, carrying its own boundary value forward (free slip). That changes the boundary condition, not only the Jacobian. It is out of scope here and named as the next question.

### Measure
- Use casimir v0's own programs (sums_ns, sums_nh: the same states with ψ inside). Append one fold pass over the two ghost rows. Each ghost row's J(ψ,G), J(ψ,η) and J(G,G/s²) is added to the adjacent interior cell, weighted by that cell's G, η, ψ and s.
- Report unpatched, patched and plain J++ for all five quantities as cancellation ratios, against the patched gross flux.
- Runner output kept (`.out` files), so **v0's unpatched numbers become bindable in the same run** (the "v0 bind" goes away).

### Calls
- P1: patched angular momentum and circulation ≤ 1e-12 on both states. Pre-stamped DEFINITIONAL.
- P2: patched C2 (swirl squared) ≥ 1e-8. Fold-back breaks it.
- P3: patched plain-ring Z ≥ 1e-8.
- P4: patched energy ≥ 1e-8 on both states.
- P5, the size: every patched square sits at or below the plain J++'s breakage (J++: 4.4e-4, 1.6e-3, 5.8e-4). Best guess: 1e-6 to 1e-4.
- KB-a: unpatched Arakawa reproduces v0 to every printed digit (C1 7.57e-5, C2 3.48e-19, Γ 6.31e-4 / 8.35e-4).
- KB-b: plain J++ reproduces v0's breakage (4.43e-4, 1.55e-3, 5.77e-4).
- DEAD condition, per the brief: patched keeps all five ≤ 1e-12.

### Price
- No ψ solves: ψ is already in v0's programs, so that saves 2.06M.
- Full sums pass 2.17M + fold ~0.3M, per state ×2 ≈ 5.0M.
- Guard and seals ≈ 1M.
- **≈ 6.0M, against 9.6M briefed. Hard stop 11M.**

## v2 result, 2026-12-09

The cross-thread grep was read **after** the call was committed. Its hits in the circulation and keep_spinning threads are "boundary fluxes" in the viscous sense and the word "flags". Neither is a Jacobian patch, so the call's statement stands.

Programs: fold_ns.i13 and fold_nh.i13, which are v0's own sums programs plus the fold pass. Runner output kept: fold_ns.out, fold_nh.out.

### Results (cancellation ratio |Σ w·R| / Σ |w·R|)

| quantity | Arakawa, unpatched | **Arakawa + fold-back** | plain J++ | call | stamp |
|---|---|---|---|---|---|
| angular momentum Σ s·G (swirling) | 7.57e-5 | **1.4e-17** | 2.5e-17 | P1 | LIT, DEFINITIONAL |
| circulation Σ s·η (swirling / plain) | 6.31e-4 / 8.35e-4 | **1.4e-17 / 2.7e-18** | (not computed) | P1 | LIT, DEFINITIONAL |
| swirl squared Σ s·G² (swirling) | 3.5e-19 | **4.33e-6** | 4.43e-4 | P2 | LIT: broken |
| plain-ring enstrophy Σ s·η² | 1.8e-17 | **1.78e-3** | 1.55e-3 | P3 | LIT: broken |
| energy (swirling / plain) | 2.0e-17 / 4.2e-17 | **6.37e-5 / 6.36e-5** | 5.77e-4 (swirling) | P4 | LIT: broken |
| P5: patched breakage ≤ J++'s on every square | swirl squared and energy yes, **plain-ring enstrophy no (1.15× worse)** | | | P5 | **DEAD** |
| KB-a: unpatched reproduces v0 | every printed digit (7.5717e-5, 3.4839e-19, 6.3132e-4, 8.3545e-4) | | | | LIT |
| KB-b: J++ reproduces v0 | 4.4317e-4, 1.5523e-3, 5.7664e-4 | | | | LIT |
| DEAD-if: patched keeps all five | no | | | | the brief's hoped-for outcome did not happen |

- **Where the cost sits:** the axis row. It carries 98% of the swirl-squared cost, ~100% of the plain-ring enstrophy cost, and 95% / 93% of the energy cost. This is the same row that carried the leak, as first principles said: the cost is the boundary-row field times the ghost-row J.
- **On the swirling ring,** the fold adds −27.03 to the rate of Σ s·η², whose real (tilting) rate is −613. That is a 4.4% error in a physical change, and it isn't rounding.

### Reading
1. **The mend costs more than it buys.**
   - It buys: angular momentum (leak 7.6e-5) and circulation (leak 6–8e-4), which v1 showed is 0.34% of a real loss and can be closed in the budget by adding one term.
   - It costs: energy at 6.4e-5 on both rings, swirl squared at 4.3e-6, and plain-ring enstrophy at 1.8e-3, worse than the deliberately bad scheme.
2. **My recommendation is to keep unpatched Arakawa and book the ghost-row leak as a named term** in any circulation or angular-momentum budget, as v1 did (closure 2e-5).
3. My guess, "it buys the linear sums and costs the squares", held. The range "1e-6 to 1e-4" held for two of three squares and missed the third by more than 10×.
4. **Still open:** a live-cell boundary (the ghost row carries a free-slip value and its own tendency) is a different boundary condition, not a Jacobian patch. It's the only route left that might keep all five.

### Binding (close_thread.py, first use)
- Rows CS9–CS16 in a second ROWS block of BOUND_t_casimir.
- Links C8–C12. Chain: 16/16 rows, 12/12 links.
- Known-bad: one digit of F_Z tampered → CS12 refused and link C10 broken.
- Seals S79–S82; meta resealed.

### Spend
- fold_ns 2,365,621 + fold_nh 2,362,890 = **4.73M**, against 6.0M priced and 9.6M briefed. No ψ solves were needed.

## v3 call, 2026-12-09, written before any run: is the leak a truncation error or a bug?

### Cross-thread grep, run first this time
`grep -il "convergence order\|halving\|refine" examples/*/README.md`. The output is pasted in the v3 result. Any hit about this Jacobian's boundary gets named there.

### First principles, two corrections to the brief
1. **Grids.** The grid is node-based: sv(i) = (i+1)·H. The ghost rows are the axis (s = 0) and the wall (s = (M+1)·H). The wall stays at s = 1 only if H = 1/(M+1). So the halvings are **M = 15, 31, 63** (NZ = 32, 64, 128; z period 2). The brief's 30 and 60 would move the wall every step and contaminate the order.
2. **The axis isn't "faster".** The ghost values are set to 0. That's right for ψ and G (both ~s² at the axis), but wrong for η and G/s², which are even and finite at the axis.

   The physical leak is h²·Σ_ghost J, the discrete form of ∫J ds dz. At the axis, the surviving Arakawa terms look like ψ(row 0)·Δ_z η(row 0)/(4h²) ~ h²·h/h² = h per point. Summed over 2/h points that is O(1), and times h² it gives **O(h²)**.

   At the wall, a field vanishing like (1−s)^k is O(h^k) on row M−1. The term is h^k·h^k·h/h², which gives **O(h^(2k))** in total. So:
   - k = 1 gives h²;
   - k = 2 gives h⁴;
   - a G that doesn't vanish at the wall (k = 0 for G, while ψ still has k = 1) gives O(h¹).

### Fields (computed in I-13 on rows 0 and M−1 only; the ghost-row J touches no other row)
- With c(z) = cos(πz + 0.3), d(z) = sin(2πz + 1.1), e(z) = sin(πz + 2.0), f(z) = cos(2πz + 0.7):
  - **smooth (k = 1):**
    - ψ = s²(1−s)(1 + 0.5c + 0.3d)
    - G = s²(1−s)(0.7 + 0.5e)
    - η = (1−s)(1.2 + 0.6f + 0.3s)
  - **wall2 (k = 2):** each field multiplied by (1−s) once more. Axis unchanged.
  - **known-bad:** G = s²(0.7 + 0.5e), so G ≠ 0 at the wall. ψ and η as in smooth.
- Leaks, per ghost row and as physical integrals:
  - angular momentum: L_AM = h²·Σ J(ψ,G);
  - circulation: L_Γ = h²·Σ [J(ψ,η) − J(G,G/s²)].

### Calls (r = L(h) / L(h/2); order = log₂ r)
- T1, axis, smooth: order 2 for L_AM and L_Γ (r → 4 within 10% at the finest pair).
- T2, wall, smooth: order 2.
- T3, wall, wall2: order 4 (r → 16 within 15%).
- T4, axis, wall2: order 2, unchanged from smooth. This is the control that rows are measured separately.
- KB, wall, known-bad, angular momentum: order 1 (r → 2 within 15%). It must be clearly slower than T2. If it converges like T2, the test can't see boundary smoothness.
- DEAD as truncation, i.e. a bug, if any smooth leak fails to shrink (r ≤ 1.2).
- Not done: the interior = −ghost cross-check on these fields. The identity is algebraic (telescoping past rows where `at()` returns 0) and already bound twice (CS8, C6). This saves 0.6M; noted here, not hidden.

### Price
- Ghost points 2·NZ = 64, 128 and 256.
- Each point needs three Arakawa J's, ≈ 3.5k steps per point.
- Per field set 0.22 + 0.45 + 0.9 = 1.57M, plus setup ≤ 0.26M; ×3 sets ≈ 5.3M.
- Guard ≈ 0.9M.
- **≈ 6.2M in total.** The third field set replaces the interior check. **Hard stop 7M.**

## v3 result, 2026-12-09

Cross-thread grep (run before computing): hits in keep_spinning (refining a peak's z position), machina (rulebook "refinement" wording) and link_audit (a refined count). None concerns this boundary.

### Physical leaks (h²·Σ_ghost J), per ghost row; conv_K_M.out

| field set, row, leak | M = 15 | M = 31 | M = 63 | r (31→63) | order | call | stamp |
|---|---|---|---|---|---|---|---|
| smooth, axis, circulation | −1.16e-3 | −3.16e-4 | −8.20e-5 | 3.855 | **1.95** | T1 (2) | LIT |
| smooth, axis, angular momentum | −4.49e-7 | −3.01e-8 | −1.95e-9 | 15.48 | **3.95** | T1 (2) | **DEAD as called**: faster, see below |
| smooth, wall, angular momentum | 1.01e-4 | 2.90e-5 | 7.73e-6 | 3.747 | **1.91** | T2 (2) | LIT |
| smooth, wall, circulation | 1.16e-3 | 3.16e-4 | 8.20e-5 | 3.855 | **1.95** | T2 (2) | LIT |
| wall2, wall, angular momentum | 3.95e-7 | 2.83e-8 | 1.89e-9 | 14.99 | **3.91** | T3 (4) | LIT |
| wall2, wall, circulation | 4.54e-6 | 3.09e-7 | 2.00e-8 | 15.42 | **3.95** | T3 (4) | LIT |
| wall2, axis, circulation | −1.02e-3 | −2.97e-4 | −7.95e-5 | 3.734 | **1.90** | T4 (2, unchanged) | LIT |
| known-bad, wall, angular momentum | 1.62e-3 | 9.27e-4 | **not run** | 1.746 (15→31) | **0.80** | KB (1) | AMBER: coarse pair only. The spend stop fired at 6.15M, as pre-registered. |
| smooth, wall, angular momentum, same coarse pair | | | | 3.491 (15→31) | 1.80 | | the known-bad is **exactly one order slower** (0.80381 against 1.80381) |

Orders are computed in I-13 (conv_combine.out, ln by an atanh series; LN2 checks to 0).

### Verdict
- **A truncation error, not a bug.** Every smooth leak shrinks at the order a count of powers of h predicts. Rows are measured separately, and smoothing only the wall left the axis's order unchanged (T4).
- The real states' leak (v0: 7.6e-5 and 8e-4 of the gross flux; v1: 0.34% of a loss) is the O(h²) circulation leak at the axis. The test predicts it falls ×4 per halving of h.

### First-principles corrections from this run
1. **T1 was half wrong.** I said the axis converges at O(h²) for both leaks. Angular momentum is J(ψ,G), and **both** ψ and G vanish like s² at the axis: h²·h²·h/h² per point, which gives **O(h⁴)**. Only circulation, where η is finite at the axis, is O(h²). The data shows exactly a two-order gap (link C17).
2. **The tilting term never leaks** (LIT, to 2e-18). A ghost-row J sees only the one adjacent row, and there it is an antisymmetric bilinear form in that row's values. On one row, G/s² is G times a constant, so J(G, G/s²) is B(G, c·G) = 0 identically. That holds in real flows too: the circulation leak is purely J(ψ,η).
3. **A symmetry in my test fields, flagged.** With smooth fields, the axis and wall circulation leaks are exact negatives (their sum is 1e-20). With wall2 fields, the angular-momentum leaks are too. This is because ψ·η ∝ s²(1−s)² on both rows, which is symmetric under s ↔ 1−s. It's a property of the field family, not of the scheme. The real states have no such symmetry (v0: 98.6% at the axis). Per-row orders are unaffected.

### Not done
- The known-bad's finest grid (1.46M), because of the stop.
- The interior = −ghost cross-check on these fields (an algebraic identity, bound as CS8 and C6).

### Binding
- Rows CS17–CS23 (CS22 is AMBER); links C13–C17.
- Chain: 23/23 rows, 17/17 links.
- Known-bad: one digit of the known-bad order breaks CS22 and C13.
- Seals S83–S88.

### Spend
- 9 field-set × grid runs planned, 8 run: 6,147,438.
- conv_combine: 15,383; the first combine attempt was refused at compile time (0 steps).
- Guard: below.

## Closing (2026-12-09)
The thread asked whether the solver keeps what it should when nothing drains it, and answered in four parts:
- **v0:** the squares are kept. The linear sums leak through the ghost rows, exactly the boundary flux.
- **v1:** in the real run the leak is 0.34% of the circulation loss, and it is the old residual.
- **v2:** sealing the leak costs more than it saves.
- **v3:** the leak is a second-order truncation error at the axis and goes to zero on refinement.

Standing practice: keep the unpatched Arakawa scheme, book the leak as a named term, and expect it to fall about ×4 when h halves.

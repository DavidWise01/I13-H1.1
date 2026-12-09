# helicity: does the solver keep the swirling ball's twist exactly? (I-13)

## v0 call, 2026-12-09, written before any run

### Prior check (machina/prior.py, run before this call)
- `helicity`: 0 hits.
- `twist`: 1 hit, toroidal_drift (magnetic field-line twist on a hot proton; unrelated).
- `u·ω`: 0 hits. A new topic.

### First principles
- **Continuum.** H = ∫u·ω dV = ∫(u_p·ω_p + u_φω_φ) dV. With u_p = ∇ψ×φ̂/s and ω_p = ∇G×φ̂/s:
  - ∫u_p·ω_p dV = ∫∇ψ·∇G/s² dV = −∫G·∇·(∇ψ/s²) dV = −∫G·E²ψ/s² dV = ∫u_φω_φ dV, using E²ψ = −sω_φ, with G = 0 or ψ = 0 on the boundary.
  - So **H = 2∫u_φω_φ dV = 4π∫G·η·s ds dz**, and the discrete Hd = Σ s·G·η.
- **The grid's exact invariant is Hd.** Hd is twice the *toroidal half*. On the grid the poloidal half equals it only to O(h²), so Hd is the scheme's invariant and H is its continuum target. Flagged, not measured: that would need ψ at every snapshot.
- **The scheme's tendencies** (wide.py rhs, read before the call):
  - G_t = −J(ψ,G)/s + ν·e2(G);
  - η_t = (−J(ψ,η) + J(G, G/s²))/s + ν·e2w/s².
- **At ν = 0:** dHd/dt = Σ s(G_t·η + G·η_t) = −Σ η·J(ψ,G) − Σ G·J(ψ,η) + Σ G·J(G, G/s²).
- **Two properties of Arakawa's J,** checked on paper:
  - antisymmetry J(a,b) = −J(b,a): J++ directly, and J+×(a,b) = −J×+(b,a) swaps the pair;
  - polarizing Σ x·J(x,b) = 0 with x = a + c gives Σ a·J(c,b) = −Σ c·J(a,b).
  - Then −Σ η·J(ψ,G) − Σ G·J(ψ,η) = Σ ψ·J(η,G) − Σ ψ·J(η,G) = 0, and Σ G·J(G, G/s²) = 0.
  - **Prediction: Hd is kept exactly by the spatial scheme**, a third quadratic invariant alongside energy and Σ s·G². The boundary caveat is the same as casimir v0: every factor is zero past the ghost rows.
- **Known-bad, as built in wide.py's `bad` flag:** swirl advection with J++. The first term becomes −Σ η·J++(ψ,G), and the cancellation fails.

### Measure (reusing what's on disk)
- **Rates:** casimir v1's snapshot program leak_10.i13 already holds X and ψ at M = 7 (snapshot 10 of the real recording, asymmetric). One I-13 pass over its 224 cells accumulates:
  - the three helicity-rate terms with Arakawa, and the J++ swap;
  - Σ|term| for the cancellation ratio.
- **Physics series** (no ψ needed): over the recording's 21 snapshots at ν = 0.01, compute Hd(t) = Σ s·G·η, Γ(t) = Σ s·η, the angular momentum L(t) = Σ s·G and C2(t) = Σ s·G². Report their relative changes over t = 0 → 0.8.

### Calls
- H1: Arakawa cancellation ratio ≤ 1e-14.
- H2, known-bad: J++ ratio ≥ 1e-5.
- H3: |Hd| decays at ν = 0.01. **Guess: faster than Γ (15.7%), 16–25%.** Reason: Hd is a product, so it pays η's axis drain *and* G's slower viscous loss.
- H4, control: L changes least of the four (G ~ s² at the axis gives no axis flux; it loses only at the wall).
- If H1 fails, the polarization argument is wrong somewhere, and I'll find where.

### Price (launch(), smallest first)
- Rate pass ≈ 224 cells × (4 Arakawa J + 1 J++) ≈ 0.9M.
- Series ≈ 21 × 224 × few ops ≈ 0.1M.
- Guard ≈ 0.8M.
- **≈ 1.8M, against 3.1M briefed** (no 15×32 pass needed). **Hard stop 3.6M**, as briefed.

## v0 result, 2026-12-09

### Rates at ν = 0 (hel_rate.out; casimir v1's snapshot 10 with ψ inside, M = 7)

| term | value | stamp |
|---|---|---|
| advection pair −Σ η·J(ψ,G) − Σ G·J(ψ,η) | 6.9e-16 | cancels |
| tilting Σ G·J(G, G/s²) | 7.6e-17 | zero |
| **H1: Arakawa rate / gross flux** | **4.1e-17** (gross 34.67) | **LIT** |
| **H2: J++ swirl advection, rate / gross** | **4.8e-3** (rate −0.167) | **LIT**, the known-bad makes noise |

**Hd = Σ s·G·η is a third quadratic invariant the scheme keeps exactly**, alongside energy and Σ s·G². This is the antisymmetry-plus-polarization argument, confirmed to rounding.

### The recording at ν = 0.01 (hel_series.out; 21 snapshots, t = 0 → 0.8)

| quantity | relative change | call | stamp |
|---|---|---|---|
| helicity Hd | **−46.0%** (20.17 → 10.89) | H3: faster than Γ, 16–25% | faster: right; **size: DEAD** (3× my guess) |
| circulation Γ | −15.78% | (matches the circulation thread: link H2, cross-thread, ≤ 1e-9) | LIT |
| angular momentum L = Σ s·G | **+0.014%** | H4: changes least | LIT |
| swirl squared C2 = Σ s·G² | **−44.8%** | | (reading) |

### Rethink after H3 (the guess failed)
- I modelled helicity as "η's axis drain plus a little G loss", so I expected it to sit near Γ. **It sits near C2 instead**: −46.0% against −44.8%.
- From first principles: Hd = Σ s·G·η is an *overlap* of swirl and spin.
  - Angular momentum is kept (+0.014%), so the swirl isn't leaving. It is **spreading**: diffusion conserves ∫G but lowers ∫G².
  - Spread swirl overlaps less with the spin, so the overlap falls with the swirl's concentration, i.e. with C2, not with Γ.
- **AMBER (mechanism):** whether the 45% loss in C2 is all viscous, or partly the time stepper, isn't measured here. Arakawa keeps C2 and Hd exactly in space, so **every** bit of their change must be the viscous terms plus the Heun step's O(dt²). That's a closed budget waiting to be checked, and it needs no ψ.

### Binding
- Rows HL1–HL6 and links H1–H4. Chain: 6/6 rows, 4/4 links.
- One tampered digit of DH breaks HL3, H1 and H4.
- Seals S103–S106; meta row M22.

### Spend
- Series 454,083 (priced 0.1M, 4.5×: 21 literal arrays of 448 values cost ~48 steps per value to build, which I didn't price).
- Rate 875,763 (0.97×). Guard: below.

## v1 call, 2026-12-09, written before any run: audit the account

### Prior check
`prior.py --own helicity "swirl squared budget" "C2 budget" "helicity budget" "dissipation of swirl"`: 0 hits outside this thread.

### First principles (checked against wide.py rhs)
- Tendencies: G_t = −J(ψ,G)/s + ν·e2(G), and η_t = (−J(ψ,η) + J(G,G/s²))/s + ν·e2w/s².
- Transport keeps Hd and C2 exactly (v0 HL1; casimir v0 K2), so the semi-discrete change is purely viscous:
  - dC2/dt = 2ν·Σ s·G·e2(G);
  - dHd/dt = ν·Σ s·(η·e2(G) + G·e2w/s²) = ν·[Σ s·η·e2(G) + Σ G·e2w/s].
  - Neither needs ψ.
- The recorded change = ∫(viscous rate)dt + the Heun step's error in a quadratic invariant (O(dt²) over the run).

### Two changes to the brief
1. **Known-bad.** "ν doubled overshoots ×2" is true by construction, because the rates are linear in ν (RULEBOOK v0+50). It isn't run. The known-bad is **drop the e2w term** from the helicity rate. That budget must miss by more than 10% of the loss, or the instrument can't tell the helicity's two dissipation channels apart.
2. **Quadrature has to be resolved before the time stepper can be named.**
   - Rates at snapshots 0, 5, 10, 15, 20 (h = 0.2), integrated two ways: Simpson and trapezoid. Their difference is the quadrature uncertainty Q.
   - The residual R = measured − Simpson.
   - If |R| > Q, the residual is the time stepper's share (named, signed). If |R| ≤ Q, that share is **below resolution**, stated as an upper bound, not as a number.

### Calls
- B1: C2 closes: |R_C2| ≤ 1% of |ΔC2|.
- B2: Hd closes: |R_Hd| ≤ 1% of |ΔHd|.
- B3: report Q for each. Guess: Q ~ 1–3% of the loss, because the swirl's sharp edge at t = 0 makes the early rate steep. If so, B1 and B2 are only decidable up to Q.
- KB: drop the e2w channel; the helicity budget misses by > 10%.
- B4, guess: the G-diffusion channel Σ s·η·e2(G) carries more of the helicity loss than the η channel, because the swirl's spreading drives it (v0's reading).

### Price (launch(), snapshot 0 first as the probe)
- Per snapshot ≈ 224 cells × (e2 + e2w) ≈ 0.3M, plus a literal of 448 values ≈ 0.02M, ×5 ≈ 1.6M.
- Combine ≈ 0.02M; guard ≈ 0.8M. **≈ 2.4M in total. Hard stop 3M.**

## v1 result, 2026-12-09

### Viscous rates from the solver's own e2 and e2w (budget_NN.out)

| snapshot | dC2/dt | helicity, G channel Σ s·η·e2(G)·ν | helicity, η channel Σ G·e2w/s·ν | C2 | Hd |
|---|---|---|---|---|---|
| 0 | −0.2066 | −9.311225013657545 | −9.311225013657547 | 0.2121 | 20.175 |
| 5 | −0.1450 | −6.9302 | −6.9302 | 0.1776 | 16.969 |
| 10 | −0.1101 | −5.4809 | −5.4809 | 0.1523 | 14.504 |
| 15 | −0.0870 | −4.4708 | −4.4708 | 0.1327 | 12.522 |
| 20 | −0.0705 | −3.7061 | −3.7061 | 0.1171 | 10.891 |

### Budgets (combine.out; Simpson and trapezoid, h = 0.2)

| call | result | stamp |
|---|---|---|
| B1: C2 closes within 1% | residual **−0.039%** of the loss (ΔC2 −0.09505, Simpson −0.09501) | LIT |
| B2: Hd closes within 1% | residual **−0.065%** (ΔHd −9.2837, Simpson −9.2777) | LIT |
| B3: quadrature uncertainty Q | C2 **1.16%**, Hd **0.85%** of the loss | LIT (reported) |
| time stepper's share | \|R\| < Q for both | **below resolution**: bounded by ~1% of each loss, with the Simpson residual itself ≤ 0.07% |
| KB: drop the η channel | misses by **50.03%** | LIT. Exactly half, see below |
| B4: the G channel carries more | the channels are **equal**, to 3.8e-16 at every snapshot | **DEAD**: equal by construction |

### Reading
1. **All of the swirl-squared and helicity loss is viscous,** to within the quadrature uncertainty (~1%). The Simpson residual is under 0.07% for both, so the time stepper's share is at most about 1% and probably far smaller. A finer time sample would bound it tighter.
2. **New, found in the probe, not called:** the two helicity dissipation channels are **identically equal on the grid**.
   - The discrete E²ₕ is self-adjoint under the weight 1/s for fields that vanish on the ghost rows: Σ (a/s)·E²ₕ b = Σ (b/s)·E²ₕ a.
   - With a = G and b = q = s²η, that is Σ G·e2w/s = Σ s·η·e2(G).
   - So dHd/dt = 2ν·Σ s·η·e2(G) exactly, and dropping either channel misses exactly half. The continuum has the same identity: E² is symmetric under ∫(·)(·)/s.
   - My B4 guess asked a question the operator had already answered. The known-bad landed at 50.03%: 0.03% is the quadrature, not a channel imbalance.
3. With v0: the scheme keeps Hd and C2 exactly; viscosity alone removes 46% and 45% here; the two helicity channels are equal. The mechanism reading (the swirl spreading) stands as the explanation of why viscosity removes so much. It's AMBER as a narrative and LIT as a budget.

### Binding
- Rows HL7–HL12 and links H5–H8. Chain: 12/12 rows, 8/8 links.
- Known-bad: one digit of KB_MISS breaks HL11.
- Seals S107–S111.

### Spend
- Snapshots 189,055 + 4 × ~190k ≈ 0.95M; combine 484; guard: below.

## v2 call, 2026-12-09, written before any run: name the clock's share (all 21 moments)

### Prior check
`prior.py --own helicity "time stepper's share" "heun error" "clock's share" "all 21 snapshots"`: 0 hits outside this thread. ring_wide's Heun O(dt²) energy drift at ν = 0 is a different quantity and condition.

### First principles: three corrections to the brief
1. **e2w isn't needed.** v1 showed Σ G·e2w/s = Σ s·η·e2(G) exactly (self-adjointness). So dHd/dt = 2ν·Σ s·η·e2(G) and dC2/dt = 2ν·Σ s·G·e2(G) share one operator, e2(G), which roughly halves the cost per snapshot.
   - **Identity check (must hold to every digit):** at snapshot 0 the e2-only helicity rate reproduces v1's RHD₀ = −18.62245002731509, and its C2 rate reproduces RC2₀.
2. **The brief's magnitude guess (1e-4 of the loss) was too small. I'm correcting it before the data can.**
   - Grid-scale friction rate λ ≈ ν·4/h² ≈ 2.6 per unit time, so λ·dt ≈ 0.1.
   - Heun's amplification 1 − x + x²/2 against e⁻ˣ (x = 2λdt for a quadratic) errs by ~x³/6 per step on those modes; over 20 steps that's ~1e-3–1e-2 of their share of the loss.
   - **Call: |R| = 0.01–0.1% of the loss.**
   - **Sign:** Heun's factor sits above e⁻ˣ, so the grid under-damps. The measured loss should be *smaller* than the integrated friction, so **R = (Δ − ∫rate)/|Δ| > 0 for both**. (v1's 5-point residuals were negative, but quadrature-dominated.)
3. **Quadrature uncertainty, done properly.**
   - With 21 points (h = dt = 0.04), estimate Simpson's error by Richardson: Q₂₁ = |S₂₁ − S₁₁|/15, where S₁₁ uses every other sample (h = 0.08). The brief's "~600×" is Simpson's h⁴ scaling, 5⁴ = 625; the Richardson estimate measures it rather than assuming it.
   - The brief's "every fifth sample reproduces ~1%" recomputes v1 from the same numbers. It's kept as a **control** (it must equal v1's Q to every digit), not as the known-bad.

### Calls
- C1: the identity check above, to every printed digit.
- C2: Q₂₁ ≤ 0.005% of each loss, so a 0.01% residual becomes nameable.
- C3: |R_C2| and |R_Hd| lie in [0.01%, 0.1%] of their losses, **and exceed Q₂₁**.
- C4: R > 0 for both (Heun under-damps).
- C5: R_C2 and R_Hd have the same sign (shared operator).
- If C4 fails, my Heun sign argument is wrong for this setup, and I'll find out why.

### Price (launch(); snapshot 0 e2-only first as the probe)
- Probe ≈ 0.1M; the 16 new snapshots in two programs of 8, ≈ 0.8M each, projected from the probe.
- Combine ≈ 0.01M; guard ≈ 0.75M.
- **≈ 2.5M in total, against 3.8M briefed. Hard stop 4.5M.**

## v2 result, 2026-12-09

### Runs (clock_ledger.json)
- Probe at snapshot 0: 107,831 (1.08× its projection).
- Two programs of 8 snapshots: 643,235 and 643,533 (1.01×). Combine: 3,081.

### Results (clock_combine.out)

| call | result | stamp |
|---|---|---|
| C1: the e2-only rate reproduces v1 at snapshot 0, every digit | RHD₀ −18.62245002731509 and RC2₀ −0.2065589139475997, identical | LIT |
| C2: 21-point quadrature uncertainty ≤ 0.005% | **0.00012%** (C2), **0.00008%** (Hd), Richardson \|S₂₁ − S₁₁\|/15 | LIT |
| C3: \|R\| in [0.01%, 0.1%] and above Q₂₁ | **0.104%** (C2), **0.107%** (Hd), ~1000× above Q₂₁ | named: yes; range: **DEAD**, just over 0.1% |
| C4: R > 0 (Heun under-damps) | **R < 0 for both**: the grid *over*-damps | **DEAD** |
| C5: same sign | yes, ratio 0.971 | LIT |
| control: every fifth sample reproduces v1's Q | C2 exact; Hd 0.008453553003792516 against …707 | value LIT; my "every digit" was too strict (the last digit is summation order) |
| trapezoid at h = dt, for reference | R_T = −0.054% (C2), −0.071% (Hd) | trapezoid's own O(h²) error is ~0.05% here |

### The clock's share, named
**The Heun time stepper removes an extra ≈ 0.105% of each loss** (swirl squared and helicity alike) on top of friction. The run's 46% helicity loss splits as ≈ 45.95% friction + ≈ 0.05% clock (0.107% of 46%).

### Rethink after C4 (the sign failed)
- My argument took two isolated linear cases:
  - **pure decay** (Heun's 1 − x + x²/2 above e⁻ˣ), which gives R > 0;
  - **pure rotation** (Heun's |1 + iy − y²/2|² = 1 + y⁴/4 > 1, which grows quadratics), also R > 0.
- Both predict under-damping. The data says over-damping, for both quadratics, by the same amount. So neither isolated case is what dominates.
- **What's left from first principles:** the second Heun stage applies friction to the *advected* state and advection to the *damped* state. The O(dt²) cross terms ⟨∇Q, F_adv'·F_visc + F_visc'·F_adv⟩ have no fixed sign in general.
- **AMBER until tested.** The decisive test is a second recording at dt/2. A clock error must shrink ×4 (O(dt²)); anything that doesn't is not the clock. That needs a new time-stepped run at M = 7: ≈ 40 steps. Priced in the recommendation.

### Binding
- Rows HL13–HL16 and links H9–H13. Chain: 16/16 rows, 13/13 links.
- One tampered digit of R_C2 breaks HL14, H12 and H13.
- Seals S112–S117.

## v3 call, 2026-12-09, written before any run: the spin-squared budget (tilting against friction)

### Prior check
`prior.py`: "enstrophy budget", "tilting budget", "Z budget" have 0 hits outside this thread.

### First principles
- Z = Σ s·η². dZ/dt = 2Σ s·η·η_t = 2Σ η·[−J(ψ,η) + J(G, G/s²)] + 2ν·Σ η·e2w/s.
- Σ η·J(ψ,η) = 0 exactly (Arakawa's Σ b·J(a,b) = 0), so **no ψ is needed**: dZ/dt = T + F, with
  - T = 2Σ η·J(G, G/s²) (tilting: swirl converted into spin);
  - F = 2ν·Σ η·e2w/s (friction).
- **The prior record contradicts the brief's guess.** casimir v0 measured the tilting part of Z's rate on ring_wide's swirling ring (the same K = 3 swirling-ball family) at **−613**: tilting *removed* Z there.
  - **My call is the reverse of the brief's:** T < 0 at every snapshot, so tilting and friction both remove Z, and **Z falls throughout with no rise**.
- **The drop-T known-bad is arithmetic:** the miss equals ∫T by construction. It is reported as T's size, not as a test.
- **The checks that can fail:**
  - the closure (residual ≈ the clock's ~0.1%, as in v2);
  - quadrature: Simpson against trapezoid on 11 points (h = 0.08).

### Calls
- Z1: T < 0 at all 11 snapshots (tilting removes spin-squared).
- Z2: Z(t) is monotone decreasing over the 11 snapshots.
- Z3: the budget closes: |measured ΔZ − Simpson(T + F)| / |ΔZ| ≤ Q + 0.3% (Q = |Simpson − trapezoid|/|ΔZ|; 0.3% allows for the clock's share, which v2 measured at ~0.1%).
- Z4 (reading, no call): the shares of ∫T and ∫F in ΔZ.

### Price (launch(); snapshot 0 as the probe)
- ≈ 0.25M per snapshot (one Arakawa J plus e2w per cell, plus the literal) × 11 ≈ 2.75M.
- Guard ≈ 0.8M. **≈ 3.6M in total. Hard stop 4.5M.**

## v3 result, 2026-12-09

### Re-pricing, recorded as a deviation
- The probe (snapshot 0) cost **382,875 against 250,000** (1.53×), so the 1.5× rule fired.
- Re-projected, 11 snapshots ≈ 4.7M with the guard, past the 4.5M stop. Simpson over 20 steps needs an even number of intervals, so the only grids are 11 points or 5.
- **Dropped to 5 points** (0, 5, 10, 15, 20). The remaining four ran in one program: 1,437,695 (1.01× its projection).
- Cost of the deviation: the quadrature haze is back at ~1% (as in v1), so the clock's share is **not** resolved this time.

### Terms (zbud_probe.out, zbud_rest.out)

| snapshot | tilting T | friction F | Z |
|---|---|---|---|
| 0 | **−1.1e-14** (zero: the z-symmetric start silences it) | −2319.9 | 2554.5 |
| 5 | −6.41 | −1658.3 | 2166.5 |
| 10 | −48.51 | −1330.7 | 1864.9 |
| 15 | −88.73 | −1110.5 | 1607.6 |
| 20 | −110.17 | −936.4 | 1382.8 |

### Budget (zbud_combine.out)

| call | result | stamp |
|---|---|---|
| Z1: T < 0 at every snapshot | **T < 0 at every snapshot after the start**; exactly 0 at t = 0 by symmetry | LIT after t = 0; the "every snapshot" wording failed at the symmetric start |
| the brief's guess: tilting builds Z, then Z falls | tilting *removes* Z | **DEAD** (the reversal, called from casimir v0's data, holds) |
| Z2: Z monotone decreasing | yes, −45.9% | LIT |
| Z3: closes within Q + 0.3% | residual **+0.029%**, Q = 1.13% | LIT |
| Z4 (reading): shares of the loss | friction **96.7%**, tilting **3.3%** | reading |
| drop T (a size readout, not a test) | misses by 3.3% | as expected by construction |

### Reading
1. **Friction removes almost all of the spin-squared** (96.7%). Tilting removes the rest (3.3%), and it grows from zero as the ball loses its z-symmetry.
2. **Why tilting removes Z here:** T = 2Σ η·J(G, G/s²). The swirl's centrifugal push J(G, G/s²) drives spin of the *opposite* sign to the existing η where the two overlap, so tilting eats into spin-squared once the shape tilts. The sign is measured (LIT); the mechanism is AMBER.
3. **AMBER (noticed, not called):** spin-squared (−45.9%), helicity (−46.0%) and swirl-squared (−44.8%) all fall by about the same fraction over this run. One reading is a single dominant viscous timescale (the ball's thinnest feature) setting all three. That's untested. It's worth a look only if cheap.

### Binding
- Rows HL17–HL22 and links H14–H17.
- The first close **refused my own link H15** (I wrote share_T + share_F + RES = 1; RES is defined over |ΔZ| with ΔZ < 0, so the identity is share_T + share_F − RES = 1). Link fixed; nothing about the data changed. Chain: 22/22 rows, 17/17 links.
- One tampered digit of SHARE_T breaks HL18, H15 and H16.
- Seals S118–S122.

## v4 call, 2026-12-09, written before any run: one clock inside the ball? (relative helicity), then close

### Brief
The message carried only the prior-check line ("relative helicity", "Cauchy-Schwarz", "alignment of swirl": 0 hits outside this thread). I read it as approval of the recommendation that line belongs to, and proceed (CONTINUANCE).

### First principles
- Cauchy-Schwarz with weight s: (Σ s·G·η)² ≤ (Σ s·G²)(Σ s·η²). So **ρ = Hd/√(C2·Z) ∈ [−1, 1]** measures how well swirl and spin line up, cell by cell.
- If one viscous timescale drives all three quantities, ρ(t) is constant. From the bound endpoints, ρ₂₀/ρ₀ = 0.540/√(0.552 × 0.541) ≈ 0.988.

### Calls
- R1: |ρ(n)/ρ(0) − 1| ≤ 2% at all 21 moments.
- R2: ρ(t) is monotone. My guess: a slow decline, about −1.2% by the end, with no mid-run dip.
- KB: misaligned pairing ρ_kb(n) = Σ s·G(n)·η(20−n)/√(C2(n)·Z(20−n)). Its spread over n must exceed 2%, or the test can't see misalignment.
  - At n = 10 the pairing is aligned by construction (it's the same snapshot), so ρ_kb(10) = ρ(10). That's a built-in sanity check.
- Cross-check: this run's Hd(n) and C2(n) equal the earlier series output (hel_series.out) to every digit.

### Price
- One program: 21 literals (≈ 0.45M) + Z, Hd, C2 and the 21 cross sums (≈ 0.05M) ≈ 0.5M.
- Guard ≈ 0.8M. **≈ 1.3M in total. Hard stop 2.2M** (launch()).
- Then a closing block for this thread.

## v4 result, 2026-12-09

### Relative helicity ρ = Hd/√(C2·Z) over 21 moments (rho.out; one program, 903,983 steps, 1.74× its projection)
0.86674, **0.86708**, 0.86699, 0.86657, 0.86592, 0.86513, 0.86425, 0.86332, 0.86238, 0.86147, 0.86059, 0.85977, 0.85902, 0.85834, 0.85775, 0.85725, 0.85683, 0.85651, 0.85628, 0.85613, 0.85606

| call | result | stamp |
|---|---|---|
| R1: within 2% of the start at all 21 moments | largest deviation **1.23%** | LIT |
| R2: monotone decline | **one rise at step 1** (+0.04%), monotone after | **DEAD** (as worded) |
| endpoint ratio from the bound endpoints | 0.98768, predicted 0.988 (link H21: v0 and v3 rows predict it to 1e-6) | LIT |
| KB: misaligned pairing spreads > 2% | **42%** | LIT, the known-bad makes noise |
| built-in check: the pairing at n = 10 is aligned | difference **0** exactly | LIT |
| cross-check with v0's series | Hd at moments 0 and 20, every digit | LIT |

### Reading
1. **Swirl and spin stay ~86% aligned throughout** (Cauchy-Schwarz ratio 0.867 → 0.856), so helicity, swirl-squared and spin-squared fade almost together. That is the "~45% each" coincidence explained: their *ratio* barely moves.
2. **The one rise is at the first step.** The ball's sharp initial edge is smoothed by friction there, and alignment briefly *improves*. My R2 ("monotone, no dip") missed it. The decline after that flattens toward ~0.856, consistent with the ball settling into a fixed decaying shape (AMBER: that shape isn't computed).

## Closing (2026-12-09): the helicity thread

| part | finding | rows |
|---|---|---|
| v0 | the grid keeps helicity Hd = Σ s·G·η **exactly** (4e-17); J++ breaks it (5e-3). The real ball loses **46%** at ν = 0.01, tracking swirl-squared, not circulation | HL1–HL6 |
| v1 | all of it is friction (residual < 0.07%); helicity's two friction routes are **identically equal** (E² is self-adjoint under weight 1/s) | HL7–HL12 |
| v2 | the clock's share: **−0.104% / −0.107%** of the loss (the grid over-damps; my sign call was DEAD) | HL13–HL16 |
| v3 | spin-squared: friction **96.7%**, tilting **3.3%**, tilting only removes (my casimir-informed reversal LIT) | HL17–HL22 |
| v4 | swirl and spin stay **86% aligned**; that is why all three fade ~45% together | HL23–HL27 |

- **Open (AMBER):**
  - the clock's over-damping mechanism (decisive test ~88M, declined);
  - the late flattening of ρ (a decaying eigen-shape, not computed).
- **Standing practice:** the grid's exact quadratics are energy, Σ s·G² and Hd; the friction operator is self-adjoint under weight 1/s; budgets report physics, quadrature and residual columns.

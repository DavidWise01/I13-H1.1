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

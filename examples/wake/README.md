# wake: where does the tail's spin come from? (lone tape, no solve)

## v0 call (2026-12-08)
**Brief:**
- Per snapshot of the lone tape: circulation behind and ahead of the centroid (cut row split by fraction), total circulation, and the rate the share behind grows.
- Calls:
  - fractional wake share rises with no sawtooth (largest step jump < 3× the median);
  - it tracks −γ (correlation > 0.9);
  - total circulation falls by the same 0.4% as the impulse, so the tail is spin moved backwards, not new spin.
- Known-bad: the old whole-row split, recomputed in the same pass, sawtooths again (largest jump ≥ 3× the median).

**Flag 1: the third call contradicts our own record.**
- The circulation thread measured this ball (lone, M = 7) losing **15.7% of its circulation over these 20 steps** (circulation v1, solver budget).
- 99.5% of that goes out through the axis: the cells next to the axis cancel against their mirror image.
- Impulse weights spin by s², and the axis carries almost none of it. That's why impulse fell only 0.42% (ball_speed v5) while circulation fell 16%.
- **My call: total Γ falls 15–16.5%**, reproducing circulation v1 on the same tape. "Same as impulse" is DEAD before running.
- The tail can't be judged "moved, not new" from totals; the totals are dominated by the axis loss.

**Flag 2: the swirl can make new azimuthal spin locally.** In swirling axisymmetric flow, η has a source from the swirl, ∂z(v_θ²)/s⁴ in this solver's variables. Over the full z-period it integrates to zero, so it can't change total Γ. But it can move spin from front to back, i.e. create a tail with no net new spin. Total Γ can't separate "moved by flow" from "made by swirl and cancelled elsewhere". This run measures only the split; the source term is flagged for a later issue.

**Flag 3: negative η.** v0/v1 counted only positive η (w = s²·max(η, 0)). If the swirl source makes negative spin anywhere, a positive-only count hides it. This run reports Γ (signed), Γ₊ (positive part) and Γ₋ separately.

**Fractional split:** row j spans z_j ± H/2. Its share behind the centroid z_c is f = clamp((z_c − (z_j − H/2))/H, 0, 1). Then Γ_behind = H²Σ s·η·f.

**Calls:**

| # | call |
|---|---|
| W0 (mine) | step 0: fractional share = **0.5 exactly** (built symmetric, centroid on a row; \|share − 0.5\| < 10⁻⁹). The whole-row split read 0.415 there |
| W1 (brief) | fractional share: largest step jump < 3× the median step (no sawtooth) |
| W2 (brief) | correlation of the share's rise with −γ > 0.9 |
| W3 (brief) | Γ falls 0.4%: **DEAD by flag 1**. Mine: Γ falls **15–16.5%** |
| W4 (mine) | Γ₋ stays below 1% of Γ₊ at every snapshot (no meaningful negative spin) |
| KB (brief) | whole-row split: largest jump ≥ 3× the median |

**Cost:** one moment pass and one split pass per snapshot, as v1's lean run: ~75k per snapshot × 21 ≈ **1.6M**. Probe one snapshot first. Binding (upgrade) ~0.8M. **≈ 2.4M.**

## v0 interim (2026-12-08), written after the main run and before the radial check
`wake_run.i13`, 2,023,412 steps (probe 97,159).

| # | call | result | stamp |
|---|---|---|---|
| W0 | step-0 fractional share = 0.5 exactly | 0.5 (dev 0) | **LIT** |
| W1 | no sawtooth: max jump < 3× median | 2.0× | **LIT** |
| KB | whole-row split sawtooths: max ≥ 3× median | 5.5× | **LIT** |
| W2 | the share's rise tracks −γ, corr > 0.9 | corr **−0.994**: the share **falls**, 0.500 → 0.474 | **DEAD** (strong link, opposite sign) |
| W3 (brief) | Γ falls 0.4% | −15.78% | **DEAD** |
| W3 (mine) | Γ falls 15–16.5% | −15.78% (circulation v1: 15.7%) | **LIT** |
| W4 | Γ₋ < 1% of Γ₊ | 0.74% at step 20 | **LIT** |

**Rethink (W2 DEAD).**
- The skew is of w = s²·η, which weights outer radii. The circulation share weights s·η, which gives the near-axis spin relatively more say.
- Outer spin trailing (the s² tail) while circulation shifts forward means the fore-aft imbalance **changes sign with radius**.
- One mechanism fits the record: the axis loss (16%, circulation thread) takes spin from the cells next to the axis. If it takes more from the back than from the front, the inner spin's balance moves forward.

**Radial check, called before running (snapshots 0, 10, 20 only).** Fractional fore-aft shares of circulation in two bands, inner s ≤ 0.25 (cells 1–2) and outer s ≥ 0.375 (cells 3–7):
- **X1:** step 0: both bands 0.5 exactly.
- **X2:** step 20: inner share < 0.5 (front-heavy) and outer share > 0.5 (tail-heavy); the sign flips with radius.
- **X3 (KB):** the s²-weighted share over all radii at step 20 is > 0.5, consistent with γ < 0. If it isn't, the skew and the share disagree about the same weight, and one of the meters is wrong.
- **Cost:** 3 snapshots × ~95k ≈ **0.3M**.

## v0 result (2026-12-08)
`radial.i13`: 248,398 steps. Total for the issue: 2.37M (priced 1.9M + 0.3M).

| quantity | step 0 | step 10 | step 20 |
|---|---|---|---|
| inner band (s ≤ 0.25) share behind the centroid | 0.500 | 0.477 | **0.448** |
| outer band (s ≥ 0.375) share | 0.500 | 0.494 | **0.493** |
| all radii, circulation (s) weight | 0.500 | 0.487 | 0.474 |
| all radii, s² weight (the skew's own weight) | | | 0.485 |

| # | call | result | stamp |
|---|---|---|---|
| X1 | both bands 0.5 at step 0 | 0.5, 0.5 | **LIT** |
| X2 | inner < 0.5, outer > 0.5 (sign flips with radius) | 0.448, 0.493: both below | **DEAD** |
| X3 | s²-weighted share > 0.5, as γ < 0 | 0.485 | **DEAD** |

**Rethink: my reading was wrong, not the meters.**
- A tail behind pulls the **mean** backwards. For a negatively skewed distribution the median sits ahead of the mean, so **less than half the mass lies behind the mean**.
- A share split at the centroid falls below 0.5 *because* there is a tail. The brief's W2 (the share should rise with the tail) and my X2/X3 rested on the same error: treating "share behind the centroid" as "amount in the tail".
- Read correctly, everything agrees:
  - the s²-share (0.485) and γ (−0.162) describe one distribution;
  - the circulation share falls smoothly with a −0.994 correlation to −γ, the expected sign;
  - every band is lopsided the same way.
- **The tail is strongest near the axis:** the inner band reaches 0.448, the outer only 0.493. That is where the circulation thread found the axis loss (99.5% of the 16% loss).

**Answer to the brief, as far as this data goes:**
1. The tail is real, smooth and the same sign at every radius. It is strongest in the cells next to the axis.
2. The total circulation falls 15.78%, almost all through the axis (circulation v1). The ball's spin doesn't move backwards intact; it is being *removed* at the axis while it reshapes. Whether the axis removes more from the front or the back is not measured here (AMBER).
3. **"Where does the tail's spin come from?" stays open.** Candidates:
   - (a) the flow carrying spin backwards relative to the centroid;
   - (b) the swirl source moving spin from front to back (flag 2);
   - (c) uneven axis loss shifting the centroid forward.
   Totals can't separate them. A flux budget per region can.

**New rule (for the rulebook):** a share split at the centroid measures mean-vs-median offset, not tail size. Split at a fixed point that moves with the ball (the median, or the initial-shape centre advected at the measured speed) to measure the tail itself.

## v1 call (2026-12-09): a region budget for the tail
**Brief:** split at the median plane z_m of w into front (> 0.3 ahead), core (±0.3) and tail (> 0.3 behind), cut rows by fraction. Per region, circulation and axis drain; carried = change − drain. Calls: the tail grows steadily; the axis drain is larger under the back half of the core; carried core → tail ≥ half the tail's growth. Known-bad: 5% of the core's circulation moved by hand to the tail at step 10 shows as a 5% ± 0.5% jump.

**Flag 1: a ±0.3 core cuts the ball itself.** The ball's radius is a = 0.6, so the brief's "tail" (> 0.3 behind) contains the back third of the ball. That region holds a large circulation at step 0, before any wake exists. **Main regions use ±a: core within 0.6 of z_m, tail more than 0.6 behind, front more than 0.6 ahead.** The staircase ball ends 0.5625 from its centre, so the tail starts at exactly 0. The brief's ±0.3 split is also reported.

**Flag 2: "carried = change − drain" lumps two real terms in with advection.** The solver's η equation is η_t = −(1/s)J(ψ, η) + (1/s)J(G, G/s²) + ν(1/s²)E²(s²η). For Γ = Σsη the per-cell rates are:
- advection −J(ψ, η): ψ isn't on the tape, so this is the residual;
- **swirl source J(G, G/s²):** zero summed over the domain, not over a region, and computable from the tape's G;
- **viscous νE²(s²η)/s:** its domain sum is the axis + wall drain (circulation v0), but over a region it also includes viscous exchange across the region's borders.

So per region: **carried by the flow = ΔΓ − dt·(viscous + swirl)**, trapezoid in time. The axis drain is reported on its own: −2ν/H·Σ f·η(first cell).

**Flag 3: a moving region needs a fixed control volume per interval.** For each interval n → n+1, regions are fixed at snapshot n's z_m: Γ, viscous and swirl are all summed over the same region at both ends. The relabelling as z_m moves on is reported separately as the **border shift**. Without it, "carried" would mix flow with the region's own motion.

**Known-good (closure):** advection conserves Γ over the whole domain (Arakawa form), so the carried terms of the three regions must sum to ≈ 0. Call: within 2% of the total |ΔΓ| over the run. Circulation v0 closed the whole-domain budget to 0.35%.

**Known-bad (brief, made concrete):** a copy of the tape from step 10 onward with Γ moved by scaling η. Rows well inside the core (centre within 0.15 of z_m at step 10) lose 5% of the core's Γ; rows well inside the tail (0.75–1.2 behind) gain exactly that. Tendencies are kept from the original, so the carried term into the tail must jump by the planted amount on interval 9 → 10 only (±10% of it), and nowhere else.

**Calls:**

| # | call |
|---|---|
| T1 | tail Γ (> 0.6 behind) = 0 at step 0 and grows every interval |
| T2 (brief) | axis drain under the core's back half (z_m − 0.6 … z_m) > front half (z_m … z_m + 0.6) at every snapshot after step 2 |
| T3 (brief) | carried core → tail ≥ half the tail's growth over the run. Mine: yes; and the **swirl source into the tail < 20%** of its growth |
| T4 | closure: Σ over regions of carried, over the run, < 2% of Σ\|ΔΓ\| |
| KB | planted jump on 9 → 10 within 10% of the planted amount; other intervals unchanged to 10⁻⁹ |

**Cost:** per snapshot one pass for the median and one per-cell pass for the viscous and swirl rates (the solver's Arakawa Jacobian: the costly unit, probe it), then region sums. Planted copy: region sums only. Probe first; estimate **~2.2–3M**. Upgrade: BOUND.md split by thread (no guard run needed until the next binding).

## v1 result (2026-12-09)
**Runs:**

| run | VM steps |
|---|---|
| probes | 452,398 + profile 103k / 209k / 454k |
| `budget_run.i13` | **7,461,054** |
| **total** | **~8.7M** (priced 3.4M) |

**Pricing miss, the worst in this run of issues:** I probed the rate pass (viscous + swirl) and never probed the circulation-only pass, which ran 21 times against two region sets. Rulebook v0+45: price every per-snapshot pass.

**Built-in checks at step 0 (all hold):**
- median at z = 1 exactly; tail Γ = 0 exactly;
- domain viscous total = axis drain to 10⁻¹⁴;
- swirl source over the domain = 9 × 10⁻¹⁶ (the Arakawa property).

**Budget over the run, regions ±a about the median, Γ = Σsη units (Γ₀ = 142.47):**

| region | Δ inside fixed volumes | viscous | swirl | **carried by the flow** | border shift |
|---|---|---|---|---|---|
| front | +5.227 | +1.109 | −0.130 | +4.248 | −4.351 |
| core | −24.337 | −24.743 | −0.179 | +0.584 | −1.109 |
| tail | −3.373 | +1.228 | +0.308 | **−4.909** | **+5.460** |

- Tail growth 2.087 = fixed-volume change (−3.373) + border shift (+5.460), to 10⁻¹⁵.
- Whole domain: ΔΓ = −22.484 against the Simpson axis + wall drain −22.407 (0.34%).

| # | call | result | stamp |
|---|---|---|---|
| T1 | tail = 0 at step 0, grows every interval | 0 exactly; 6 of 20 intervals don't rise (dips to −0.205 by step 2; bursts every ~7 steps) | **DEAD** |
| T2 (brief) | axis drain larger under the core's back half after step 2 | front drains more on 11 of 18 snapshots (step 20: back −10.85, front −12.66) | **DEAD** |
| T3 (brief) | carried core → tail ≥ half the tail's growth | the flow carries spin **out of** the tail: −4.909 = −235% | **DEAD** |
| T3 (mine) | swirl into the tail < 20% of its growth | 14.8% | **LIT** |
| T4 | closure: Σ carried < 2% of Σ\|Δ\| | −0.23% | **LIT** |
| KB | planted jump on 9 → 10 = planted amount ± 10% | **1.0000** | **LIT** |
| KB | other intervals unchanged to 10⁻⁹ | 8 → 9: 0; 10 → 11: −0.030 | **DEAD (by design)**: the plant scales η, so the amount moved differs at snapshot 11 (the field has moved). An additive plant would be exact |
| brief's ±0.3 split | tail at step 0 | 17.99 (12.6% of Γ): the ball's own back third | flag 1 **confirmed** |

**Reading:**
1. **The tail isn't spin carried backwards; it's spin the ball leaves behind.** Inside fixed volumes the flow carries spin *out* of the tail region (−4.91). The tail grows only because the region itself moves on with the median (+5.46): the ball outruns part of its own spin.
2. **In the ball's own frame** (border shift plus flow, +0.55), the tail's growth splits into: **viscosity 59%, flow relative to the ball 26%, swirl 15%.** Mostly diffusion: spin spreading out of the moving core and being left in its wake. LIT as arithmetic on the bound terms; the "ball frame" reading is AMBER.
3. **The axis drains the front more than the back**, against the brief. Removing more near-axis spin at the front also shifts the inner centroid back, which is one more way the inner band (0.448) leans. AMBER, not tested separately.
4. **T1's dips and bursts:** the tail starts slightly negative (opposite-sign spin behind the ball at steps 1–2, Γ₋ was 0.74% of Γ₊ in v0). The bursts come every ~6.9 steps, the time the median takes to advance one row (0.018 per step), as the tail's border sweeps the ball's sharp-edged rows. That's the field's row structure, not a cutting artefact. **AMBER.**

**Upgrade done: per-thread bound pages.** The guard's cost came from re-hashing BOUND.md in the meta-seal, not from forgeries. Guard v3 binds per thread and refuses duplicate ids. This issue's rows sit on `BOUND_t_wake.md` (WB1–WB6) and the guard cost 357k against ~1.1M before.

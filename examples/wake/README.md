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

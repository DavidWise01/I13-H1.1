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

# sawtooth: is the old sawtooth the ruler or the ball's core breathing? (saved tapes only, no solve)

## v0 call (2026-12-08)
**Brief:** on the saved runs, measure the ball centre with weight powers p = 2, 4, 8 and the core radius per snapshot. If the sawtooth's amplitude changes by more than 2× across p, it's the ruler; if the core radius oscillates with the sawtooth's period, it's breathing. Known-bad: a tape with planted breathing (±3%, period 5 snapshots) must be detected.

**Flag 1, my own error, corrected first: the sawtooth was not unexplained.** keep_spinning v0+28 traced it: the **peak tape** (a sub-cell parabola through the brightest cell and its two z-neighbours) has a position bias that resets each time the peak changes cell. Its gap rises smoothly, then drops at cell crossings (steps 10→11 and 18→19 in the pair). That was shown in a Python cross-check (`gapseries.py`). The **centroid tape** was 10× smoother, and the v0+27 gap growth was retracted. Last issue's "unexplained again" was my misremembering. **What is still open:**
- (a) the mechanism was never shown in the house language;
- (b) the p-weighted centroid rulers were never checked for a leftover sawtooth;
- (c) breathing was never tested.

This issue does those three.

**Flag 2: the brief's ruler test compares rulers that all lack the mechanism.** Every p-centroid sums over the whole core, so none of them is cell-locked. If the sawtooth is the peak ruler's, it'll be similar (and small) for p = 2, 4, 8, and "amplitude changes 2× across p" won't fire. The decisive comparison is **peak ruler vs centroid rulers**. I keep the brief's test as a line and add that one.

**Flag 3: the sawtooth has no fixed period in time.** It's locked to cell crossings: the lone ball moves 2.83 rows in 20 steps (ball_speed v5), so one crossing every ~7 snapshots. "Breathing with the sawtooth's period" is tested as: does the core radius jump at the same steps where the peak changes cell? The planted period-5 breathing tests the meter separately; it doesn't share that period, which keeps the two apart.

**Tape:** the lone swirling ball, `keep_spinning/q_pair_L.json`, 21 snapshots (steps 0..20, dt = 0.04), M = 7, η half. The pair tape is left out unless the probe prices both under 2M: the lone tape already carried the sawtooth (peak speed −45% vs centroid −19%, v0+28).

**Meters (all in I-13, per snapshot):**
- **peak ruler:** v0+25's sub-cell parabola on ω = sη, tracked from the previous centre;
- **centroid rulers p = 2, 4, 8:** weight s²·max(ω, 0)^p over rows within ±8 of the previous centre;
- **core radius R:** R² = Σw[(z − z_w)² + s²]/Σw, w = s²·max(η, 0), about its own centroid z_w;
- per series: remove a quadratic trend in time; report max |residual|; the period-5 amplitude A5 = (2/N)|Σ res·e^{2πin/5}|; and the **crossing ratio**: mean |Δres| on steps where the peak changes cell ÷ mean |Δres| on other steps.

**Calls:**

| # | call |
|---|---|
| S1 (mine) | peak-ruler residual ≥ **5×** every centroid ruler's (reproduces v0+28 in I-13) |
| S2 | peak-ruler crossing ratio ≥ **3** (its jumps sit on cell crossings) |
| S3 (brief) | centroid amplitude changes > 2× across p ⇒ ruler. Mine: it **won't** fire (within 2×) |
| S4 (mine) | no breathing: core-radius residual < **0.3%** of R, A5 < 0.1%, crossing ratio < 2 |
| KB | planted breathing R → R·(1 + 0.03 sin(2πn/5)), built in I-13 by stretching each snapshot's η about its centroid (bilinear): A5 in **2–4%** and ≥ 10× the real tape's |

**Cost:** probe one snapshot first; estimate ~30k per snapshot per pass, 2 passes × 21 ≈ **1.3M**.

## v0 interim (2026-12-08), written after the main run and before the rethink run
**Main run:** `breathe_run.i13` → `breathe_run.out`, 2,512,011 steps (probe priced 2.35M; brief 1.3M).

| quantity | value |
|---|---|
| residual amplitude after quadratic trend: peak / p = 2 / p = 4 / p = 8 | **0.149 H** / 0.024 H / 0.019 H / 0.029 H |
| peak ÷ centroid ruler | 6.1×, 8.0×, 5.2× |
| spread across p (p8 ÷ p2) | 1.18× |
| core radius R | 0.4544 → 0.5193 (+14%, smooth) |
| R residual / A5 / crossing ratio | **0.16%** / **0.016%** / 0.84 |
| planted breathing: R residual / A5 | 4.0% / **3.13%** (195× the real A5) |
| crossing ratio, peak ruler | **0.73** (4 crossings) |

| # | call | result | stamp |
|---|---|---|---|
| S1 | peak residual ≥ 5× every centroid ruler's | 5.2–8.0× | **LIT** |
| S2 | peak crossing ratio ≥ 3 | 0.73 | **DEAD** |
| S3 (brief) | > 2× across p ⇒ ruler | 1.18×: doesn't fire | brief's detector **DEAD** as a detector; mine (won't fire) **LIT** |
| S4 | no breathing: R residual < 0.3%, A5 < 0.1%, crossing ratio < 2 | 0.16%, 0.016%, 0.84 | **LIT** |
| KB | planted A5 in 2–4% and ≥ 10× real | 3.13%, 195× | **LIT** |

**Rethink (S2 DEAD).** v0+28 said the peak ruler "rises smoothly, then drops at grid-cell crossings". On this lone tape the peak ruler has **no drops**. Its per-step motion swings slowly between 0.08 H and 0.30 H, with kinks near crossings. Its offset from the p = 2 centroid, d = z_peak − z_p2, rises to +0.86 H, falls to +0.64 H, then rises again.
- **New reading:** d = (a slow physical lead, the ω peak sitting ahead of the core's centroid as the ball goes fore-aft asymmetric) + (a ruler bias b(φ) set by the sub-cell phase φ = z/H, periodic once per cell). A parabola through three cells of a non-parabolic peak is biased by an amount that depends on where the true peak sits in its cell. That's smooth in φ, not a reset.
- The crossing-ratio meter was built for jumps, so it couldn't see a smooth phase-locked bias.

**Rethink call (written before running):**
- **R1:** after removing a quadratic trend from d, its projection onto cos 2πφ and sin 2πφ (φ = z_p2/H, 2.96 cycles over the tape) explains **≥ 60%** of the residual variance. That means the peak ruler's wobble is phase-locked to the grid.
- **R2 (known-bad, must make noise):** the same projection onto a period-5-*snapshot* sinusoid (not tied to the grid) explains **< 30%**. If it explains as much as the grid phase, the projection meter can't tell grid-locked from any wiggle.
- **R3:** the same phase projection applied to the p = 2 ruler's own residual explains much less of a much smaller residual: amplitude < 0.03 H.

**Cost:** the series are already in `breathe_run.out`; the rethink runs on them alone, about 0.05M.

### Rethink result, and one more meter (written before running it)
`phase.i13` (103,599 steps): grid phase explains **16.5%** of d's residual variance (amplitude 0.050 H, d rms 0.088 H). **R1 DEAD.** KB R2: period-5 explains 6.8% (< 30%, **LIT**: quiet). R3: the p = 2 ruler's phase-locked amplitude is 0.0037 H (< 0.03 H, **LIT**). The slow lead of the peak over the centroid is +0.63 H by step 20 (trend).

**Third meter, flagged as a forking path:** two mechanism meters have now died on the same 21 points, so any third one is chosen after seeing the data. **It's stamped AMBER whatever it shows.**
- **Meter:** the kink ratio. Mean |Δ²z_peak| on steps where the peak's row changes, over the mean on the other steps.
- **Call:** ≥ 3.
- **Known-bad:** the same ratio for the p = 2 ruler must be < 1.5.

## v0 result (2026-12-08)
**Runs:**

| run | VM steps |
|---|---|
| probes | 367,451 + 4 profiling runs 359,515 + single-pass probe 99,527 |
| `breathe_run.i13` | 2,512,011 |
| `phase.i13` (with kink meter) | 107,271 (first pass 103,599) |
| **total** | **3.55M** (brief 1.6M; my re-price after probing 2.35M + rethinks) |

| meter | result | stamp |
|---|---|---|
| kink ratio, peak ruler | **2.81** (call ≥ 3) | **AMBER** (forking path, and short of the call) |
| kink ratio, p = 2 ruler (KB) | 0.74 (< 1.5) | **LIT** (quiet) |

**Answer to the brief's question: the ruler, not breathing.**
1. **No breathing.** The core radius grows smoothly, 0.454 → 0.519 (+14%, viscous spreading). After a quadratic trend its residual is 0.16% and its period-5 amplitude 0.016%. The same meter finds planted ±3% breathing at 3.13% (195×). **LIT.**
2. **The wobble lives in the peak ruler.** Its residual is 5–8× every centroid ruler's (0.149 H vs 0.019–0.029 H). The p-weighted centroids agree with each other within 1.18×, so **the brief's across-p test can't see the ruler effect** (DEAD as a detector, as flagged). The centroid rulers are clean: their grid-locked part is 0.004 H. **LIT.**
3. **The peak ruler's mechanism is only partly pinned down:**
   - not drops at crossings (S2 DEAD);
   - not a clean once-per-cell sinusoid (R1 DEAD, 16%);
   - kinks in its speed sit at crossings 2.8× more than elsewhere (AMBER).
   - Best reading: each time the brightest cell changes, the three-point parabola's stencil jumps, so the ruler's *speed* jumps. Its position doesn't.
4. **A physical finding underneath (AMBER):** the ω peak runs ahead of the core's centroid by a trend reaching +0.63 H at step 20. The ball grows fore-aft asymmetric as it travels. That's consistent with the wake reading of keep_spinning v0+28 (AMBER there too). Not ruler error: it is smooth and survives detrending only as the trend.
5. **Not retracted:** v0+28's "drops at cell crossings" was seen in the **pair** tape's *gap*. This issue measured the **lone** tape's position. The two needn't share a shape; the pair tape is untested here.

**What it can't see:**
- one tape, 21 snapshots, 3 cell crossings;
- the pair tape not measured;
- the kink meter was a third pick on the same data.

## v1 call (2026-12-08): why does the ball lean forward? Plus the kink meter out of sample
**Brief:** per snapshot of the lone tape, the core's axial skewness (third moment of w = s²·max(η, 0) about its centroid, ÷ R³) and the wake share. Calls: skewness starts at 0 and grows positive (forward lean); the wake share grows with it; skewness × R explains ≥ half the peak lead (+0.63 H). Known-bad: front-to-back mirrored snapshots flip skewness exactly (6 digits). And the kink meter unchanged on the pair tape.

**Flag 1: the brief's sign is inverted.** A peak sitting *ahead* of the centroid means the bulk is forward and the long tail trails *behind*, the wake. That's **negative** skewness (tail toward −z, against the motion). So I call skewness starting at 0 and growing **negative**.

**Flag 2: skewness × R is the wrong scale.** R mixes the radial spread (s²) into the size. The axial lead of the mode over the mean is set by the axial spread σ_z. Pearson's moment relation for a mildly skewed hump gives mean − mode ≈ γσ_z/2, so the predicted lead is mode − mean ≈ −γσ_z/2. I report both forms and call on the σ_z one. Being a mode-vs-mean relation, it can only be compared with the **trend** of the lead. The peak ruler's own wobble rides on top of that trend (v0).

**Flag 3: "mirrored about the centroid" can't flip to 6 digits.** The centroid sits between rows, so mirroring about it needs interpolation, and interpolation smooths. Mirror instead about the nearest row or half-row line, z_m = round(2z_c/H)·H/2: rows map onto rows exactly, and the skewness of the mirrored field about *its own* centroid is exactly −γ. 6 digits holds.

**Flag 4: the window.** v0 summed rows within ±8 (±1.0 in z). A wake reaching further back is clipped, which under-reads |γ|. This run uses **±12 rows** (±1.5; the period is 4, so no wrap onto the front). As a cross-check it also reports γ in the ±8 window: if the two differ by more than 30%, the tail is window-limited and γ is a lower bound.

**Flag 5: "the kink meter, unchanged" on the pair needs a split.** The meter itself (mean |Δ²z| at peak-row changes over the other steps) is unchanged. The pair tape (`q_pair_P.json`, the tape where v0+28 saw drops) needs per-ring tracking:
- peak search restricted to rows within ±6 of each ring's previous peak;
- the p = 2 centroid (the known-bad) over the same ±6 rows, i.e. ±0.75. The ring gap is 1.75, so a window can't reach the other ring's core (radius ~0.6).

**Calls:**

| # | call |
|---|---|
| L1 | γ(step 0) = 0 to rounding (\|γ\| < 10⁻⁹); γ falls steadily, **negative** by step 20 (brief: positive) |
| L2 | wake share (Γ behind ÷ Γ total, split at the centroid) starts 0.5 and grows with −γ |
| L3 | trend of the peak lead at step 20 (+0.63 H) vs −γσ_z/2: the prediction is **≥ half** of it (brief's form γR reported, not called) |
| L4 | window check: \|γ(±12)\| vs \|γ(±8)\| within 30% |
| KB | mirrored snapshots (n = 5, 10, 20) about z_m: γ′ = −γ to 6 digits (`dg`) |
| P1 | pair tape, each ring: kink ratio ≥ 3 (v0's 2.81 was AMBER; out of sample this decides it) |
| P2 (KB) | pair p = 2 centroid kink ratio < 1.5 |

**Cost:** lone skewness pass ±12 rows ≈ 50k per snapshot × 21 ≈ 1.05M; mirrors ≈ 0.15M; pair tracking with windowed search ≈ 50k per snapshot ≈ 1.05M. **≈ 2.3M** (brief 1.5M). Probe one snapshot of each first.

## v1 result (2026-12-08)
**Runs:**

| run | VM steps |
|---|---|
| lean probe | 79,359 |
| `lean_run.i13` | 1,717,642 |
| pair probe | 41,211 |
| `pairkink_run.i13` | 1,026,452 |
| **total** | **2.86M** (priced 2.3M; brief 1.5M) |

**Lone tape, the lean:**

| snapshot | 0 | 5 | 10 | 15 | 20 |
|---|---|---|---|---|---|
| γ (axial skewness of w) | 0.0000 | −0.0170 | −0.0594 | −0.1096 | **−0.1619** |
| wake share (split at the centroid, whole rows) | 0.415 | 0.450 | 0.488 | 0.536 | 0.427 |

| # | call | result | stamp |
|---|---|---|---|
| L1 (mine) | γ(0) = 0, then falls steadily negative | 0 → −0.162, monotone from step 2 | **LIT** |
| L1 (brief) | grows positive | negative | **DEAD** (sign flagged before running) |
| L2 | wake share grows with −γ | sawtooth 0.41–0.57, jumping at steps 1, 7, 14 | **DEAD**: the meter is cell-locked |
| L3 (mine) | −γσ_z/2 ≥ half the lead trend (0.633 H) | 0.179 H = **28%** | **DEAD** |
| L3 (brief form, not called) | −γR | 0.673 H = 106% | **AMBER**: matches, but no derivation; could be coincidence |
| L4 | γ(±12) / γ(±8) within 30% | 1.003 | **LIT** (window not limiting) |
| KB | mirror flips γ to 6 digits | sums 1.6 × 10⁻¹⁶, 5.3 × 10⁻¹⁶, −5.3 × 10⁻¹⁶ | **LIT** |

**Pair tape (u = 0.5), the kink meter out of sample:**

| # | call | result | stamp |
|---|---|---|---|
| P1 | kink ratio ≥ 3, each ring | back **3.42**, front **2.50** (4 crossings each) | **split: AMBER stays** |
| P2 (KB) | p = 2 centroid kink ratio < 1.5 | 0.74, 0.75 | **LIT** |
| (v0 open item a) | v0+28's peak-gap drops reproduced in I-13 | drops at 10→11 (1.7533 → 1.7513) and 18→19 (1.7571 → 1.7554); end 1.7557 = v0+28 | **LIT** |

**Reading:**
1. **The ball really does lean, and backwards in skew.** Its axial skewness, measured with no peak at all, falls steadily from 0 to −0.162. The mirror known-bad shows the meter flips exactly. A negative skew is a tail trailing behind, a wake, with the bulk forward. That's the direction the peak lead implied. **LIT.**
2. **How big the lean is in position isn't settled.** The scale I derived (−γσ_z/2, Pearson's mode–mean relation) gives only 28% of the peak lead's trend. The brief's −γR gives 106%, but R includes the radial spread and has no derivation here. The peak of ω in one cell and the mode of an axial marginal are different objects, so neither relation is exact. **AMBER.**
3. **My wake-share meter reproduced the very artefact this thread is about.** Splitting at the centroid assigns whole rows to one side, so the share jumps each time the centroid crosses a row (steps 1, 7, 14: one row every ~6.7 steps at 0.15 H per step). Any cut at a point on a cell grid is cell-locked unless the cut row is split by fraction. **Rule-worthy.**
4. **v0+28's drops are now shown in the house language.** In the pair, both rings change row together, because the gap 1.75 = 14 rows exactly. Their peak-ruler biases jump at the same step, and the gap shows the difference as a drop. The lone tape's single ruler shows kinks rather than drops (v0). The two observations are the same mechanism seen through one ruler or through a difference of two.
5. **The kink ratio stays AMBER:** 3.42 and 2.50 out of sample straddle the call. The p = 2 known-bad stays quiet everywhere.

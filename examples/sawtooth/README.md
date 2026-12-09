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

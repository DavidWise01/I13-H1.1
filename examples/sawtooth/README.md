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

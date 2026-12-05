# The lock-width law — banked

Stamped sheet. LIT = verified, AMBER = constructed, DEAD = disproven.

## The law
- **System:** dφ/dt = i_dc + i_ac·sin t − sin φ − b·sin 2φ  (i_ac = 1.2 unless noted). A p/q lock is a current window where the q-fold map has a fixed point.
- **The law:** width(p/q, b) = 4b·|ĝ_q| / (dα/di_dc) · (1 + c(q)·b² + c₄·b⁴ + …)
- **The wave:** |ĝ_q| = 4·e^(−κq)·∫₀^∞ Im θ′(t₀(s))·e^(−qs) ds  →  4π·q⁻²·e^(−κq)
- **Where it comes from:** g jumps across a cut by Δg = −4πi·dθ/dt₀; two mirror singular moments, t₀ and π − t̄₀, land on each cut point; their growing parts cancel and leave 2i·Im.
- **The b² term:** c(q) = Re(R₃,q/R₁,q) + ½·Im(R₂,q/R₁,q)² + ⟨u′²⟩ − (d m₂/d i_dc)/(qα′) + shift + curvature, all as Fourier sums from a second-order normal form.

## Derived constants

| Quantity | Value | Stamp |
|---|---|---|
| κ = |Im θ_c| | 0.24746 (i_ac 1.2), 0.28102 (i_ac 1.0) | LIT |
| θ_c | −0.18467 + 0.24746i (escape of the singular moment to −i∞) | LIT |
| Escape rate and coefficient | 1, and (i_ac/2)·sin x₀: 0.58514 predicted vs 0.58508 fitted | LIT |
| Jump of the push | Δg = −4πi·dθ/dt₀, to 5e-11 | LIT |
| Waves, zero parameters | predicted/measured = 1 to 1e-8 (q 110–460) | LIT |
| Ceiling of F | h∞ = Im c − i_dc·π/2 = π (3.14159265396); F∞ = 4π; π again at i_ac 1.0 | LIT |
| Mean push ĝ₀ | 0 (1.7e-12): no first-order centre shift | LIT |
| Centre shift | −b²·m₂/(qα′), m₂ = −1489.51 at q = 144; 7e-7 against measurement | LIT |
| First-order lock wave | A₂/A₁ purely imaginary: 105.71i, 187.25i, 305.42i at q = 55, 89, 144 | LIT |
| c(q) | 148.90, 365.64, 568.06, 1137.20, 1817.12, 3288.61, 5314.53, 9118.14 (q = 55 … 1597) | LIT |
| Closed form vs lock edges | agree to 2e-7 at q = 55, 89, 144 | LIT |
| Jacobian ⟨u′²⟩ | 8.41 at every lock | LIT |
| Singular point motion | s₁ = −0.477930 − 0.776232i; s₂ = −5.92399 − 0.60447i (from the escape) | LIT |
| Higher pushes | ĝ₂/ĝ₁ ≈ 0.92q, ĝ₃/ĝ₁ ≈ 0.42q²: same singular point, one more power of q each order | LIT |
| Cassini zigzag | modes n ≡ ±q_(k−1) mod q: switched off, the zigzag is gone; flipped, it reverses | LIT |
| c₄ | ≈ 5e4 (q 55, 89), ≈ 6e5 (q 233); read off, not derived | AMBER |
| Ceiling of c/q | C∞ ≈ 6.2–6.3 ± 0.15; side-by-side extrapolation, not derived | AMBER |

## Blind and retro calls

| Lock | Law used | Predicted | Measured | Miss | Status |
|---|---|---|---|---|---|
| 34/55, b = 0.01 | first-order law | 6.14310e-12 | 6.23779e-12 | 1.5e-2 | blind (first-order era) |
| 89/144, b = 1e-3 | first-order law | 2.61982e-23 | 2.62131e-23 | 5.7e-4 | blind, committed 7717976 |
| 89/144, b = 1e-4 | first-order law | 2.619824e-24 | 2.619839e-24 | 5.7e-6 | blind, committed 7717976 |
| 89/144, both b | with c = 568.06 | 2.62131211e-23 / 2.6198388e-24 | same | 1.5e-7 / 1.3e-8 | retro |
| 55/89, b = 0.006 | with c = 365.64 | 3.27605e-16 | 3.27626e-16 | 6.5e-5 | blind, committed 9ea5b04 |
| 34/55, b = 0.01 | with c = 148.90 | 6.23457e-12 | 6.23779e-12 | 5.2e-4 | retro |
| 144/233, b = 0.002 | with c = 1137.20 | 5.64078e-33 | 5.64083e-33 | 9.4e-6 | blind, committed 20352a4 |

## Forecasts

| Forecast | Result | Outcome |
|---|---|---|
| c/q at 377 below 233's 4.88 | 4.82 | held |
| c/q at 987: ceiling model 5.451 vs growth model 5.695 (bcb0661) | 5.385 | ceiling model nearer |
| c/q at 1597 in (5.385, 5.76) (f545653) | 5.709 | held |
| Im s₂ at scale q = 1597 in (−1.46, −0.60) | −1.22 | held |
| Combination at 1597 = 6.00 ± 0.03 | 6.20 | failed |

## Retractions (DEAD)

| Claim | Why it died | Caught by | Issue |
|---|---|---|---|
| F = Y^r with r ≈ 0.75 as the law | r → 0; F climbs to 4π | derivation | 115–118 |
| One mirror root alone | misses the waves by 3.6% | control | 120 |
| Centre shift linear in b | ĝ₀ = 0; the shift is b² | derivation | 122 |
| |q-th wave| of the iterated map as the lock size | −18,000: coordinates smear it at (qb)² | sign and size | 123/124 |
| Third-order truncated map near q·b ≈ ½ | +0.48%, worse than the b² law | measurement | 126 |
| “The series sums, so the law reaches b ~ 1/q” | the summed factor is a phase | derivation | 126 |
| Singular point moves by +b·J | it moves by −b·J | escape integration | 126 → 131 |
| Split c into fold and push | pieces ~q², non-separable | closed form | 128 |
| c/q → about 5 | 5.39 at 610 and 987, still climbing | measurement | 129 |
| C∞ ≈ 9 | the fit assumed a pure 1/ln q approach | derivation | 129 → 131 |
| q = 377 row at 1024 samples | aliased modes, amplified at θ* | check | 131 |
| Combination settled at 6.00; C∞ ≈ 5.76 | read across the Cassini zigzag; 6.20 at 1597 | forecast | 131 → 134 |

## Rules learned
- Never read a limit across the Cassini zigzag: compare same-side locks only.
- Commit the forecast before the run; give it a margin.
- Lock edges are coordinate-free; wave sizes are not, past first order.
- In φ the lobes are ~4× narrower than in θ: at least 7 samples per lobe.
- Debug with the harness's own numbers (binary double, not decimal).
- Sampling points must exceed twice the highest Fourier mode used, more when evaluating at θ*.

## Open
- Derive the combination's limit, one Cassini side at a time, as a regularised sum at θ*.
- Derive c₄ (b⁴).
- q = 2584 to pin the above side (~1 hour).

---
## v0+1 — 2026-12-04 — the ceiling, derived (appended; v0 above unchanged)

| Quantity | Value | Stamp |
|---|---|---|
| Golden-limit combination K∞ = −Im v(θ*) − Re φ₁·Im u′(θ*) | 6.35640 ± 0.001 (Aitken, both Fibonacci-cutoff sides agree to 6e-5) | LIT |
| Pure phase in the limit: Im u(θ*) → Im s₁ | −0.77621 at cutoff 121393, vs −0.776232 | LIT |
| Shift term per q | 0.3643 ± 0.0002 (0.36181 … 0.36414, q = 144 … 1597) | LIT |
| **C∞ = Im s₂ + K∞ + shift/q** | **6.116 ± 0.002** | AMBER (conditional on the gap c_NF/q − Im φ₂ → 0; observed falling ~3/ln q) |
| Method | θ*-frame: aₙ = ĝₙe^(inθ*) ≈ 4i·L(n), double-precision FFT sums to n = 121393; validated against 720-bit Arb at q = 1597 to all printed digits | LIT |

Superseded: "C∞ ≈ 6.2–6.3 ± 0.15" (side-by-side extrapolation, Issue 134). The derived 6.116 lies inside that band's error.
Correction: the rational-q combination values in Issues 131–134 were sums cut off at n = q + 150. Untruncated, q = 1597 reads 6.279 (not 6.197). The conclusions there stand; the numbers carried a truncation bias.

---
## v0+2 — 2026-12-04 — the gap closed (appended; v0 and v0+1 above unchanged)

| Quantity | Value | Stamp |
|---|---|---|
| Closed-form c_NF in the θ*-frame vs 720-bit Arb at q = 1597 | 5.350245 = 5.350245; X/q 2.292188 = 2.292188 | LIT |
| c_NF untruncated | identical at cutoffs 4q, 8q, 16q; the q+150 cutoff never affected c itself, only the pointwise pieces at θ* | LIT |
| c_NF/q at q = 2584 … 46368 | 5.36992, 5.55017, 5.56612, 5.65626, 5.66548, 5.70815, 5.71272 | LIT (push at the q = 1597 current) |
| Gap to the derived limit 5.7519 | 0.0392 at q = 46368; falls like (ln q)²/q, coefficient ≈ 12 (below the golden mean) and ≈ 16 (above) | LIT |
| Free-limit fits, each side | 5.7556–5.7600, vs derived 5.7519 | LIT |
| **C∞ = 6.116** (= 5.7519 + 0.3643) | independent free-limit check 6.120–6.124 | **LIT** (lifted from AMBER) |
| "The gap falls like ~3/ln q" (v0+1) | the gap falls like (ln q)²/q; a 1/ln q fit gives limits 6.66/7.01 with residuals 3e-2/6e-2 | DEAD |
| Coefficient of (ln q)²/q from the lock wave's prefactor | measured ≈ 14–24 by fit form and side; not derived | AMBER |

---
## v0+3 — 2026-12-04 — the gap's coefficient, narrowed (appended; earlier blocks unchanged)

| Quantity | Value | Stamp |
|---|---|---|
| Free-limit fits of c_NF/q to q = 317811 | 5.7514–5.7536 vs derived 5.7519 (0.03%) | LIT |
| gap·q/(ln q)², q = 1597 … 317811 | 11.8–12.1 (below the golden mean), 15.7–16.2 (above); flat to 3% | LIT (as effective values) |
| Asymptotic coefficient of (ln q)²/q | fits with an ln q/q or 1/q term leave it at 9–15 (below), 12–17 (above): degenerate | AMBER |
| Mechanism "gap = k·(Re u′(θ*))²/q" (Re u′ grows like 2π ln q via the climb) | k drifts 38% while gap·q/(ln q)² is flat to 3% | DEAD |
| Re u′(θ*) slope in ln N tracks the climb 2n²L(n) | 4.47/4.47 (n = 10³) … 5.28/5.30 (n = 10⁶), heading for 2π | LIT |
| Side difference of the gap comes from the Cassini modes | modes off: below 12 → 17–19; above 16 → 15–16 | LIT |
| "12 below, 16 above" as constants | base piece (Cassini off) drifts down (18.7 → 17.2; 16.1 → 14.7); flatness is a cancellation of drifts | DEAD as asymptotic coefficients |
| above/below ratio of effective coefficients | 1.32–1.36 | AMBER |

---
## v0+4 — 2026-12-05 — the near-resonant modes, one at a time (appended; earlier blocks unchanged)

| Quantity | Value | Stamp |
|---|---|---|
| The d = 1 (Cassini) share of the gap coefficient lives in the first period | switching off its copies at |n| ≥ q changes it by 0.00 | LIT |
| It is four modes, n = ±q_(k−1), ±q_(k−2), and additive | single-pair contributions sum to the class total within 0.04 | LIT |
| Per-mode law: contribution ≈ c_s·q/n, s = residue of n·p mod q | c₊ ≈ −3.8 (−4.00, −3.84, −3.69, −3.55), c₋ ≈ +2.6 (+2.70, +2.61, +2.66, +2.57); same constant whichever mode carries the sign | LIT (constants measured, drifting slowly) |
| Side totals from φ and φ² | below: c₊φ² + c₋φ ≈ −5.6; above: c₋φ² + c₊φ ≈ +0.7 (measured −5.4…−6.1 and +0.6…+1.0) | LIT |
| Why the above side is "almost nothing" | it would cancel exactly if c₊/c₋ were φ; the measured ratio is ≈ 1.46 | LIT (mechanism); constants AMBER |
| Other near-resonant classes (d = 2, 3, 4–10) | switching each off shifts the coefficient by −3 … +19, with signs that alternate by side: the gap is the whole ladder, nearly cancelling | LIT |
| c₊, c₋ and the ladder's sum in closed form | not derived | AMBER |

---
## v0+5 — 2026-12-05 — one near-resonant mode, derived; c₊/c₋ followed out (appended; earlier blocks unchanged)

| Quantity | Value | Stamp |
|---|---|---|
| One near-resonant mode's share of Im u′(θ*): s·(q/n)·2n²L(n)/π (rational lock, residue s = ±1) | derived from the small denominator e^(2πis/q) − 1 ≈ 2πis/q | LIT |
| Golden version: ±2√5·n²L(n)/π per Fibonacci mode, → ±2√5 = ±4.472 | matches the golden sums to 1e-5 at every Fibonacci n from 233 to 121393 | LIT |
| This explains the q/n law and the residue-sign dependence of the per-mode contributions | — | LIT |
| |c₊/c₋| heading toward φ | 1.556 → 1.345 from q = 4181 to 317811: falling, away from 1.618 | DEAD |
| c₊, c₋ as constants | c₊ drifts 4.15 → 3.40, c₋ 2.67 → 2.53 (Issue 143 sign convention flipped here) | DEAD as constants |
| Closed form for each mode's share of c (after the cancellation between Im v and Re φ₁·Im u′) | not derived | AMBER |

---
## v0+6 — 2026-12-05 — the v-side of one mode (appended; earlier blocks unchanged)

| Quantity | Value | Stamp |
|---|---|---|
| Mode coefficient ũₙ = 2qL(n)/(πs); δu′ = in·ũₙ | exact at four modes, two locks | LIT |
| Lock-wave phase shift from the pair (n, q − n): δX = Im[i(q−n)·a_(q−n)·ũₙ/a_q] | exact (17.4146 = 17.4146, −10.7628 = −10.7628, …) | LIT |
| First guess δv(θ*) ≈ ũₙ·u′(θ*) | 0.007 vs actual 9.606i | DEAD |
| v-side identity: vₙ = −in·φ₁·ũₙ, so δv(θ*) = −φ₁·δu′ (from N₂,ₙ ≈ −in·aₙ·(s₁ − u(θ*))) | δv/δu′ vs −φ₁: miss 1.3e-3 … 7e-3 at eight modes, shrinking with n | LIT |
| The O(q/n) parts cancel in −Im v − Re φ₁·Im u′ | follows from the identity | LIT |
| Size of the cancellation in c | ½X² and Re y each move by ~25–40 per mode; the net is 0.006–0.016 (1 part in 2,500–5,400) | LIT |
| Per-mode share of the combination = −D·Re(miss), with δu′ = iD | — | LIT (bookkeeping) |
| The miss from the push's own ln n/n corrections, i(B ln n + C)/(nφ₁) | right order and real-part sign; 1.5–1.7× short (q/n = φ), 2.4–2.6× (q/n = φ²): a q/n-dependent term is missing | AMBER |

---
## v0+7 — 2026-12-05 — the miss, decomposed exactly (appended; earlier blocks unchanged)

| Quantity | Value | Stamp |
|---|---|---|
| miss = T_g₂ + T_conv + cross, computed exactly in the frame | sums to the measured miss within 1e-8 at eight modes | LIT |
| T_g₂ = s₁ − s₁,eff(n): the push's singular-point shift at scale n vs its limit | carries 65–110% of Re(miss) | LIT |
| T_conv, the (n·aₙ)′·u′ term | Re part −0.00001 … +0.0007; Taylor estimate gets its Im part low by exactly ×2.02 (modes above n count as much as below) | LIT |
| Cross term, partner included | Re part −0.0003 … +0.0006 | LIT |
| "The push's log corrections are 1.5–2.6× short" (v0+6) | an extra division by φ₁ in my formula; taken exactly, they are the dominant term | DEAD |
| A mode's change in c/q = its change in the combination −Im v − Re φ₁·Im u′ | ratio 1.6–2.7 by mode: the prefactor also moves per mode | DEAD |
| c₊, c₋ as formulas | the combination's share is derived; the prefactor's share is not | AMBER |

---
## v0+8 — 2026-12-05 — the prefactor's per-mode share (appended; earlier blocks unchanged)

| Quantity | Value | Stamp |
|---|---|---|
| One mode's change in c/q vs its change in the full pointwise Im φ₂ = Im(s₂ − v − u′φ₁) (dropped terms restored) | Im φ₂ accounts for 41–68% of each mode's share | LIT |
| Remainder (the prefactor's per-mode share) | ≈ ⅓ of the share for the larger mode (q/n = φ²), > ½ for the smaller (q/n = φ); 8 modes, 4 locks | LIT |
| Remainder ∝ the mode's phase shift δX | remainder·q/δX drifts 16 → 39 | DEAD |
| Remainder in the gap's (ln q)²/n form | R·n/(ln q)² = +1.21, −1.58, −0.93, +1.95 | DEAD |
| c₊, c₋ as formulas | the prefactor's per-mode share is not one of the known pieces | AMBER — thread parked here |

---
## v0+9 — 2026-12-05 — the other drive, i_ac = 1.0 (appended; earlier blocks unchanged)

| Quantity | i_ac = 1.2 | i_ac = 1.0 | Stamp |
|---|---|---|---|
| Golden current (rotation number 1/φ) | 0.8366259184 | 0.9195793614 | LIT |
| 987/1597 current (frame built here, 720 bits, 8192 samples, 3 tags) | 0.8366258627 | 0.9195793027 | LIT |
| κ = Im θ_c | 0.24746 | 0.28102 | LIT (v0) |
| Frame waves aₙ / 4i·L(n), n = 300 … end of data | 1 − 5e-7 | 1 − 4e-7 (to n = 1600) | LIT |
| Fast-DFT frame vs the old power-loop frame (1.2 data) | identical to 1.6e-16 | — | LIT |
| s₁ (escape, first order) | −0.477933 − 0.776254i | −0.443599 − 0.923618i | LIT |
| s₂ (escape, second order) | −5.924106 − 0.604559i | −6.158485 − 1.415546i | LIT |
| Im u(θ*) at golden cutoff 121393 → Im s₁ | −0.77621 → −0.776232 | −0.923577 → −0.923618 | LIT (frame sum meets the escape independently) |
| K∞ (Aitken, two Fibonacci sides) | 6.35640 | 8.252181 (sides agree to 5e-6) | LIT |
| lim c_NF/q = Im s₂ + K∞ | 5.7519 | 6.836635 | LIT |
| Free-limit fits of c_NF/q, q = 1597 … 121393, three forms, each side | 5.7514–5.7536 | 6.8380–6.8393 (all above, by 2–4e-4 relative) | LIT at 4e-4 |
| shift/q | 0.36414 at q = 1597 → 0.3643 | 0.334582 at q = 1597 → ≈ 0.3347 (1.2's 1597→∞ correction borrowed) | LIT at 1597; limit AMBER |
| Shift-piece code vs the banked 1.2 ctot_1597 | 581.537533241 = 581.537533241 | — | LIT |
| **C∞ = Im s₂ + K∞ + shift/q** | **6.116** | **7.171 ± 0.003** | LIT in structure; value AMBER until shift/q has a second lock |
| Gap coefficient gap·q/(ln q)², q ≥ 1597 | 11.8–12.1 below, 15.7–16.2 above | 10.7–11.7 below, 14.2–15.6 above | LIT (effective) |
| Above/below ratio of gap coefficients | 1.32–1.36 | 1.32–1.33 | LIT (observed); drive-independent ratio AMBER |
| Known-bad: 1.0 frame with 1.2's s₁, s₂ in the tails | — | c_NF/q 240 and 1220 (not 6.80, 6.82); K 10.63 | LIT (control made noise) |
| C∞ ∝ κ | — | ceiling ratio 1.173 vs κ ratio 1.136 | DEAD |
| c(q) at 1.0 against measured lock edges | — | not run | AMBER |

---
## v0+10 — 2026-12-05 — second lock at 1.0, and the first blind call off the 1.2 drive (appended; earlier blocks unchanged)

| Quantity | Value | Stamp |
|---|---|---|
| 610/987 current at i_ac = 1.0 (600 bits, 4096 samples, 3 tags) | 0.919579514829791 | LIT |
| shift/q at 1.0 | 0.3344855 (q = 987), 0.3345820 (q = 1597) | LIT |
| shift/q limit at 1.0, 1/q extrapolation from its own two locks | 0.33474 ± 0.00005 (the same method at 1.2 gives 0.36431, banked 0.3643; method error 4e-5) | LIT |
| Shift code control at 1.2, q = 987 | 359.3100555124 = banked 359.310055512 | LIT |
| **C∞ at i_ac = 1.0 = Im s₂ + K∞ + shift/q** | **−1.415546 + 8.252181 + 0.33474 = 7.1714 ± 0.0001** (derived) | **LIT** (lifted from AMBER) |
| c(55) at 1.0, closed form (c_NF 195.775, jacobian 7.787, drift −14.404, shift 19.215, curvature −0.729) | 207.6452 | LIT (same code gives banked 148.8994 at 1.2) |
| Blind 34/55 at 1.0, b = 0.005 (forecast committed e0a6c9b) | predicted 5.08951257e-13, measured 5.08956352e-13, miss 1.00e-5 | LIT |
| Blind 34/55 at 1.0, b = 0.01 | predicted 1.03367284e-12, measured 1.03383647e-12, miss 1.58e-4 | LIT |
| Misses scale as b⁴: implied c₄(55) at 1.0 | 1.60e4 (b = 0.005), 1.58e4 (b = 0.01) | LIT (read off, not derived) |
| Centre shift b²·(−m₂/(qα′)) = 0.51335·b² | residual −0.4784·b⁴ and −0.4779·b⁴ (clean b⁴) | LIT |
| Known-bad b = 0 at the centre | no lock (no extrema in window) | LIT |

---
## v0+11 — 2026-12-05 — c₄ computed, and a bent tooth in the ruler (appended; earlier blocks unchanged)

| Quantity | Value | Stamp |
|---|---|---|
| Pushes g₁…g₅ by Taylor-mode RK4 (truncated power series in b), same integrator and straightening | g₁–g₃ equal the variational-equation pushes to 1e-95 | LIT |
| Width series of the order-5 straightened map: exact edges at 14 values of b in [5e-5, 7e-4], 288 bits, polynomial QR fit degree 7–10 | c = 207.6451723 (1.0), 148.8994436 (1.2): equals the closed form to 1e-9 | LIT (control) |
| **c₄(34/55), i_ac = 1.0** | **16011.2 ± 0.3** | **LIT** |
| **c₄(34/55), i_ac = 1.2** | **7338.4 ± 0.5** | **LIT** |
| Order-by-order anatomy of c₄ (map truncated at K = 3, 4, 5) | 1.0: 385270 → 70663 → 16011; 1.2: 524282 → −191656 → 7338 (heavy cancellation; coordinate-dependent split) | LIT |
| Map orders needed | width to relative b⁴ needs the map through b⁵; truncating at b⁵ leaves odd b⁵ terms only | LIT |
| Blind forecast at 1.2 (committed 41541d9 before measuring) | W(0.005) 3.08299582680e-12 vs 3.08299580976e-12 (−5.5e-9); W(0.01) 6.23501773033e-12 vs 6.23501769284e-12 (−6.0e-9) | LIT |
| Measured implied c₄ at 1.2 (b = 0.0025, 0.005, 0.01) | 7344.8, 7341.4, 7349.6 | LIT |
| Measured implied c₄ at 1.0 (b = 0.005, 0.01) | 16021.0, 16063.0 (the drift is the b⁶ term, c₆ ≈ 4–5e5) | LIT |
| Centre's b⁴ coefficient from the map | −0.47821 (1.0), −0.35540 (1.2); measured −0.4780/−0.4779 and −0.3559/−0.3555/−0.3553 | LIT at 0.1% |
| c₄ in closed form (θ*-frame, fifth-order normal form) | not derived; the pushes g₄, g₅ it needs now exist | AMBER |
| "c₄ ≈ 5e4 at q = 55, i_ac = 1.2" (v0 sheet) | it is 7338; the old b = 0.01 width (6.23779e-12) is off by 4.5e-4 from today's 6.23501769e-12 | DEAD |
| "c₄ ≈ 6e5 at q = 233" (v0 sheet) | same read-off method, not rechecked | AMBER (suspect) |
| Edge-finder bug (meas10.py, inherited from reach/measq.py): the secant loop compared the new point with itself after the swap and stopped after one step | edges off by up to 1e-5 relative at 1.2, 1e-6 at 1.0; caught because the computed c₄ disagreed with the first 1.2 measurement | fixed; DEAD for any number measured with it |
| Corrected Issue-154 blind numbers (1.0, 34/55) | widths 5.08956327e-13 and 1.03383550e-12 (were …352e-13 and …647e-12); misses 1.001e-5 and 1.606e-4; conclusions unchanged | LIT (corrected) |

---
## v0+12 — 2026-12-05 — c₄ as a formula: the fifth-order normal form (appended; earlier blocks unchanged)

| Quantity | Value | Stamp |
|---|---|---|
| Method | Normal form T∘H = H∘N solved weight by weight on the grid (b weight 1, δ = α − β weight 2, through weight 6); pushes g₁…g₅ and their current-dependence from the Taylor-mode samples; lock exactly where R₀ + 2\|R_q\|cos(·) has a zero, so W = 4\|R_q(b, δ_c)\| / ∂_δR₀(b, δ_c) · x′(δ_c) with R₀(b, δ_c) = 0 | LIT |
| Precision device | the whole normal form run on the contour Im θ = −Y (every step is holomorphic), with inputs continued spectrally in Arb; Y = κ − 0.08 at N = 1024, κ − 0.05 at N = 2048 | LIT |
| c(55) by pieces, both drives | c_NF 195.775445 / 137.333521, shift 19.215171 / 19.304524, Jacobian + drift −6.616711 / −6.624886, curvature −0.728732 / −1.113715: every banked piece reproduced | LIT |
| **c₄(55) from the normal form** | **16011.22 (1.0), 7338.41 (1.2)**; the series method gave 16011.2 ± 0.3 and 7338.4 ± 0.5 | **LIT** |
| Odd terms | c₁ = −2.82e-8 (1.0), +2.38e-8 (1.2); c₃ ≈ 0. The same in the series fit, so c₁ is real, not noise | LIT |
| Anatomy of c₄(55) | resonant amplitude at exact resonance +722140 / +775753, centre-shift part −708352 / −769898 (98% cancellation), Jacobian/drift +48 / +51, curvature −12 / −14, cross terms of the b² pieces +2187 / +1446 | LIT |
| Centre, δ-series | δ_c = 9.648 b² − 5.472 b⁴ (1.0), 10.339 b² − 1.269 b⁴ (1.2) | LIT |
| Ladder at 1.2: c₄(q) | 7338 (55), 50378 (89), 144340 (144), 5.874e5 (233; N = 2048) | LIT for 55–144; 233 at ~1% (narrow contour window) |
| c(q) on the same ladder vs banked | 365.6440, 568.0627, 1137.2044 vs 365.64, 568.06, 1137.20 | LIT (control) |
| "c₄ ≈ 6e5 at q = 233" (v0) | 5.87e5: it was right | LIT (lifted from AMBER-suspect) |
| c₄/q⁴ has a ceiling | 8.0e-4, 8.0e-4, 3.4e-4, 2.0e-4: falling. c₄ grows like q², not q⁴ | DEAD (the scaling in the recommendation was wrong) |
| c₄/(c²/2) | 0.662, 0.754, 0.895, 0.908: c₄ is mostly the square of the b² term, i.e. the width factor exponentiates | LIT (observed); limit 1 AMBER |
| κ₄ = c₄ − c²/2 (the b⁴ term of ln W) | −3747, −16470, −17008, −59216; κ₄/q² = −1.24, −2.08, −0.82, −1.09 (zigzags by Cassini side) | LIT (values); law AMBER |

# The junction at a real temperature

Outer shell of `examples/unify`: `{{ state ; mandel / josephson \ julia }}`. The lock law's system is the overdamped
Josephson junction (RSJ) under AC drive. Here it gets thermal noise, so "kelvin" is computed rather than named:

    dphi/dt = i_dc + i_ac sin t - sin phi + xi(t),   <xi(t) xi(t')> = 2 gamma delta(t - t'),   gamma = k_B T / E_J

E_J = hbar I_c / (2e) is the Josephson energy and I_c the critical current.

## In I-13 (`noise.py`)

- **Integration:** Euler-Maruyama, 200 steps per drive period, 100 periods per run, written in I-13. Each run is five
  programs of 20 periods; the host only carries the phase and the seed between them.
- **Noise:** a Park-Miller generator (`s <- 16807 s mod (2^31 - 1)`, exact in f64; I-13's `%` is fmod) feeding a sum of
  12 uniforms minus 6 (unit variance). The table of sin t is built once per program; sin phi is a 24-term Taylor series
  after reduction to [-pi, pi].
- **Mirror:** **140 / 140 programs bit-identical** to the pure-Python mirror. 671,115,718 VM steps.
- **Operating point:** the centre of the 1/1 Shapiro step at i_ac = 1.2, b = 0. An RK4 scan (`rehearse.py`) puts the
  step at i_dc from about 0.93 to 1.67, width about 0.74; we use i_dc = 1.30.
- **Phase slips:** (phi_end - phi_end of the same seed at gamma = 0) / 2 pi, over 100 periods. Four seeds per gamma.

| gamma | 0 | 0.03 | 0.1 | 0.2 | 0.3 | 0.5 | 1.0 |
|---|---|---|---|---|---|---|---|
| mean abs slips / 100 periods | 0 | 0.02 | 0.29 | **1.54** | 3.80 | 5.47 | 13.47 |

- Below gamma = 0.1 the lock holds: the phase only jitters. Between 0.1 and 0.2 the first full slips appear (more than
  one per 100 periods). At gamma = 1 the lock is gone: 13.5 slips per 100 periods.
- Known-bad: gamma = 1 has to make noise, and it does. Control: gamma = 0 gives 0 by construction.

## Kelvin (`kelvin.py`, in I-13)

E_J / k_B = hbar I_c / (2 e k_B). I_c is a stated input.

| critical current I_c | E_J / k_B | lock melts (gamma 0.1 to 0.2) |
|---|---|---|
| 1 uA | 23.84 K | **2.4 to 4.8 K** |
| 100 uA | 2,383.7 K | 238 to 477 K |

A 1 uA junction keeps this step only around liquid-helium temperature. A 100 uA junction keeps it at room temperature.

## The Fibonacci locks (AMBER)

The lock law's p/q locks need the second harmonic b (at b = 0 the overdamped junction has no fractional steps) and are
tiny: 34/55 at b = 0.01 is about 6e-12 wide. If the melting gamma scales with lock width (an assumption, not tested
here: this step melts near gamma 0.15 at width 0.74), 34/55 at 1 uA melts near **3e-11 K**. The golden-ladder locks
would then be a zero-temperature object.

## v0+1 (2026-12-05): does the melting point scale with step width?

The estimate above assumed the melting gamma is proportional to the step width. Here it is tested directly. `noise.py`
now takes i_ac, i_dc and the gamma ladder from the environment; the I-13 program is unchanged.

**Thinner steps.** The 1/1 step narrows toward a zero near i_ac ≈ 4 (`width.py`, noiseless RK4 scan):

| i_ac | 1.2 | 1.6 | 2.0 | 2.4 | 2.8 | 3.2 | 3.6 | 3.80 | 3.92 | 4.0 | 4.4 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| width | 0.757 | 0.915 | 1.005 | 0.995 | 0.86 | 0.625 | 0.33 | 0.176 | **0.072** | none | 0.245 |

**Predictions, written before each run** (`thin_prediction.txt`). At i_ac = 3.92 (width 0.072, 10.5x thinner),
proportional scaling puts the first full slips between gamma 0.01 and 0.02. Then a third point at i_ac = 3.80
(width 0.176), predicted from the power law through the first two: gamma* ≈ 0.065.

**Runs in I-13.** Same seeds (11, 23, 37, 41) and 100 periods. **160 / 160 and 140 / 140 programs bit-identical** to the
mirror. 766,139,110 and 670,365,674 VM steps.

| gamma | 0.003 | 0.01 | 0.02 | 0.03 | 0.05 | 0.07 | 0.1 | 0.2 |
|---|---|---|---|---|---|---|---|---|
| width 0.072, slips / 100 | 0.06 | 0.12 | 0.71 | 0.80 | 1.37 | | 2.25 | 3.50 |
| width 0.176, slips / 100 | | 0.05 | | 0.71 | 0.73 | 1.38 | 2.38 | 3.55 |

**gamma\***, where the mean reaches 1 slip per 100 periods (linear interpolation, `scaling.txt`):

| width | 0.757 | 0.176 | 0.072 |
|---|---|---|---|
| gamma* | 0.157 | 0.058 | 0.037 |

- **Proportional scaling is DEAD.** It predicted 0.015 for the thin step; the measurement is 0.037. A 10.5x thinner step
  melts only 4.2x sooner.
- **Power law: gamma\* ≈ 0.18 · width^0.62.** The third point, predicted from the first two before its run (0.065),
  came in at 0.058, 10% off. That is the only out-of-sample check, with 4 seeds per point. AMBER.
- **The golden locks, re-estimated.** 34/55 at b = 0.01 (width 6.2e-12) gives gamma* ≈ 2e-8, about **5e-7 K** at 1 uA,
  not 3e-11 K. That is an extrapolation over 11 decades of width, from integer steps to a fractional lock that comes
  from a different mechanism (the b sin 2phi harmonic). AMBER, and weak. Either way it sits far below any cryostat, so
  "a zero-temperature object" survives. Only the number moved, by four decades.
- **Caveat on the criterion.** "1 slip per 100 periods" depends on the observation length: slips are a rate. A longer
  window would lower every gamma*. The exponent is the more robust quantity.

## v0+2 (2026-12-05): melting a fractional lock directly

The golden locks are fractional: they exist only because of the second harmonic, `- b sin 2phi`. So the 1/2 step was
melted on its own mechanism. `noise.py` now carries the b term (in I-13 and in the mirror). At b = 0 it reproduces the
v0 result exactly; the regression check is a b = 0 seed 11 run at gamma 0.1.

**The step.** At i_ac = 1.2 the 1/2 step has zero width at b = 0, and grows with b (`width_half.py`):
b = 0.1: 0.0223 · b = 0.2: 0.0478 · b = 0.4: 0.1020.

**Predictions and corrections were written before each run** (`half_prediction.txt`):
- A first I-13 pass started its gamma ladder too high: everything from 0.005 up was already melted. Its b = 0.1 run also
  crashed, because two parallel runs wrote the same temporary program file. The other two runs of that pass still
  matched their mirrors 160 / 160, so the collision touched only b = 0.1. That pass is superseded. The file is now
  per process.
- A numpy rehearsal (64 realisations, `rehearse_half.py`) found the fractional lock moves in **half slips**: its two
  period-2 sub-states differ by pi. Counts therefore come in steps of 0.5.

**Final runs in I-13:** gamma 0 to 0.01, **8 seeds**, 100 periods (10 programs of 10). **1,440 / 1,440 programs
bit-identical**, 5.47 billion VM steps.

| gamma | 0.0005 | 0.001 | 0.002 | 0.005 | 0.01 |
|---|---|---|---|---|---|
| b 0.1 (width 0.022) | 0.05 | 0.39 | 0.40 | 1.50 | 2.15 |
| b 0.2 (width 0.048) | 0.00 | 0.09 | 0.41 | 1.00 | 2.49 |
| b 0.4 (width 0.102) | 0.00 | 0.07 | 0.38 | 1.04 | 1.12 |

(mean |slips| per 100 periods)

**Against the integer law, at two thresholds** (`scaling_half.txt`):

| threshold | 1/2 step gamma* (b .4 / .2 / .1) | integer law at the same widths | fractional more fragile by |
|---|---|---|---|
| 1 slip / 100 periods | 0.0048 / 0.0050 / 0.0036 | 0.044 / 0.028 / 0.017 | 4.7x to 9.2x |
| 0.25 slips / 100 periods | 0.0016 / 0.0015 / 0.0008 | 0.014 / 0.007 / 0.0036 | 4.5x to 8.7x |

- **LIT:** at the same width, the fractional lock melts 5 to 9 times sooner than an integer step. The integer law does
  not carry over (DEAD for fractional locks).
- **The fractional melting point hardly depends on width.** The exponent is 0.19 at one threshold and 0.45 at the other.
  Doubling b barely moves gamma*, so something other than width sets it, most likely the barrier between the two
  half-slip sub-states.
- **The golden-lock estimate cannot be made from these data.** Extrapolated to 34/55 (width 6.2e-12), the four fits give
  3.5e-10 K, 5e-7 K, 1.1e-6 K and 1.5e-3 K at 1 uA: seven decades of disagreement, decided by which law and which
  threshold you pick. The 1.5e-3 K end is within reach of a dilution refrigerator. **"The golden locks are a
  zero-temperature object" is downgraded from AMBER to unsupported.** Both earlier numbers (3e-11 K, then 5e-7 K) are
  withdrawn.
- What would settle it: melt locks of higher order (q = 3, 5, 8, ... at fixed b) and follow gamma* up the Fibonacci
  ladder in q, not in width.

## v0+3 (2026-12-05): up the golden ladder at fixed b

i_ac = 1.2, b = 0.4, and the golden convergents 1/2, 2/3, 3/5, 5/8. Each lock was melted at its centre in I-13 with
8 seeds and 100 periods (`ladder_prediction.txt` was written first). **1,840 / 1,840 programs bit-identical**,
6.99 billion VM steps. The 1/2 rung is the v0+2 run at b = 0.4.

| rung | q | width (RK4 scan) | onset gamma* (0.25 slips / 100 periods, log-interpolated) | drop from the rung before |
|---|---|---|---|---|
| 1/2 | 2 | 0.102 | 1.5e-3 | |
| 2/3 | 3 | 0.0184 | 9.9e-5 | x15.0 |
| 3/5 | 5 | 0.0029 | 7.0e-6 | x14.3 |
| 5/8 | 8 | 5.4e-4 | (7.5e-6, invalid; see below) | |

- **LIT, three rungs:** each step up the ladder makes the lock about 5.5 to 6.3 times thinner and **about 15 times easier to
  melt**. Per unit of width that is an exponent near 1.5, steeper than proportional: up the ladder, high-order locks
  lose to noise faster than their width shrinks. AMBER as a law (two ratios).
- **DEAD, the 5/8 run.** It came out no easier to melt than 3/5, so it was checked. In the scheme I-13 actually
  integrates (Euler, 200 steps per period), the 5/8 lock is not at the RK4 position. It sits at i_dc 0.916472 and is
  **5e-6 wide, 100 times thinner than in RK4 (5.4e-4)**. The run at 0.915229 was off the lock, and 8/13 does not appear
  at all. The lower rungs survive the discretisation: 2/3 is 0.0189 wide in that scheme (RK4: 0.0184), 3/5 is 0.00305
  (RK4: 0.0029), and both runs sat inside their locks.
- **What that means:** the stochastic integrator, not the physics, is the limit on climbing further. 5/8 and above need a
  better scheme (stochastic Heun, or many more steps per period) before their melting points mean anything.
- The golden lock's temperature stays unestimated. What the ladder now gives is a rate, about 15x per rung at b = 0.4,
  measured on three rungs.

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

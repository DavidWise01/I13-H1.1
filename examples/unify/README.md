# Everything in one nest

The stated unification:

    {{ state ; mathea , geometria , : mandel / jospenson \ julia
      [[ space literally and figuratelvy ; cosmea , quanta , : kelvin / jacobi \ cassimer
        (( galactic ; universal , percpetia : einstien / hawking \ rosenburg )) ]] }}

It has three shells in the stated shape `{{ brace [[ box (( toroid )) ]] }}`. Each shell has a domain, two names and a
triad `X / Y \ Z`. Below, every thread of work on disk is placed in its shell, with one I-13 probe per shell. A
placement is AMBER (our reading). A probe result is LIT or DEAD.

Readings committed to: "per chance" as *through probability*, so temperature is the thread through all three shells
(each one has one). "cassimer" as Casimir; the lock-law bank's own Cassini identity lives in the same shell's arithmetic.
"rosenburg" as Rosen, as in the Einstein-Rosen bridge.

## {{ state ; mathea, geometria : mandel / josephson \ julia }}: the law and the drive

| piece | what's on disk | stamp |
|---|---|---|
| geometria | Sun of Anton, `sun_of_anton.i13` unchanged, judging every candidate (`examples/soa*`) | LIT (it runs) |
| josephson | The lock law's system `dphi/dt = i_dc + i_ac sin t - sin phi - b sin 2phi` (`examples/constructor/LAW.md`) **is** the overdamped Josephson junction (RSJ) under AC drive, with a second harmonic in the current-phase relation. Its p/q locks are Shapiro steps. | LIT (same equation) |
| mandel | the parameter plane (i_dc, b, i_ac), where the locks are tongues | AMBER |
| julia | the state plane (the phase phi and the theta-frame), where a lock is an attracting cycle | AMBER |
| probe | c = 0 Julia boundary in I-13: z -> z^2 from 1 stays 1 after 60 squarings; 1.001 reaches 1.29e7 in 14 | LIT |

## [[ space ; cosmea, quanta : kelvin / jacobi \ casimir ]]: the network's mode space

| piece | what's on disk | stamp |
|---|---|---|
| quanta | the discrete Fourier modes of Z_23 that the networks run on (`examples/inference`, `flag`, `soa_structure`) | LIT |
| jacobi | **Jacobi's eigenvalue method written in I-13** (`jacobi.py`), on the Gram matrix G = A A^T of the network Anton admitted (the 43) | see below |
| kelvin | the softmax temperature: p(correct) is a Boltzmann weight at T = 1 | AMBER |
| casimir | ideal-plate pressure at 1 um, in I-13: 1.3001e-3 Pa (level-0 arithmetic only; no link to the networks claimed) | LIT (arithmetic) |

**The Jacobi probe.** Prediction, written in the script before the run: G is near-circulant, so its Jacobi axes are
Fourier modes, in near-equal pairs, at the network's own frequencies.

- 15 cyclic sweeps, one I-13 program each. All 15 sweeps are bit-identical to the Python mirror. Eigenvalues match
  numpy's `eigvalsh` to 4.5e-16 (relative); V is orthogonal to 4e-15. 10,143,286 VM steps. The off-diagonal mass was
  9e-28 from sweep 10 on, so the last 5 sweeps were wasted.
- **Rank:** 10 non-zero eigenvalues. The 43 neurons span only a 10-dimensional space of residues.
- **Jacobi axes ≈ Fourier modes, partly.** Each large axis is mostly one frequency, and the frequencies are the notes:

| lambda | 16186 | 13150 | 12552 | 8842 | 7435 | 6663 | 2003 | 388 | 169 |
|---|---|---|---|---|---|---|---|---|---|
| frequency | 2 | 6 | 6 | 5 | 2 | 5 | 3 | 10 | 11 |
| purity | 0.79 | 0.94 | 0.82 | 0.86 | 0.48 | 0.60 | 0.91 | 0.76 | 0.61 |

- **The pairs are not equal** (frequency 2: 16186 vs 7435), because G is not circulant: 37% of its norm is
  off-circulant. The network is not fully translation-symmetric. Only frequency 6 comes close to a degenerate pair.
- **Frequency 4 has no Jacobi axis**, though it carries 2.2% of the table's Fourier power and is one of the six notes.
- Stamps: "Jacobi space = Fourier space for this network" is **DEAD** as an identity; "the Jacobi axes are dominated by
  the network's notes" is **LIT**.

## (( galactic ; universal, percpetia : einstein / hawking \ rosen )): no work of ours lives here yet

| piece | | stamp |
|---|---|---|
| hawking | T_H = hbar c^3 / (8 pi G M k_B) in I-13. One solar mass: 6.170074e-8 K (control; Python agrees to 1 ulp). The galactic-centre black hole at 4.3 million solar masses (stated input): **1.4349e-14 K**, about 1.9e14 times colder than the 2.7255 K microwave background, so it absorbs far more than it radiates. | LIT (arithmetic) |
| einstein / rosen | nothing computed | AMBER, label only |
| universal / percpetia | the role of the locked FINAL drawer, information leaving once and never coming back, is offered as an analogy only | AMBER, ornament |

## The thread: temperature, "per chance"

Each shell has a temperature: the junction's thermal noise (outer shell; our lock-law equation is noiseless, so it was
never computed), the softmax's T (middle), and the Hawking temperature (inner, computed). That is the honest common
factor, a Boltzmann weight in each shell. It is a reading, not a derivation: **AMBER**.

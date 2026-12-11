# axisrun · the K = 6 ring in motion, both monitors logged

## v0 · 2026-12-11 · pre-registration (append-only)

**Brief:** evolve INIT_RING(6) for a short run; at each step log the uncorrected monitor W (grid peak), the corrected monitor
Wc = max(W, AX) (AX = two-node axis estimate), and both running BKM totals.

**prior.py, count lines verbatim:**
- "running total": `PRIOR: 0 hit(s) outside any own thread`
- "K = 6": `PRIOR: 3 hit(s) outside any own thread` (two are axiswin v0+1, this thread's own t = 0 parent; one is link_audit, an unrelated K)
- "monitor gap": `PRIOR: 0 hit(s) outside any own thread`
- "INIT_RING(6)": `PRIOR: 0 hit(s) outside any own thread`

**Ambiguity flags, each with the guess I commit to:**
1. *"Short run"*: 3 Heun steps at the fine-grid DT 0.0166 (t = 0 to 0.0498): 4 monitored states. Cost decides: one fine-grid Heun step is about 16M I-13 steps (driven's ledger).
2. *Which solver*: the unforced minmod solver (driven's step without the AF forcing patch). INIT_RING is built in its own program with the central library (the g(r) name clash), as axiswin did.
3. *DT gate*: K = 6 moves faster than the ring DT 0.0166 was chosen for. The stage program computes marg (the Courant/viscous margin). If marg at t = 0 is negative, DT halves to 0.0083 and the run is 6 half-steps (same end time). Committed before seeing it.
4. *Known-bad (K = 3 totals equal at step 0)*: a running total at step 0 is the integral over zero time, so it is 0 for both monitors whatever K is. That check cannot fail. I keep it (it is in the brief) and add the meaningful version: at t = 0, K = 3 has Wc = W exactly (axiswin KW, SAME = 1), so the integrand gap is 0; reused, not recomputed. The planted noise: K = 6 at t = 0 must show a gap (axiswin: 91 per mille).
5. *Call 2 as written cannot fail*: Wc ≥ W at every state, so I_c − I_u = ∫(Wc − W)dt is non-decreasing by construction; it cannot "cancel out". The testable version: the RELATIVE gap (I_c − I_u)/I_c stays above 5% through the run. That replaces call 2.
6. *Lean brief is false as stated*: "both linear, AX's slope larger, so AX/W rises" fails in general. With AX = c' + dK and W = a + bK (both positive), the ratio rises iff d·a > b·c'. Counterexample: AX = 10 + 2K, W = 1 + K (slope 2 > 1), ratio 6 at K = 1, 14/3 at K = 2: it falls. The true lemma for our case: AX = cK through the origin (2.5K) with W = a + bK, a > 0: the ratio rises. The Lean file proves that, proves the counterexample, and the brief's general form is the known-bad.

**Level-0 derivation (before running):**
- On the axis G ≈ a(z,t) s², so ω_z(axis) = 2a. Axisymmetric vorticity on the axis obeys Dω_z/Dt = ω_z ∂u_z/∂z + ν∇²ω_z: it changes only by axial stretching and diffusion.
- Size of the change: stretching rate ~ |u|/R with |u| ~ ω·RA/2 ~ 15·0.3 ~ 4.5 over RA 0.6: rate ~ 7.5 per unit time; over t = 0.05: e^(±0.37) at most, i.e. up to ±40% if the whole axis were stretched at the peak rate. Diffusion: ν/RA² · t = 0.01/0.36 · 0.05 ~ 0.14%: negligible.
- So the call on W, AX is not "nearly constant": the stretching sign at the axis maximum decides. A ball moving along +z stretches its axis at the rear and compresses at the front; the maximum sits at the centre, where ∂u_z/∂z ≈ 0 by symmetry. Guess: AX changes by under 10% over the run, and so does W.
- The gain Wc/W − 1 at t = 0 is 9.1% (axiswin); call 1 holds if AX and W move together.

**Calls:**
| # | Call | Fails if |
|---|---|---|
| R1 | Gain (Wc − W)/Wc stays above 5% at every monitored state | any state ≤ 5% |
| R2 | Relative running gap (I_c − I_u)/I_c stays above 5% (replaces the untestable call 2) | ≤ 5% at the last state |
| R3 | The axis keeps the peak: AX > W at every monitored state | any state with AX ≤ W |
| R4 | AX changes by under 10% over the run (level-0 guess) | |AX(end)/AX(0) − 1| ≥ 0.10 |
| KB | K = 3 at t = 0: Wc = W exactly (reused); K = 6 at t = 0: gap > 0 (planted noise) | either fails |
| DTG | marg ≥ 0 at every stage at the chosen DT | any negative marg |

**Calls table (price, I-13 steps):**
| Run | Count | Each | Total |
|---|---|---|---|
| init X (central lib) + psi(X0) fwd + inv | 1 | 0.3M + 1.5M + 2.2M | 4.0M |
| stage A + psi + stage B + psi (monitor folded into stage B) | 3 | 16.6M | 49.8M |
| t = 0 monitor | 1 | 0.4M | 0.4M |
| guard | 1 | 3.2M | 3.2M |
| **total** | | | **57.4M** (about 9 times axiswin; if DTG halves DT, about double) |

Lean: `Ratio.lean` (core Lean 4, no Mathlib).

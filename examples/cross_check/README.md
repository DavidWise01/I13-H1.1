# cross_check · one fingerprint, two solvers

Opened 2026-12-11 from ns_map row C2: the owner's 2D periodic solver (`navier_stokes/`) has never been cross-checked against the swirling (axisymmetric) line. Both are built from the same parts: Arakawa's Jacobian, a conservative diffusion operator, Heun's step. This thread tests their shared fingerprint.

## v0 · 2026-12-11 · pre-registration (derivation on paper first; before any run)

**The fingerprint.** For any eigenvector of a solver's discrete diffusion operator, with eigenvalue λ, and no advection, one Heun step multiplies the mode by exactly **F = 1 + z + z²/2, z = ν·DT·λ**. That is Heun's polynomial; any other value means the step isn't Heun, or the operator isn't the one assumed.

**2D solver (ns.py, unchanged):** Taylor–Green ω = 2 sin x sin y is an eigenmode of its 5-point Laplacian with λ = −(8/h²)·sin²(h/2), h = 2π/N. Its Arakawa advection vanishes for a single mode. One Heun step at N = 8 and N = 16 (ν 0.1, DT 0.05, as in its README), the amplitude ratio A₁/A₀ = ⟨W₁,G⟩/⟨W₀,G⟩, against F, all in one I-13 program. Its README already shows 20 steps matching to 2e-16 and 1e-15, but those numbers are in no bound row. This binds one step of each.

**Swirling solver (wide.lib, unforced minmod, M 15, NZ 64, ν 0.01, DT 0.0166):** the swirl G diffuses by ν·e2 with e2 = radial tridiagonal (a_i, −(a_i+c_i), c_i; zero beyond the axis and the wall) plus the z second difference.
- The mode: G = ε·v_i·sin(2πj/NZ), with v the radial operator's **lowest eigenvector**, found in I-13 by **inverse iteration** (a Thomas solve, 80 iterations). λ = λ_s + λ_z, with λ_z = −(4/H²)·sin²(π/NZ).
- Measure: one Heun step of the solver's own `rhs` and `ax2`; the worst |G_next − F·G| over max|G|.

**Corrections and choices, made before running:**
- **ψ is held at 0 in both stages.** Swirl alone makes η only through the tilting term, which is ∝ G². With ε = 1e-8 that's η ~ 1e-16·DT, and its feedback on G ~ ε³. So holding ψ = 0 changes G by about ε² = 1e-16 relative, below the tolerance. The swirling run therefore checks the diffusion-plus-Heun fingerprint; the full step with the ψ solve is not exercised.
- **Arrays pass by value in I-13** (tested before writing: A[0] stays 1 after a function sets its copy's [0] to 9). So reusing work arrays inside one program is safe.
- My recommendation also listed an invariants call on a mixed field. That's already done for the 2D solver (its README §2: Arakawa drift 7.4e-6 vs the known-bad's 1.7e-2) and for the swirl solver (its energy identity). I drop it here to keep this test to one question.

**prior.py, count lines verbatim:**
- "eigenmode": `PRIOR: 0 hit(s) outside any own thread`
- "eigenvector": `PRIOR: 0 hit(s) outside any own thread`
- "Taylor-Green": `PRIOR: 4 hit(s) outside any own thread`. All four are inside navier_stokes/README.md itself (L14, L20, L37, L55), the material under test.

| call | test | pass if |
|---|---|---|
| Q1 | 2D, N = 8: one-step ratio vs F | \|ratio − F\| < 1e-12 |
| Q2 | 2D, N = 16: one-step ratio vs F | < 1e-12 |
| Q3 | swirl: inverse iteration converged | eigen-residual max\|A·v − λ_s·v\|/max\|v\| < 1e-10 |
| Q4 | swirl: one Heun step vs F | worst \|G_next − F·G\|/max\|G\| < 1e-12 |
| Q5 known-bad | the swirl program with ν × 1.01 in the library, F with the true ν | miss > 1e-6 |
| Q6 known-bad | the 2D program at N = 8 with ν × 1.01 | miss > 1e-6 |

Price: 2D one step ≈ 0.8M (N 8) + 3.1M (N 16) + 0.8M (known-bad); swirl ≈ 2 rhs passes + set-up ≈ 3M, plus 3M for its known-bad; total ≈ 11M. Ledger cx_ledger.json, stop 15M, guard 1M.

*Disclosed before the swirl runs were split:* the single swirl program **hit the 8M-step cap** (E0502). Two full rhs passes over both equations and 960 nodes, plus set-up, don't fit in one program. My 3M price was wrong by more than 2.5×. The ledger booked the three failed runs at 3M each as unmeasured; each really ran to the cap, and a fourth, direct diagnostic run outside the ledger did too: **about 32M steps wasted**. Repriced on the record: stage A (eigenvector, X0, R1, X1; prints X1 and R1) and stage B (rebuilds X0 deterministically, reads X1 and R1, then R2 and X_next) at about 4.5M each, for both sw and swkb. Stop raised from 15M to 36M.

### v0 results · 2026-12-11

| solver | mode | eigenvalue λ | Heun factor F | one step measured | miss |
|---|---|---|---|---|---|
| 2D, N = 8 | Taylor–Green | −1.8993 | 0.99054867888526 | 0.99054867888526 | **1.1e-16** |
| 2D, N = 16 | Taylor–Green | −1.9744 | 0.99017658134844 | 0.99017658134844 | **1.1e-15** |
| swirl, M 15 × NZ 64 | lowest radial × sin(2πz/4) | −14.6119 − 2.4654 | 0.99716917945058 | per node | **1.65e-16** of max G |

| call | measured | stamp |
|---|---|---|
| Q1 2D N 8 within 1e-12 | 1.1e-16 (CX3 ×1e18 = 111.0, CX15) | LIT |
| Q2 2D N 16 within 1e-12 | 1.1e-15 (CX6 ×1e18 = 1110.2, CX16) | LIT |
| Q3 swirl eigenvector converged, residual < 1e-10 | 6.6e-14 (CX9 ×1e18, CX17) | LIT |
| Q4 swirl one Heun step within 1e-12 | 1.65e-16 (CX12 ×1e18 = 165.4, CX18) | LIT |
| Q5 known-bad swirl, ν × 1.01 | misses by 2.8e-5 (CX13) | LIT |
| Q6 known-bad 2D, ν × 1.01 | misses by 9.4e-5 (CX7) | LIT |

**What it means:**
- **The owner's 2D solver and the swirling solver carry the same fingerprint:** each one's diffusion operator and Heun step reproduce Heun's polynomial on an eigenmode to round-off (1e-16 to 1e-15). A 1% error in ν is visible in both at 3e-5 to 9e-5, eight orders above the match.
- **A physics check for free:** the swirl operator's lowest radial eigenvalue, −14.61, sits close to the continuum's −(3.8317)² = −14.68. That's G = s·J₁(ks) with the wall at s = 1, where 3.8317 is J₁'s first zero. (A first-principles reading, not a bound row.)
- **Scope, as pre-registered:** the swirl step held ψ at 0, so it tests diffusion plus Heun, not advection or the ψ solve. The 2D step is the solver's full Heun step, with its Poisson solve and Arakawa advection, which vanishes for Taylor–Green.
- So C2 on the map moves from untouched to settled, for the shared diffusion and time-stepping core.

**Disclosed:**
- **Overrun:** the first swirl program hit the 8M cap. I'd priced it at 3M; it needed two programs of about 5.2–5.3M each. The ledger booked the three capped runs at 3M each as unmeasured; each really ran to 8M, and a fourth, direct diagnostic run outside the ledger did too. **Real spend is about 57.1M** (25,109,244 measured plus about 32M capped); **the ledger shows 34,109,244.** Repriced on the record before the split runs.
- **Four values were too small to show a forged digit** (1e-16 to 1e-13): the chain's tamper test missed one. They're rebound ×1e18 with under-threshold flags, from a 60-step program (cx_scaled.i13) that copies them by script; links Q1L, Q5L–Q7L tie them back. Same fix as slope_k's SK3.
- **Carried-over fixes, done this turn:**
  - chain_tool.py now refuses a row whose description contains `|`, naming it, instead of a KeyError. Tested by planting `|eigen|` in a copy.
  - map_check.py prints CITES (it reads 32).

Bound: CX1–CX18 (0 DEAD), links Q1L–Q7L, seals S486–S495.

## v0+1 · 2026-12-11 · close cross_check; the ledger books a cap hit at its real size; the map. Pre-registration

**Listed before any number was called:** threads closed now: close_audit, driven, faster_step, fine_run, fine_step, headroom, leak_scale, ns_close, ns_review, runner_steps, slope_k, step_edge, thin_ring, upwind_order, value_margin, wide_limiter. That's **16**. **Stamps, read from the bound page:** cross_check 18 rows, 18 LIT, 0 AMBER, 0 DEAD.

**prior.py "unmeasured", count line verbatim:** `PRIOR: 11 hit(s) outside any own thread`. Read before writing:
- **upwind_order v0+6** set the rule now in launch.py: a runtime error (E05xx) has lost its step count, so charge the projection as "unmeasured".
- **runner_steps** proposed a runner change that prints `RUN ERROR · N step(s)`. That's the owner's open pull request #67, unmerged, so the runner here doesn't print it.
- keep_spinning and ns_close use the word for other things.

**First-principles correction to my recommendation (before any change):** the cap error does carry its count. The runner says `reference VM exceeded 8000000 steps`. So the fix is narrow: in `classify`, when that line appears, charge the stated N, kind 'cap-hit', ledger green, because it's a measured cost. Other E05xx errors keep v0+2's rule. And the known-bad needs **no 8M run**: the real failed outputs are on disk (cx_sw.out, cx_swkb.out), so I test `classify` on them directly, at 0 steps. That replaces the 8M known-bad I'd priced.

| call | test | pass if |
|---|---|---|
| Y1 | closing_check on cross_check | passes |
| Y2 | closing_gate --all | 17 triggered, 17 passed |
| Y3 known-bad | cross_check's stamps line claiming 17 LIT, in a copy | fails on counts |
| Y4 | `classify` on the stored cx_sw.out | ('cap-hit', 8000000) |
| Y5 known-bad | `classify` on a stored ok run (cx_swA.out) | ('ok', 5186411), unchanged |
| Y6 known-bad | `classify` on a synthetic E05xx error without the "exceeded" line | ('unmeasured', projection), unchanged |
| Y7 | cx_ledger.json corrected by `reprice` | the three capped runs re-booked from 3M to 8M each; spent rises by 15M; the fourth capped run (outside any ledger) noted |

Price: 0 machine programs, except one seal program and the commit inspection.

### v0+1 results · 2026-12-11

| call | measured | stamp |
|---|---|---|
| Y1 closing_check on cross_check | passes (y1.out) | LIT |
| Y2 closing_gate --all | **TRIGGERED = 17, PASSED = 17, REFUSED = 0** (y2.out) | LIT |
| Y3 known-bad: stamps line claiming 17 LIT | fails, COUNTS_MATCH = 0 (y3_kb.out) | LIT |
| Y4 `classify` on the stored cap failures | ('cap-hit', 8000000) for cx_sw.out and cx_swkb.out (y456.out) | LIT |
| Y5 known-bad: an ok run | ('ok', 5186411), unchanged | LIT |
| Y6 known-bad: another runtime error | ('unmeasured', projection), unchanged | LIT |
| Y7 the ledger re-booked | +15,000,000; spent 49,109,244; ledger_guard: ESTIMATES_REAL = 0 across 42 ledgers | LIT |

## Closing table · cross_check · 2026-12-11 (thread closed)

| block | question | answer | stamps |
|---|---|---|---|
| v0 | do the owner's 2D solver and the swirling solver share the diffusion-plus-Heun fingerprint? | yes: one Heun step on a diffusion eigenmode hits Heun's factor to 1.1e-16 and 1.1e-15 (2D, N 8 and 16) and 1.65e-16 (swirl, ψ held at 0); a 1% ν error shows at 2.8e-5 to 9.4e-5. The swirl's lowest radial eigenvalue is −14.61 (continuum −14.68) | 18 LIT |
| v0+1 | close; book cap hits at their real size; the map | the ledger now charges a cap hit the count the runner states (8,000,000), tested on the real stored failures at 0 steps; cross_check's ledger re-booked to 49,109,244 | evidence files only |

**Stamps:** 18 rows, 18 LIT, 0 AMBER, 0 DEAD

**Spend:** 49,109,244 I-13 steps in cx_ledger.json (re-booked: the three capped runs at 8M each), plus one 8M capped diagnostic run outside any ledger: **57,109,244 real**. About 32M of that was lost to the cap on a mispriced single program. Commit-time inspections are in no ledger.

**What the board can't see:** the swirling step's advection and ψ solve (ψ was held at 0 here); the 2D solver's convergence against the continuum beyond its README (3.95× per halving); any nonlinear cross-check, since the two solvers share no common nonlinear flow on these grids.

Bound: CX1–CX18, links Q1L–Q7L. RULEBOOK v0+121, v0+122.

*Closing checks* (evidence files, not bound rows): y1.out (closing_check), y2.out (closing_gate --all), y3_kb.out (stamps line claiming 17 LIT), y456.out (`classify` on the stored outputs).

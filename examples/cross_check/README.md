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

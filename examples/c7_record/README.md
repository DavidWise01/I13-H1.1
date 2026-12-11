# c7_record — the ns_map item C7, re-observed: the records of an outside unforced-blowup claim

## v0 · 2026-12-11 · pre-registration (before any fetch or run; frozen, later material appended as v0+n)

**What C7 is:** two of the owner's records in `convergence/evidence/candidates/` (2026-11-20): TD-NAVIER-STOKES-REDDIT-001 and TD-MILLENNIUM-CLUSTER-001. They record an outside claim of finite-time blowup for unforced 3-D Navier–Stokes, with stamps "mathematics UNKNOWN" and "reproduction NOT_ESTABLISHED". Their stated reasons: certificate not supplied; interval-arithmetic validation not supplied; the Nov 20 Lean patch not rebuilt; Lean v4.33.1 with Mathlib pinned. Per the standing rule, the outside paper's content isn't restated here; only what the owner's records say is re-checked.

**prior.py, count lines verbatim:**
- "certificate": `PRIOR: 1 hit(s) outside any own thread` (ns_review L27, the review's line for this record);
- "Buckmaster": `PRIOR: 1 hit(s) outside any own thread` (the same line);
- "unforced": `PRIOR: 9 hit(s) outside any own thread` (cross_check, driven, ns_review: this repo's own unforced runs);
- "moment": `PRIOR: 44 hit(s) outside any own thread` (moments of distributions in other threads: same word, not this lemma).

**Ambiguity flag, best guess:** "test C7" could mean testing the claim or testing the record. Best guess: the record. The claim is 3-D and unforced; this solver is axisymmetric on a 15 × 64 grid, the same reason C13 is out of reach. What can be checked is whether the record's stated limitations still hold today. Those are a dated observation, and observations go stale.

**Calls (re-observation of the public repository the record names, through the GitHub connector):**

| call | test | pass if |
|---|---|---|
| O1 | the repository the record names still resolves | root listing returned |
| O2 (my guess) | the certificate the record says is missing is still missing | no file or directory named like a certificate at the root or in a top-level `certificate*`/`cert*` path |
| O3 | the pinned Lean version matches the record | `lean-toolchain` reads v4.33.1 |
| KB | the fetcher can report absence: a made-up path in the same repository | must return an error, not content |

**The I-13 + Lean leg: a fact this repo's own swirl work rests on.** thin_ring v0+7 and axial_flow use the impulse centroid and claim viscosity cannot move it. From first principles, the 3-D axisymmetric viscous operator on η = ω_φ/s is L = ∂ss + (3/s)∂s + ∂zz. Its adjoint, weighted by s ds dz, sends the moment weight z·sⁿ to **n(n − 2)·z·sⁿ⁻²**, since (n+1)n − 3n = n(n − 2).
- So the only z·sⁿ moments viscosity can't touch are n = 0 and **n = 2, the impulse**.

| call | test | pass if |
|---|---|---|
| M1 | I-13: the adjoint applied to z·sⁿ by central differences, at (s, z) = (0.7, 1.3), against n(n − 2)·z·sⁿ⁻², n = 0…5 | relative error under 1e-6 (zero cases under 1e-8 absolute) |
| M2 | Lean: (n+1)n − 3n = n(n − 2) over ℤ, and n(n − 2) = 0 only at n = 0 and n = 2 (natural n) | `lean` exit 0, no `sorry`, standard axioms only |
| KB-M | Lean: a file claiming the n = 3 moment is also untouched (3·(3 − 2) = 0) | must fail |

**Price:** a few connector reads; one I-13 program (about 20k steps); three Lean runs. Ledger cr_ledger.json, stop 0.2M, guard 0.05M.

**Pre-registration correction (before binding):** the row prefix I would have used, CR, is taken by the circulation thread's page, so the rows are CQ1–CQ7. The zero-valued M1 rows (n = 0 and n = 2, about 1e-10) are not bound, because the commit guard's one-digit forgery sweep can't see them. They sit in cr_moment.out under the M1 flag.

## v0 result · 2026-12-11 · the record's limitations still hold; the impulse is the one nontrivial moment viscosity can't touch

**Re-observation** (observed.txt; README read at commit ad53419d…):

| call | test | result | stamp |
|---|---|---|---|
| O1 | the repository resolves | root: `.gitignore`, `README.md`, `lean/`, `paper/` | **LIT** |
| O2 (my guess) | the certificate is still missing | README: "The certificate whose hash the paper gives is not in this repository; the paper says that it will be released." The interval-arithmetic validation is "not in this repository either". `lean/` holds `CertificateChallenge.lean` and two siblings, which are statement files by the README's account, not certificate data. | **LIT** |
| O3 | Lean pinned at v4.33.1 | `lean/lean-toolchain`: `leanprover/lean4:v4.33.1` | **LIT** |
| KB | a made-up path errors | "Failed to get file contents. … does not exist" | **LIT** |
| also | the patch | README: "The patched package was not rebuilt when this repository was assembled." Unchanged since the record. | (observed) |

These are LIT as observations of the repository today, through the connector. They say nothing about the mathematics, which stays **UNKNOWN**, as the owner's record has it.

**The moment lemma:**

| call | test | result | stamp |
|---|---|---|---|
| M1 | I-13 central differences against n(n − 2)·z·sⁿ⁻², n = 0…5, at (0.7, 1.3) | all six within tolerance; n = 0 and n = 2 come out at 1.6e-10 and 1.3e-10 (rounding) | **LIT** |
| M2 | Lean: coef n = n(n − 2); coef n = 0 ↔ n = 0 ∨ n = 2; coef 2 = 0 | exit 0; axioms propext, Quot.sound only (impulse_untouched uses none); 0 `sorry` | **LIT** |
| KB-M | Lean: "the n = 3 moment is untouched" | `decide` proved the proposition false; exit 1 | **LIT** |

**Reading:**
1. **C7 is a record, and the record is still right.** Three weeks on, the certificate, its interval validation and the patched build are all still absent, exactly as the record says. Nothing to promote, nothing to retract.
2. **This grid can't test the claim itself.** It is 3-D and unforced; the solver is axisymmetric at 15 × 64. That's the same wall as C13.
3. **The lemma closes a loose end in this repo's own work.** thin_ring and axial_flow measured speeds with the impulse centroid and said viscosity can't move it. That's now proved (the coefficient algebra in Lean) and measured (the calculus in I-13). It also shows the impulse is special: the s³ and s⁴ moments *are* moved by viscosity.
4. **The two halves are joined by reading.** Lean proves the algebra; I-13 checks that the operator produces that algebra. No machine connects them.

**Spend:** cr 6,493 steps; 4 connector reads; 3 Lean runs.

## Closing table · c7_record · 2026-12-11 (thread closed)

| block | question | answer | stamps |
|---|---|---|---|
| v0 | do the C7 record's limitations still hold, and is the impulse really viscosity-free? | yes: certificate, validation and patched build still absent, Lean pinned v4.33.1 (observed); the z·sⁿ viscous coefficient is n(n − 2), zero only at n = 0 and 2 (I-13 + Lean) | 5 LIT |

**Stamps:** 5 rows, 5 LIT, 0 AMBER, 0 DEAD

**What the board can't see:** the outside mathematics (UNKNOWN); the paper itself (not read); whether the certificate appears later; the link between the Lean algebra and the I-13 calculus (by reading).

Bound: CQ2, CQ4–CQ7, link Q1L.

**Count correction (caught by me):** "4 connector reads" above should be **5**: root, the made-up path, README.md, lean/, lean/lean-toolchain.

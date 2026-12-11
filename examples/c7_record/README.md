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

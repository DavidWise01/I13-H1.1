# slope_k: the exact positivity coefficient of the minmod update, node by node

## v0 · 2026-12-10 · pre-registration (derivation on paper first; before any run)

**Derivation.** `madv` uses the node's velocity on both faces. Take one axis with u > 0, Δ = G_i − G_{i−1}, and minmod slopes σ_i, σ_{i−1}:

- the advective term is dt·u·[(G_i + σ_i·H/2) − (G_{i−1} + σ_{i−1}·H/2)]/H = c·Δ·k, with c = |u|·dt/H;
- k = 1 + (φ − ψ)/2, where φ = σ_i·H/Δ and ψ = σ_{i−1}·H/Δ;
- minmod makes σ_i·H and σ_{i−1}·H the same sign as Δ and no larger in size, so φ, ψ ∈ [0, 1] and **k ∈ [½, 3/2]**;
- if Δ = 0, both slopes are 0 and the term vanishes (take k = 1);
- for u < 0 the mirror image: Δ = G_{i+1} − G_i, φ = σ_{i+1}·H/Δ, ψ = σ_i·H/Δ, k = 1 − (φ − ψ)/2.

So the stage update is G_new = G_i·(1 − c_s·k_s − c_z·k_z − V) + c_s·k_s·G_up,s + c_z·k_z·G_up,z + (viscous neighbour terms, ≥ 0). The **exact self-coefficient** is SC = 1 − c_s·k_s − c_z·k_z − V. The solver's margin is SC with k = 3/2 on both axes, the worst case.

**Two consequences, stated before measuring:**
1. SC ≥ margin always, with equality when both k = 3/2.
2. SC < 0 still does not force G_new < 0. G_new = G_i + Σ c·k·(G_up − G_i) + viscous terms, which is ≥ 0 whenever G_up is close to G_i. Flat swirl along the flow keeps G safe even with a negative self-coefficient.

**Calls.**
- P1 (the derivation, checked in I-13): at a stored stage (8B input), the advective update `dt·madv` equals −(c_s·k_s·Δ_s + c_z·k_z·Δ_z) with signs, recomputed from the slopes, at every active node, to within 1e-12.
- P2: at the 3B worst node, k_z = 1.5 (φ_z = 1.0, computed from the stored slope and difference). So SC there equals the full margin to rounding, about −0.0003, not +0.26.
- P3: min SC over active nodes at all 14 stages. SC ≥ margin at every stage; SC goes negative at the same stages as the margin, best guess, since the worst node has k_z = 1.5 at 3B.
- P4: at the node of min SC at 8B, the upwind difference relative to G, |Δ|/G_i, is small (< 0.05). That is the flat-upwind reason for no negatives.
- P5 (known-bad): a synthetic stencil with φ = 1, ψ = 0 gives k = 1.5 exactly; one with φ = 0, ψ = 1 gives k = 0.5 exactly.

**prior.py "slope-aware":** 1 hit, driven's own closing table. Read before writing.

**Price:**
- P1 identity at one stage: about 1.2M;
- P3/P4 at 14 stages: about 1M each, about 14M, in 4 programs;
- P5: tiny.

Ledger `sk_ledger.json`; stop 18M.

### v0 results · 2026-12-10

| stage | 2A | 2B | 3A | 3B | 4A | 4B | 5A | 5B | 6A | 6B | 7A | 7B | 8A | 8B |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| min exact self-coefficient SC (×10⁻³) | +5.47 | +2.28 | +2.48 | −0.30 | −0.08 | −2.40 | −2.16 | −4.01 | −3.76 | **−4.29** | **−4.05** | −7.71 | −7.46 | −10.63 |
| solver margin (×10⁻³) | +5.47 | +2.28 | +2.48 | −0.30 | −0.08 | −2.40 | −2.16 | −4.01 | −3.76 | −5.16 | −4.92 | −7.71 | −7.46 | −10.63 |
| active nodes with SC < 0 | 0 | 0 | 0 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |
| min node (i, j) | (0,17) | (0,17) | (0,17) | (0,17) | (0,17) | (0,17) | (0,17) | (0,17) | (0,17) | (0,18) | (0,18) | (0,18) | (0,18) | (0,18) |

| call | measured | stamp |
|---|---|---|
| P1 the derivation reproduces the solver's update | max difference **7.8e-18** over every active node at 8B (SK3) | LIT |
| P2 k_z = 1.5 at the 3B worst node, so SC there = the margin | k_z = 1.5 (SK32); SC = −0.00029958 = the margin to 1e-12 (link K1L) | LIT |
| P3 SC ≥ margin at all 14 stages, negative at the same stages | 14 of 14; equal except at 6B and 7A, where the margin's worst node (j = 17) has k < 1.5 and SC's minimum moves to j = 18 (SK4–SK17); first negative at 3B, as with the margin | LIT |
| P4 the upwind difference over G at the 8B minimum node is small | **axial** 0.0108 (SK34). **Radial** 1.0 (SK35), because the upwind side is the axis ghost value 0. The call did not name an axis | AMBER |
| P5 known-bad stencils | k = 1.5 and 0.5 exactly (SK1, SK2, link K3L) | LIT |

**What it means, and what it corrects:**
- **The solver's margin is not loose at its worst node.** The axial k there is exactly 1.5 at every stage, so the exact self-coefficient equals the margin. driven v0+3's "plain upwind, +0.26 to spare" was wrong, and a correction is appended there.
- **Only one node** in the whole active set ever has a negative self-coefficient: the axis row under the jet.
- **No negatives appear because the swirl is flat along the jet.** At that node the axial upwind difference is only 0.2–1.6% of G. So G_new = G − c_z·k_z·Δ_z − c_s·k_s·Δ_s + viscous terms differs from G by about 1% in the axial term; the radial term is small because c_s ≈ 0.004. A negative weight on G itself is harmless when the neighbour it's traded against is almost equal.
- **The tool for that is the update's actual value, not its coefficient.** A margin that bounds the coefficient cannot see flatness.

**Disclosed:**
- A third mid-line comment bug: my reprice edit appended `# repriced …` before `; src=''` on the same line, and all 7 scan programs failed in Python before launching anything (0 VM steps). I removed the comment and re-ran.
- The scan had been repriced to 28M after the identity run cost 2.06M. It used **15,639,721** in total: the scan programs did less than the identity check per stage (0.36× to 0.60×).

Bound: SK1–SK35 (1 AMBER), links K1L–K3L, seals S387–S397.

*Appended after the first binding commit was refused:* the full inspection forged one digit of SK3 (value 7.8e-18) and the chain still passed. The value is far below the check's tolerance, so the row couldn't detect tampering. SK3 is now bound in a forge-detectable form, **ID_E18 = 7.80626** (MAXDIFF × 10¹⁸), plus SK36 **ID_OK = 1** (MAXDIFF < 1e-12), both from `sk_id_scaled.i13`, whose copied literal is listed in DERIVED.md. The resubmitted commit passed: 36 rows forged, all caught.

## v0+1 · 2026-12-10 · close slope_k, and a check at the door for code swallowed by a comment. Pre-registration

**Ambiguity, with my best guess:**
- *"Code that looks swallowed".* A comment can legitimately contain a `;`, so I commit to a narrow pattern. The text after a `;` inside a `#` comment must start like a Python statement: a name or dotted name, followed by `=` (not `==`), an augmented `+=`-style operator, `.`, `(` or `[`.
- Comments are found with Python's `tokenize`, so a `#` inside a string is never read as a comment.

**First-principles correction to the recommendation (before any run):** `; <name> =` and `; <name>.` miss swallowed calls (`; print(x)`), index assignments (`; a[0] = 1`) and augmented assignments (`; n += 1`). All three are added. `==` is excluded, because prose in comments compares things with it.

**prior.py "comment"** (read before writing this): 3 hits, all inside this topic's own threads: close_audit L84, slope_k L59, wide_limiter L109. None is an earlier check for this bug.

**Not computed in I-13, on purpose:** this is a text check on source files, like closing_check.py and closing_gate.py, which are also Python. It spends no machine steps. Its evidence files are sealed through I-13 checksums (seal_batch), as all evidence is.

| call | test | pass if |
|---|---|---|
| L1 | `comment_lint.py` over every tracked `.py` under examples/ | 0 flags |
| L2 known-bad | the three real bad lines, rebuilt from the current good lines and the rulebook's descriptions (ring_wide/wide.py `s.vm=0; …`, closing_check.py `sec=…`, sk.py `src=''`), each in a scratch copy | 3 of 3 flagged, each naming its file and line |
| L3 known-bad at the door | one rebuilt bad file staged in a throwaway clone with the new hook | the commit is refused, naming the file |
| L4 | slope_k's standard closing block, checked by closing_check.py | passes: 36 rows, 35 LIT, 1 AMBER, 0 DEAD |
| L5 | closing_gate.py --all | 12 triggered, 12 passed (11 earlier threads + slope_k) |

Price: 0 machine programs for the checks; seals ≈ 1 seal_batch program; commit inspections are extra and in no ledger.

### v0+1 · L1 result, and a re-run pre-registered before it

**L1 DEAD:** 202 files, **2 flags**, where I called 0. Both are prose in whole-line comments:
- psi_mms/mms2.py:52 `# A: …; overhead_7 = A_old_7 - A_new_7`
- push_pull/orbit.py:94 `# 2. the Sun's orbit: …; dt = 0.5 Myr, …`

**Rethink.** The bug needs code *before* the `#` on the same line: an edit appends a comment to a line that already has code. A whole-line comment has nothing on its line to swallow. So the pattern was right and the scope was too wide.

**L1b (called before running):** flag only comments that follow a code token on the same line. Over the same 202 files: 0 flags. L2 and L3 are unchanged; all three real bugs were inline comments, so they must still be flagged.

### v0+1 results · 2026-12-10

| call | measured | stamp |
|---|---|---|
| L1 0 flags over every tracked `.py` | **2 flags**, both prose in whole-line comments (cl1.out) | DEAD |
| L1b 0 flags, inline comments only (called before running) | 202 files, **0 flags** (cl1b.out) | LIT |
| L2 3 of 3 rebuilt bad lines flagged | **3 of 3**, each with its file and line (cl2_kb.out; copies in kb_lint/ as `.pykb`, so the door doesn't refuse its own evidence) | LIT |
| L3 a rebuilt bad file is refused at the door | **3 of 3** refused, each naming the file; a clean commit accepted (cl3_door.out, throwaway clone) | LIT |
| L4 slope_k's closing block passes closing_check.py | passes: section found, counts match, 0 DEAD to list (c1.out); known-bad: SK35 restamped DEAD with no reason line fails and names it (c3_kb.out) | LIT |
| L5 closing_gate --all: 12 triggered, 12 passed | **11 triggered, 11 passed** (c2.out). Every closed thread passes, but my count was wrong: 10 threads were closed before slope_k, not 11 (the same count, without this block, gives 10 of 10). The "11 of 11" in last turn's recommendation was the same miscount | DEAD |

## Closing table · slope_k · 2026-12-10 (thread closed)

| block | question | answer | stamps |
|---|---|---|---|
| v0 | why does the worst-node margin go negative with no negative swirl? | the minmod update is exactly G − c·k·Δ with k = 1 ± (φ − ψ)/2 (checked to 7.8e-18); at the worst node k_z = 1.5 at every stage, so the margin is exact there; one node is ever negative, saved because the swirl is flat along the jet (axial difference 0.2–1.6% of G) | 35 LIT, 1 AMBER |
| v0+1 | can the door stop code swallowed by a mid-line comment? | yes, for inline comments: 0 flags over 202 files, 3 of 3 real bugs refused at the door; the first, wider scope flagged 2 prose lines (DEAD, not a bound row) | evidence files only |

**Stamps:** 36 rows, 35 LIT, 1 AMBER, 0 DEAD

**The AMBER row:** SK35, the radial upwind difference over G is 1.0, because the upwind side is the axis ghost value 0. My call didn't name an axis; the axial one, which carries the flow, is 0.0108.

**Spend:** 15,639,736 I-13 steps (sk_ledger.json; the stop was set at 32M, and the scan repriced on the record to 28M after the identity run cost 2.06M for one stage). v0+1 spent 0 machine steps on its checks. Commit-time inspections are in no ledger.

**What the board can't see:** a positivity bound that uses flatness (a value bound, not a coefficient bound); forcings other than ω × 0.45; grids other than 15 × 64; and, for the door check, swallowed code that doesn't start like a statement (for example `; return x` or `; if …`). Keywords are not matched.

Bound: SK1–SK36, links K1L–K3L. RULEBOOK v0+109, v0+110.

*Closing checks* (evidence files, not bound rows, so the stamps line above stays the science count):
- `c1.out`: closing_check.py on this thread;
- `c2.out`: closing_gate.py --all;
- `c3_kb.out`: with SK35 restamped DEAD in a copy of the bound page and no reason line, the check fails and names it.

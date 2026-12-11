# toolfix — four recurring tool faults, repaired once

## v0 · 2026-12-11 · pre-registration (before any change; frozen, later material appended as v0+n)

**prior.py, count lines verbatim:**
- "exit code": `PRIOR: 0 hit(s) outside any own thread`;
- "resolution test": `PRIOR: 3 hit(s) outside any own thread` (bkm's own blocks, where the test was run by hand).

**The brief arrived cut off after its calls.** The Lean target, the prior.py words and the price are taken from bkm v0+17's recommendation.

**STOP · FLAG, found while reading the tools before changing anything: fault 1 isn't in shot.js.** shot.js already ends with `process.exit(1)` on refusal. A direct run on a 5-character ELI5 page prints REFUSED and **exits 1**. The "exit 0" I reported over several turns came from **my own pipeline**: `node shot.js … | tee file` returns tee's status (0), while bash's `PIPESTATUS[0]` shows shot.js's 1. **The repair is in how it's called** (`set -o pipefail`), not in shot.js, which stays unchanged. My earlier reports blaming shot.js are retracted here.

**Ambiguity flags, best guesses (CONTINUANCE):**
1. **mkad.py:** N = `auto` takes the next free number (highest existing + 1). In every mode it rewrites the body's `Issue No. X<` to N, so a stale number can't ship. An explicit N still refuses if taken (kept). An `MKAD_DIR` environment variable points it at a scratch copy for the known-bad, so the real index isn't touched by tests.
2. **The bind-time resolution test** goes in a small new module, `resolution.py`, called by bound_guard4 on **new or changed** rows before the sweep: a `dg` row whose value has a decimal point and whose last digit can change without changing the parsed double is refused. Changing bound_guard4 changes sealed files: M16 (old sum, via reseal_meta) and SEAL_POLY's M16 (polynomial, re-emitted in I-13). Both are part of this turn.
3. **"Every existing row still passes":** the new test applies to new rows only, as the sweep does. Every existing row is still **checked and the count reported**. If some fail, that's a finding about the record, not a regression.
4. **The picture lint:** shotpic.js reads the page source before launching the browser and refuses any `const|let|var|function` declaration of a reserved window name (top, name, status, parent, self, length, origin, location, history, event, screen, frames, closed, opener). Exit 1.

| call | pass if |
|---|---|
| F1 | shot.js on a short-ELI5 page exits 1 (direct), and with `set -o pipefail` through tee also exits 1 |
| F2 | mkad `auto` in a scratch copy: a body saying `Issue No. 0<` comes out with the next free number; an explicit taken N still refuses |
| F3 | a staged 17-digit row (bkm's dropped BK6 value) is refused by the bind check **before** the sweep; existing rows: count of those failing the test, reported |
| F4 | a picture with `const top` is refused (exit 1, no browser); all 137 existing pictures pass, or the failures are counted |
| Lean | `Resolution.lean`: (2.1553571428571425 : Float) == 2.1553571428571426 by `native_decide`. Predicted AMBER: native_decide trusts the compiler (axiom `Lean.ofReduceBool`), since core Lean's kernel can't evaluate Float. Known-bad: the two claimed different must fail |

**Price:** text and tool checks; the M16 polynomial re-emit about 0.2M in I-13; guard runs about 3.1M. **About 3.4M.** Rows TF.

## v0+1 · 2026-12-11 · results (appended)

| call | result | stamp |
|---|---|---|
| F1 shot.js refuses with exit 1 | direct **1**; through tee with pipefail **1**; through plain tee **0** (the old pipeline) | LIT. **shot.js was never at fault.** My pipeline was, and the fix is `set -o pipefail` |
| F2 mkad numbers from the next free file | a body saying "Issue No. 0" came out "No. 474" in a scratch copy; an explicit taken number still exits 1 | LIT |
| F3 bind-time resolution test | the staged 17-digit row refused at bind (BIND_REFUSED 1, exit 1, before any machine step, via GUARD_BINDONLY); clean tree exit 0; **all 1,398 existing bound rows pass** (0 unguardable); full GUARD4 PASS with the check in place | LIT |
| F4 picture lint | the `const top` page refused before a browser launches (exit 1); **0 of 43** existing pictures refused; a `top` local to a function allowed | LIT, after a correction (below) |
| Lean `Resolution.lean` | 2.1553571428571425 == …426 == …424 as doubles; a guardable value moves; known-bad exit 1 | **AMBER as predicted**: `native_decide` adds its own axiom (it trusts the compiled Float evaluator; the kernel can't evaluate Float) |

**The lint's first version was wrong, and measuring fixed it.** It refused 14 names anywhere in the source, and caught 2 existing pictures that render without error: picture 102's `const top` is local to an arrow function, and picture 109's top-level `function screen` is allowed. A probe in Chromium (`reserved_probe.js`, `f4_probe.out`) declared each of the 14 names four ways at a script's top level. **Only `top` and `location` throw** (const, let, function: 6 of 56). The lint now refuses those two names at brace depth 0, including `var`, which fails silently.

**Sealing:** changing bound_guard4.py changed M16. The old sum was resealed (reseal_meta). The polynomial seal was re-emitted in I-13 (642866135 → 176275667, tf_m16.out), and all 4 dual-sealed files pass both halves (tf_dual.out). New files: `machina/resolution.py`, and `work/mkad_v0.py`, `work/shotpic_v0.js` (the old tools, kept).

**Price:** tf ledger 1,011,540 (M16 re-emit 197,312; dual check 814,228; the stop raised before the dual check, recorded); guard 3.17M; bind-only runs (no machine steps); close and reseals. **About 4.3M**, against the pre-registered 3.4M: I hadn't priced the four-file dual check.

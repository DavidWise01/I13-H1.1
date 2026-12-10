# runner_steps: a crashed I-13 run reports the steps it spent

## v0 · 2026-12-10 · pre-registration (before any change)

**Read from source (`DavidWise01/i13-h1.1`, main b246828):**
- `vm::run_inner` keeps `steps` as a local.
- Every runtime error returns a `Diagnostic` that carries no count.
- `i13 run` prints `RUN OK · N step(s)` only on success.
- `vm.rs`, `mod.rs` and `bin/i13.rs` are identical on main and on the `constructor` branch that the installed binary was built from.

**Change (a pull request against main; the owner merges):**
- `run_inner` gains a `steps_out: &mut u64` that mirrors its counter.
- A new `vm::run_counted` and `compiler::run_counted` return the count alongside an error. A compile error carries no count.
- `i13 run` prints `RUN ERROR · N step(s)` on stdout before the diagnostics, only when a runtime error happens.
- Success output is untouched.
- Built and tested in a separate worktree, so the installed binary that every thread uses does not change.

**Launcher (this repo):** `launch.py` v0+3 reads `RUN ERROR · N step(s)` when present and charges N, marked `runtime-error`. The ledger stays green, because the count is measured. Without the line it behaves as v0+2: amber estimate. It is a no-op until the runner pull request is merged and rebuilt.

| call | statement |
|---|---|
| S1 | `cargo test` passes in the worktree, all existing tests |
| S2 known-bad | a successful run's stdout is byte-identical between the old and new binary (3 programs, including one bignum) |
| S3 | the divide-by-zero program from upwind_order G4 (zero at iteration 50 of 100) prints a count strictly between those of the same loop run cleanly to 49 and to 51 iterations |
| S4 | a compile error (G1's program) prints no `RUN ERROR` line |
| S5 | launch.py v0+3 with the new binary charges G4's crash its printed count, kind `runtime-error`, ledger green |

**Price:** no VM spend beyond test programs of a few hundred steps; one Rust build, one pull request, about 15 calls.

### v0 results · 2026-12-10

| call | result | stamp |
|---|---|---|
| S1 | `cargo test --release`: all existing tests pass, plus 1 new (`run_counted_reports_steps_on_runtime_error_only`); warning count 11, same as main (RS1) | LIT |
| S2 known-bad | 3 of 3 successful programs give byte-identical stdout, new vs unchanged main build (RS2) | LIT |
| S3 | crash count **1023** is *not* between the clean 49- and 51-iteration counts (1042, 1084). Those include the return unwinding a crash never reaches (RS3, RS4) | **DEAD** |
| S3, after the fact | `i13 trace` shows the failing Div at step **1023**, equal to the printed count (RS5, link L1) | LIT |
| S4 | a compile error prints no `RUN ERROR` line (RS6) | LIT |
| S5 | launch.py v0+3 with the new binary charges the crash **1023**, kind `runtime-error`, ledger green (RS7, RS8, link L2) | LIT |

**Pull request:** https://github.com/DavidWise01/I13-H1.1/pull/67 (`runner/steps-on-error` → main), for the owner to review and merge. Until the binary is rebuilt, launch.py v0+3 behaves exactly like v0+2.
Chain 8/8 rows, 2/2 links; the tamper on S5_CHARGED was refused. Seals S241–S244. RULEBOOK v0+88.

## Closing table (standard form) · runner_steps · 2026-12-10

*Appended by close_audit v0+1. The original closing text above is unchanged; this block restates it in the form `machina/closing_check.py` reads. Each reason is the thread's own line, with table cells joined by " — " and bold marks removed.*

**Stamps:** 8 rows, 7 LIT, 0 AMBER, 1 DEAD

- RS3: S3 — crash count 1023 is *not* between the clean 49- and 51-iteration counts (1042, 1084). Those include the return unwinding a crash never reaches (RS3, RS4) — DEAD

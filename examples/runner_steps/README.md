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

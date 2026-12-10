# BOUND_t_runner_steps: the runner_steps thread's bound rows (2026-12-10). Evidence: build, test and output checks of the i13-h1.1 change.
<!-- ROWS -->
RS1 | runner_steps S1 cargo test failures | ../runner_steps/s.out | S1_FAILED | dg | 0 | LIT | runner_steps v0
RS2 | runner_steps S2 known-bad successful-run outputs byte-identical to unchanged main (of 3) | ../runner_steps/s.out | S2_IDENTICAL | dg | 3 | LIT | runner_steps v0
RS3 | runner_steps S3 crash count (called strictly between the 49- and 51-iteration clean counts) | ../runner_steps/s.out | S3_CRASH | dg | 1023 | DEAD | runner_steps v0
RS4 | runner_steps S3 clean 49-iteration count (includes the return unwinding the crash never reaches) | ../runner_steps/s.out | S3_C49 | dg | 1042 | LIT | runner_steps v0
RS5 | runner_steps S3 post hoc: trace step number of the failing instruction | ../runner_steps/s.out | S3B_TRACE_LAST | dg | 1023 | LIT | runner_steps v0
RS6 | runner_steps S4 RUN ERROR lines on a compile error | ../runner_steps/s.out | S4_LINES | dg | 0 | LIT | runner_steps v0
RS7 | runner_steps S5 launch.py v0+3 charge for the crash | ../runner_steps/s.out | S5_CHARGED | dg | 1023 | LIT | runner_steps v0
RS8 | runner_steps S5 ledger amber after a measured crash (must be 0) | ../runner_steps/s.out | S5_AMBER | dg | 0 | LIT | runner_steps v0
<!-- /ROWS -->

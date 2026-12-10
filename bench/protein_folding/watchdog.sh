#!/bin/bash
# watchdog v0 (2026-12-09): run on every poll. Usage: bash watchdog.sh SCRIPT LOG
# Prints DONE if LOG ends the batch, RUNNING if SCRIPT is alive, else relaunches it with nohup and prints RELAUNCHED.
# v0.1: match only "/bin/bash SCRIPT" (the shebang run); v0 matched its own command line and never relaunched (caught by test 1).
# The batch script must be restart-safe (done markers, checkpoints): a relaunch then only redoes unfinished work.
# v0.2 (2026-12-10): refuses to run without both arguments (called with one, v0.1 tried to relaunch into an empty log name);
# also counts a batch started as "bash SCRIPT", not only "/bin/bash SCRIPT" (a hand launch was missed and a second copy nearly started).
[ $# -eq 2 ] || { echo "WATCHDOG REFUSED: usage: bash watchdog.sh SCRIPT LOG" >&2; exit 2; }
S=$1; L=$2
grep -q '^DONE$' "$L" 2>/dev/null && { echo DONE; exit 0; }
pgrep -f "^(/bin/)?bash $S( |$)" >/dev/null && { echo RUNNING; exit 0; }
echo "WATCHDOG: relaunched $(date -u +%FT%TZ)" >> "$L.watchdog"
nohup "$S" >> "$L" 2>&1 & echo RELAUNCHED

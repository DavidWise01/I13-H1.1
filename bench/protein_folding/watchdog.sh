#!/bin/bash
# watchdog v0 (2026-12-09): run on every poll. Usage: bash watchdog.sh SCRIPT LOG
# Prints DONE if LOG ends the batch, RUNNING if SCRIPT is alive, else relaunches it with nohup and prints RELAUNCHED.
# v0.1: match only "/bin/bash SCRIPT" (the shebang run); v0 matched its own command line and never relaunched (caught by test 1).
# The batch script must be restart-safe (done markers, checkpoints): a relaunch then only redoes unfinished work.
S=$1; L=$2
grep -q '^DONE$' "$L" 2>/dev/null && { echo DONE; exit 0; }
pgrep -f "^/bin/bash $S( |$)" >/dev/null && { echo RUNNING; exit 0; }
echo "WATCHDOG: relaunched $(date -u +%FT%TZ)" >> "$L.watchdog"
nohup "$S" >> "$L" 2>&1 & echo RELAUNCHED

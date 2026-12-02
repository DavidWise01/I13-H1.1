#!/usr/bin/env bash
# CONDUCTOR v0: the hands. Hand-written.
# Does exactly what conductor.i13 (the brain) decides and nothing else:
#   ask the brain -> run a runner leg | file it with the archivist | run the red team | stop
# Keeps the spend in work units (runner-seconds bought, VM steps used). It never judges the clock.
#
# usage:  WORK=<dir> bash conductor.sh
#   settings (env, used only when <dir>/state.i13 doesn't exist yet):
#     BUDGET LEG TARGET_GAP STALE_RESTART STALE_STOP RED_EVERY SEED
#   known-bad hooks, for testing that the stops fire:
#     TAMPER_LEG=n          the runner's claim on leg n is replaced with a lie
#     CH_ARCHIVIST=<file>   run the red team against a different archivist (e.g. the v0 with the header hole)
set -euo pipefail
PF=$(cd "$(dirname "$0")" && pwd)
I13=${I13:-$PF/../../target/release/i13}
RUNNER=${RUNNER:-$PF/searcher/target/release/hp-searcher}
# v0+1 (2026-12-02): files with archivist_v0p2.i13 (second fingerprint, zero-contact fix) unless ARCHIVIST is given
ARCHIVIST=${ARCHIVIST:-$PF/archivist_v0p2.i13}
CH_ARCHIVIST=${CH_ARCHIVIST:-$ARCHIVIST}
W=${WORK:-./conductor_run}; mkdir -p "$W"; cd "$W"

[ -f state.i13 ] || cat > state.i13 <<EOF
I BUDGET <- ${BUDGET:-24}
I SPENT <- 0
I LEG <- ${LEG:-6}
I LEGS <- 0
I BEST <- 0
I LAST_GAIN_LEG <- 0
I CEILING <- 797
I TARGET_GAP <- ${TARGET_GAP:-0}
I STALE_RESTART <- ${STALE_RESTART:-2}
I STALE_STOP <- ${STALE_STOP:-4}
I RED_EVERY <- ${RED_EVERY:-2}
I LEGS_SINCE_RED <- 0
I RED_VERDICT <- 1
I REJECTED <- 0
I SEED <- ${SEED:-1}
EOF
[ -f header.i13 ] || echo "I LEDGER <- [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0]" > header.i13
touch ledger.txt

val()  { grep -E "^I $1 <- " state.i13 | sed 's/.*<- //'; }
setv() { sed -i "s/^I $1 <- .*/I $1 <- $2/" state.i13; }
get()  { echo "$2" | grep -E "^$1 = " | awk '{print $3}'; }
steps(){ echo "$1" | grep -oE 'RUN OK · [0-9]+' | grep -oE '[0-9]+$' || echo 0; }
log()  { echo "$*" | tee -a ledger.txt; }
NAMES=(x CONTINUE FRESH RED_TEAM); STOPS=([10]="budget spent" [11]="gap closed" [12]="plateau" [13]="red team failed" [14]="runner caught lying")

for turn in $(seq 1 ${MAX_TURNS:-100}); do
  cat state.i13 "$PF/conductor.i13" > brain.i13
  bo=$("$I13" run brain.i13)
  A=$(get ACTION "$bo"); SECS=$(get LEG_SECONDS "$bo"); SEED_=$(get LEG_SEED "$bo"); bs=$(steps "$bo")

  if [ "$A" = 1 ] || [ "$A" = 2 ]; then
    legs=$(( $(val LEGS) + 1 ))
    from=serpentine; if [ "$A" = 1 ] && [ -f best.json ]; then from=best.json; fi
    "$RUNNER" "$SECS" "$SEED_" "leg$legs.json" --from "$from" >/dev/null 2>runner.err
    if [ "${TAMPER_LEG:-}" = "$legs" ]; then sed -i 's/^LEDGER <- file(LEDGER, -\?[0-9]*,/LEDGER <- file(LEDGER, -9999,/' "leg$legs.line"; fi
    claim=$(grep -oE 'file\(LEDGER, -?[0-9]+' "leg$legs.line" | grep -oE -- '-?[0-9]+$')
    if [ "$claim" -ge "$(val BEST)" ] && [ "$(val LEGS)" -gt 0 ]; then
      # no better than the best on file: filing it would only cost ~4M VM steps to mark a duplicate.
      # A lie always claims to be better, so it is still filed and still caught.
      setv LEGS "$legs"; setv SPENT $(( $(val SPENT) + SECS )); setv LEGS_SINCE_RED $(( $(val LEGS_SINCE_RED) + 1 ))
      log "turn $turn | ${NAMES[$A]} leg $legs from $from | runner ${SECS}s seed $SEED_ claims $claim | not filed: no better than $(val BEST) on file | vm steps $bs"
      continue
    fi
    { sed '/^I LEDGER <- \[0, 0, 0/d' "$ARCHIVIST"; cat header.i13 "leg$legs.line" "$PF/archivist_close.i13"; } > "vol$legs.i13"
    vo=$("$I13" run "vol$legs.i13")
    echo "I LEDGER <- [$(get ENTRIES "$vo"), $(get ACCEPTED "$vo"), $(get REJECTED "$vo"), $(get DUPLICATES "$vo"), $(get BEST_ENERGY "$vo"), $(get BEST_ENTRY "$vo"), $(get CHAIN "$vo"), $(get LAST_SIGNATURE "$vo"), $(get SIG_0 "$vo"), $(get SIG_1 "$vo"), $(get SIG_2 "$vo"), $(get SIG_3 "$vo"), $(get SIG_4 "$vo"), $(get SIG_5 "$vo"), $(get SIG_6 "$vo"), $(get SIG_7 "$vo")]" > header.i13
    onfile=$(get BEST_ENERGY "$vo"); old=$(val BEST)
    if [ "$onfile" -lt "$old" ]; then setv LAST_GAIN_LEG "$legs"; cp "leg$legs.json" best.json; fi
    setv BEST "$onfile"; setv REJECTED "$(get REJECTED "$vo")"; setv LEGS "$legs"
    setv SPENT $(( $(val SPENT) + SECS )); setv LEGS_SINCE_RED $(( $(val LEGS_SINCE_RED) + 1 ))
    log "turn $turn | ${NAMES[$A]} leg $legs from $from | runner ${SECS}s seed $SEED_ claims $claim | archivist: best on file $onfile, accepted $(get ACCEPTED "$vo"), rejected $(get REJECTED "$vo"), dup $(get DUPLICATES "$vo"), chain $(get CHAIN "$vo") | vm steps $(( bs + $(steps "$vo") ))"
  elif [ "$A" = 3 ]; then
    cat "$CH_ARCHIVIST" "$PF/challenger_data.i13" "$PF/challenger.i13" > red.i13
    ro=$("$I13" run red.i13)
    setv RED_VERDICT "$(get VERDICT "$ro")"; setv LEGS_SINCE_RED 0
    log "turn $turn | RED_TEAM against $(basename "$CH_ARCHIVIST") | caught $(get FORGERIES_CAUGHT "$ro")/$(get FORGERIES_TRIED "$ro"), verdict $(get VERDICT "$ro") | vm steps $(( bs + $(steps "$ro") ))"
  else
    log "turn $turn | STOP ($A): ${STOPS[$A]} | spent $(val SPENT)/$(val BUDGET) runner-s over $(val LEGS) legs | best on file $(val BEST) | ceiling 797 | gap $(( 797 + $(val BEST) ))"
    exit 0
  fi
done
log "turn limit reached without a stop decision"; exit 1

#!/usr/bin/env bash
# TORUS CONDUCTOR v0 (2026-12-01): the hands, for the toroidal world. The brain is conductor.i13, unchanged:
# it only ever reads 15 numbers, so it doesn't care which world it's in.
# Per leg:  runner --torus L --seq ~~> torus archivist re-referees and files ~~> torus second referee re-judges the same fold.
# The ceiling is the torus bounder's (faces / parity if L even / pairs), computed once in I-13 at the start.
# Two judges disagreeing is the house's own checks failing, so the hands report it to the brain as a failed red team
# (RED_VERDICT 0, stop 13).
# v0+1 (2026-12-02): the torus challenger exists, so the red-team turn is back (RED_EVERY, default 2). It forges against
# the archivist on a fixed 60-bead fixture. Known-bad hook: CH_ARCHIVIST=<file> runs the red team against another archivist.
#
# usage:  WORK=<dir> bash torus_conductor.sh <L> <H/P string>
#   settings (env): BUDGET LEG TARGET_GAP STALE_RESTART STALE_STOP SEED
#   known-bad hooks: TAMPER_LEG=n (the claim on leg n becomes a lie)   JUDGE2=<file> (a different second referee)
set -euo pipefail
PF=$(cd "$(dirname "$0")" && pwd)
I13=${I13:-$PF/../../target/release/i13}; RUNNER=${RUNNER:-$PF/searcher/target/release/hp-searcher}
JUDGE2=${JUDGE2:-$PF/torus_second_referee.i13}
# v0+2 (2026-12-02): files with the v0+1 archivist (second fingerprint, zero-contact fix) unless ARCHIVIST is given
ARCHIVIST=${ARCHIVIST:-$PF/torus_archivist_v0p1.i13}
CH_ARCHIVIST=${CH_ARCHIVIST:-$ARCHIVIST}
L=$1; SEQ=$2; n=${#SEQ}; HA=$(echo $SEQ | sed 's/H/1, /g; s/P/0, /g; s/, $//')
W=${WORK:-./torus_conductor_run}; mkdir -p "$W"; cd "$W"
get()  { echo "$2" | grep -E "^$1 = " | awk '{print $3}'; }
if [ ! -f state.i13 ]; then
  { sed '/^I N1C <-/,$d' "$PF/bounder.i13"; echo "I TL <- $L"; echo "I HSEQ <- [$HA]"; echo "I TN <- $n"; cat "$PF/torus_bounder.i13" "$PF/torus_bounder_v0p1.i13"; } > bound.i13
  CEIL=$(get TORUS_CEILING_V1 "$("$I13" run bound.i13)")
  cat > state.i13 <<EOS
I BUDGET <- ${BUDGET:-12}
I SPENT <- 0
I LEG <- ${LEG:-3}
I LEGS <- 0
I BEST <- 0
I LAST_GAIN_LEG <- 0
I CEILING <- $CEIL
I TARGET_GAP <- ${TARGET_GAP:-0}
I STALE_RESTART <- ${STALE_RESTART:-2}
I STALE_STOP <- ${STALE_STOP:-4}
I RED_EVERY <- ${RED_EVERY:-2}
I LEGS_SINCE_RED <- 0
I RED_VERDICT <- 1
I REJECTED <- 0
I SEED <- ${SEED:-1}
EOS
fi
[ -f header.i13 ] || echo "I LEDGER <- [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0]" > header.i13
touch ledger.txt
val()  { grep -E "^I $1 <- " state.i13 | sed 's/.*<- //'; }
setv() { sed -i "s/^I $1 <- .*/I $1 <- $2/" state.i13; }
steps(){ echo "$1" | grep -oE 'RUN OK · [0-9]+' | grep -oE '[0-9]+$' || echo 0; }
log()  { echo "$*" | tee -a ledger.txt; }
NAMES=(x CONTINUE FRESH RED_TEAM); STOPS=([10]="budget spent" [11]="gap closed" [12]="plateau" [13]="the house's checks failed" [14]="runner caught lying")
CEIL=$(val CEILING)
for turn in $(seq 1 ${MAX_TURNS:-60}); do
  cat state.i13 "$PF/conductor.i13" > brain.i13; bo=$("$I13" run brain.i13)
  A=$(get ACTION "$bo"); SECS=$(get LEG_SECONDS "$bo"); SEED_=$(get LEG_SEED "$bo")
  if [ "$A" = 1 ] || [ "$A" = 2 ]; then
    legs=$(( $(val LEGS) + 1 )); from=serpentine; if [ "$A" = 1 ] && [ -f best.json ]; then from=best.json; fi
    "$RUNNER" "$SECS" "$SEED_" "leg$legs.json" --seq "$SEQ" --torus "$L" --from "$from" >/dev/null 2>runner.err
    if [ "${TAMPER_LEG:-}" = "$legs" ]; then sed -i 's/^LEDGER <- file(LEDGER, -\?[0-9]*,/LEDGER <- file(LEDGER, -9999,/' "leg$legs.line"; fi
    claim=$(grep -oE 'file\(LEDGER, -?[0-9]+' "leg$legs.line" | grep -oE -- '-?[0-9]+$')
    setv LEGS "$legs"; setv SPENT $(( $(val SPENT) + SECS )); setv LEGS_SINCE_RED $(( $(val LEGS_SINCE_RED) + 1 ))
    if [ "$claim" -ge "$(val BEST)" ] && [ "$legs" -gt 1 ]; then
      log "turn $turn | ${NAMES[$A]} leg $legs from $from | ${SECS}s seed $SEED_ claims $claim | not filed: no better than $(val BEST)"; continue
    fi
    { echo "I L <- $L"; echo "I N <- $n"; echo "I H <- [$HA]"; sed '/^I LEDGER <- \[0, 0, 0/d' "$ARCHIVIST"; cat header.i13 "leg$legs.line"; echo; cat "$PF/archivist_close.i13"; } > "vol$legs.i13"
    vo=$("$I13" run "vol$legs.i13")
    echo "I LEDGER <- [$(get ENTRIES "$vo"), $(get ACCEPTED "$vo"), $(get REJECTED "$vo"), $(get DUPLICATES "$vo"), $(get BEST_ENERGY "$vo"), $(get BEST_ENTRY "$vo"), $(get CHAIN "$vo"), $(get LAST_SIGNATURE "$vo"), $(get SIG_0 "$vo"), $(get SIG_1 "$vo"), $(get SIG_2 "$vo"), $(get SIG_3 "$vo"), $(get SIG_4 "$vo"), $(get SIG_5 "$vo"), $(get SIG_6 "$vo"), $(get SIG_7 "$vo")]" > header.i13
    # the second judge, on the same fold. The archivist's verdict stands in as the first judge's.
    PK=$(sed 's/.*\[\(.*\)\])$/\1/' "leg$legs.line"); rej_now=$(( $(get REJECTED "$vo") - $(val REJECTED) ))
    av=1; [ "$rej_now" -gt 0 ] && av=0
    { echo "I L <- $L"; echo "I N <- $n"; echo "I H <- [$HA]"; echo "I P <- [$PK]"; echo "I CLAIM <- $claim"; echo "I REF_VALID <- $av"; echo "I REF_ENERGY <- $claim"; cat "$JUDGE2"; } > "judge$legs.i13"
    jo=$("$I13" run "judge$legs.i13"); agree=$(get AGREE "$jo"); v2=$(get VERDICT2 "$jo")
    # agreement means: the archivist accepted it and judge 2 signs it, or the archivist rejected it and judge 2 refuses it
    ok=0; { [ "$av" = 1 ] && [ "$v2" = 1 ]; } && ok=1; { [ "$av" = 0 ] && [ "$v2" = 0 ]; } && ok=1
    [ "$ok" = 1 ] || setv RED_VERDICT 0
    onfile=$(get BEST_ENERGY "$vo"); old=$(val BEST)
    if [ "$onfile" -lt "$old" ]; then setv LAST_GAIN_LEG "$legs"; cp "leg$legs.json" best.json; fi
    setv BEST "$onfile"; setv REJECTED "$(get REJECTED "$vo")"
    log "turn $turn | ${NAMES[$A]} leg $legs from $from | ${SECS}s seed $SEED_ claims $claim | archivist: best $onfile, acc $(get ACCEPTED "$vo") rej $(get REJECTED "$vo") dup $(get DUPLICATES "$vo") | judge 2: verdict $v2, judges agree $ok | vm steps $(( $(steps "$vo") + $(steps "$jo") ))"
  elif [ "$A" = 3 ]; then
    { cat "$PF/torus_challenger_fixture.i13"; sed '/^I LEDGER <- \[0, 0, 0/d;/^\/\/ ---- ENTRIES/d' "$CH_ARCHIVIST"; cat "$PF/torus_challenger.i13"; } > red.i13
    ro=$("$I13" run red.i13); setv RED_VERDICT "$(get VERDICT "$ro")"; setv LEGS_SINCE_RED 0
    log "turn $turn | RED_TEAM against $(basename "$CH_ARCHIVIST") | caught $(get FORGERIES_CAUGHT "$ro")/$(get FORGERIES_TRIED "$ro"), verdict $(get VERDICT "$ro") | vm steps $(steps "$ro")"
  else
    log "turn $turn | STOP ($A): ${STOPS[$A]} | spent $(val SPENT)/$(val BUDGET) runner-s over $(val LEGS) legs | best on file $(val BEST) | torus ceiling -$CEIL | gap $(( CEIL + $(val BEST) ))"
    exit 0
  fi
done
log "turn limit reached without a stop"; exit 1

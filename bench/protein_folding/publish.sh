# PUBLISHER hands. usage: bash publish.sh <vol.i13> ...      log: ${SEALS:-seals/PUBLISHED.log} (append-only)
# For each volume: re-run it (the publisher reads the archive itself, never a closing someone hands it),
# ask publisher.i13 whether the closing may follow the log's last line, append the line if yes,
# then re-audit the whole log in I-13 from line 1.
A=$(cd "$(dirname "$0")" && pwd); B=${I13:-$A/../../target/release/i13}; LOG=${SEALS:-$A/seals/PUBLISHED.log}
mkdir -p "$(dirname "$LOG")"; touch "$LOG"
csv(){ echo "$*" | tr ' ' ',' | sed 's/,/, /g'; }
for vol in "$@"; do
  o=$($B run "$vol" 2>&1); g(){ echo "$o" | grep -E "^$1 = " | awk '{print $3}'; }
  NOW="$(g ENTRIES) $(g ACCEPTED) $(g REJECTED) $(g DUPLICATES) $(g BEST_ENERGY) $(g BEST_ENTRY) $(g CHAIN) $(g LAST_SIGNATURE) $(g SIG_0) $(g SIG_1) $(g SIG_2) $(g SIG_3) $(g SIG_4) $(g SIG_5) $(g SIG_6) $(g SIG_7)"
  last=$(tail -n 1 "$LOG")
  if [ -z "$last" ]; then K=0; PP=0; PREV="0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0"
  else set -- $last; K=$1; PP=${18}; PREV=$(echo "$last" | cut -d' ' -f2-17); fi
  { cat $A/publisher.i13
    echo "I PREV <- [$(csv $PREV)]"; echo "I NOW <- [$(csv $NOW)]"
    echo "I REASON <- decide(PREV, NOW)"; echo "I PUB <- publish($PP, $((K+1)), NOW)"; } > /tmp/pub_step.i13
  s=$($B run /tmp/pub_step.i13 2>&1); R=$(echo "$s" | grep '^REASON = ' | awk '{print $3}'); P=$(echo "$s" | grep '^PUB = ' | awk '{print $3}')
  if [ "$R" = "0" ]; then echo "$((K+1)) $NOW $P" >> "$LOG"; echo "PUBLISHED  line $((K+1))  $(basename $vol)  PUB $P"
  else echo "REFUSED    $(basename $vol)  code $R"; fi
done
n=$(wc -l < "$LOG")
{ cat $A/publisher.i13; echo "I LOG <- [$(csv $(cat "$LOG"))]"; echo "I A <- audit(LOG, 0, $n, 0, ZERO)"
  echo "I AUDIT_CODE <- A[0]"; echo "I AUDIT_LINE <- A[1]"; echo "I LAST_PUB <- A[2]"; } > /tmp/pub_audit.i13
$B run /tmp/pub_audit.i13 2>&1 | grep -E "^(AUDIT_CODE|AUDIT_LINE|LAST_PUB) =|RUN" | tr '\n' ' '; echo "($n lines)"

# TWINS + SLACK hands (v0, 2026-12-04). usage: bash twins_slack.sh FOLD.json   (300-bead seed-1201 chain, L = 8)
A=$(cd "$(dirname "$0")" && pwd); cd "$A"; B=${I13:-$A/../../target/release/i13}; W=$(mktemp -d)
python3 - "$1" > $W/h.i13 <<'PY'
import sys,json,seqhelp
S=seqhelp.chain(1201,300);P=json.load(open(sys.argv[1]))['coords']
print("I H <- [%s]"%', '.join('1' if c=='H' else '0' for c in S))
print("I C <- [%s]"%', '.join(str(x*64+y*8+z) for x,y,z in P))
print("I G <- [%s]"%', '.join(['0']*512))
print("I SPB <- [%s]"%', '.join(str((i+(1 if i>=150 else 0))%2) for i in range(300)))
PY
{ cat $W/h.i13; cat twins_slack.i13; } > $W/t.i13
$B run $W/t.i13 2>&1 | grep -E "^(CONTACTS|EVEN_GAP_CONTACTS|ALT_SCORE|BROKEN_ALT_SCORE|CAP0|CAP1|CEILING|USED0|USED1|EMPTY0|EMPTY1|PLAIN0|PLAIN1) = |rror|RUN" | sed 's/ · peak.*//' | tr '\n' ' '; echo

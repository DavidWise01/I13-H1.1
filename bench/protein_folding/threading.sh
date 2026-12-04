# THREADING hands (v0, 2026-12-04). usage: bash threading.sh FOLD.json [break]   ('break' = known-bad: a sticky chain link torn)
A=$(cd "$(dirname "$0")" && pwd); cd "$A"; B=${I13:-$A/../../target/release/i13}; W=$(mktemp -d)
python3 - "$1" "${2:-}" > $W/h.i13 <<'PY'
import sys,json,seqhelp
S=seqhelp.chain(1201,300);P=[tuple(p) for p in json.load(open(sys.argv[1]))['coords']]
K=next(i for i in range(150,299) if S[i]=='H' and S[i+1]=='H')
if sys.argv[2]=='break':
    occ=set(P);P[K]=next((x,y,z) for x in range(8) for y in range(8) for z in range(8) if (x,y,z) not in occ and max(abs(x-P[K][0]),abs(y-P[K][1]))>=3)
print("I H <- [%s]"%', '.join('1' if c=='H' else '0' for c in S))
print("I C <- [%s]"%', '.join(str(x*64+y*8+z) for x,y,z in P))
print("I G <- [%s]"%', '.join(['0']*512))
PY
{ cat $W/h.i13; cat threading.i13; } > $W/t.i13
$B run $W/t.i13 2>&1 | grep -E "^(BIND_CAP|OTHER_CAP|BIND_WASTE|OTHER_WASTE|CONTACTS|IDENTITY_HOLDS|BIND_CLOSABLE|BIND_CLOSED|OTHER_CLOSABLE|OTHER_CLOSED|CLOSED|NEED_CLOSED_AT_LEAST|A_MET|C_MET|DIRECT_CONTACTS|CONTACTS_AGREE) = |rror|RUN" | sed 's/ · peak.*//' | tr '\n' ' '; echo

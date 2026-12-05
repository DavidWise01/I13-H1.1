# LEDGER 512 hands (v0, 2026-12-05). usage: bash ledger512.sh FOLD.json CLAIM
A=$(cd "$(dirname "$0")" && pwd); cd "$A"; B=${I13:-$A/../../target/release/i13}; W=$(mktemp -d)
python3 - "$1" "$2" > $W/h.i13 <<'PY'
import sys,json,seqhelp
S=seqhelp.chain(1201,300);P=json.load(open(sys.argv[1]))['coords']
idx=lambda x,y,z:(x%8)*64+(y%8)*8+(z%8)
occ=[0]*512;ix=[-1]*512
for i,p in enumerate(P): occ[idx(*p)]=2 if S[i]=='H' else 1; ix[idx(*p)]=i
print("I CLAIM <- %s"%sys.argv[2])
print("I OCC <- [%s]\nI IDX <- [%s]"%(', '.join(map(str,occ)),', '.join(map(str,ix))))
for k,d in enumerate([(1,0,0),(0,1,0),(0,0,1)]): print("I P%d <- [%s]"%(k,', '.join(str(idx(c//64+d[0],(c//8)%8+d[1],c%8+d[2])) for c in range(512))))
PY
cat ledger512.i13 >> $W/h.i13
$B run $W/h.i13 2>&1 | grep -E "^[A-Z_]+ = |rror" | sed 's/ = /=/' | tr '\n' ' '; echo

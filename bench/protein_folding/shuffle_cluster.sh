# SHUFFLE CLUSTER hands (v0, 2026-12-05). usage: bash shuffle_cluster.sh FOLD.json "i,j,..." (flagged bead indices) 
A=$(cd "$(dirname "$0")" && pwd); cd "$A"; B=${I13:-$A/../../target/release/i13}; W=$(mktemp -d)
python3 - "$1" "$2" > $W/h.i13 <<'PY'
import sys,json,seqhelp
S=seqhelp.chain(1201,300);P=json.load(open(sys.argv[1]))['coords'];fl={int(x) for x in sys.argv[2].split(',') if x}
H=[i for i in range(300) if S[i]=='H']
print("I K <- %d"%len(H))
for k,n in enumerate('XYZ'): print("I %s <- [%s]"%(n,', '.join(str(P[i][k]) for i in H)))
print("I F <- [%s]"%', '.join('1' if i in fl else '0' for i in H))
PY
cat shuffle_cluster.i13 >> $W/h.i13
$B run $W/h.i13 2>&1 | grep -E "^(MEAN_ALL|NFLAG_PAIRS|MEAN_FLAGGED|RATIO) = |rror" | tr '\n' ' '; echo

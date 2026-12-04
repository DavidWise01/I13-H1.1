# CORE ELLIPSE hands (v0, 2026-12-04). usage: bash core_ellipse.sh FOLD.json   (8-torus fold, unwrapped along the chain)
A=$(cd "$(dirname "$0")" && pwd); cd "$A"; B=${I13:-$A/../../target/release/i13}; W=$(mktemp -d)
python3 - "$1" > $W/h.i13 <<'PY'
import sys,json,seqhelp
S=seqhelp.chain(1201,300);P=json.load(open(sys.argv[1]))['coords'];U=[P[0]]
for a,b in zip(P,P[1:]):
    U.append([u+((y-x+4)%8-4) for u,x,y in zip(U[-1],a,b)])
H=[U[i] for i in range(300) if S[i]=='H']
print("I K <- %d\nI M <- [0, 0, 0, 0, 0, 0]"%len(H))
for k,n in enumerate('XYZ'): print("I %s <- [%s]"%(n,', '.join(str(h[k]) for h in H)))
PY
cat core_ellipse.i13 >> $W/h.i13
$B run $W/h.i13 2>&1 | grep -E "^(AXIS1|AXIS2|AXIS3|LONG_OVER_SHORT|OFFDIAG) = |rror" | tr '\n' ' '; echo

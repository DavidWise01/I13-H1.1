# RING REFEREE hands (v0, 2026-12-05). usage: bash ring_judge.sh FOLD.json LX LY LZ N [bad]
A=$(cd "$(dirname "$0")" && pwd); cd "$A"; B=${I13:-$A/../../target/release/i13}; W=$(mktemp -d)
python3 - "$@" > $W/h.i13 <<'PY'
import sys,json,seqhelp
f,lx,ly,lz,n=sys.argv[1],*map(int,sys.argv[2:6]);S=seqhelp.chain(1201,300)[:n];P=json.load(open(f))['coords'][:n]
if len(sys.argv)>6: P[5]=list(P[9])
print("I N <- %d\nI LX <- %d\nI LY <- %d\nI LZ <- %d"%(n,lx,ly,lz))
for k,c in enumerate('XYZ'): print("I %s <- [%s]"%(c,', '.join(str(p[k]) for p in P)))
print("I H <- [%s]"%', '.join('1' if c=='H' else '0' for c in S))
PY
cat ring_referee.i13 >> $W/h.i13
$B run $W/h.i13 2>&1 | grep -E "^(LEGAL|CONTACTS|CELLS) = |rror" | tr '\n' ' '; echo

# PLAIN JUDGE (v0, 2026-12-04): the I-13 torus referee on a 300-bead seed-1201 fold on the 8-torus, for book.sh.
# usage: bash plain_judge.sh FOLD.json  -> LEGAL = 0/1, CONTACTS = n
A=$(cd "$(dirname "$0")" && pwd); cd "$A"; B=${I13:-$A/../../target/release/i13}; W=$(mktemp -d)
python3 - "$1" > $W/h.i13 <<'PY'
import sys,json,seqhelp
S=seqhelp.chain(1201,300);P=json.load(open(sys.argv[1]))['coords']
print("I L <- 8\nI N <- 300\nI H <- [%s]\nI P <- [%s]"%(', '.join('1' if c=='H' else '0' for c in S),', '.join(str(x*64+y*8+z) for x,y,z in P)))
PY
cat torus_referee.i13 >> $W/h.i13
O=$($B run $W/h.i13 2>&1); echo "LEGAL = $(echo "$O" | grep -oP '^VALID = \K[0-9]+') CONTACTS = $(echo "$O" | grep -oP '^CONTACTS = \K[0-9]+')"

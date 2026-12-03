# TEXT WITNESS hands (v0, 2026-12-03). usage: bash text_witness.sh HOME.log OUT.log  -> WITNESS_CODE, LINE, LAG, HOUSE_HEAD
A=$(cd "$(dirname "$0")" && pwd); cd "$A"; B=${I13:-$A/../../target/release/i13}; W=$(mktemp -d)
python3 - "$1" "$2" > $W/data.i13 <<'PY'
import sys
def enc(p):
    L=[l for l in open(p).read().split('\n') if l.strip()]
    return len(L), [len(l) for l in L], [ord(c) for l in L for c in l]
kh,hl,hc=enc(sys.argv[1]); ko,ol,oc=enc(sys.argv[2])
j=lambda a:'['+', '.join(map(str,a or [0]))+']'
print(f"I KH <- {kh}\nI HL <- {j(hl)}\nI HC <- {j(hc)}\nI KO <- {ko}\nI OL <- {j(ol)}\nI OC <- {j(oc)}")
PY
{ cat publisher.i13; cat $W/data.i13; cat text_witness.i13; } > $W/tw.i13
$B run $W/tw.i13 2>&1 | grep -E "^(WITNESS_CODE|LINE|LAG|HOUSE_HEAD) = |rror" | paste -sd' '

# ENTANGLE hands (v0, 2026-12-03). usage: bash entangle.sh DEAL.hex  (48 = up, 84 = down; 300-bead seed-1201 chain)
A=$(cd "$(dirname "$0")" && pwd); cd "$A"; B=${I13:-$A/../../target/release/i13}; W=$(mktemp -d)
S=$(python3 -c "import seqhelp;print(seqhelp.chain(1201,300))")
python3 - "$S" "$(cat $1)" > $W/h.i13 <<'PY'
import sys
S,h=sys.argv[1],sys.argv[2]
print("I H <- [%s]\nI SP <- [%s]"%(', '.join('1' if c=='H' else '0' for c in S), ', '.join('1' if h[2*i:2*i+2]=='48' else '0' for i in range(300))))
PY
{ cat $W/h.i13; cat entangle.i13; } > $W/e.i13
$B run $W/e.i13 2>&1 | grep -E "^(UP|DN|CAN_BOND_FRACTION|LOCKED_PARTNERS|STICKY_PARTNERS|STICKY_PARTNERS_OPPOSITE|ENTANGLED) = |rror|RUN" | sed 's/ · peak.*//' | tr '\n' ' '; echo

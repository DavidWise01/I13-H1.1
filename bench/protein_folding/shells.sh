# SHELLS hands (v0, 2026-12-04). usage: bash shells.sh FOLD.json
A=$(cd "$(dirname "$0")" && pwd); cd "$A"; B=${I13:-$A/../../target/release/i13}; W=$(mktemp -d)
python3 - "$1" > $W/h.i13 <<'PY'
import sys,json,seqhelp
S=seqhelp.chain(1201,300);P=json.load(open(sys.argv[1]))['coords']
print("I H <- [%s]"%', '.join('1' if c=='H' else '0' for c in S))
print("I C <- [%s]"%', '.join(str(x*64+y*8+z) for x,y,z in P))
print("I G <- [%s]"%', '.join(['0']*512))
PY
{ cat $W/h.i13; cat shells.i13; } > $W/s.i13
$B run $W/s.i13 2>&1 | grep -E "^(NOBLE_[0-9]|WELL_[0-9]|SPINORBIT_[0-9]|SKIN_[0-9]|N168_IN_NOBLE|N168_IN_WELL|N164_ANYWHERE|HELIUM_MAGIC_IN_ALL_THREE|NOBLE_BEADS) = |rror|RUN" | sed 's/ · peak.*//'

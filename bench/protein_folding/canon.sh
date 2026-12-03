# CANON hands (v0, 2026-12-02). usage: bash canon.sh <fold.json> [rot90z dx dy dz]
# Prints the fold's family key (smallest of its 48 x 512 twins). With rot90z, the fold is first turned 90 degrees about z
# and slid by (dx, dy, dz): the known-bad that must come back with the SAME key.
A=$(cd "$(dirname "$0")" && pwd); cd "$A"; B=${I13:-$A/../../target/release/i13}; W=$(mktemp -d)
PP=$(python3 - "$@" <<'PY'
import json,sys
c=json.load(open(sys.argv[1]))['coords']
if len(sys.argv)>2 and sys.argv[2]=='rot90z':
    dx,dy,dz=map(int,sys.argv[3:6]); c=[((-y+dx)%8,(x+dy)%8,(z+dz)%8) for x,y,z in c]
print(', '.join(str(x*64+y*8+z) for x,y,z in c)); print(len(c),file=sys.stderr)
PY
)
N=$(python3 -c "import json;print(len(json.load(open('$1'))['coords']))")
{ echo "I N <- $N"; echo "I P <- [$PP]"; cat canon.i13; } > $W/c.i13
$B run $W/c.i13 2>&1 | grep -E "^(SYMMETRIES|SELF_SYMMETRIES|KEY_A|KEY_B) = |rror|step" | paste -sd' '

# GEOMETRY FLOOR hands (v0, 2026-12-04). usage: bash geometry_floor.sh SEQ   (open lattice only)
A=$(cd "$(dirname "$0")" && pwd); cd "$A"; B=${I13:-$A/../../target/release/i13}; W=$(mktemp -d)
python3 -c "import sys;S=sys.argv[1];print('I N <- %d\nI H <- [%s]'%(len(S),', '.join('1' if c=='H' else '0' for c in S)))" "$1" > $W/g.i13
cat geometry_floor.i13 >> $W/g.i13
$B run $W/g.i13 2>&1 | grep -E "^(NH|BHH|PARITY_CEILING|SKIN_FLOOR|GEOMETRY_CEILING|BEST_AT_MOST) = |rror" | tr '\n' ' '; echo

# SHORTAGE hands (v0, 2026-12-04). usage: bash shortage.sh SEQ   (H/P string)
A=$(cd "$(dirname "$0")" && pwd); cd "$A"; B=${I13:-$A/../../target/release/i13}; W=$(mktemp -d)
python3 -c "import sys;S=sys.argv[1];print('I N <- %d\nI H <- [%s]'%(len(S),', '.join('1' if c=='H' else '0' for c in S)))" "$1" > $W/s.i13
cat shortage.i13 >> $W/s.i13
$B run $W/s.i13 2>&1 | grep -E "^(CEILING|SHORTAGE_LB|BEST_AT_MOST) = |rror" | tr '\n' ' '; echo

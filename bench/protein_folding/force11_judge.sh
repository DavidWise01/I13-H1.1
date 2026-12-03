# FORCE11 JUDGE hands (v0, 2026-12-03). usage: bash force10_judge.sh FOLD.json HEX W(a,b,c,d) SPINS|none [precess]
A=$(cd "$(dirname "$0")" && pwd); cd "$A"; B=${I13:-$A/../../target/release/i13}; W=$(mktemp -d)
S=$(python3 -c "import seqhelp;print(seqhelp.chain(1201,300))"); HA=$(echo $S | sed 's/H/1, /g; s/P/0, /g; s/, $//')
CA=$(python3 -c "h='$2';print(', '.join(str(int(h[k:k+2],16)) for k in range(0,len(h),2)))")
PP=$(python3 -c "import json;print(', '.join(str(x*64+y*8+z) for x,y,z in json.load(open('$1'))['coords']))")
if [ "$4" = none ]; then GY=0; SPA=$(python3 -c "print(', '.join(['0']*300))"); else GY=1; SPA=$(echo $4 | sed 's/./&, /g; s/, $//'); fi
{ echo "I N <- 300"; echo "I H <- [$HA]"; echo "I C <- [$CA]"; echo "I P <- [$PP]"; echo "I W <- [$3]"; echo "I GY <- $GY"; echo "I PR <- $( [ "$5" = precess ] && echo 1 || echo 0 )"; echo "I SP <- [$SPA]"; cat force11_referee.i13; } > $W/c.i13
$B run $W/c.i13 2>&1 | grep -E "^(LEGAL|PLAIN_CONTACTS|SCORE|SPIN_ALLOWED_CONTACTS|BONDS_[WXYZ]|KB_SPIN_SAME_AXIS|SAME_SPIN_CONTACTS) = |rror" | paste -sd' '

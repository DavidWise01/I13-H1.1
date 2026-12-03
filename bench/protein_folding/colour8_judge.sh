# COLOUR8 JUDGE hands (v0, 2026-12-03). usage: bash colour8_judge.sh FOLD.json DIGITS   (300-bead seed-1201 chain, L = 8)
A=$(cd "$(dirname "$0")" && pwd); cd "$A"; B=${I13:-$A/../../target/release/i13}; W=$(mktemp -d)
S=$(python3 -c "import seqhelp;print(seqhelp.chain(1201,300))"); HA=$(echo $S | sed 's/H/1, /g; s/P/0, /g; s/, $//')
CA=$(echo $2 | sed 's/./&, /g; s/, $//')
PP=$(python3 -c "import json;print(', '.join(str(x*64+y*8+z) for x,y,z in json.load(open('$1'))['coords']))")
{ echo "I N <- 300"; echo "I H <- [$HA]"; echo "I C <- [$CA]"; echo "I P <- [$PP]"; cat colour8_referee.i13; } > $W/c.i13
$B run $W/c.i13 2>&1 | grep -E "^(LEGAL|COLLISIONS|BROKEN_BONDS|PLAIN_CONTACTS|BIT_SCORE|DIFFER_[0-3]|KB_[A-Z0-9_]+) = |rror" | paste -sd' '

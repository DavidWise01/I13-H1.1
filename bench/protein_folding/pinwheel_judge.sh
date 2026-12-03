# PINWHEEL hands (v0, 2026-12-03). Runs pinwheel_colours.i13 on the 300-bead seed-1201 chain and checks the letter string
# in archive/torus/pinwheel/colours.txt against I-13's checksum. usage: bash pinwheel_judge.sh
A=$(cd "$(dirname "$0")" && pwd); cd "$A"; B=${I13:-$A/../../target/release/i13}; W=$(mktemp -d)
S=$(python3 -c "import seqhelp;print(seqhelp.chain(1201,300))"); HA=$(echo $S | sed 's/H/1, /g; s/P/0, /g; s/, $//')
{ echo "I N <- 300"; echo "I H <- [$HA]"; cat pinwheel_colours.i13; } > $W/p.i13
OUT=$($B run $W/p.i13 2>&1 | grep -E "^[A-Z_]+ = " | grep -v "^T = \|^H = ")
echo "$OUT" | paste -sd' '
HANDS=$(python3 -c "c=open('archive/torus/pinwheel/colours.txt').read().strip();print(sum((i+1)*'PRGB'.index(x) for i,x in enumerate(c)))")
I13S=$(echo "$OUT" | grep COLOUR_CHECKSUM | awk '{print $3}')
[ "$HANDS" = "$I13S" ] && echo "STRING AGREES ($HANDS)" || echo "STRING DISAGREES: hands $HANDS, I-13 $I13S"

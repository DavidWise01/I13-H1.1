# COLOUR LEDGER (v0, 2026-12-03): append-only, hash-chained seals for the colour and force records.
# usage: bash colour_ledger.sh NAME CLAIM FOLD JUDGE_SCRIPT "JUDGE_ARGS" MIRROR_SCHEME "MIRROR_ARGS"
# v0 note: the score is read with a word boundary (\b), so BROKEN_BONDS = 0 is never mistaken for BONDS.
# Seals only if: the fold is legal, the house-language judge's score == CLAIM, the Python mirror's score == CLAIM, the same
# fold is not already sealed, and the known-bad (CLAIM + 1) is refused by the same comparison.
A=$(cd "$(dirname "$0")" && pwd); cd "$A"; LOG=seals/COLOUR_LEDGER.log; touch $LOG
NAME=$1; CLAIM=$2; FOLD=$3; JUDGE=$4; JARGS=$5; MS=$6; MARGS=$7
OUT=$(bash $JUDGE $FOLD $JARGS); J=$(echo "$OUT" | grep -oP '\b(COLOUR_SCORE|BIT_SCORE|BONDS|SCORE) = \K[0-9]+' | head -1); LEG=$(echo "$OUT" | grep -oP 'LEGAL = \K[0-9]')
M=$(python3 ledger_mirror.py $MS $FOLD $MARGS)
H=$(sha256sum $FOLD | cut -c1-16)
[ "$LEG" = 1 ] || { echo "REFUSED $NAME: illegal fold"; exit 1; }
[ "$J" = "$CLAIM" ] || { echo "REFUSED $NAME: judge says $J, claim $CLAIM"; exit 1; }
[ "$M" = "$CLAIM" ] || { echo "REFUSED $NAME: mirror says $M, claim $CLAIM"; exit 1; }
[ "$J" = "$((CLAIM + 1))" ] && { echo "BROKEN: known-bad would pass"; exit 1; }
grep -q " $H " $LOG && { echo "REFUSED $NAME: fold $H already sealed"; exit 1; }
PREV=$(tail -1 $LOG | awk '{print $NF}'); PREV=${PREV:-genesis}
N=$(( $(wc -l < $LOG) + 1 ))
LINE="$N $NAME $CLAIM $H judge=$J mirror=$M"
CH=$(printf '%s %s' "$PREV" "$LINE" | sha256sum | cut -c1-16)
echo "$LINE $CH" >> $LOG; echo "SEALED $LINE chain=$CH"

# THE BOOK v0.2 (2026-12-08: name check for box schemes; v0.1 2026-12-05 ring scheme; v0 2026-12-03): one append-only, hash-chained ledger for every record, plain and coloured.
# usage: bash book.sh NAME CLAIM FOLD JUDGE "JUDGE_ARGS" FIELD SCHEME "MIRROR_ARGS"
# FIELD = the judge's output field holding the score (read with a word boundary). Seals only if the fold is legal, the
# judge and the Python mirror both equal CLAIM, and the fold is not already in the book. Every refusal prints its reason.
A=$(cd "$(dirname "$0")" && pwd); cd "$A"; LOG=seals/BOOK.log
NAME=$1; CLAIM=$2; FOLD=$3; JUDGE=$4; JARGS=$5; FIELD=$6; MS=$7; MARGS=$8
# v0.2: for box schemes (ring), the name must read <shape><LX>x<LY>x<LZ>_<CLAIM>[_tag] with LX LY LZ from MIRROR_ARGS,
# as entries 27-33 do. Checked before the judge runs, so a bad name costs nothing.
if [ "$MS" = ring ]; then set -- $MARGS; PAT="^[a-z]+$1x$2x$3_${CLAIM}(_[a-z0-9]+)?$"
  echo "$NAME" | grep -qE "$PAT" || { echo "REFUSED $NAME: name must match $PAT (box $1x$2x$3, claim $CLAIM)"; exit 1; }; fi
OUT=$(bash $JUDGE $FOLD $JARGS); J=$(echo "$OUT" | grep -oP "\b$FIELD = \K[0-9]+" | head -1); LEG=$(echo "$OUT" | grep -oP '\bLEGAL = \K[0-9]')
M=$(python3 book_mirror_v0p1.py $MS $FOLD $MARGS); H=$(sha256sum $FOLD | cut -c1-16)
[ "$LEG" = 1 ] || { echo "REFUSED $NAME: illegal fold (LEGAL=$LEG)"; exit 1; }
[ "$J" = "$CLAIM" ] || { echo "REFUSED $NAME: judge says $J, claim $CLAIM"; exit 1; }
[ "$M" = "$CLAIM" ] || { echo "REFUSED $NAME: mirror says $M, claim $CLAIM"; exit 1; }
grep -q " $H " $LOG && { echo "REFUSED $NAME: fold $H already in the book"; exit 1; }
PREV=$(tail -1 $LOG | awk '{print $NF}'); N=$(( $(wc -l < $LOG) ))
LINE="$N $NAME $CLAIM $H judge=$J mirror=$M"; CH=$(printf '%s %s' "$PREV" "$LINE" | sha256sum | cut -c1-16)
echo "$LINE $CH" >> $LOG; echo "SEALED $LINE chain=$CH"

# READINGS v0+1 (2026-12-04): house chain rule (genesis chained from the word "genesis"). Was: READINGS (v0, 2026-12-04): seal the four threading readings of a BOOK line's fold, measured by I-13, in their own hash chain.
# usage: bash readings.sh N   (N = BOOK line). Finds the fold whose sha256[:16] the BOOK line names, runs threading.sh on it,
# refuses unless the I-13 derived and direct contact counts agree, then appends to seals/READINGS.log:
#   N NAME fold=SHA16 contacts=C bind_waste=BW other_waste=OW bind_closed=BC/BCL closed=CL/NEED CHAIN16
# CHAIN16 = sha256(previous CHAIN16 + " " + line)[:16]; the genesis line is written once.
A=$(cd "$(dirname "$0")" && pwd); cd "$A"; LOG=seals/READINGS_V0P1.log; BOOK=seals/BOOK.log
[ -f $LOG ] || { G="0 GENESIS book_head=$(tail -1 $BOOK | awk '{print $NF}')"; echo "$G $(printf 'genesis %s' "$G" | sha256sum | cut -c1-16)" > $LOG; }
L=$(awk -v n="$1" '$1==n' $BOOK); [ -n "$L" ] || { echo "REFUSED: no BOOK line $1"; exit 1; }
NAME=$(echo "$L" | awk '{print $2}'); H=$(echo "$L" | awk '{print $4}')
grep -q "^$1 " $LOG && { echo "REFUSED: line $1 already read"; exit 1; }
F=$(for f in $(find archive -name '*.json'); do [ "$(sha256sum $f | cut -c1-16)" = "$H" ] && { echo $f; break; }; done)
[ -n "$F" ] || { echo "REFUSED $1 $NAME: no archived fold with sha $H"; exit 1; }
O=$(bash threading.sh $F); g(){ echo "$O" | grep -oP "\b$1 = \K-?[0-9]+" | head -1; }
[ "$(g CONTACTS_AGREE)" = 1 ] || { echo "REFUSED $1 $NAME: derived and direct contacts disagree"; exit 1; }
LINE="$1 $NAME fold=$H contacts=$(g DIRECT_CONTACTS) bind_waste=$(g BIND_WASTE) other_waste=$(g OTHER_WASTE) bind_closed=$(g BIND_CLOSED)/$(g BIND_CLOSABLE) closed=$(g CLOSED)/$(g NEED_CLOSED_AT_LEAST)"
PREV=$(tail -1 $LOG | awk '{print $NF}'); CH=$(printf '%s %s' "$PREV" "$LINE" | sha256sum | cut -c1-16)
echo "$LINE $CH" >> $LOG; echo "READ $LINE chain=$CH"

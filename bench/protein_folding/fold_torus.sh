# FOLD ON THE TORUS (v0). usage: bash fold_torus.sh <side L> <H/P string> [runner seconds=3] [seed=1]
# runner --torus L (Rust) ~~> torus referee (I-13) re-judges ~~> torus bounder (I-13) ceiling; equal = PROVEN best on that torus.
# A logic benchmark on the HP lattice model, not a physical protein model.
PF=$(cd "$(dirname "$0")" && pwd); B=${I13:-$PF/../../target/release/i13}; R=$PF/searcher/target/release/hp-searcher
L=$1; SEQ=$2; SECS=${3:-3}; SEED=${4:-1}; n=${#SEQ}; W=${WORK:-/tmp/fold_torus}; mkdir -p $W
$R $SECS $SEED $W/fold.json --seq $SEQ --torus $L 2>/dev/null >/dev/null || { echo "runner refused (n=$n, L=$L)"; exit 1; }
CLAIM=$(grep -o '"energy":-*[0-9]*' $W/fold.json | cut -d: -f2)
HA=$(echo $SEQ | sed 's/H/1, /g; s/P/0, /g; s/, $//'); PK=$(sed 's/.*\[\(.*\)\])$/\1/' $W/fold.line)
{ echo "I L <- $L"; echo "I N <- $n"; echo "I H <- [$HA]"; echo "I P <- [$PK]"; cat $PF/torus_referee.i13; } > $W/judge.i13
J=$($B run $W/judge.i13 2>&1); jv(){ echo "$J" | grep -E "^$1 = " | awk '{print $3}'; }
{ sed '/^I N1C <-/,$d' $PF/bounder.i13; echo "I TL <- $L"; echo "I HSEQ <- [$HA]"; echo "I TN <- $n"; cat $PF/torus_bounder.i13 $PF/torus_bounder_v0p1.i13; } > $W/bound.i13
BO=$($B run $W/bound.i13 2>&1); CE=$(echo "$BO" | grep "^TORUS_CEILING_V1 = " | awk '{print $3}'); OC=$(echo "$BO" | grep '^OPEN_CEILING = ' | awk '{print $3}')
C2=$(jv CONTACTS)
# v0+1: the second referee re-judges independently; the fold is signed only when both judges agree
{ echo "I L <- $L"; echo "I N <- $n"; echo "I H <- [$HA]"; echo "I P <- [$PK]"; echo "I CLAIM <- $CLAIM"; echo "I REF_VALID <- $(jv VALID)"; echo "I REF_ENERGY <- $((0 - C2))"; cat $PF/torus_second_referee.i13; } > $W/judge2.i13
J2=$($B run $W/judge2.i13 2>&1); kv(){ echo "$J2" | grep -E "^$1 = " | awk '{print $3}'; }
V=REFUSED; [ "$(jv VALID)" = "1" ] && [ "$((0 - C2))" = "$CLAIM" ] && [ "$(kv VERDICT2)" = "1" ] && [ "$(kv AGREE)" = "1" ] && V="SIGNED x2"
[ "$(kv AGREE)" = "1" ] || V="JUDGES DISAGREE"
GAP=$((CE - C2)); [ $GAP -eq 0 ] && P=PROVEN-BEST || P="gap $GAP"
echo "L=$L n=$n  runner $CLAIM  torus-referee $V ($C2, $(jv SEAM_CONTACTS) across seams)  torus ceiling -$CE (open-box ceiling -$OC)  $P"

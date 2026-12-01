# FOLD ANY CHAIN (v0). usage: bash fold_any.sh <H/P string> [runner seconds=3] [seed=1]
# runner (Rust) proposes  ~~>  second referee (I-13) re-judges legality and energy  ~~>  bounder (I-13) gives the ceiling
# If the refereed score equals the ceiling, the fold is PROVEN best: nothing anywhere can beat it.
# A logic benchmark on the HP lattice model, not a physical protein model.
PF=$(cd "$(dirname "$0")" && pwd); B=${I13:-$PF/../../target/release/i13}; R=$PF/searcher/target/release/hp-searcher
SEQ=$1; SECS=${2:-3}; SEED=${3:-1}; n=${#SEQ}; W=${WORK:-/tmp/fold_any}; mkdir -p $W
$R $SECS $SEED $W/fold.json --seq $SEQ 2>/dev/null >/dev/null
CLAIM=$(grep -o '"energy":-*[0-9]*' $W/fold.json | cut -d: -f2)
HA=$(echo $SEQ | sed 's/H/1, /g; s/P/0, /g; s/, $//')
PK=$(sed 's/.*\[\(.*\)\])$/\1/' $W/fold.line)
{ echo "I HSEQ <- [$HA]"; echo "I P <- [$PK]"; echo "I CLAIM <- $CLAIM"; echo "I REF_VALID <- 1"; echo "I REF_ENERGY <- $CLAIM"
  awk -v n=$n '/^I N <- 731/{print "I N <- " n; next} /^def hydro\(I i\)/{print "def hydro(I i) {\n    -> HSEQ[i]\n}"; skip=1; next} skip&&/^}/{skip=0; next} !skip' $PF/second_referee.i13
} > $W/judge.i13
J=$($B run $W/judge.i13 2>&1); jv(){ echo "$J" | grep -E "^$1 = " | awk '{print $3}'; }
{ sed '/^I N1C <-/,$d' $PF/bounder.i13; echo "I HSEQ <- [$HA]"; echo "I C <- ceilings(counts_array([0, 0, 0, 0, 0], HSEQ, 0, $n, 0))"; echo "I CEILING <- C[0]"; } > $W/bound.i13
CE=$($B run $W/bound.i13 2>&1 | grep '^CEILING = ' | awk '{print $3}')
E2=$(jv ENERGY2); GAP=$((CE + E2)); [ "$(jv VERDICT2)" = "1" ] && V=SIGNED || V=REFUSED; [ $GAP -eq 0 ] && P=PROVEN-BEST || P="gap $GAP"
echo "n=$n  runner $CLAIM  second-referee $V (energy $E2)  ceiling -$CE  $P"

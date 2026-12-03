# LEGS v0+5 (2026-12-02): FAMILY CHECK at the door. Before staging, the new fold is named by canon.sh (smallest of its
# 48 x 512 twins); a name already in archive/torus/families.txt is REFUSED as a twin (exit 3), nothing staged. A filed fold
# appends its name. Note: while only strict gains file, a twin of a filed record cannot be a gain, so this guards the
# ledger against tampering and future rule changes rather than catching an ordinary run. Earlier legs frozen.
# LEGS v0+4 (2026-12-02): REFUSE, not just shout. The seal is written to a STAGED copy of the log; the confluence check
# (confluence_v0p4.sh) reads the staged copy; only CONFLUENCE = 1 moves the staged log, volume and best fold into place.
# Anything else prints REFUSED and leaves the real log and archive exactly as they were. Earlier legs frozen.
# LEGS v0+3 (2026-12-02): the in-filing check is confluence_v0p3.sh. Earlier legs frozen.
# LEGS v0+2 (2026-12-02), beside v0 and v0+1 (frozen): EXTRA defaults to --quad, and every filing is followed by the
# confluence check (confluence_v0p2.sh); a filing whose CONFLUENCE is not 1 is announced as a FAULT.
# LEGS v0+1 (2026-12-02), appended beside legs.sh (v0, frozen). Adds: EXTRA="--quad" passes runner options; LEGS_DIR=dir
# files legs already run (dir/l<seed>.json) instead of running them again. Everything after the legs is unchanged.
# LEGS (v0, 2026-12-02): one patience round as one call.
# usage: bash legs.sh <start.json> <seconds> <seed> <seed> ...      (300-bead seed-1201 chain, L = 8, RUN2 ledger)
# Runs one leg per seed from <start.json>. If the best leg beats the start, it is filed by archivist v0+1 on the RUN2
# ledger (header = the last sealed line), sealed by publish.sh, then judged by Patricia, the second referee and a
# Python mirror, with a known-bad claim (one point too many) that Patricia must refuse, and a skin audit.
# Prints one ROUND line. Writes nothing to the archive unless all three judges agree and the known-bad is refused.
A=$(cd "$(dirname "$0")" && pwd); EXTRA=${EXTRA---quad}; cd "$A"; B=${I13:-$A/../../target/release/i13}; W=$(mktemp -d)
LOG=seals/TORUS_L8_N300_RUN2.log; START=$1; SECS=$2; shift 2
S=$(python3 -c "import seqhelp;print(seqhelp.chain(1201,300))"); HA=$(echo $S | sed 's/H/1, /g; s/P/0, /g; s/, $//')
E0=$(python3 -c "import json;print(json.load(open('$START'))['energy'])"); best=$E0; bs=""; res=""
for sd in "$@"; do if [ -n "$LEGS_DIR" ]; then cp $LEGS_DIR/l$sd.json $LEGS_DIR/l$sd.line $W/; else ./searcher/target/release/hp-searcher $SECS $sd $W/l$sd.json --from $START --seq $S --torus 8 $EXTRA 2>/dev/null >/dev/null; fi
  e=$(python3 -c "import json;print(json.load(open('$W/l$sd.json'))['energy'])"); res="$res $e"
  [ "$e" -lt "$best" ] && { best=$e; bs=$sd; }; done
echo "LEGS from $E0, ${SECS}s:$res"
[ -z "$bs" ] && { echo "ROUND: no gain"; exit 0; }
F=$W/l$bs.json; PP=$(python3 -c "import json;print(', '.join(str(x*64+y*8+z) for x,y,z in json.load(open('$F'))['coords']))")
python3 gen_referee_any.py $F $W/p.i13 --seq $S --torus 8 >/dev/null; PV=$($B run $W/p.i13 2>&1 | grep -E '^(ENERGY|VERDICT) =' | awk '{print $3}' | tr '\n' ' ')
python3 gen_referee_any.py $F $W/k.i13 --seq $S --torus 8 --claim $((best-1)) >/dev/null; KB=$($B run $W/k.i13 2>&1 | grep '^VERDICT =' | awk '{print $3}')
{ echo "I L <- 8"; echo "I N <- 300"; echo "I H <- [$HA]"; echo "I P <- [$PP]"; echo "I CLAIM <- $best"; echo "I REF_VALID <- 1"; echo "I REF_ENERGY <- $best"; cat torus_second_referee.i13; } > $W/s.i13
SR=$($B run $W/s.i13 2>&1 | grep -E '^(ENERGY2|AGREE) =' | awk '{print $3}' | tr '\n' ' ')
PY=$(python3 - $F $S <<'PYE'
import json,sys; c=[tuple(p) for p in json.load(open(sys.argv[1]))['coords']]; s=sys.argv[2]; L=8
ok=len(set(c))==300 and all(sum(min((a-b)%L,(b-a)%L) for a,b in zip(c[i],c[i+1]))==1 for i in range(299))
pos={p:i for i,p in enumerate(c)}; e=0
for i,p in enumerate(c):
  if s[i]!='H': continue
  for d in [(1,0,0),(0,1,0),(0,0,1)]:
    j=pos.get(tuple((p[k]+d[k])%L for k in range(3)))
    if j is not None and s[j]=='H' and abs(i-j)>1: e-=1
print(int(ok), e)
PYE
)
echo "JUDGES Patricia [$PV] second [$SR] python [$PY] known-bad($((best-1))) verdict $KB"
[ "$PV" = "$best 1 " ] && [ "$SR" = "$best 1 " ] && [ "$PY" = "1 $best" ] && [ "$KB" = "0" ] || { echo "ROUND: JUDGES DISAGREE, nothing filed"; exit 1; }
FAM=archive/torus/families.txt; touch $FAM
NAME=$(bash canon.sh $F 2>/dev/null | grep -o 'KEY_A = [0-9]* KEY_B = [0-9]*' | awk '{print $3" "$6}')
[ -z "$NAME" ] && { echo "REFUSED: the fold could not be named"; exit 3; }
if grep -q "^$NAME " $FAM; then echo "REFUSED: TWIN of $(grep "^$NAME " $FAM | cut -d' ' -f3-) (family $NAME); nothing staged"; exit 3; fi
echo "FAMILY $NAME: new"
last=$(tail -1 $LOG); n=$(( $(wc -l < $LOG) + 1 )); HD=$(echo "$last" | cut -d' ' -f2-17 | sed 's/ /, /g')
STG=$W/stage; mkdir -p $STG; cp $LOG $STG/log
{ echo "I L <- 8"; echo "I N <- 300"; echo "I H <- [$HA]"; sed '/^I LEDGER <- \[0, 0, 0/d' torus_archivist_v0p1.i13; echo "I LEDGER <- [$HD]"; cat $W/l$bs.json.line 2>/dev/null || cat $W/l$bs.line; echo; cat archivist_close.i13; } > $STG/run2_vol$n.i13
SEALS=$STG/log bash publish.sh $STG/run2_vol$n.i13 | tr '\n' ' '; echo
cp $F $STG/best_${best#-}.json
C=$(SEALS_LOG=$STG/log bash confluence_v0p4.sh $STG/best_${best#-}.json $STG/run2_vol$n.i13 $W | tr ' ' '\n' | paste -d' ' - - - | grep -E "^(SEALED_E|RUN_CLAIM|BALANCE_FAULTS|CONFLUENCE|CENTRE_LAID_IT|CENTRE_LAID_LEVEL2|CENTRE_REACHES_ALL|GAP) " | paste -sd' ')
echo "CONFLUENCE CHECK (staged): $C"
if echo "$C" | grep -q "CONFLUENCE = 1"; then
  mv $STG/log $LOG; mv $STG/run2_vol$n.i13 archive/torus/; mv $STG/best_${best#-}.json archive/torus/; echo "$NAME $best best_${best#-}.json" >> $FAM
  { echo "I L <- 8"; echo "I N <- 300"; echo "I H <- [$HA]"; echo "I P <- [$PP]"; cat surface_audit.i13; } > $W/a.i13
  echo "SKIN $($B run $W/a.i13 2>&1 | grep -E '^(CONTACTS|LOOSE_P_FACES|EMPTY_FACES|UNFLOORED_SKIN|IDENTITY_OK) =' | awk '{print $1"="$3}' | tr '\n' ' ')"
  echo "ROUND: gain $E0 -> $best (seed $bs), SEALED line $n, filed as best_${best#-}.json"
else
  echo "REFUSED: the staged filing does not balance; real log ($(wc -l < $LOG) lines) and archive untouched"; exit 2
fi

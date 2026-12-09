#!/bin/bash
# well 56: COOLFROM=last|best|away (away: best snapshot >= AWAYD beads from the start, via snapsel.py); SAMEAS=dir copies cool+warm when the chosen snapshot is the same file-for-file (determinism).
# well 55: COOLFROM=best|last per trip; HOT_T per trip; REUSE=dir copies an earlier identical hot leg (same start, seed, tries). Restart-safe at two levels. Each leg has its own done marker; an interrupted leg resumes from its checkpoint (--ckpt).
cd /home/claude/i13-h1.1/bench/protein_folding
S=$(python3 -c "import seqhelp;print(seqhelp.chain(1201,300))"); R0=searcher/target/release/hp-searcher; W=archive/ring/w56; mkdir -p $W
R(){ taskset -c ${CORE:?lane core not set} $R0 "$@"; }
score(){ python3 book_mirror_v0p1.py ring $1 32 4 4 300; }
bestof(){ b=0; bf=; for f in "$@"; do [ -f $f ] || continue; c=$(score $f); [ "$c" != ILLEGAL ] && [ $c -gt $b ] && b=$c && bf=$f; done; echo $bf; }
fam(){ python3 archive/ring/famlabel.py label $1; }
C="--seq $S --torus3 32 4 4 --quad --bigloops --ckpt 100000000"
trip(){ d=$W/$1; start=$2; seed=$3; [ -f $d/done ] && return; mkdir -p $d/snaps
  [ -f $d/log.txt ] || echo "TRIP-LOG: start $start family $(fam $start)" > $d/log.txt
  if [ -n "$REUSE" ] && [ ! -f $d/hot.done ]; then [ -f $REUSE/hot.done ] || [ -f $REUSE/done ] || { echo "TRIP-LOG: waiting: $REUSE has no finished hot leg" >> $d/log.txt; return; }
    cp -r $REUSE/snaps $REUSE/hot.json $d/; echo "TRIP-LOG: hot leg reused from $REUSE (same start, seed and tries: a rerun would be identical)" >> $d/log.txt; touch $d/hot.done; fi
  [ -f $d/hot.done ] || { R 600 $seed $d/hot.json $C --from $start --thi 0.28 --tlo 0.28 --cycles 1 --snap 20 $d/snaps --tries ${HOT_T:-300000000} >> $d/log.txt 2>&1 && touch $d/hot.done; }
  [ -f $d/hot.done ] || return
  last=$(ls $d/snaps/snap*.json 2>/dev/null | sort -V | tail -1)
  if [ -z "$last" ]; then echo "TRIP-LOG: NO SNAPSHOT - trip stopped, nothing cooled" >> $d/log.txt; touch $d/done; return; fi
  if [ ! -f $d/hotlog.done ]; then all=$(for f in $(ls $d/snaps/snap*.json | sort -V); do score $f; done | tr '\n' ' ')
    echo "TRIP-LOG: hot snapshot scores in order: $all" >> $d/log.txt
    echo "TRIP-LOG: hot leg lowest snapshot score $(echo $all | tr ' ' '\n' | sort -n | head -1)" >> $d/log.txt
    echo "TRIP-LOG: last snapshot $last (score $(score $last))" >> $d/log.txt
    sel=$(python3 archive/ring/snapsel.py $start $d/snaps ${COOLFROM:-best} ${AWAYD:-50}); set -- $sel
    echo "TRIP-LOG: COOLFROM=${COOLFROM:-best}$([ "${COOLFROM:-best}" = away ] && echo " (>= ${AWAYD:-50} beads)")" >> $d/log.txt
    echo "TRIP-LOG: cooled from $1 (score $2; $3 beads from the start; $4)" >> $d/log.txt; echo $1 > $d/coolfrom; touch $d/hotlog.done; fi
  if [ -n "$SAMEAS" ] && [ ! -f $d/warm.done ] && [ -f $SAMEAS/done ] && [ "$(basename $(cat $d/coolfrom))" = "$(basename $(cat $SAMEAS/coolfrom))" ] && cmp -s $(cat $d/coolfrom) $(cat $SAMEAS/coolfrom); then
    cp $SAMEAS/cool*.json $SAMEAS/warm*.json $d/; touch $d/cool.done $d/warm.done $d/coollog.done
    echo "TRIP-LOG: same snapshot as $SAMEAS, same seeds: cool and warm copied (a rerun would be identical)" >> $d/log.txt; fi
  [ -f $d/cool.done ] || { R 120 $((seed+1)) $d/cool.json $C --from $(cat $d/coolfrom) --thi 0.1 --tlo 0.02 --cycles 1 --tries ${COOL_T:-120000000} >> $d/log.txt 2>&1 && touch $d/cool.done; }
  [ -f $d/cool.done ] || return
  b=$(bestof $d/cool*.json); [ -f $d/coollog.done ] || { echo "TRIP-LOG: warmed from $b (score $(score $b))" >> $d/log.txt; touch $d/coollog.done; }
  [ -f $d/warm.done ] || { R 900 $((seed+2)) $d/warm.json $C --from $b --thi 0.4 --tries ${WARM_T:-900000000} >> $d/log.txt 2>&1 && touch $d/warm.done; }
  [ -f $d/warm.done ] || return
  e=$(bestof $d/warm*.json); echo "TRIP-LOG: end $e family $(fam $e)" >> $d/log.txt; touch $d/done; }
[ -n "$TESTONLY" ] && { CORE=${CORE:-0}; W=$WDIR; mkdir -p $W; trip $TESTONLY $TESTSTART $TESTSEED; exit; }
R7=archive/ring/best_ring32_270.json; O54=archive/ring/w54; O55=archive/ring/w55
J=archive/ring/plateau268/w55/sp_s269d_warm.json; E9=archive/ring/plateau269/p269_w54_s269d.json; F7=archive/ring/plateau267/w54/n268f_warm.json; G7=archive/ring/plateau267/w54/n268g_warm.json
O9=archive/ring/plateau269/p269_w52_s269c_b.json; OF=archive/ring/plateau268/w52/e268a_a_warm.json; OG=archive/ring/plateau268/w52/f268e_warm.json; OE=archive/ring/plateau267/w52/s269c_a_warm.json
# (A) four new starts at 300M: BEST runs the hot leg; LAST reuses it. With wells 54/55 this makes 8 trips per arm.
# (B) the 270 with COOLFROM=away (>= 50 beads, the family linkage): r270a/b reuse well 55's hot legs; two new 270 trips (best + away share hot legs).
# (C) 200M hot, best snapshot, the four old starts and seeds.
( CORE=0; trip bJ $J 1900000; COOLFROM=last REUSE=$W/bJ trip lJ $J 1900000; trip bE $E9 1910000; COOLFROM=last REUSE=$W/bE trip lE $E9 1910000
  COOLFROM=away REUSE=$O55/r270a SAMEAS=$O55/r270a trip a270a $R7 1800000; trip b270c $R7 1820000; COOLFROM=away REUSE=$W/b270c SAMEAS=$W/b270c trip a270c $R7 1820000
  HOT_T=200000000 trip h200_s269d $O9 1700000; HOT_T=200000000 trip h200_n268g $OG 1720000 ) &
( CORE=1; trip bF $F7 1920000; COOLFROM=last REUSE=$W/bF trip lF $F7 1920000; trip bG $G7 1930000; COOLFROM=last REUSE=$W/bG trip lG $G7 1930000
  COOLFROM=away REUSE=$O55/r270b SAMEAS=$O55/r270b trip a270b $R7 1810000; trip b270d $R7 1830000; COOLFROM=away REUSE=$W/b270d SAMEAS=$W/b270d trip a270d $R7 1830000
  HOT_T=200000000 trip h200_n268f $OF 1710000; HOT_T=200000000 trip h200_n267e $OE 1730000 ) &
wait; echo DONE

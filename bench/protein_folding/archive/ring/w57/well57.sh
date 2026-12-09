#!/bin/bash
# well 57: same trip() as well 56.
# well 56: COOLFROM=last|best|away (away: best snapshot >= AWAYD beads from the start, via snapsel.py); SAMEAS=dir copies cool+warm when the chosen snapshot is the same file-for-file (determinism).
# well 55: COOLFROM=best|last per trip; HOT_T per trip; REUSE=dir copies an earlier identical hot leg (same start, seed, tries). Restart-safe at two levels. Each leg has its own done marker; an interrupted leg resumes from its checkpoint (--ckpt).
cd /home/claude/i13-h1.1/bench/protein_folding
S=$(python3 -c "import seqhelp;print(seqhelp.chain(1201,300))"); R0=searcher/target/release/hp-searcher; W=archive/ring/w57; mkdir -p $W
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
P9=archive/ring/plateau269; J=archive/ring/plateau268/w55/sp_s269d_warm.json; E9=$P9/p269_w54_s269d.json; F7=archive/ring/plateau267/w54/n268f_warm.json; G7=archive/ring/plateau267/w54/n268g_warm.json
# (1) the new 269 families: 269-F x2, 269-G x2 (two different folds), 200M hot, best snapshot
# (2) 200M on well 56's four new starts, same seeds as their 300M trips (bJ bE bF bG), for a paired 8-start comparison
# (3) the three far-side 270 trips, warm leg rerun at 1.8B tries (dirs pre-made: hot, snapshots and cool copied)
( CORE=0; HOT_T=200000000 trip sF_a $P9/p269_w56_a270a.json 2000000; HOT_T=200000000 trip sG_c $P9/p269_w56_a270c.json 2020000
  HOT_T=200000000 trip h200_J $J 1900000; HOT_T=200000000 trip h200_E $E9 1910000; HOT_T=200000000 trip h200_G $G7 1930000
  WARM_T=1800000000 trip lw_a270a archive/ring/best_ring32_270.json 1800000 ) &
( CORE=1; HOT_T=200000000 trip sF_b $P9/p269_w56_a270a.json 2010000; HOT_T=200000000 trip sG_d $P9/p269_w56_a270d.json 2030000
  HOT_T=200000000 trip h200_F $F7 1920000
  WARM_T=1800000000 trip lw_a270c archive/ring/best_ring32_270.json 1820000; WARM_T=1800000000 trip lw_a270d archive/ring/best_ring32_270.json 1830000 ) &
wait; echo DONE

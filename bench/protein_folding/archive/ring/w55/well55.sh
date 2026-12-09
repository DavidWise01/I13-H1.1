#!/bin/bash
# well 55: COOLFROM=best|last per trip; HOT_T per trip; REUSE=dir copies an earlier identical hot leg (same start, seed, tries). Restart-safe at two levels. Each leg has its own done marker; an interrupted leg resumes from its checkpoint (--ckpt).
cd /home/claude/i13-h1.1/bench/protein_folding
S=$(python3 -c "import seqhelp;print(seqhelp.chain(1201,300))"); R0=searcher/target/release/hp-searcher; W=archive/ring/w55; mkdir -p $W
R(){ taskset -c ${CORE:?lane core not set} $R0 "$@"; }
score(){ python3 book_mirror_v0p1.py ring $1 32 4 4 300; }
bestof(){ b=0; bf=; for f in "$@"; do [ -f $f ] || continue; c=$(score $f); [ "$c" != ILLEGAL ] && [ $c -gt $b ] && b=$c && bf=$f; done; echo $bf; }
fam(){ python3 archive/ring/famlabel.py label $1; }
C="--seq $S --torus3 32 4 4 --quad --bigloops --ckpt 100000000"
trip(){ d=$W/$1; start=$2; seed=$3; [ -f $d/done ] && return; mkdir -p $d/snaps
  [ -f $d/log.txt ] || echo "TRIP-LOG: start $start family $(fam $start)" > $d/log.txt
  if [ -n "$REUSE" ] && [ ! -f $d/hot.done ]; then cp -r $REUSE/snaps $REUSE/hot.json $d/; echo "TRIP-LOG: hot leg reused from $REUSE (same start, seed and tries: a rerun would be identical)" >> $d/log.txt; touch $d/hot.done; fi
  [ -f $d/hot.done ] || { R 600 $seed $d/hot.json $C --from $start --thi 0.28 --tlo 0.28 --cycles 1 --snap 20 $d/snaps --tries ${HOT_T:-300000000} >> $d/log.txt 2>&1 && touch $d/hot.done; }
  [ -f $d/hot.done ] || return
  last=$(ls $d/snaps/snap*.json 2>/dev/null | sort -V | tail -1)
  # v54: cool from the best snapshot; among ties the latest (sort -V order, best score kept on >=)
  bs=-1; for f in $(ls $d/snaps/snap*.json 2>/dev/null | sort -V); do c=$(score $f); [ "$c" != ILLEGAL ] && [ $c -ge $bs ] && bs=$c && best=$f; done
  if [ -z "$last" ]; then echo "TRIP-LOG: NO SNAPSHOT - trip stopped, nothing cooled" >> $d/log.txt; touch $d/done; return; fi
  if [ ! -f $d/hotlog.done ]; then all=$(for f in $(ls $d/snaps/snap*.json | sort -V); do score $f; done | tr '\n' ' ')
    echo "TRIP-LOG: hot snapshot scores in order: $all" >> $d/log.txt
    echo "TRIP-LOG: hot leg lowest snapshot score $(echo $all | tr ' ' '\n' | sort -n | head -1)" >> $d/log.txt
    echo "TRIP-LOG: last snapshot $last (score $(score $last))" >> $d/log.txt
    echo "TRIP-LOG: cooled from $best (score $bs; best snapshot, latest among ties)" >> $d/log.txt; if [ "${COOLFROM:-best}" = last ]; then echo "TRIP-LOG: COOLFROM=last: cooling from the last snapshot instead" >> $d/log.txt; echo "TRIP-LOG: cooled from $last (score $(score $last); last snapshot)" >> $d/log.txt; echo $last > $d/coolfrom; else echo $best > $d/coolfrom; fi; touch $d/hotlog.done; fi
  [ -f $d/cool.done ] || { R 120 $((seed+1)) $d/cool.json $C --from $(cat $d/coolfrom) --thi 0.1 --tlo 0.02 --cycles 1 --tries ${COOL_T:-120000000} >> $d/log.txt 2>&1 && touch $d/cool.done; }
  [ -f $d/cool.done ] || return
  b=$(bestof $d/cool*.json); [ -f $d/coollog.done ] || { echo "TRIP-LOG: warmed from $b (score $(score $b))" >> $d/log.txt; touch $d/coollog.done; }
  [ -f $d/warm.done ] || { R 900 $((seed+2)) $d/warm.json $C --from $b --thi 0.4 --tries ${WARM_T:-900000000} >> $d/log.txt 2>&1 && touch $d/warm.done; }
  [ -f $d/warm.done ] || return
  e=$(bestof $d/warm*.json); echo "TRIP-LOG: end $e family $(fam $e)" >> $d/log.txt; touch $d/done; }
[ -n "$TESTONLY" ] && { CORE=${CORE:-0}; W=$WDIR; mkdir -p $W; trip $TESTONLY $TESTSTART $TESTSEED; exit; }
P9=archive/ring/plateau269; P8=archive/ring/plateau268/w52; P7=archive/ring/plateau267/w52; O=archive/ring/w54; R7=archive/ring/best_ring32_270.json
# split: well 54's hot legs reused, cooled from the LAST snapshot (same cool and warm seeds as well 54)
# h150: 150M hot, best snapshot, well 53/54 starts and seeds; r270: the 270 itself, 300M hot, best snapshot
( CORE=0; COOLFROM=last REUSE=$O/s269d trip sp_s269d $P9/p269_w52_s269c_b.json 1700000; COOLFROM=last REUSE=$O/n268g trip sp_n268g $P8/f268e_warm.json 1720000
  HOT_T=150000000 trip h150_s269d $P9/p269_w52_s269c_b.json 1700000; HOT_T=150000000 trip h150_n268g $P8/f268e_warm.json 1720000; trip r270a $R7 1800000 ) &
( CORE=1; COOLFROM=last REUSE=$O/n268f trip sp_n268f $P8/e268a_a_warm.json 1710000; COOLFROM=last REUSE=$O/n267e trip sp_n267e $P7/s269c_a_warm.json 1730000
  HOT_T=150000000 trip h150_n268f $P8/e268a_a_warm.json 1710000; HOT_T=150000000 trip h150_n267e $P7/s269c_a_warm.json 1730000; trip r270b $R7 1810000 ) &
wait; echo DONE

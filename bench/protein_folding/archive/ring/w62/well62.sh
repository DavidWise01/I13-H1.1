#!/bin/bash
# well 62: TURNS=P adds --turns P to every leg (his four turns as a runner move); NOWARM=1 ends the trip after the cool leg.
# well 60: HOT_HEAT sets the hot leg heat (default 0.28); R() writes each leg's exact command line into the log.
# well 59: FREEZE="LO HI" adds --freeze LO HI to every leg (only those beads may move).
# well 58: start line now carries the seed; COOLHI sets the cool leg's starting heat (default 0.1).
# well 57: same trip() as well 56.
# well 56: COOLFROM=last|best|away (away: best snapshot >= AWAYD beads from the start, via snapsel.py); SAMEAS=dir copies cool+warm when the chosen snapshot is the same file-for-file (determinism).
# well 55: COOLFROM=best|last per trip; HOT_T per trip; REUSE=dir copies an earlier identical hot leg (same start, seed, tries). Restart-safe at two levels. Each leg has its own done marker; an interrupted leg resumes from its checkpoint (--ckpt).
cd /home/claude/i13-h1.1/bench/protein_folding
S=$(python3 -c "import seqhelp;print(seqhelp.chain(1201,300))"); R0=searcher/target/release/hp-searcher; W=archive/ring/w62; mkdir -p $W
R(){ echo "TRIP-LOG: cmd taskset -c ${CORE:?lane core not set} $R0 $* ${FREEZE:+--freeze $FREEZE} ${TURNS:+--turns $TURNS}"; taskset -c ${CORE:?lane core not set} $R0 "$@" ${FREEZE:+--freeze $FREEZE} ${TURNS:+--turns $TURNS}; }  # v59: FREEZE read at call time (v0 of this script read it once at start and never applied it)
score(){ python3 book_mirror_v0p1.py ring $1 32 4 4 300; }
bestof(){ b=0; bf=; for f in "$@"; do [ -f $f ] || continue; c=$(score $f); [ "$c" != ILLEGAL ] && [ $c -gt $b ] && b=$c && bf=$f; done; echo $bf; }
fam(){ python3 archive/ring/famlabel.py label $1; }
C="--seq $S --torus3 32 4 4 --quad --bigloops --ckpt 100000000"
trip(){ d=$W/$1; start=$2; seed=$3; [ -f $d/done ] && return; mkdir -p $d/snaps
  [ -f $d/log.txt ] || echo "TRIP-LOG: start $start family $(fam $start) seed $seed" > $d/log.txt
  if [ -n "$REUSE" ] && [ ! -f $d/hot.done ]; then [ -f $REUSE/hot.done ] || [ -f $REUSE/done ] || { echo "TRIP-LOG: waiting: $REUSE has no finished hot leg" >> $d/log.txt; return; }
    cp -r $REUSE/snaps $REUSE/hot.json $d/; echo "TRIP-LOG: hot leg reused from $REUSE (same start, seed and tries: a rerun would be identical)" >> $d/log.txt; touch $d/hot.done; fi
  [ -f $d/hot.done ] || { R 600 $seed $d/hot.json $C --from $start --thi ${HOT_HEAT:-0.28} --tlo ${HOT_HEAT:-0.28} --cycles 1 --snap 20 $d/snaps --tries ${HOT_T:-300000000} >> $d/log.txt 2>&1 && touch $d/hot.done; }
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
  [ -f $d/coolheat.logged ] || { echo "TRIP-LOG: cool leg heat ${COOLHI:-0.1} -> 0.02" >> $d/log.txt; touch $d/coolheat.logged; }
  [ -f $d/cool.done ] || { R 120 $((seed+1)) $d/cool.json $C --from $(cat $d/coolfrom) --thi ${COOLHI:-0.1} --tlo 0.02 --cycles 1 --tries ${COOL_T:-120000000} >> $d/log.txt 2>&1 && touch $d/cool.done; }
  [ -f $d/cool.done ] || return
  if [ -n "$NOWARM" ]; then e=$(bestof $d/cool*.json); echo "TRIP-LOG: NOWARM: end $e score $(score $e) family $(fam $e)" >> $d/log.txt; touch $d/done; return; fi
  b=$(bestof $d/cool*.json); [ -f $d/coollog.done ] || { echo "TRIP-LOG: warmed from $b (score $(score $b))" >> $d/log.txt; touch $d/coollog.done; }
  [ -f $d/warm.done ] || { R 900 $((seed+2)) $d/warm.json $C --from $b --thi 0.4 --tries ${WARM_T:-900000000} >> $d/log.txt 2>&1 && touch $d/warm.done; }
  [ -f $d/warm.done ] || return
  e=$(bestof $d/warm*.json); echo "TRIP-LOG: end $e family $(fam $e)" >> $d/log.txt; touch $d/done; }
[ -n "$TESTONLY" ] && { CORE=${CORE:-0}; W=$WDIR; mkdir -p $W; trip $TESTONLY $TESTSTART $TESTSEED; exit; }
R7=archive/ring/best_ring32_270.json
# (T) four seed-paired trips from the 270: p_k plain, t_k with --turns 0.02; same seeds; warm leg skipped
( CORE=0; for k in 0 1; do NOWARM=1 HOT_T=200000000 trip p_$k $R7 $((2600000+k*10000)); NOWARM=1 HOT_T=200000000 TURNS=0.02 trip t_$k $R7 $((2600000+k*10000)); done ) &
( CORE=1; for k in 2 3; do NOWARM=1 HOT_T=200000000 trip p_$k $R7 $((2600000+k*10000)); NOWARM=1 HOT_T=200000000 TURNS=0.02 trip t_$k $R7 $((2600000+k*10000)); done ) &
wait; echo DONE

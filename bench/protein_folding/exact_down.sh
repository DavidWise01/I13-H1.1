# EXACT DOWN (v0, 2026-12-03): exact best by stepping down from the I-13 ceiling. usage: bash exact_down.sh L SEQ CEILING
# Asks "is there a fold with >= T contacts?" for T = CEILING, CEILING-1, ...; the first REACHED is the exact best (the ceiling
# is sound, so nothing above it exists). Prints: exact best, total nodes, steps down.
L=$1; S=$2; T=$3; tot=0; k=0
while [ $T -ge 0 ]; do r=$(./exact/target/release/hp-exact $L $S target $T); nd=$(echo $r | awk '{print $5}'); tot=$((tot+nd)); k=$((k+1))
  if echo "$r" | grep -q REACHED$; then :; fi
  if [ "$(echo $r | awk '{print $4}')" = "REACHED" ]; then echo "$S exact=$T nodes=$tot steps=$k"; exit 0; fi; T=$((T-1)); done

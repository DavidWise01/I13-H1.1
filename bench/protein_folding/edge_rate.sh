# EDGE RATE hands (v0, 2026-12-05). usage: bash edge_rate.sh NS HS
A=$(cd "$(dirname "$0")" && pwd); cd "$A"; B=${I13:-$A/../../target/release/i13}; W=$(mktemp -d)
printf "I NS <- %d\nI HS <- %d\n" $1 $2 > $W/h.i13; cat edge_rate.i13 >> $W/h.i13
$B run $W/h.i13 2>&1 | grep -E "^(SANE|RATE|P_UPPER_95_IF_NONE|RULE_OF_THREE) = |rror" | tr '\n' ' '; echo

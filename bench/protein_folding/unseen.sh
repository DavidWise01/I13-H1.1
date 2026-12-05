# UNSEEN hands (v0, 2026-12-05). usage: bash unseen.sh M SOBS Q1 Q2
A=$(cd "$(dirname "$0")" && pwd); cd "$A"; B=${I13:-$A/../../target/release/i13}; W=$(mktemp -d)
printf "I M <- %d\nI SOBS <- %d\nI Q1 <- %d\nI Q2 <- %d\n" $1 $2 $3 $4 > $W/h.i13; cat unseen.i13 >> $W/h.i13
$B run $W/h.i13 2>&1 | grep -E "^(SANE|UNSEEN|TOTAL_AT_LEAST|SINGLETON_SHARE) = |rror" | tr '\n' ' '; echo

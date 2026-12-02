# usage: bash archive_volumes.sh <entry> ...   (each <entry>.line is a runner-written entry; volumes are filed in order)
# each volume header = the previous volume's closing ledger, so the CHAIN seal runs across volumes
# v0+1 (2026-12-02): ARCHIVIST_FILE=<name in this folder> files with another archivist (default archivist.i13, v0)
A=$(cd "$(dirname "$0")" && pwd); B=${I13:-$A/../../target/release/i13}; cd "${WORKDIR:-.}"
hdr="I LEDGER <- [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0]"; v=0
for e in "$@"; do v=$((v+1))
  { sed '/^I LEDGER <- \[0, 0, 0/d' $A/${ARCHIVIST_FILE:-archivist.i13}; echo "$hdr"; cat $e.line $A/archivist_close.i13; } > vol$v.i13
  o=$($B run vol$v.i13 2>&1); g(){ echo "$o" | grep -E "^$1 = " | awk '{print $3}'; }
  echo "vol$v [$e] $(echo "$o" | grep -oE '[0-9]+ step' ) | entries $(g ENTRIES) acc $(g ACCEPTED) rej $(g REJECTED) dup $(g DUPLICATES) best $(g BEST_ENERGY)@$(g BEST_ENTRY) | sig $(g LAST_SIGNATURE) chain $(g CHAIN)"
  hdr="I LEDGER <- [$(g ENTRIES), $(g ACCEPTED), $(g REJECTED), $(g DUPLICATES), $(g BEST_ENERGY), $(g BEST_ENTRY), $(g CHAIN), $(g LAST_SIGNATURE), $(g SIG_0), $(g SIG_1), $(g SIG_2), $(g SIG_3), $(g SIG_4), $(g SIG_5), $(g SIG_6), $(g SIG_7)]"
done

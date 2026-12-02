# TORUS ARCHIVE (v0). usage: bash torus_archive.sh <L> <H/P string> <entry.line> ...
# Files each entry into its own volume (one fold per volume); each header is the previous volume's closing ledger.
# Volumes are written to ${WORKDIR:-.}/tvol<k>.i13 and can be handed to publish.sh unchanged.
A=$(cd "$(dirname "$0")" && pwd); B=${I13:-$A/../../target/release/i13}; cd "${WORKDIR:-.}"
L=$1; SEQ=$2; shift 2; n=${#SEQ}; HA=$(echo $SEQ | sed 's/H/1, /g; s/P/0, /g; s/, $//')
hdr="I LEDGER <- [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0]"; v=0
for e in "$@"; do v=$((v+1))
  { echo "I L <- $L"; echo "I N <- $n"; echo "I H <- [$HA]"; sed '/^I LEDGER <- \[0, 0, 0/d' $A/${ARCHIVIST_FILE:-torus_archivist.i13}; echo "$hdr"; cat $e; echo; cat $A/archivist_close.i13; } > tvol$v.i13
  o=$($B run tvol$v.i13 2>&1); g(){ echo "$o" | grep -E "^$1 = " | awk '{print $3}'; }
  echo "tvol$v [$(basename $e)] $(echo "$o" | grep -oE '[0-9]+ step') | entries $(g ENTRIES) acc $(g ACCEPTED) rej $(g REJECTED) dup $(g DUPLICATES) best $(g BEST_ENERGY)@$(g BEST_ENTRY) | sig $(g LAST_SIGNATURE) chain $(g CHAIN)"
  hdr="I LEDGER <- [$(g ENTRIES), $(g ACCEPTED), $(g REJECTED), $(g DUPLICATES), $(g BEST_ENERGY), $(g BEST_ENTRY), $(g CHAIN), $(g LAST_SIGNATURE), $(g SIG_0), $(g SIG_1), $(g SIG_2), $(g SIG_3), $(g SIG_4), $(g SIG_5), $(g SIG_6), $(g SIG_7)]"
done

# CONFLUENCE hands v0+4 (2026-12-02): SEALS_LOG picks the log to read (a staged copy during filing). Earlier hands frozen.
# CONFLUENCE hands v0+3 (2026-12-02): also runs confluence_v0p3.i13 (turns J, K out of the plane). Earlier hands frozen.
# CONFLUENCE hands v0+2 (2026-12-02): also runs confluence_v0p2.i13 (each seat lays its own eight). v0, v0+1 frozen.
# CONFLUENCE hands v0+1 (2026-12-02): also runs confluence_v0p1.i13, where the centre {{i}} lays the arrows. v0 frozen.
# CONFLUENCE hands (v0, 2026-12-02). usage: bash confluence.sh <best.json> <archive volume.i13> [legs dir]
# Gathers every seat's live reading of the fold at the FOCUS (300-bead seed-1201 chain, L = 8, RUN2 ledger) and hands them
# to confluence.i13. Prints CONFLUENCE = 1 only when the geometry cancels and all four opposite pairs balance.
A=$(cd "$(dirname "$0")" && pwd); cd "$A"; B=${I13:-$A/../../target/release/i13}; W=$(mktemp -d); F=$1; VOL=$2; LD=${3:-}
S=$(python3 -c "import seqhelp;print(seqhelp.chain(1201,300))"); HA=$(echo $S | sed 's/H/1, /g; s/P/0, /g; s/, $//')
g(){ grep -E "^$1 = " | awk '{print $3}'; }
RC=$(python3 -c "import json;print(json.load(open('$F'))['energy'])")
SE=$(tail -1 ${SEALS_LOG:-seals/TORUS_L8_N300_RUN2.log} | cut -d' ' -f6)   # field 1 is the line number; field 6 is BEST_ENERGY
CB=$RC; [ -n "$LD" ] && CB=$(for f in $LD/l*.json; do python3 -c "import json;print(json.load(open('$f'))['energy'])"; done | sort -n | head -1)
AB=$($B run $VOL 2>&1 | g BEST_ENERGY)
{ cat torus_challenger_fixture.i13; sed '/^I LEDGER <- \[0, 0, 0/d;/^\/\/ ---- ENTRIES/d' torus_archivist_v0p1.i13; cat torus_challenger.i13; } > $W/red.i13
R=$($B run $W/red.i13 2>&1); TR=$(echo "$R" | g FORGERIES_TRIED); CA=$(echo "$R" | g FORGERIES_CAUGHT); CT=$(echo "$R" | g MOVED_CONTROL_OK)
{ cat bounder.i13; echo "I TL <- 8"; echo "I HSEQ <- [$HA]"; echo "I TN <- 300"; cat torus_bounder.i13 torus_bounder_v0p1.i13 torus_bounder_v0p2.i13; } > $W/b.i13
CE=$($B run $W/b.i13 2>&1 | g TORUS_CEILING_V2)
python3 gen_referee_any.py $F $W/p.i13 --seq $S --torus 8 >/dev/null; PC=$(( 0 - $($B run $W/p.i13 2>&1 | g ENERGY) ))
PP=$(python3 -c "import json;print(', '.join(str(x*64+y*8+z) for x,y,z in json.load(open('$F'))['coords']))")
{ echo "I L <- 8"; echo "I N <- 300"; echo "I H <- [$HA]"; echo "I P <- [$PP]"; echo "I CLAIM <- $RC"; echo "I REF_VALID <- 1"; echo "I REF_ENERGY <- $RC"; cat torus_second_referee.i13; } > $W/s.i13
SC=$(( 0 - $($B run $W/s.i13 2>&1 | g ENERGY2) ))
{ for kv in "RUN_CLAIM $RC" "SEALED_E $SE" "COND_BEST $CB" "ARCH_BEST $AB" "CH_TRIED $TR" "CH_CAUGHT $CA" "CH_CONTROL $CT" "CEILING $CE" "PAT_COUNT $PC" "SEC_COUNT $SC"; do set -- $kv; echo "I $1 <- $2"; done; cat confluence.i13 confluence_v0p1.i13 confluence_v0p2.i13 confluence_v0p3.i13; } > $W/c.i13
$B run $W/c.i13 2>&1 | grep -E "^(LAY_FAULTS|LANDING_FAULTS|LAID_SUM_RE|LAID_SUM_IM|OPPOSITE_BY_I2_FAULTS|I_SQUARED_RE|I_FOURTH_RE|AXIS_U_FROM_I|AXIS_V_FROM_I|AXES_AGREE_WITH_V0|CENTRE_LAID_IT|KB_WRONG_TURN_RE|KB_TYPO_LAY_FAULTS|KB_DOUBLE_LANDING|CENTRE_LAID_LEVEL2|REACH_WITH_J_AND_K|CENTRE_REACHES_ALL|KB_MIRROR_REACH|LEVEL2_GAPS|LEVEL2_DOUBLES|UNREACHED_ALL_SEATS|RUN_CLAIM|SEALED_E|COND_BEST|ARCH_BEST|CH_TRIED|CH_CAUGHT|CEILING|PAT_COUNT|SEC_COUNT|BALANCE_FAULTS|GEOMETRY_FAULTS|GAP|CONFLUENCE|KB_[A-Z_]*) = " | paste -sd' '

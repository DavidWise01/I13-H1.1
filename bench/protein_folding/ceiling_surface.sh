# CEILING SURFACE hands (v0, 2026-12-04). usage: bash ceiling_surface.sh FOLD.json [break]
# 'break' = known-bad: the first sticky bead from 150 on with a sticky chain partner is moved to an empty cell, so the fold has a broken chain link and the face count must disagree.
A=$(cd "$(dirname "$0")" && pwd); cd "$A"; B=${I13:-$A/../../target/release/i13}; W=$(mktemp -d)
python3 - "$1" "${2:-}" > $W/h.i13 <<'PY'
import sys,json,seqhelp
S=seqhelp.chain(1201,300);P=[tuple(p) for p in json.load(open(sys.argv[1]))['coords']]
K=next(i for i in range(150,299) if S[i]=='H' and S[i+1]=='H')
if sys.argv[2]=='break':
    occ=set(P);P[K]=next((x,y,z) for x in range(8) for y in range(8) for z in range(8) if (x,y,z) not in occ and max(abs(x-P[K][0]),abs(y-P[K][1]))>=3)
# test cluster: two full layers (z=0,1) and a 3-row band at z=2 (y=0..2): 64+64+24 = 152 cells
SL=[1 if (z<2 or (z==2 and y<3)) else 0 for x in range(8) for y in range(8) for z in range(8)]
print("I H <- [%s]"%', '.join('1' if c=='H' else '0' for c in S))
print("I C <- [%s]"%', '.join(str(x*64+y*8+z) for x,y,z in P))
print("I G <- [%s]"%', '.join(['0']*512))
print("I SL <- [%s]"%', '.join(map(str,SL)))
PY
{ cat $W/h.i13; cat ceiling_surface.i13; } > $W/c.i13
$B run $W/c.i13 2>&1 | grep -E "^(NSTICKY|BHH|CONTACTS|SURFACE|PREDICTED|IDENTITY_HOLDS|SURFACE_FOR_301|CLUSTER_CELLS|CLUSTER_SURFACE) = |rror|RUN" | sed 's/ · peak.*//' | tr '\n' ' '; echo

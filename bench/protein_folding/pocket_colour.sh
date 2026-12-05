# POCKET COLOUR hands (v0, 2026-12-05). usage: bash pocket_colour.sh FOLD.json [CLAIM]
A=$(cd "$(dirname "$0")" && pwd); cd "$A"; B=${I13:-$A/../../target/release/i13}; W=$(mktemp -d)
python3 - "$1" "$2" > $W/h.i13 <<'PY'
import sys,json,seqhelp
S=seqhelp.chain(1201,300);P=json.load(open(sys.argv[1]))['coords']
idx=lambda x,y,z:(x%8)*64+(y%8)*8+(z%8)
occ=[0]*512;ix=[-1]*512
for i,p in enumerate(P): occ[idx(*p)]=2 if S[i]=='H' else 1; ix[idx(*p)]=i
pos={idx(*p):i for i,p in enumerate(P)};c=0
for i,p in enumerate(P):
  if S[i]!='H': continue
  for d in [(1,0,0),(0,1,0),(0,0,1)]:
    j=pos.get(idx(p[0]+d[0],p[1]+d[1],p[2]+d[2]))
    if j is not None and S[j]=='H' and abs(i-j)>1: c+=1
cc=int(sys.argv[2]) if len(sys.argv)>2 and sys.argv[2] else c
print("I CC <- %d"%cc)
print("I OCC <- [%s]\nI IDX <- [%s]\nI PAR <- [%s]"%(', '.join(map(str,occ)),', '.join(map(str,ix)),', '.join(str((q//64+(q//8)%8+q%8)%2) for q in range(512))))
D=[(1,0,0),(-1,0,0),(0,1,0),(0,-1,0),(0,0,1),(0,0,-1)]
for k,d in enumerate(D): print("I N%d <- [%s]"%(k,', '.join(str(idx(q//64+d[0],(q//8)%8+d[1],q%8+d[2])) for q in range(512))))
PY
cat pocket_colour.i13 >> $W/h.i13
$B run $W/h.i13 2>&1 | grep -E "^(FACES_A|CELLS_A|A1|A2|A3UP|FACES_B|CELLS_B|B1|B2|B3UP|AVOID_HOLDS) = |rror" | sed 's/ = /=/' | tr '\n' ' '; echo

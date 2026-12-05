# FACE ROOM hands v0+1 (2026-12-05): also writes IDX. Was: FACE ROOM hands (v0, 2026-12-05). usage: bash face_room.sh FOLD.json [C]   (C = claimed contacts, for the identity; default: recount)
A=$(cd "$(dirname "$0")" && pwd); cd "$A"; B=${I13:-$A/../../target/release/i13}; W=$(mktemp -d)
python3 - "$1" "$2" > $W/h.i13 <<'PY'
import sys,json,seqhelp
S=seqhelp.chain(1201,300);P=json.load(open(sys.argv[1]))['coords']
SH={12,15,17,38,112,115,117,119,130,134,135,137,139,144,158,162,165,166,219,223,224,228,254,258,266,276,277,279,289,293}
idx=lambda x,y,z:(x%8)*64+(y%8)*8+(z%8)
occ=[0]*512;fl=[0]*512
for i,(x,y,z) in enumerate(P): occ[idx(x,y,z)]=2 if S[i]=='H' else 1; fl[idx(x,y,z)]=1 if i in SH else 0
pos={idx(*p):i for i,p in enumerate(P)}
c=0
for i,p in enumerate(P):
  if S[i]!='H': continue
  for d in [(1,0,0),(0,1,0),(0,0,1)]:
    j=pos.get(idx(p[0]+d[0],p[1]+d[1],p[2]+d[2]))
    if j is not None and S[j]=='H' and abs(i-j)>1: c+=1
cc=int(sys.argv[2]) if len(sys.argv)>2 and sys.argv[2] else c
print("I NH <- %d\nI BHH <- %d\nI CC <- %d"%(S.count('H'),sum(S[i]=='H'==S[i+1]=='H' or (S[i]=='H' and S[i+1]=='H') for i in range(299)),cc))
idxa=[-1]*512
for i,p in enumerate(P): idxa[idx(*p)]=i
print("I IDX <- [%s]"%", ".join(map(str,idxa)))
print("I OCC <- [%s]\nI FL <- [%s]"%(', '.join(map(str,occ)),', '.join(map(str,fl))))
D=[(1,0,0),(-1,0,0),(0,1,0),(0,-1,0),(0,0,1),(0,0,-1)]
for k,d in enumerate(D): print("I N%d <- [%s]"%(k,', '.join(str(idx(c//64+d[0],(c//8)%8+d[1],c%8+d[2])) for c in range(512))))
PY
cat face_room_v0p1.i13 >> $W/h.i13
$B run $W/h.i13 2>&1 | grep -E "^(S_EMPTY|S_PLAIN|OPEN|IDENTITY_HOLDS|CORNER_EMPTY|CORNER_PLAIN|POCKETS_3UP|POCKET_MAX|CORNER_POCKETS_3UP|CORNER_POCKET_MAX|EMPTIES|S_PLAIN_CHAIN_FORCED|S_PLAIN_LIFTABLE|AVOIDABLE) = |rror" | tr '\n' ' '; echo

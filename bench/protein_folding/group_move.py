# GROUP MOVE (v0, 2026-12-05): exact two-window move. Window 1 (around bead O, the plain bead sitting in cell Q) is re-threaded
# every legal way that leaves Q empty; for each, window 2 (around filler F) is re-threaded every legal way that puts F in Q.
# Gain = full recount of sticky contacts minus the start. With O = -1 (Q already empty) only window 2 is used.
# usage: python3 group_move.py FOLD.json O F x,y,z L1MAX L2MAX
import sys,json,seqhelp
S=seqhelp.chain(1201,300);P0=[tuple(p) for p in json.load(open(sys.argv[1]))['coords']];N=300;LB=8
O,F=int(sys.argv[2]),int(sys.argv[3]);Q=tuple(int(x) for x in sys.argv[4].split(','));L1,L2=int(sys.argv[5]),int(sys.argv[6])
D=[(1,0,0),(-1,0,0),(0,1,0),(0,-1,0),(0,0,1),(0,0,-1)]
add=lambda p,d:((p[0]+d[0])%LB,(p[1]+d[1])%LB,(p[2]+d[2])%LB)
td=lambda a,b:sum(min((x-y)%LB,(y-x)%LB) for x,y in zip(a,b))
def count(P):
  pos={p:i for i,p in enumerate(P)};t=0
  for i,p in enumerate(P):
    if S[i]!='H': continue
    for d in D[::2]:
      j=pos.get(add(p,d))
      if j is not None and S[j]=='H' and abs(i-j)>1: t+=1
  return t
base=count(P0)
def threads(P,s,e,must=None,avoid=None):
  occ={p:i for i,p in enumerate(P) if not (s<=i<e)}
  pb=P[e];out=[];path=[]
  def dfs(cur,b):
    if b==e:
      if td(cur,pb)==1: out.append(list(path))
      return
    for d in D:
      q=add(cur,d)
      if q in occ or q in path or td(q,pb)>e-b: continue
      if avoid is not None and q==avoid: continue
      if must and b==must[0] and q!=must[1]: continue
      path.append(q);dfs(q,b+1);path.pop()
  dfs(P[s-1],s);return out
def wins(c,Lmax):
  for L in range(1,Lmax+1):
    for s in range(max(1,c-L+1),min(c,N-1-L)+1): yield s,s+L
best=-99;bestP=None;tried=0
firsts=[(None,P0)] if O<0 else []
if O>=0:
  for s,e in wins(O,L1):
    for th in threads(P0,s,e,avoid=Q):
      P=list(P0);P[s:e]=th;firsts.append(((s,e),P))
for w1,P1 in firsts:
  for s,e in wins(F,L2):
    if w1 and not (e<=w1[0] or s>=w1[1]): continue
    for th in threads(P1,s,e,must=(F,Q)):
      P=list(P1);P[s:e]=th;tried+=1
      g=count(P)-base
      if g>best: best=g;bestP=P
print('first windows',len(firsts),'combined moves tried',tried,'best gain',best if tried else 'none possible')
if bestP: json.dump({'coords':[list(p) for p in bestP]},open('/tmp/group_best.json','w'))

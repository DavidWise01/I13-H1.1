# WINDOW SEARCH (v0, 2026-12-05): exact. Re-thread every window of L consecutive beads in every legal way (ends anchored to the
# beads just outside it, through empty cells and the window's own cells) and report the best change in sticky contacts.
# A window that can gain is a group move the record has missed; if none can, the record is "L-window optimal".
# usage: python3 window_search.py FOLD.json LMAX [force_bead force_cell_x,y,z]  (force: that bead must end in that cell)
import sys,json,seqhelp
S=seqhelp.chain(1201,300);P=[tuple(p) for p in json.load(open(sys.argv[1]))['coords']];N=300;Lb=8
H=[c=='H' for c in S]
D=[(1,0,0),(-1,0,0),(0,1,0),(0,-1,0),(0,0,1),(0,0,-1)]
add=lambda p,d:((p[0]+d[0])%Lb,(p[1]+d[1])%Lb,(p[2]+d[2])%Lb)
def td(a,b): return sum(min((x-y)%Lb,(y-x)%Lb) for x,y in zip(a,b))
occ={p:i for i,p in enumerate(P)}
def local(cells,s,e):  # contacts with at least one end in [s,e), given window placement cells (dict bead->cell)
  where=dict(cells); t=0
  for i in range(s,e):
    if not H[i]: continue
    for d in D:
      q=add(where[i],d); j=occ_w.get(q)
      if j is None or not H[j] or abs(i-j)<=1: continue
      if s<=j<e:
        if j>i: t+=1
      else: t+=1
  return t
force=None
if len(sys.argv)>3: force=(int(sys.argv[3]),tuple(int(x) for x in sys.argv[4].split(',')))
LMAX=int(sys.argv[2]); best=(0,None); alts=0; nwin=0; npaths=0
for L in range(2,LMAX+1):
  for s in range(1,N-L):
    e=s+L
    if force and not (s<=force[0]<e): continue
    nwin+=1
    win={i:P[i] for i in range(s,e)}
    occ_w={p:i for p,i in occ.items() if not (s<=i<e)}
    for i in range(s,e): occ_w[P[i]]=i
    old=local(win,s,e)
    for i in range(s,e): del occ_w[P[i]]
    pa,pb=P[s-1],P[e]
    path=[]
    def dfs(cur,b):
      global best,alts,npaths
      if b==e:
        if td(cur,pb)!=1: return
        npaths+=1
        cells={s+k:c for k,c in enumerate(path)}
        if all(cells[i]==P[i] for i in cells): return
        if force and cells[force[0]]!=force[1]: return
        for i,c in cells.items(): occ_w[c]=i
        g=local(cells,s,e)-old
        for c in cells.values(): del occ_w[c]
        if g==0: alts+=1
        if g>best[0]: best=(g,(s,e,dict(cells)))
        return
      left=e-b
      for d in D:
        q=add(cur,d)
        if q in occ_w or q in path: continue
        if td(q,pb)>left: continue
        if force and b==force[0] and q!=force[1]: continue
        path.append(q); dfs(q,b+1); path.pop()
    dfs(pa,s)
    for i in range(s,e): occ_w[P[i]]=i
print('windows',nwin,'re-threadings tried',npaths,'best gain',best[0],'zero-gain alternatives',alts)
if best[1]:
  s,e,cells=best[1]; Q=list(P)
  for i,c in cells.items(): Q[i]=c
  json.dump({'energy':-(256+best[0]),'coords':[list(q) for q in Q]},open('/tmp/window_best.json','w')); print('improved window',s,e,'-> /tmp/window_best.json')

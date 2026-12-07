# Backtracking chain-laying start for the 32x4x4 ring (2026-12-07). Depth-first: at each bead try cells best-first
# (more sticky contacts, more filled neighbours, a little noise); back up when stuck, within a node budget.
# mode 'box': sticky beads only in layers 0-6 and 9-15 (each block 112 cells < 152 sticky, so the chain must cross 7-8).
# mode 'ctl': sticky beads only in layers 0-15 (same rule shape, no gap).
import sys,json,random,seqhelp
sys.setrecursionlimit(10000)
mode,seed,tries,budget,out=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]),int(sys.argv[4]),sys.argv[5]
S=seqhelp.chain(1201,300);H=[c=='H' for c in S];L=(32,4,4)
def nb(c): return [tuple((c[k]+(d if k==a else 0))%L[k] for k in range(3)) for a in range(3) for d in (1,-1)]
def allowed(i,c):
    x=c[0]
    if not H[i]: return True   # v0.1 (same day): plain beads anywhere; v0 confined them to 304 cells for 300 beads, so no walk finished
    return (x<=6 or 9<=x<=15) if mode=='box' else x<=15
def contacts(P):
    pos={p:i for i,p in enumerate(P)};s=set()
    for i,p in enumerate(P):
        if H[i]:
            for q in nb(p):
                j=pos.get(q)
                if j is not None and H[j] and abs(i-j)>1: s.add((min(i,j),max(i,j)))
    return len(s)
# v0.2 (same day): reach(i,c) — the next sticky bead after i must be able to get back to an allowed layer in time.
NXT=[next((j for j in range(i+1,300) if H[j]),None) for i in range(300)]
OK=[x for x in range(32) if allowed(NXT[0] or 0,(x,0,0))] if False else None
def xdist(x,okx): return min(min((x-o)%32,(o-x)%32) for o in okx)
def reach(i,c):
    j=NXT[i] if not H[i] else NXT[i]
    if j is None: return True
    okx=[x for x in range(32) if allowed(j,(x,0,0))]
    return xdist(c[0],okx)<=j-i
best=None;rng=random.Random(seed)
for t in range(tries):
    P=[(0,1,1)];occ={P[0]:0};nodes=[0]
    def go(i):
        if i==300: return True
        nodes[0]+=1
        if nodes[0]>budget: return False
        cand=[c for c in nb(P[-1]) if c not in occ and allowed(i,c)]
        cand=[c for c in cand if reach(i,c)]
        def sc(c): return 3*sum(1 for q in nb(c) if q in occ and H[i] and H[occ[q]] and occ[q]!=i-1)+0.5*sum(1 for q in nb(c) if q in occ)+rng.random()*1.5
        cand.sort(key=sc,reverse=True)
        for c in cand:
            P.append(c);occ[c]=i
            if go(i+1): return True
            P.pop();del occ[c]
        return False
    if go(1):
        k=contacts(P)
        if best is None or k>best[0]: best=(k,list(P))
print(mode,'walks finished: best start',best[0] if best else None)
if best: json.dump({'coords':[list(p) for p in best[1]]},open(out,'w'))

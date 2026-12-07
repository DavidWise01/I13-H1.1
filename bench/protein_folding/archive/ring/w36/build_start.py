# v0.2 (same day): mode 'box' = sticky beads only in layers 0-6 and 9-15 (each holds 112 < 152, so both are needed).
# v0.1 (same day): mode 'hard' = 'lam' plus no sticky bead may enter layers 7-8.
# Greedy chain-laying start for the 32x4x4 ring (2026-12-07). mode 'lam': sticky beads aimed at two blocks
# (layers 0-6 and 9-15) with a plain lamella pair (layers 7-8) between; mode 'ctl': same walk, sticky aimed at 0-15, no lamella aim.
import sys,json,random,seqhelp
mode,seed,tries,out=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]),sys.argv[4]
S=seqhelp.chain(1201,300);H=[c=='H' for c in S];L=(32,4,4)
def nb(c): return [tuple((c[k]+(d if k==a else 0))%L[k] for k in range(3)) for a in range(3) for d in (1,-1)]
def contacts(P):
    pos={p:i for i,p in enumerate(P)};s=set()
    for i,p in enumerate(P):
        if H[i]:
            for q in nb(p):
                j=pos.get(q)
                if j is not None and H[j] and abs(i-j)>1: s.add((min(i,j),max(i,j)))
    return len(s)
def score(i,c,occ):
    x=c[0];sc=0.0;n=nb(c)
    sc+=0.5*sum(1 for q in n if q in occ)
    if H[i]:
        sc+=3*sum(1 for q in n if q in occ and H[occ[q]] and occ[q]!=i-1)
        if mode in ('lam','hard','box'): sc+= -4 if x in (7,8) else (0 if x<=15 else -2)
        else: sc+= 0 if x<=15 else -2
    else:
        if mode in ('lam','hard','box'): sc+= 1.5 if x in (7,8) else (0.5 if x in (16,17,31) else 0)
    return sc
rng=random.Random(seed);best=None
for t in range(tries):
    occ={};P=[(0,0,0)];occ[P[0]]=0;ok=True
    for i in range(1,300):
        cand=[c for c in nb(P[-1]) if c not in occ and (i==299 or any(q not in occ for q in nb(c) if q!=P[-1]))]
        if mode=='hard' and H[i]: cand=[c for c in cand if c[0] not in (7,8)]
        if mode=='box' and H[i]: cand=[c for c in cand if c[0]<=6 or 9<=c[0]<=15]
        if not cand: ok=False;break
        c=max(cand,key=lambda c:score(i,c,occ)+rng.random()*1.2); P.append(c); occ[c]=i
    if ok:
        k=contacts(P)
        if best is None or k>best[0]: best=(k,P)
json.dump({'coords':[list(p) for p in best[1]]},open(out,'w')); print(mode,'best start',best[0])

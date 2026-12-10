# regrow v0 (2026-12-10): erase beads CUT..299 of a fold and grow new tails from scratch on the fixed core.
# Each attempt grows bead by bead from bead CUT-1's cell into free cells; a step's choice is weighted exp(BETA * new hugs)
# and dead ends (a cell with no free neighbour, unless it is the last bead) are avoided. Failed attempts (trapped) are counted.
# Usage: regrow.py FOLD ATTEMPTS BETA SEED OUTDIR KEEP  -> writes the KEEP best distinct tails as full folds, prints a summary.
import sys,os,json,math,random
sys.path.insert(0,os.getcwd()); import seqhelp
L=(32,4,4); S=seqhelp.chain(1201,300); H=[c=='H' for c in S]; N=300; CUT=210
fold,att,beta,seed,outd,keep=sys.argv[1],int(sys.argv[2]),float(sys.argv[3]),int(sys.argv[4]),sys.argv[5],int(sys.argv[6])
r=random.Random(seed); os.makedirs(outd,exist_ok=True)
D=[(1,0,0),(-1,0,0),(0,1,0),(0,-1,0),(0,0,1),(0,0,-1)]
def nb(p): return [((p[0]+d[0])%32,(p[1]+d[1])%4,(p[2]+d[2])%4) for d in D]
P=[tuple(v%L[k] for k,v in enumerate(p)) for p in json.load(open(fold))['coords'][:N]]
core=P[:CUT]; occ0={p:i for i,p in enumerate(core)}
CI=sum(1 for i in range(CUT) if H[i] for q in nb(P[i]) if q in occ0 and occ0[q]>i+1 and H[occ0[q]])
res=[]; trapped=0; seen=set()
for a in range(att):
    occ=dict(occ0); path=[]; cur=core[-1]; sc=0; ok=True
    for j in range(CUT,N):
        cands=[]
        for q in nb(cur):
            if q in occ: continue
            free=sum(1 for z in nb(q) if z not in occ)-(0)
            if free==0 and j<N-1: continue
            g=sum(1 for z in nb(q) if z in occ and H[occ[z]] and occ[z]!=j-1) if H[j] else 0
            cands.append((q,g))
        if not cands: ok=False; break
        w=[math.exp(beta*g) for q,g in cands]; x=r.random()*sum(w)
        for (q,g),wi in zip(cands,w):
            x-=wi
            if x<=0: break
        occ[q]=j; path.append(q); sc+=g; cur=q
    if not ok: trapped+=1; continue
    key=tuple(path)
    if key in seen: continue
    seen.add(key); res.append((CI+sc,path))
res.sort(key=lambda t:-t[0]); best=res[:keep]
for k,(s,path) in enumerate(best):
    json.dump({'coords':[list(p) for p in core+path]},open(f'{outd}/tail_{k:02d}.json','w'))
import collections
hist=collections.Counter(s for s,_ in res)
print(json.dumps({'attempts':att,'grown':len(res),'trapped':trapped,'beta':beta,'best':[s for s,_ in best],'histogram_top':sorted(hist.items())[-8:]}))

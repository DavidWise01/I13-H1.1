# Per-bead hugs for beads 210-299: the 270 against every 269 fold (13), grouped by family. Hugs recounted as in regions.py.
import sys,os,json,collections
sys.path.insert(0,os.getcwd()); import seqhelp
L=(32,4,4); S=seqhelp.chain(1201,300); H=[c=='H' for c in S]
D=[(1,0,0),(-1,0,0),(0,1,0),(0,-1,0),(0,0,1),(0,0,-1)]
def per(f):
    P=[tuple(v%L[k] for k,v in enumerate(p)) for p in json.load(open(f))['coords'][:300]]; at={p:i for i,p in enumerate(P)}; c=[0]*300
    for i,p in enumerate(P):
        if not H[i]: continue
        for d in D:
            j=at.get(tuple((p[k]+d[k])%L[k] for k in range(3)))
            if j is not None and abs(j-i)>1 and H[j]: c[i]+=1
    return c
fam=json.load(open('archive/ring/families.json'))
T=per('archive/ring/best_ring32_270.json'); assert sum(T)//2==270
G=collections.defaultdict(list)
for k,v in fam.items():
    if v.startswith('269'): G[v].append(per(k))
allc=[c for v in G.values() for c in v]; assert all(sum(c)//2==269 for c in allc)
print('beads 0-209: per-bead hugs, 270 vs mean of 13 269s, total',sum(T[:210]),'vs',round(sum(sum(c[:210]) for c in allc)/len(allc),2))
print('beads 210-299: total',sum(T[210:]),'vs',round(sum(sum(c[210:]) for c in allc)/len(allc),2))
rows=[]
for i in range(210,300):
    m=sum(c[i] for c in allc)/len(allc); rows.append((T[i]-m,i,T[i],m))
print('sticky tail beads where the 270 has MORE hugs than the 269 average:')
for d,i,t,m in sorted(rows,reverse=True)[:10]:
    if d>0: print(f'  bead {i} ({S[i]}): 270 has {t}, 269s average {m:.2f} ({d:+.2f}); 269 folds with fewer: {sum(1 for c in allc if c[i]<t)} of 13')
print('tail beads where the 270 has FEWER:')
for d,i,t,m in sorted(rows)[:6]:
    if d<0: print(f'  bead {i} ({S[i]}): 270 has {t}, 269s average {m:.2f} ({d:+.2f})')
print('tail sequence 210-299:',S[210:300])

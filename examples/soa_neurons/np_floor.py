exec(open('/tmp/claude-0/np_prune.py').read().split("t=time.time()")[0])
import itertools
okA=lambda k: ok(k,HA,YA)
def greedyA(order):
    keep=list(range(H))
    while True:
        for k in order:
            if k in keep:
                t=[x for x in keep if x!=k]
                if okA(t): keep=t; break
        else: return keep
rng=np.random.default_rng(1);R=[greedyA(list(rng.permutation(H))) for _ in range(300)]
L=[len(r) for r in R];print('all-529 random greedy x300: min',min(L),'median',np.median(L),'max',max(L))
best=min(R,key=len)
# swap search: try remove 2, add 1 (shrinks by 1)
def swap(keep):
    out=[x for x in range(H) if x not in keep]
    for i,j in itertools.combinations(keep,2):
        base=[x for x in keep if x not in (i,j)]
        if okA(base): return base
        for o in out:
            t=base+[o]
            if okA(t): return t
    return None
cur=best;n=0
while True:
    s=swap(cur)
    if s is None or len(s)>=len(cur): break
    cur=s;n+=1;print('swap step ->',len(cur),flush=True)
print('floor found',len(cur),sorted(cur))
json.dump(dict(rand=L,best=sorted(int(x) for x in cur)),open('/tmp/claude-0/np_floor.json','w'))

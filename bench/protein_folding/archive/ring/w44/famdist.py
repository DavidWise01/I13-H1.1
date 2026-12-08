# Warm-walk family distances (2026-12-08): for each snapshot, its score and its distance (best slide) to the nearest fold of each 267 family.
import json,glob,itertools,sys
ld=lambda f:[tuple(p) for p in json.load(open(f))['coords'][:300]]
def d(a,b): return min(sum(1 for p,q in zip(a,b) if ((p[0]+s)%32,p[1],p[2])!=q) for s in range(32))
F={f.split('/')[-1][:8]:ld(f) for f in sorted(glob.glob('archive/ring/plateau267/*.json'))}
ks=list(F);par={k:k for k in ks}
def r(k):
    while par[k]!=k: k=par[k]
    return k
for a,b in itertools.combinations(ks,2):
    if d(F[a],F[b])<=50: par[r(a)]=r(b)
rec=[k for k in ks if d(F[k],ld('archive/ring/best_ring32_267.json'))==0][0]
fams={};[fams.setdefault(r(k),[]).append(k) for k in ks]
order=sorted(fams,key=lambda x:(r(rec)!=x,x)); print('families:',[(i+1,fams[x]) for i,x in enumerate(order)],'(family 1 holds the record)')
fs=[]
for leg in sorted(glob.glob('archive/ring/w44/warmwalk/leg*'),key=lambda s:int(s[-1])):
    if glob.glob(leg+'/done'): fs+=sorted(glob.glob(leg+'/snaps/snap*.json'),key=lambda f:int(f.split('snap')[-1][:-5]))
rows=[]
for f in fs:
    P=ld(f);e=-json.load(open(f))['energy'];rows.append((e,[min(d(P,F[k]) for k in fams[x]) for x in order]))
print('snapshots',len(rows),'| scores min %d max %d | at 267: %d | above 267: %d'%(min(e for e,_ in rows),max(e for e,_ in rows),sum(1 for e,_ in rows if e==267),sum(1 for e,_ in rows if e>267)))
for i in range(len(order)): print('  nearest approach to family %d: %d beads'%(i+1,min(v[i] for _,v in rows)))
print('  every 6th snapshot (score, distances to families 1-3):',[(e,tuple(v)) for e,v in rows[::6]])

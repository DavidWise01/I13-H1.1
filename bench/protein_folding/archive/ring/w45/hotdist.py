# Hot-walk family distances (2026-12-08): for each hot snapshot and each cooled leg end, score and distance (best slide)
# to the nearest fold of each 267 family (families linked at <= 50 beads, as in v0+134/145).
import json,glob,itertools
ld=lambda f:[tuple(p) for p in json.load(open(f))['coords'][:300]]
def d(a,b): return min(sum(1 for p,q in zip(a,b) if ((p[0]+s)%32,p[1],p[2])!=q) for s in range(32))
F={f.split('/')[-1][:8]:ld(f) for f in sorted(glob.glob('archive/ring/plateau267/*.json'))}
ks=list(F);par={k:k for k in ks}
def r(k):
    while par[k]!=k: k=par[k]
    return k
for a,b in itertools.combinations(ks,2):
    if d(F[a],F[b])<=50: par[r(a)]=r(b)
rec=ld('archive/ring/best_ring32_267.json');home=r([k for k in ks if d(F[k],rec)==0][0])
fams={};[fams.setdefault(r(k),[]).append(k) for k in ks];order=[home]+sorted(x for x in fams if x!=home)
def dist(P): return [min(d(P,F[k]) for k in fams[x]) for x in order]
import subprocess
for k in (1,2,3):
    leg='archive/ring/w45/hot/leg%d'%k
    if not glob.glob(leg+'/done'): continue
    fs=sorted(glob.glob(leg+'/snaps/snap*.json'),key=lambda f:int(f.split('snap')[-1][:-5]))
    es=[-json.load(open(f))['energy'] for f in fs]; ds=[dist(ld(f)) for f in fs]
    print('leg %d: %d snapshots, score %d..%d; nearest to home %d, to the other families %s'%(k,len(fs),min(es),max(es),min(x[0] for x in ds),[min(x[i] for x in ds) for i in range(1,len(order))]))
    c='archive/ring/w45/hot/cool%d'%k
    if glob.glob(c+'/done'):
        best=max(glob.glob(c+'/*.json'),key=lambda f:int(subprocess.run(['python3','book_mirror_v0p1.py','ring',f,'32','4','4','300'],capture_output=True,text=True).stdout.strip()))
        P=ld(best);sc=subprocess.run(['python3','book_mirror_v0p1.py','ring',best,'32','4','4','300'],capture_output=True,text=True).stdout.strip()
        print('   cooled end: %s, distances to families (home first) %s'%(sc,dist(P)))

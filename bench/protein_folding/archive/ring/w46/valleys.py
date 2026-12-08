# Valley count (2026-12-08): cooled trip ends, clustered at <= 30 beads (best slide); depth = cooled score.
import json,glob,itertools,subprocess
ld=lambda f:[tuple(p) for p in json.load(open(f))['coords'][:300]]
def d(a,b): return min(sum(1 for p,q in zip(a,b) if ((p[0]+s)%32,p[1],p[2])!=q) for s in range(32))
sc=lambda f:int(subprocess.run(['python3','book_mirror_v0p1.py','ring',f,'32','4','4','300'],capture_output=True,text=True).stdout.strip())
ends=[]
for k in range(1,11):
    fs=glob.glob('archive/ring/w46/trip%d/cool*.json'%k)
    if not fs: continue
    f=max(fs,key=sc); ends.append((k,sc(f),ld(f)))
rec=ld('archive/ring/best_ring32_267.json'); old=[ld(max(glob.glob('archive/ring/w45/hot/cool%d/*.json'%k),key=sc)) for k in (1,2,3)]
P267=[ld(f) for f in glob.glob('archive/ring/plateau267/*.json')]
par=list(range(len(ends)))
def r(i):
    while par[i]!=i: i=par[i]
    return i
for i,j in itertools.combinations(range(len(ends)),2):
    if d(ends[i][2],ends[j][2])<=30: par[r(i)]=r(j)
for k,s,P in ends: print('trip %2d: cooled %d | from the record %3d | nearest known 267 %3d | nearest v0+146 valley %3d'%(k,s,d(P,rec),min(d(P,Q) for Q in P267),min(d(P,Q) for Q in old)))
print('distinct valleys (linked at <= 30 beads): %d among %d trips; depths %s'%(len({r(i) for i in range(len(ends))}),len(ends),sorted(s for _,s,_ in ends)))

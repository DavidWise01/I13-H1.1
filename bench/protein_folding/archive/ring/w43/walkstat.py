# Plateau walk counter (2026-12-08): distinct folds at the top score, newness through the walk, distance from the start.
import json,glob,hashlib,sys
name,top,start,L=sys.argv[1],int(sys.argv[2]),sys.argv[3],tuple(map(int,sys.argv[4:7]))
ld=lambda f:[tuple(p) for p in json.load(open(f))['coords'][:300]]
def moved(a,b): return min(sum(1 for p,q in zip(a,b) if ((p[0]+s)%L[0],p[1],p[2])!=q) for s in range(L[0]))
fs=[]
for leg in sorted(glob.glob('archive/ring/w43/%s/leg*'%name),key=lambda d:int(d.split('leg')[-1])):
    if not glob.glob(leg+'/done'): continue
    fs+=sorted(glob.glob(leg+'/snaps/snap*.json'),key=lambda f:int(f.split('snap')[-1][:-5]))
S0=ld(start);seen=set();new=[];es=[];dist=[]
for f in fs:
    d=json.load(open(f));e=-d['energy'];es.append(e);P=ld(f);h=hashlib.sha1(str(P).encode()).hexdigest()
    new.append(e==top and h not in seen); seen.add(h) if e==top else None
    if e==top: dist.append(moved(P,S0))
n=len(fs);q=max(1,n//4)
print('%s: %d snapshots | at %d: %d | above: %d | distinct top folds: %d'%(name,n,top,sum(1 for e in es if e==top),sum(1 for e in es if e>top),len(seen)))
print('   new top folds per quarter of the walk:',[sum(new[i:i+q]) for i in range(0,n,q)],'(quarter size %d)'%q)
print('   distance from the start: max %d, last ten %s'%(max(dist) if dist else 0,dist[-10:]))

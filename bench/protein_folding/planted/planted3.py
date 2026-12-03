"""Plant in compact folds by carving a core: take the beads nearest a centre, keep scarce-side beads whose
four free faces all land on core beads, make them and their partners sticky. Ceiling-tight by construction."""
import json, random
from planted import energy, bound
from planted2 import nonbond_map, stats
L=8
def tdist(a,b): return sum(min((a[k]-b[k])%L,(b[k]-a[k])%L)**2 for k in range(3))
def carve(C, center, size, parity):
    n=len(C); NB=nonbond_map(C)
    order=sorted(range(n),key=lambda i:(tdist(C[i],center),i)); S=set(order[:size])
    A={i for i in S if i%2==parity and 0<i<n-1 and len(NB[i])==4 and all(j in S for j in NB[i])}
    Q=set(j for i in A for j in NB[i])
    seq=''.join('H' if (i in A or i in Q) else 'P' for i in range(n))
    return seq
if __name__=="__main__":
    folds=json.load(open('compact_folds.json'))+[json.load(open('chain300.json'))['C']]
    rnd=random.Random(455); found=[]
    for fi,C in enumerate(folds):
        for t in range(60):
            center=[rnd.randrange(8) for _ in range(3)]
            for par in (0,1):
                for size in range(150,300,6):
                    seq=carve(C,center,size,par); h=seq.count('H')
                    if not 140<=h<=165: continue
                    st=stats(seq); e=energy(seq,C); b=bound(seq)
                    if e!=b: continue
                    found.append(dict(fold=fi,center=center,size=size,parity=par,seq=seq,opt=e,stats=st,C=C))
    found.sort(key=lambda x:-x['stats']['balance'])
    for f in found[:8]: print(f['fold'],f['stats'],'opt',f['opt'])
    print('per fold best balance',{fi:max(f['stats']['balance'] for f in found if f['fold']==fi) for fi in range(len(folds)) if any(f['fold']==fi for f in found)})
    json.dump(found[:400],open('carved.json','w'))

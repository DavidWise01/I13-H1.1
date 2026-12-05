"""Audit of anton_swap: (1) replay the admitted walk in numpy (every step took the top-ranked move, 11 gate programs each)
 and report, at each size, whether held-out / all 529 are exact (reported, never used); (2) the same swap walk run with ALL
 529 pairs as its population, to see how low an exact-everywhere network goes with this move set."""
import json,itertools,numpy as np
exec(open('anton_swap.py').read().split("inc=json.load")[0].split("exec(open('anton_neurons.py')")[0])
B=json.load(open('fe_01.json'));P,H=23,128;A=np.array(B['A']);c=np.array(B['c']);W=np.array(B['W']);d=np.array(B['d'])
pairs=[(a,b) for a in range(P) for b in range(P)];perm=np.random.default_rng(108).permutation(529)
def pop(ix): X=np.array([pairs[i] for i in ix]); return np.maximum(A[X[:,0]]+A[X[:,1]]+c,0),(X[:,0]+X[:,1])%P
(HT,YT),(HH,YH),(HA,YA)=pop(sorted(perm[:264])),pop(sorted(perm[264:])),pop(range(529))
def ex(keep,Hm,Y): return int(((Hm[:,keep]@W[:,keep].T+d).argmax(1)==Y).sum())
def walk(Hm,Y,keep):
    Cm=Hm[:,:,None]*W.T[None,:,:]; i=np.arange(len(Y)); path=[]
    def mg(L): t=L[i,Y].copy(); L=L.copy(); L[i,Y]=-1e9; return (t-L.max(1)).min()
    while True:
        base=Cm[:,keep,:].sum(1)+d; out=[x for x in range(H) if x not in keep]; best=None
        for k in keep:
            m=mg(base-Cm[:,k,:])
            if m>0 and (best is None or m>best[0]): best=(m,[x for x in keep if x!=k])
        for a,b in itertools.combinations(keep,2):
            L0=base-Cm[:,a,:]-Cm[:,b,:]
            for o in out:
                m=mg(L0+Cm[:,o,:])
                if m>0 and (best is None or m>best[0]): best=(m,sorted([x for x in keep if x not in (a,b)]+[o]))
        if best is None: return keep,path
        keep=best[1]; path.append(keep)
inc=json.load(open('anton_neurons.json'))['MARGIN']['kept']
end,path=walk(HT,YT,list(inc))
rows=[(len(k),ex(k,HT,YT),ex(k,HH,YH),ex(k,HA,YA)) for k in path]
print('training walk (size, train/264, hold/265, all/529):'); [print(' ',r) for r in rows]
endA,pathA=walk(HA,YA,list(inc)); print('all-529 walk from the same 51 stops at',len(endA),'exact on all:',ex(endA,HA,YA))
json.dump(dict(train_walk=rows,all_walk_end=[int(x) for x in endA],all_walk_sizes=[len(k) for k in pathA]),open('swap_audit.json','w'))

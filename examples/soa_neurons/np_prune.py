import json,numpy as np,time
B=json.load(open('fe_01.json'));P,H=23,128
A=np.array(B['A']);c=np.array(B['c']);W=np.array(B['W']);d=np.array(B['d'])
pairs=[(a,b) for a in range(P) for b in range(P)];perm=np.random.default_rng(108).permutation(529)
TR=np.array([pairs[i] for i in sorted(perm[:264])]);HO=np.array([pairs[i] for i in sorted(perm[264:])]);AL=np.array(pairs)
def acts(pop): return np.maximum(A[pop[:,0]]+A[pop[:,1]]+c,0)   # n x H
HT=acts(TR);YT=(TR[:,0]+TR[:,1])%P;HA=acts(AL);YA=(AL[:,0]+AL[:,1])%P
def ok(keep,Hm=HT,Y=YT):
    L=Hm[:,keep]@W[:,keep].T+d; return (L.argmax(1)==Y).all()
def margin(keep,Hm=HT,Y=YT):
    L=Hm[:,keep]@W[:,keep].T+d; t=L[np.arange(len(Y)),Y]; L2=L.copy();L2[np.arange(len(Y)),Y]=-1e9; return (t-L2.max(1)).min()
print('full ok',ok(list(range(H))),'margin',margin(list(range(H))))
norm=np.linalg.norm(W,axis=0)*np.abs(HT).mean(0)
def greedy(order):
    keep=list(range(H))
    while True:
        for k in order:
            if k in keep:
                t=[x for x in keep if x!=k]
                if ok(t): keep=t; break
        else: return keep
def greedy_best():  # remove the neuron whose removal leaves the largest margin
    keep=list(range(H))
    while True:
        best=None
        for k in keep:
            t=[x for x in keep if x!=k]
            if ok(t):
                m=margin(t)
                if best is None or m>best[0]: best=(m,t)
        if best is None: return keep
        keep=best[1]
t=time.time()
g1=greedy(list(np.argsort(norm)));print('contribution-order greedy',len(g1),'hold ok',ok(g1,acts(HO),(HO[:,0]+HO[:,1])%P),'all ok',ok(g1,HA,YA))
g2=greedy_best();print('max-margin greedy',len(g2),'all ok',ok(g2,HA,YA),time.time()-t)
rng=np.random.default_rng(0);S=[len(greedy(list(rng.permutation(H)))) for _ in range(200)]
print('random-order greedy x200: min',min(S),'median',np.median(S),'max',max(S))
json.dump(dict(g1=[int(x) for x in g1],g2=[int(x) for x in g2],rand=S),open('/tmp/claude-0/np_prune.json','w'))

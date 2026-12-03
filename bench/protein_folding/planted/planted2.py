"""Planted puzzles along a balance ladder: scarce/abundant sticky ratio from low to as high as a fold allows."""
import json, random
from planted import nb, D, energy, bound
L=8
def nonbond_map(C):
    occ={tuple(c):i for i,c in enumerate(C)}; n=len(C)
    return [[j for d in D for j in [occ.get(nb(tuple(C[i]),d))] if j is not None and abs(i-j)>1] for i in range(n)]
def plant_greedy(C, target_H, parity, mix, seed):
    """mix=0: random buried picks (low balance); mix=1: always the pick that adds fewest new partners (dense core)."""
    rnd=random.Random(seed); n=len(C); NB=nonbond_map(C)
    buried=[i for i in range(1,n-1) if i%2==parity and len(NB[i])==4]
    A=set(); Q=set()
    while len(A)+len(Q)<target_H:
        cand=[i for i in buried if i not in A]
        if not cand: break
        if rnd.random()<mix:
            if A:   # grow next to what we have: fewest new partners, ties broken at random
                best=min(len(set(NB[i])-Q) for i in cand); pool=[i for i in cand if len(set(NB[i])-Q)==best]
            else: pool=cand
        else: pool=cand
        i=rnd.choice(pool); A.add(i); Q.update(NB[i])
    seq=''.join('H' if (i in A or i in Q) else 'P' for i in range(n))
    return seq, len(A), len(Q)
def stats(seq):
    n=len(seq); he=sum(1 for i in range(n) if seq[i]=='H' and i%2==0); ho=seq.count('H')-he
    runs=[len(r) for r in seq.replace('P',' ').split()]
    return dict(H=seq.count('H'),even=he,odd=ho,balance=round(min(he,ho)/max(he,ho),3),mean_run=round(sum(runs)/len(runs),2),runs=len(runs))
if __name__=="__main__":
    d=json.load(open('chain300.json')); C=d['C']
    print('real', stats(d['seq']), 'ceiling', bound(d['seq']))
    out=[]
    for mix in (0.0,0.5,0.8,0.95,1.0):
        best=None
        for s in range(40):
            seq,a,q=plant_greedy(C,152,0,mix,1000*int(mix*100)+s)
            st=stats(seq); e=energy(seq,C); b=bound(seq)
            if e!=b: continue
            if best is None or st['balance']>best[1]['balance']: best=(seq,st,e)
        print('mix',mix,best[1],'optimum',best[2])
        out.append(dict(mix=mix,seq=best[0],opt=best[2],stats=best[1]))
    json.dump(out,open('ladder.json','w'))

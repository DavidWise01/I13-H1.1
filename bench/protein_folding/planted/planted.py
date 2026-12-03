"""Planted-optimum HP chains on the 8x8x8 torus: optimum known by construction (H455 / new subject)."""
import json, random, sys
L=8; D=[(1,0,0),(-1,0,0),(0,1,0),(0,-1,0),(0,0,1),(0,0,-1)]
def nb(c,d): return tuple((c[k]+d[k])%L for k in range(3))
def plant(C, target_H, parity, seed):
    rnd=random.Random(seed); n=len(C); occ={tuple(c):i for i,c in enumerate(C)}
    def nonbond(i):
        out=[]
        for d in D:
            j=occ.get(nb(tuple(C[i]),d))
            if j is not None and abs(i-j)>1: out.append(j)
        return out
    buried=[i for i in range(1,n-1) if i%2==parity and len(nonbond(i))==4]
    rnd.shuffle(buried)
    A=set(); Q=set()
    for i in buried:
        if len(A)+len(Q)>=target_H: break
        A.add(i); Q.update(nonbond(i))
        Q-=A
    seq=''.join('H' if (i in A or i in Q) else 'P' for i in range(n))
    return seq, sorted(A), len(buried)
def bound(seq):
    n=len(seq); b={}
    for p in (0,1):
        b[p]=sum((4 if 0<i<n-1 else 5) for i in range(n) if seq[i]=='H' and i%2==p)
    return min(b.values())
def energy(seq,C):
    occ={tuple(c):i for i,c in enumerate(C)}; E=0
    for i,c in enumerate(C):
        if seq[i]!='H': continue
        for d in D[::2]:
            j=occ.get(nb(tuple(c),d))
            if j is not None and abs(i-j)>1 and seq[j]=='H': E+=1
    return E
if __name__=="__main__":
    d=json.load(open('chain300.json')); C=d['C']
    out=[]
    for n in (60,120,200,300):
        for par in (0,1):
            seq,A,nb_=plant(C[:n], round(n*152/300), par, 454+n+par)
            e=energy(seq,C[:n]); b=bound(seq)
            print(n,'parity',par,'buried',nb_,'H',seq.count('H'),'|A|',len(A),'planted E',e,'bound',b,'OPTIMAL' if e==b else 'not tight')
            out.append(dict(n=n,parity=par,seq=seq,E=e,bound=b,C=C[:n]))
    json.dump(out,open('planted.json','w'))

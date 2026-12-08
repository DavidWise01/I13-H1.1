# Families by single linkage at <=50 beads, distance = beads differing after best wrap-around slide (32x4x4).
import json,sys,glob
import numpy as np
def ld(f): return np.array(json.load(open(f))['coords'][:300])%[32,4,4]
def dist(A,B):
    best=301
    for dx in range(32):
        for dy in range(4):
            for dz in range(4):
                C=(B+[dx,dy,dz])%[32,4,4]; best=min(best,int((C!=A).any(1).sum()))
    return best
if __name__=='__main__':
    fs=sys.argv[1:]; P=[ld(f) for f in fs]; n=len(fs)
    D=[[0 if i==j else dist(P[i],P[j]) for j in range(n)] for i in range(n)]
    fam=list(range(n))
    def root(i):
        while fam[i]!=i: i=fam[i]
        return i
    for i in range(n):
        for j in range(i):
            if D[i][j]<=50: fam[root(i)]=root(j)
    for i,f in enumerate(fs): print(f.split('/')[-1], 'family', root(i), 'nearest', min(D[i][j] for j in range(n) if j!=i))
    json.dump({'files':fs,'D':D},open('archive/ring/w49/fams_D.json','w'))

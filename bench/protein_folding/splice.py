"""SPLICE v0 (2026-12-04): cross two folds of the same 300-bead chain on the 8-torus (data side; 48 x 512 transforms x 300
cuts is past I-13's step ceiling). Align B to A by each of the cube's 48 turns/mirrors and the translations the beads vote for;
for every cut k, child = A[0..k] + B'[k+1..] (and B'[0..k] + A[k+1..]). Legal if the cut joins neighbouring cells and no cell is
used twice. Scores every legal child; writes the best. Children are then judged in I-13 like any fold.
usage: python3 splice.py A.json B.json OUT.json [top_translations=6]"""
import sys,json,itertools,collections,seqhelp
L=8;S=seqhelp.chain(1201,300);D=[(1,0,0),(-1,0,0),(0,1,0),(0,-1,0),(0,0,1),(0,0,-1)]
def contacts(P):
    pos={tuple(p):i for i,p in enumerate(P)}
    return sum(1 for i,p in enumerate(P) if S[i]=='H' for d in D if (j:=pos.get(tuple((a+e)%L for a,e in zip(p,d)))) is not None and j>i+1 and S[j]=='H')
def adj(p,q): return sum(min((a-b)%L,(b-a)%L) for a,b in zip(p,q))==1
def legal_cuts(X,Y):
    ix={tuple(p):i for i,p in enumerate(X)};bad=[0]*301
    for j,q in enumerate(Y):
        i=ix.get(tuple(q))
        if i is not None and i<j:  # X holds this cell at i, Y at j: cuts k in [i, j-1] put both in the child
            bad[i]+=1;bad[j]-=1
    run=0;ok=[]
    for k in range(299):
        run+=bad[k]
        if run==0 and adj(X[k],Y[k+1]): ok.append(k)
    return ok
A=json.load(open(sys.argv[1]))['coords'];B=json.load(open(sys.argv[2]))['coords'];top=int(sys.argv[4]) if len(sys.argv)>4 else 6
best=(-1,None,None);tried=legal=0;agree_max=0
for perm in itertools.permutations(range(3)):
    for sg in itertools.product((1,-1),repeat=3):
        R=[[sg[a]*b[perm[a]] for a in range(3)] for b in B]
        votes=collections.Counter(tuple((A[i][a]-R[i][a])%L for a in range(3)) for i in range(300))
        for t,v in votes.most_common(top):
            agree_max=max(agree_max,v)
            Bp=[[(r[a]+t[a])%L for a in range(3)] for r in R]
            for X,Y,tag in ((A,Bp,'A|B'),(Bp,A,'B|A')):
                for k in legal_cuts(X,Y):
                    tried+=1;C=X[:k+1]+Y[k+1:];c=contacts(C);legal+=1
                    if c>best[0]: best=(c,C,(perm,sg,t,k,tag,v))
print('most beads in the same cell under any alignment:',agree_max,'| legal children:',legal)
if best[1]:
    c,C,info=best;print('best child contacts',c,'| cut',info[3],info[4],'| alignment agreement',info[5])
    json.dump({'coords':C,'energy':-c,'splice':str(info)},open(sys.argv[3],'w'))

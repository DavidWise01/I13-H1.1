"""A balance-1.0 planted puzzle: two stacked 'ladders' on the 8x8x8 torus.
Layer 1 and layer 2 are all sticky; layers 0 and 3 are all plain and carry the chain's exits.
Every sticky bead has its two chain bonds = one in-layer partner + one bond out of the slab, so all four
of its other faces touch sticky beads. The parity ceiling is met exactly -> the fold is optimal."""
import json
from planted import energy, bound
from planted2 import stats
def snake(start_row=0):
    p=[]
    for r in range(8):
        cols=range(8) if r%2==0 else range(7,-1,-1)
        for c in cols: p.append((c,(r+start_row)%8))
    return p
def ladder(path, A, B):
    """cells visited: (p0,B),(p0,A),(p1,A),(p1,B),(p2,B),(p2,A),... ; A = sticky layer, B = exit layer"""
    out=[(path[0],B)]
    for k in range(len(path)):
        first,second=(B,A) if k%2==0 else (A,B)
        if k==0: out.append((path[0],A)); continue
        out.append((path[k],first)); out.append((path[k],second))
    return [(c[0],c[1],z) for c,z in out]
p=snake(); q=list(reversed(p))
LA=ladder(p,1,0); LB=ladder(q,2,3)
assert LA[-1][:2]==p[-1] and LB[0][:2]==q[0]==p[-1]
x,y=p[-1]
conn=[(x,y,7),(x,y,6),(x,y,5),(x,y,4)]
C=LA+conn+LB
# tail: 40 plain beads wandering layers 4..6 from (p0,3)
used=set(C); tail=[]; cur=C[-1]
import itertools
def nbrs(c):
    for d in ((1,0,0),(-1,0,0),(0,1,0),(0,-1,0),(0,0,1),(0,0,-1)):
        yield tuple((c[k]+d[k])%8 for k in range(3))
while len(C)+len(tail)<300:
    nxt=[n for n in nbrs(cur) if n not in used and n[2] in (4,5,6)]
    nxt.sort(key=lambda n:(n[2],n))
    if not nxt: raise SystemExit('tail stuck')
    cur=nxt[0]; used.add(cur); tail.append(cur)
C=[list(c) for c in C+tail]
seq=''.join('H' if c[2] in (1,2) and i<len(LA)+len(conn)+len(LB) else 'P' for i,c in enumerate(C))
L=8
ok=len(set(map(tuple,C)))==300 and all(sum(min((C[i][k]-C[i+1][k])%L,(C[i+1][k]-C[i][k])%L) for k in range(3))==1 for i in range(299))
print('valid',ok,'H',seq.count('H'),stats(seq),'energy',energy(seq,C),'ceiling',bound(seq))
print(seq)
json.dump(dict(seq=seq,C=C,opt=energy(seq,C)),open('ladder_fold.json','w'))

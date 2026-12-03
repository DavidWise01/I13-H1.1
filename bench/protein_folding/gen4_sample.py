import numpy as np, math
IT=1000
def walk(X,Y):
    C=X+1j*Y; Z=np.zeros_like(C); a=np.ones(C.shape,bool)
    for _ in range(IT):
        Z[a]=Z[a]**2+C[a]; a&=(Z.real**2+Z.imag**2)<=4
        if not a.any(): break
    return a
def cell_pts(n,i,j,k):
    # the k x k sub-points of generation-n cell (i, j): centres of its descendants k levels... (k = 10 or 100)
    s=10**n; w=2.5/s; t=(np.arange(k)+0.5)/k
    X=-2+w*(i+t)[None,:]; Y=-1.25+w*(j+t)[:,None]
    return np.broadcast_to(X,(k,k)),np.broadcast_to(Y,(k,k))
def mixed_children(n,i,j):
    # split cell (i,j) of gen n into 10x10 children; each child is mixed if its 10x10 grandchildren disagree
    X,Y=cell_pts(n,i,j,100); A=walk(X,Y).reshape(10,10,10,10).sum(axis=(1,3))
    return int(((A>0)&(A<100)).sum()), int(((A>0)&(A<100)).sum()>0)
def is_mixed(n,i,j):
    X,Y=cell_pts(n,i,j,10); a=walk(X,Y).sum(); return 0<a<100
rng=np.random.default_rng(42)
# generation 1: all 100 cells
m1=[(i,j) for j in range(10) for i in range(10) if is_mixed(1,i,j)]
r1=[mixed_children(1,i,j)[0] for i,j in m1]
# generation 2: candidates = children of mixed gen-1 cells; sample 120, keep the mixed ones
c2=[(i*10+a,j*10+b) for i,j in m1 for a in range(10) for b in range(10)]
pick=rng.permutation(len(c2))[:600]; m2=[c2[k] for k in pick if is_mixed(2,*c2[k])][:100]
r2=[mixed_children(2,i,j)[0] for i,j in m2]
# generation 3: children of the sampled mixed gen-2 cells; keep 100 mixed
c3=[(i*10+a,j*10+b) for i,j in m2 for a in range(10) for b in range(10)]
pick=rng.permutation(len(c3))[:800]; m3=[]
for k in pick:
    if is_mixed(3,*c3[k]): m3.append(c3[k])
    if len(m3)>=100: break
r3=[mixed_children(3,i,j)[0] for i,j in m3]
for n,r,m in ((1,r1,m1),(2,r2,m2),(3,r3,m3)):
    mu=np.mean(r); se=np.std(r)/math.sqrt(len(r))
    print('gen %d -> %d: mixed parents sampled %d, mixed children per mixed parent %.2f +- %.2f, dimension %.3f'%(n,n+1,len(r),mu,se,math.log10(mu)))
print('gen1 mixed count at 1000 steps:',len(m1))

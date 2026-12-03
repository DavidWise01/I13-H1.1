import numpy as np, math
IT=1000
def walk(X,Y):
    C=X+1j*Y; Z=np.zeros_like(C); a=np.ones(C.shape,bool)
    for _ in range(IT):
        Z[a]=Z[a]**2+C[a]; a&=(Z.real**2+Z.imag**2)<=4
        if not a.any(): break
    return a
def pts(n,i,j,k):
    s=8**n; w=2.5/s; t=(np.arange(k)+0.5)/k
    return np.broadcast_to(-2+w*(i+t)[None,:],(k,k)),np.broadcast_to(-1.25+w*(j+t)[:,None],(k,k))
def is_mixed(n,i,j):
    a=walk(*pts(n,i,j,8)).sum(); return 0<a<64
def mixed_children(n,i,j):
    A=walk(*pts(n,i,j,64)).reshape(8,8,8,8).sum(axis=(1,3)); return int(((A>0)&(A<64)).sum())
rng=np.random.default_rng(42)
m1=[(i,j) for j in range(8) for i in range(8) if is_mixed(1,i,j)]
r=[[mixed_children(1,i,j) for i,j in m1]]
cur=m1
for n in (2,3):
    c=[(i*8+a,j*8+b) for i,j in cur for a in range(8) for b in range(8)]
    pick=rng.permutation(len(c)); nxt=[]
    for k in pick:
        if is_mixed(n,*c[k]): nxt.append(c[k])
        if len(nxt)>=100: break
    r.append([mixed_children(n,i,j) for i,j in nxt]); cur=nxt
print('gen1 mixed (of 64):',len(m1))
for n,x in zip((1,2,3),r):
    mu=np.mean(x); print('gen %d->%d scale 1/%d -> 1/%d: sampled %d, mixed kids %.2f +- %.2f, dimension log8 = %.3f'%(n,n+1,8**n,8**(n+1),len(x),mu,np.std(x)/math.sqrt(len(x)),math.log(mu,8)))

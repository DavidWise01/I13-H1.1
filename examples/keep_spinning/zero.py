r"""v0+15: start at rest (x0 y0 z0), whole pinned push at strength K toward the starting ring. Args: K steps.
Energy is reported as a share of the ring's starting energy E0. Snapshots every 10 steps for the n/s/e/w split."""
import sys,json,math
sys.path.insert(0,'/home/claude/i13-inference/examples/ring_wide'); import wide
M,NZ=7,16; MN=M*NZ
K=sys.argv[1]; NS=int(sys.argv[2])
_orig=wide.run; wide.run=lambda src: _orig(src.replace('I ZC <- SZA / SZB','I ZC <- SZA / (SZB + 0.000000000001)'))  # rest: no ring yet, guard the centroid
base=(wide.lib(M,NZ,0.01,0.04)+wide.SQ).replace('I H <- 0.0625','I H <- 0.125')
S=wide.Sim(M,NZ,0.01,0.04); S.L=base
X0=wide.rd(S.go(wide.INIT_RING(3)+wide.outs('x','X',2*MN)),'x',2*MN)
E0=json.load(open('q_bk4f.json'))['h'][0][1]
L=base.replace("e2w(X, i, j) / (s * s)\n","e2w(X, i, j) / (s * s) + KAP * (TT[k] - X[k])\n",1).replace("NU * e2(X, MN, i, j)\n","NU * e2(X, MN, i, j) + KAP * (TT[MN + k] - X[MN + k])\n",1)
S.L=L+f'I KAP <- {K}\nI TT <- {wide.arr(X0)}\n'
X=[0.0]*(2*MN); hist=[]; snaps=[]
for n in range(NS+1):
    if n%10==0: snaps.append(X[:])
    R1,X1,d=S.stage(X,'A'); hist.append((n,)+d)
    if n==NS or not all(math.isfinite(x) for x in X1): break
    _,X=S.stage(X1,'B',X,R1)
json.dump(dict(h=hist,E0=E0,snaps=snaps,X=X,vm=S.vm),open(f'q_zero_{K}.json','w'))
h=hist; print(K,'E/E0',h[-1][1]/E0,'dEdt/D',(h[-1][3]/h[-1][2]) if h[-1][2] else 0,'max|X|',max(abs(x) for x in X),'vm',S.vm,flush=True)

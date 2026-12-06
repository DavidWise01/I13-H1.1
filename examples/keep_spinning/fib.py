r"""v0+13: pinned clamp (no riding) toward the starting ring, strength 4, on the N cells nearest the core (s=0.4, z=1),
ties ordered by 15-degree sector (360/4/3/2). Args: N steps [far]. 'far' = the N cells farthest from the core (known-bad)."""
import sys,json,math
sys.path.insert(0,'/home/claude/i13-inference/examples/ring_wide'); import wide
M,NZ=7,16; MN=M*NZ; H=0.125
N=int(sys.argv[1]); NS=int(sys.argv[2]); far=len(sys.argv)>3 and sys.argv[3]=='far'
cells=sorted((round(math.hypot((i+1)*H-0.4,j*H-1.0),6),(math.degrees(math.atan2(j*H-1.0,(i+1)*H-0.4))%360)//15,i*NZ+j) for i in range(M) for j in range(NZ))
pick=set(c[2] for c in (cells[-N:] if far else cells[:N]))
MK=[1.0 if k in pick else 0.0 for k in range(MN)]
base=(wide.lib(M,NZ,0.01,0.04)+wide.SQ).replace('I H <- 0.0625','I H <- 0.125')
S=wide.Sim(M,NZ,0.01,0.04); S.L=base
X0=wide.rd(S.go(wide.INIT_RING(3)+wide.outs('x','X',2*MN)),'x',2*MN)
L=base.replace("e2w(X, i, j) / (s * s)\n","e2w(X, i, j) / (s * s) + KAP * MK[k] * (TT[k] - X[k])\n",1).replace("NU * e2(X, MN, i, j)\n","NU * e2(X, MN, i, j) + KAP * MK[k] * (TT[MN + k] - X[MN + k])\n",1)
assert L.count('KAP * MK')==2
S.L=L+f'I KAP <- 4\nI TT <- {wide.arr(X0)}\nI MK <- {wide.arr(MK)}\n'
X=X0[:]; hist=[]
for n in range(NS+1):
    R1,X1,d=S.stage(X,'A'); hist.append((n,)+d)
    if n==NS or not all(math.isfinite(x) for x in X1): break
    _,X=S.stage(X1,'B',X,R1)
tag=f'{N}{"far" if far else ""}_{NS}'
json.dump(dict(h=hist,X=X,cells=sorted(pick),vm=S.vm),open(f'q_fib_{tag}.json','w'))
h=hist; print(tag,'kept',h[-1][1]/h[0][1],'dEdt/D',h[-1][3]/h[-1][2],'Pin',h[-1][3]+h[-1][2],'zc',h[-1][4],'vm',S.vm,flush=True)

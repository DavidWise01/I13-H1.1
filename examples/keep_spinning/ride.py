r"""v0+7: the push rides with the ring. Target = starting ring shifted along z by whole rows to the ring's current centre."""
import sys,json,math
sys.path.insert(0,'/home/claude/i13-inference/examples/ring_wide'); import wide
import onequad
from gen import lit
M,NZ=7,16; MN=M*NZ; H=0.125
base=(wide.lib(M,NZ,0.01,0.04)+wide.SQ).replace('I H <- 0.0625','I H <- 0.125')
S=wide.Sim(M,NZ,0.01,0.04); S.L=base
X0=wide.rd(S.go(wide.INIT_RING(3)+wide.outs('x','X',2*MN)),'x',2*MN)
L=base.replace("e2w(X, i, j) / (s * s)\n","e2w(X, i, j) / (s * s) + KAP * (TT[k] - X[k])\n",1).replace("NU * e2(X, MN, i, j)\n","NU * e2(X, MN, i, j) + KAP * (TT[MN + k] - X[MN + k])\n",1)
assert L.count('KAP * (TT')==2
SHF='def shf(I A, I O, I k) { if k >= MN { -> O } I i <- (k - k % NZ) / NZ  I j <- k % NZ  I jj <- (j - KS + 4 * NZ) % NZ  O[k] <- A[i * NZ + jj]  O[MN + k] <- A[MN + i * NZ + jj] -> shf(A, O, k + 1) }\n'
def setL(ks): S.L=L+f'I KAP <- 4\nI T0 <- {wide.arr(X0)}\nI KS <- {ks}\n'+SHF+f'I TT <- shf(T0, {wide.arr([0]*(2*MN))}, 0)\n'
X=X0[:]; hist=[]; ks=0; shifts=[]
for n in range(61):
    setL(ks); R1,X1,d=S.stage(X,'A'); hist.append((n,)+d); shifts.append(ks)
    if n==60: break
    _,X=S.stage(X1,'B',X,R1)
    ks=int(round((d[3]-1.0)/H))
# split against the final shifted target, as in split.py
setL(ks)
v=S.go(f'I XS <- {wide.arr(X)}\n'+''.join(f'I t{q} <- TT[{q}]\n' for q in range(2*MN)))
TT=[float(v[f't{q}']) for q in range(2*MN)]
json.dump(dict(h=hist,X0=X0,X=X,TT=TT,shifts=shifts,vm=S.vm),open('q_ride.json','w'))
h=hist; print('kept',h[-1][1]/h[0][1],'dEdt/D',h[-1][3]/h[-1][2],'zc',h[-1][4],'shift',ks,'vm',S.vm)

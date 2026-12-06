r"""v0+12 governor (from gentle.py, args: mode[gov|bad] steps). K reset each step from last E: gov K=3(1-E/E*) floored 0; bad K=-3(1-E/E*). E*=0.82 E0. v0+10: a masked push that rides with the ring. Target and mask both shift by whole rows to follow the ring's centre.
Masks: 'corner' = dark inner corner (rows i <= 2, z outside [1,2)); shells around the core (s = 0.4, z = 1): C, ii, io, oi, oo."""
import sys,json,math
sys.path.insert(0,'/home/claude/i13-inference/examples/ring_wide'); import wide
M,NZ=7,16; MN=M*NZ; H=0.125
def band(r): return 'C' if r<0.1 else 'ii' if r<0.2 else 'io' if r<0.3 else 'oi' if r<0.45 else 'oo'
def mask(which):
    m=[]
    for i in range(M):
        for j in range(NZ):
            if which=='corner': m.append(1.0 if (i<=2 and not (1.0<=j*H<2.0)) else 0.0)
            else: m.append(1.0 if band(math.hypot((i+1)*H-0.4,j*H-1.0))==which else 0.0)
    return m
mode=sys.argv[1]; NS=int(sys.argv[2]); job='ii'; MK=mask(job)
def kex(k): return f'0 - {-k:.8f}' if k<0 else f'{k:.8f}'
base=(wide.lib(M,NZ,0.01,0.04)+wide.SQ).replace('I H <- 0.0625','I H <- 0.125')
S=wide.Sim(M,NZ,0.01,0.04); S.L=base
X0=wide.rd(S.go(wide.INIT_RING(3)+wide.outs('x','X',2*MN)),'x',2*MN)
L=base.replace("e2w(X, i, j) / (s * s)\n","e2w(X, i, j) / (s * s) + KAP * MM[k] * (TT[k] - X[k])\n",1).replace("NU * e2(X, MN, i, j)\n","NU * e2(X, MN, i, j) + KAP * MM[k] * (TT[MN + k] - X[MN + k])\n",1)
assert L.count('KAP * MM')==2
SHF='def shf(I A, I O, I k) { if k >= MN { -> O } I i <- (k - k % NZ) / NZ  I j <- k % NZ  I jj <- (j - KS + 4 * NZ) % NZ  O[k] <- A[i * NZ + jj]  O[MN + k] <- A[MN + i * NZ + jj] -> shf(A, O, k + 1) }\n'
Z=wide.arr([0]*(2*MN))
def setL(ks,kap): S.L=L+f'I KAP <- {kex(kap)}\nI T0 <- {wide.arr(X0)}\nI M0 <- {wide.arr(MK+MK)}\nI KS <- {ks}\n'+SHF+f'I TT <- shf(T0, {Z}, 0)\nI MM <- shf(M0, {Z}, 0)\n'
X=X0[:]; hist=[]; ks=0; shifts=[]; kap=0.0; ES=None; kaps=[]
for n in range(NS+1):
    setL(ks,kap); R1,X1,d=S.stage(X,'A'); hist.append((n,)+d); shifts.append(ks); kaps.append(kap)
    if ES is None: ES=0.82*d[0]
    kap=3*(1-d[0]/ES); kap=max(kap,0.0) if mode=='gov' else -kap
    if n==NS or not all(math.isfinite(x) for x in X1): break
    _,X=S.stage(X1,'B',X,R1)
    ks=int(round((d[3]-1.0)/H))
json.dump(dict(h=hist,X0=X0,X=X,shifts=shifts,kaps=kaps,cells=sum(MK),vm=S.vm),open(f'q_gov_{mode}.json','w'))
h=hist; print(mode,'K',kap,'cells',sum(MK),'kept',h[-1][1]/h[0][1],'dEdt/D',h[-1][3]/h[-1][2],'Pin',h[-1][3]+h[-1][2],'zc',h[-1][4],'shift',ks,'vm',S.vm,flush=True)

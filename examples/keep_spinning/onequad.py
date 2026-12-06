r"""v0+1: drive only the light side. Coarse grid (8 x 16, h = 1/8; dt = 0.04, 40 steps, t = 1.6), narrow tube.
 Flag: the solver is axisymmetric, so quad a and quad b are one field seen twice (the cut's left half mirrors the right).
 Driving 'only a' therefore drives a and b together: the light (top) half, z in [1, 2) above the ring's centre z = 1.
 Runs: drive on the light half only; on the dark half only; on both (the coarse twin of v0's kappa = 5); off;
 known-bad: light half driven the wrong way (kappa = -5). Readings: total energy kept, drive power vs friction at the end,
 and the energy held in the light half and in the dark half (pi h^2 sum (psi s eta + G^2/s) over each half)."""
import sys,json,math
sys.path.insert(0,'/home/claude/i13-inference/examples/ring_wide'); import wide
from gen import lit
M,NZ=7,16; MN=M*NZ
def mask(which):
    m=[]
    for i in range(M):
        for j in range(NZ):
            top= 1.0 <= j*0.125 < 2.0
            m.append(1.0 if (which=='both' or (which=='light' and top) or (which=='dark' and not top) or (which=='darkinner' and not top and i<=2)) else 0.0)
    return m
def sim(kap,which,nsteps,tag):
    base=(wide.lib(M,NZ,0.01,0.04)+wide.SQ).replace('I H <- 0.0625','I H <- 0.125')
    S=wide.Sim(M,NZ,0.01,0.04); S.L=base
    X0=wide.rd(S.go(wide.INIT_RING(3)+wide.outs('x','X',2*MN)),'x',2*MN)
    L=base.replace("e2w(X, i, j) / (s * s)\n","e2w(X, i, j) / (s * s) + KAP * MK[k] * (TT[k] - X[k])\n",1)
    L=L.replace("NU * e2(X, MN, i, j)\n","NU * e2(X, MN, i, j) + KAP * MK[k] * (TT[MN + k] - X[MN + k])\n",1)
    assert L.count('KAP * MK')==2
    S.L=L+f'I KAP <- {lit(kap)}\nI TT <- {wide.arr(X0)}\nI MK <- {wide.arr(mask(which))}\n'
    X=X0[:]; hist=[]
    for n in range(nsteps+1):
        R1,X1,d=S.stage(X,'A'); hist.append((n,)+d)
        if n==nsteps or not all(math.isfinite(x) for x in X1) or abs(d[0])>1e3: break
        _,X=S.stage(X1,'B',X,R1)
    halves=[]
    for Y in (X0,X):
        P=S.psi(Y)
        v=S.go(f'I X <- {wide.arr(Y)}\nI P <- {wide.arr(P)}\nI MK <- {wide.arr(mask("light"))}\n'
               'def hs(I k, I lt, I dk) { if k >= MN { -> [lt, dk] } I s <- sv((k - k % NZ) / NZ)  I e <- P[k] * s * X[k] + X[MN + k] * X[MN + k] / s  if MK[k] > 0 { -> hs(k + 1, lt + e, dk) } -> hs(k + 1, lt, dk + e) }\n'
               'I HH <- hs(0, 0, 0)\nI EL <- PI * HH[0] * H * H\nI ED <- PI * HH[1] * H * H\n')
        halves.append((float(v['EL']),float(v['ED'])))
    return dict(h=hist,halves=halves,vm=S.vm,tag=tag,X0=X0,X=X)
if __name__=='__main__':
    job=sys.argv[1]
    if job=='corner':
        out=sim(4,'darkinner',60,job); json.dump(out,open('q_corner.json','w')); h=out['h']
        print('corner kept',h[-1][1]/h[0][1],'dEdt/D',h[-1][3]/h[-1][2],'Pin',h[-1][3]+h[-1][2],'D',h[-1][2],'zc',h[-1][4],'vm',out['vm']); sys.exit()
    if job=='bk4f':
        out=sim(4,'both',60,job); json.dump(out,open('q_bk4f.json','w')); print('bk4f done',out['h'][-1][1]/out['h'][0][1],out['vm']); sys.exit()
    if job=='free':
        out=sim(0,'both',40,job); json.dump(out,open('q_free.json','w')); print('free done',out['vm']); sys.exit()
    if job.startswith('bk'):
        k=float(job[2:]); out=sim(k,'both',60,job); json.dump(out,open(f'q_{job}.json','w')); h=out['h']
        print(job,'kept',h[-1][1]/h[0][1],'dEdt',h[-1][3],'D',h[-1][2],'vm',out['vm']); sys.exit()
    if job.startswith('dk'):
        k=float(job[2:]); out=sim(k,'dark',60,job); json.dump(out,open(f'q_{job}.json','w')); h=out['h']
        print(job,'kept',h[-1][1]/h[0][1],'dEdt',h[-1][3],'D',h[-1][2],'halves',out['halves'],'vm',out['vm']); sys.exit()
    cfg={'light':(5,'light'),'dark':(5,'dark'),'both':(5,'both'),'off':(0,'both'),'bad':(-5,'light')}[job]
    out=sim(cfg[0],cfg[1],40,job); json.dump(out,open(f'q_{job}.json','w'))
    h=out['h']; print(job,'kept',h[-1][1]/h[0][1],'Pin',h[-1][3]+h[-1][2],'D',h[-1][2],'halves',out['halves'],'vm',out['vm'])

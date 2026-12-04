import numpy as np, json, sys
sys.argv=['x']; exec(open('F2.py').read().split('# 1. identity test')[0])
def walk(t,S):
    out=[]
    for s in S:
        for it in range(60):
            w,dth,_=state(t); f=th(w)-thc-1j*s; step=f/dth
            if abs(step)>0.2: step*=0.2/abs(step)
            t-=step
            if abs(step)<1e-13: break
        w,dth,_=state(t); out.append((s,t,dth,abs(th(w)-thc-1j*s)))
    return out
Sfull=np.concatenate([np.linspace(0.4,0.02,200)[:-1],np.geomspace(0.02,1e-10,500)])
i0=np.argmin(abs(Sfull-0.03)); 
up=walk(complex(3.341490,-2.397858),Sfull[:i0+1][::-1])[::-1]; dn=walk(complex(3.341490,-2.397858),Sfull[i0+1:])
o=up+dn; print('worst residual',max(x[3] for x in o))
s=np.array([x[0] for x in o])[::-1]; tt=np.array([x[1] for x in o])[::-1]; D=np.array([x[2] for x in o])[::-1]
np.save('cutA.npy',np.c_[s,tt,D])
print('branch A t0 at s=0.3,0.03,1e-3,1e-6,1e-10:',[f'{tt[np.argmin(abs(s-v))]:.4f}' for v in (0.3,0.03,1e-3,1e-6,1e-10)])
print('|theta_A\'|/s at s=1e-3,1e-6,1e-10:',[f'{abs(D[np.argmin(abs(s-v))])/v:.4f}' for v in (1e-3,1e-6,1e-10)])
B=np.load('cut.npy'); print('|theta_B\'|/s at same:',[f'{abs(B[np.argmin(abs(B[:,0].real-v)),2])/v:.4f}' for v in (1e-3,1e-6,1e-10)])

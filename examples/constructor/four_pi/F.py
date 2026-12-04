import numpy as np, json, sys
sys.path.insert(0,'/home/claude/straight'); import theory as T
IAC=1.2; IDC=0.8366259; T.IAC=IAC
M_,ws,lam=T.straighten(IDC)
P=json.load(open('/home/claude/sing/pinch.json'))['1.2']; x0=P['t0c'][0]; sgn=-1 if P['t0c'][1]<0 else 1
def A(t): a=(IDC+IAC*np.sin(t))/2; return np.array([[-0.5,a],[-a,0.5]],dtype=complex)
def prop(t_from,t_to,hmax=0.002):
    """propagator U(t_to, t_from) of X' = A(t) X along the straight segment"""
    U=np.eye(2,dtype=complex); L=t_to-t_from; s=0.0
    while s<1.0:
        t=t_from+L*s; a=abs((IDC+IAC*np.sin(t))/2); ds=min(hmax/max(1.0,a)/max(abs(L),1e-12),1.0-s)
        f=lambda ss,U: L*(A(t_from+L*ss)@U)
        k1=f(s,U); k2=f(s+ds/2,U+ds/2*k1); k3=f(s+ds/2,U+ds/2*k2); k4=f(s+ds,U+ds*k3)
        U=U+ds/6*(k1+2*k2+2*k3+k4); s+=ds
    return U
dthdw=lambda w: -1j*(1/(w-ws)-1/(w-np.conj(ws)))
theta=lambda w: -1j*np.log((w-ws)/(w-np.conj(ws)))
U_T0=prop(0.0,2*np.pi)                         # U(T,0)
U_0t=prop(complex(x0,0),0.0)                    # U(0, x0): state at x0 -> state at 0
dY=0.0005; Ys=np.arange(0.0,4.5+1e-12,dY); rows=[]
cur=complex(x0,0)
for k,Y in enumerate(Ys):
    if k>0:
        nxt=complex(x0,sgn*Y); U_0t=U_0t@prop(nxt,cur,hmax=0.002); cur=nxt
    X0=U_0t@np.array([1j,1.0]); w0=X0[0]/X0[1]
    XT=U_T0@X0; wT=XT[0]/XT[1]; ciT=XT[1]                       # c_T i + d_T  (U(T,t0) = U(T,0) U(0,t0))
    dg=4*np.pi*dthdw(wT)/ciT**2
    rows.append((Y,theta(w0),dg))
Y=np.array([r[0] for r in rows]); TH=np.unwrap(np.array([r[1] for r in rows]).real)+1j*np.array([r[1] for r in rows]).imag; DG=np.array([r[2] for r in rows])
np.save('path.npy',np.c_[Y,TH,DG])
print('theta at Y=0, 1, 2, 3, 4.5:',[f'{TH[int(y/dY)]:.6f}' for y in (0,1,2,3,4.5)],' theta_c(pinch)=',P['theta_c'])
print('|jump| at Y=1, 2, 3, 4:',[f'{abs(DG[int(y/dY)]):.3e}' for y in (1,2,3,4)])

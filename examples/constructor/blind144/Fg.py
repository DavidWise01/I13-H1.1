"""Generic: the up-cut, the Laplace wave integral and the ceiling, at any (iac, idc).  Same maths as four_pi/F2,F4,hinf."""
import numpy as np, json, sys, time
sys.path.insert(0,'/home/claude/straight'); import theory as T
from scipy.interpolate import CubicSpline
def build(IAC,IDC,x0):
    T.IAC=IAC; M_,ws,lam=T.straighten(IDC); wsc=np.conj(ws)
    def A(t): a=(IDC+IAC*np.sin(t))/2; return np.array([[-0.5,a],[-a,0.5]],dtype=complex)
    def prop(t_from,t_to,hmax=0.004):
        U=np.eye(2,dtype=complex); L=t_to-t_from; s=0.0
        if abs(L)==0: return U
        while s<1.0-1e-15:
            t=t_from+L*s; a=abs((IDC+IAC*np.sin(t))/2); ds=min(hmax/max(1.0,a)/abs(L),1.0-s)
            k1=L*(A(t)@U); k2=L*(A(t+L*ds/2)@(U+ds/2*k1)); k3=L*(A(t+L*ds/2)@(U+ds/2*k2)); k4=L*(A(t+L*ds)@(U+ds*k3))
            U=U+ds/6*(k1+2*k2+2*k3+k4); s+=ds
        return U
    dthdw=lambda w: -1j*(1/(w-ws)-1/(w-wsc)); thraw=lambda w: -1j*np.log((w-ws)/(w-wsc))
    dY=0.01; YT=np.arange(0,6+1e-9,dY); TAB=[]; U=prop(complex(x0,0),0.0); cur=complex(x0,0)
    for k,Y in enumerate(YT):
        if k: nxt=complex(x0,-Y); U=U@prop(nxt,cur); cur=nxt
        TAB.append(U.copy())
    def state(t):
        k=int(np.clip(round(-t.imag/dY),0,len(YT)-1)); U=TAB[k]@prop(t,complex(x0,-YT[k]))
        X0=U@np.array([1j,1.0]); w0=X0[0]/X0[1]; return w0, dthdw(w0)*1j/X0[1]**2
    thc=thraw(state(complex(x0,-6.0))[0])
    th=lambda w: (lambda z: z-2*np.pi*np.round((z-thc).real/(2*np.pi)))(thraw(w))
    return dict(state=state,th=th,thc=thc,ws=ws,lam=lam,IAC=IAC,IDC=IDC,x0=x0)
def cut(E,start=None):
    state,th,thc=E['state'],E['th'],E['thc']
    S=np.concatenate([np.linspace(0.4,0.02,200)[:-1],np.geomspace(0.02,1e-10,500)])
    t=start if start is not None else complex(E['x0'],-0.6); out=[]
    for s in S:
        for it in range(40):
            w,dth=state(t); f=th(w)-thc-1j*s; step=f/dth
            if abs(step)>0.3: step*=0.3/abs(step)
            t-=step
            if abs(step)<1e-13*max(1,abs(t)): break
        w,dth=state(t); out.append((s,t,dth,abs(th(w)-thc-1j*s)))
    s=np.array([o[0] for o in out])[::-1]; tt=np.array([o[1] for o in out])[::-1]; D=np.array([o[2] for o in out])[::-1]
    return s,tt,D,max(o[3] for o in out)
def laplace(s,D):
    u=np.log(s); sp=CubicSpline(u,np.imag(D)/s); U=np.linspace(u[0],u[-1],400001); SS=np.exp(U); HH=sp(U)
    def L(q): f=HH*SS*SS*np.exp(-q*SS); return np.sum((f[1:]+f[:-1])/2*np.diff(U))
    return L
def ceiling(E):
    state=E['state']; t=complex(np.pi/2,-6.0); w,d=state(t); c=np.log(d)-(1j*E['IAC']*np.cos(t)-1j*E['IDC']*t)
    return (c.imag-E['IDC']*np.pi/2)%(2*np.pi)

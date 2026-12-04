"""Read F off the escape.  Identity under test: the jump of g equals -4*pi*i * dtheta/dt0 (the push jumps by how fast
the straightened angle moves with the singular moment).  Then the waves are a pure Laplace integral along the
cut hanging UP from theta_c:  g_hat_{-q} = 2 e^{i q theta_c} * Int_0^inf theta'(t0(s)) e^{-q s} ds,  theta(t0(s)) = theta_c + i s."""
import numpy as np, json, sys, time
sys.path.insert(0,'/home/claude/straight'); import theory as T
IAC=1.2; IDC=0.8366259; T.IAC=IAC
M_,ws,lam=T.straighten(IDC); wsc=np.conj(ws)
P=json.load(open('/home/claude/sing/pinch.json'))['1.2']; x0=P['t0c'][0]
def A(t): a=(IDC+IAC*np.sin(t))/2; return np.array([[-0.5,a],[-a,0.5]],dtype=complex)
def prop(t_from,t_to,hmax=0.004):
    U=np.eye(2,dtype=complex); L=t_to-t_from; s=0.0
    if abs(L)==0: return U
    while s<1.0-1e-15:
        t=t_from+L*s; a=abs((IDC+IAC*np.sin(t))/2); ds=min(hmax/max(1.0,a)/abs(L),1.0-s)
        k1=L*(A(t)@U); k2=L*(A(t+L*ds/2)@(U+ds/2*k1)); k3=L*(A(t+L*ds/2)@(U+ds/2*k2)); k4=L*(A(t+L*ds)@(U+ds*k3))
        U=U+ds/6*(k1+2*k2+2*k3+k4); s+=ds
    return U
dthdw=lambda w: -1j*(1/(w-ws)-1/(w-wsc))
thraw=lambda w: -1j*np.log((w-ws)/(w-wsc))
t0=time.time()
U_T0=prop(0.0,2*np.pi)
# table of U(0, x0 - iY) every 0.01 in Y, to Y=6
dY=0.01; YT=np.arange(0,6+1e-9,dY); TAB=[]; U=prop(complex(x0,0),0.0); cur=complex(x0,0)
for k,Y in enumerate(YT):
    if k: nxt=complex(x0,-Y); U=U@prop(nxt,cur); cur=nxt
    TAB.append(U.copy())
print('table',round(time.time()-t0,1),'s',flush=True)
def U0(t):   # U(0,t) for t near the vertical line
    k=int(np.clip(round(-t.imag/dY),0,len(YT)-1)); tk=complex(x0,-YT[k]); return TAB[k]@prop(t,tk)
def state(t):
    U=U0(t); X0=U@np.array([1j,1.0]); w0=X0[0]/X0[1]; d0=1j/X0[1]**2       # dw0/dt0
    XT=U_T0@X0; wT=XT[0]/XT[1]; dg=4*np.pi*dthdw(wT)/XT[1]**2
    return w0, dthdw(w0)*d0, dg
# theta_c = the limit at depth 6
w6,_,_=state(complex(x0,-6.0)); thc=thraw(w6)
th=lambda w: (lambda z: z-2*np.pi*np.round((z-thc).real/(2*np.pi)))(thraw(w))
print('theta_c',thc)
# 1. identity test on the vertical line, and dw0/dt0 vs finite difference
idt=[]
for Y in (0.5,1.0,1.5,2.0,2.5,3.0):
    t=complex(x0,-Y); w,dth,dg=state(t); h=1e-5
    fd=(th(state(t+h)[0])-th(state(t-h)[0]))/(2*h)
    idt.append(dict(Y=Y,ratio=dg/(-4j*np.pi*dth),fd_check=abs(fd/dth-1)))
    print(f'  Y={Y}: jump/(-4 pi i theta\') = {dg/(-4j*np.pi*dth):.12f}   theta\' vs finite diff rel err {abs(fd/dth-1):.1e}')
# 2. the up-cut: solve theta(t0) = theta_c + i s by Newton, walking s down from 0.4 to 1e-10
S=np.concatenate([np.linspace(0.4,0.02,200)[:-1],np.geomspace(0.02,1e-10,500)])
t=complex(x0,-0.6); out=[]
for s in S:
    for it in range(40):
        w,dth,_=state(t); f=th(w)-thc-1j*s; step=f/dth
        if abs(step)>0.3: step*=0.3/abs(step)
        t-=step
        if abs(step)<1e-13*max(1,abs(t)): break
    w,dth,dg=state(t); out.append((s,t,dth,abs(th(w)-thc-1j*s)))
print('cut solved',round(time.time()-t0,1),'s; worst residual',max(o[3] for o in out),flush=True)
s=np.array([o[0] for o in out])[::-1]; tt=np.array([o[1] for o in out])[::-1]; D=np.array([o[2] for o in out])[::-1]
np.save('cut.npy',np.c_[s,tt,D])
print('t0 along cut at s=0.3,0.03,1e-3,1e-6,1e-10:',[f'{tt[np.argmin(abs(s-v))]:.4f}' for v in (0.3,0.03,1e-3,1e-6,1e-10)])
json.dump(dict(theta_c=[thc.real,thc.imag],identity=[dict(Y=d['Y'],ratio=[d['ratio'].real,d['ratio'].imag],fd=d['fd_check']) for d in idt]),open('F2.json','w'),indent=1)

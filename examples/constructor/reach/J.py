"""How the singular point moves with the spoiler.  theta_c(b) = theta_c + b*J_inf,
J(Y*) = Int_{t*}^{0} theta_w(w0) * [1/(c(s) w(s) + d(s))^2] * F(w(s)) ds,   F(w) = -2w(1-w^2)/(1+w^2),
w(s): the b=0 solution with w(t*) = i, t* = x0 - iY*; (c,d) = bottom row of U(0,s)."""
import numpy as np, json, sys
sys.path.insert(0,'/home/claude/blind'); import Fg
P=json.load(open('/home/claude/sing/pinch.json'))['1.2']; x0=P['t0c'][0]
IAC=1.2; IDC=0.8366327731081151
import theory as T
T.IAC=IAC; M_,ws,lam=T.straighten(IDC); wsc=np.conj(ws)
def A(t): a=(IDC+IAC*np.sin(t))/2; return np.array([[-0.5,a],[-a,0.5]],dtype=complex)
def prop(t_from,t_to,hmax=0.002):
    U=np.eye(2,dtype=complex); L=t_to-t_from; s=0.0
    if abs(L)==0: return U
    while s<1.0-1e-15:
        t=t_from+L*s; a=abs((IDC+IAC*np.sin(t))/2); ds=min(hmax/max(1.0,a)/abs(L),1.0-s)
        k1=L*(A(t)@U); k2=L*(A(t+L*ds/2)@(U+ds/2*k1)); k3=L*(A(t+L*ds/2)@(U+ds/2*k2)); k4=L*(A(t+L*ds)@(U+ds*k3))
        U=U+ds/6*(k1+2*k2+2*k3+k4); s+=ds
    return U
thw=lambda w: -1j*(1/(w-ws)-1/(w-wsc))
F=lambda w: -2*w*(1-w*w)/(1+w*w)
# path from 0 -> x0 (real) -> x0 - iY*, tabulate U(0,s) at fine steps
pts=[]; U=np.eye(2,dtype=complex)
xs=np.linspace(0,x0,1201); cur=0.0
for x in xs:
    U=U@prop(complex(x),complex(cur)) if x!=cur else U; cur=x; pts.append((complex(x),U.copy()))
dY=0.001; cur=complex(x0)
for Y in np.arange(dY,6+1e-9,dY):
    nxt=complex(x0,-Y); U=U@prop(nxt,cur); cur=nxt; pts.append((nxt,U.copy()))
S=np.array([p[0] for p in pts]); UU=np.array([p[1] for p in pts])
def J(Ystar,cut=1e-3):
    k=np.argmin(abs(S-complex(x0,-Ystar))); X0=UU[k]@np.array([1j,1.0]); w0=X0[0]/X0[1]
    # w(s) = U(0,s)^{-1} X0 projectively; sensitivity 1/(c w + d)^2 with (c,d) of U(0,s)
    vals=[]
    for j in range(k+1):
        Uj=UU[j]; Xs=np.linalg.solve(Uj,X0); w=Xs[0]/Xs[1]; c,d=Uj[1]
        vals.append(thw(w0)/(c*w+d)**2*F(w))
    vals=np.array(vals); s=S[:k+1]
    m=np.abs(s-S[k])>cut          # stay off the endpoint's log singularity (weight there ~ theta'(t*), negligible deep)
    v=vals[m]; ss=s[m]
    return np.sum((v[1:]+v[:-1])/2*np.diff(ss)), w0
out={}
for Ys in (2,3,3.5,4):
    j,w0=J(Ys); out[Ys]=j; print(f'Y*={Ys}: J = {j:.8f}   (w0 -> {w0:.6f})')
# compare: delta' read from second order,  r2(n)/n with r2 = g2hat_n/g1hat_n  ->  delta' = i r2/n
from flint import arb
exec(open('/home/claude/second/third.py').read().split('# ---- second order')[0].replace("R=json.load(open('samples.json'))","R=json.load(open('/home/claude/second/samples.json'))"))
ns=list(range(60,341,10)); r=[complex(float((G2[n]/G1[n]).real.mid()),float((G2[n]/G1[n]).imag.mid()))/n for n in ns]
nn=np.array(ns,float); rr=np.array(r)
Am=np.vstack([np.ones_like(nn),np.log(nn)/nn,1/nn]).T
cr=np.linalg.lstsq(Am,rr.real,rcond=None)[0]; ci=np.linalg.lstsq(Am,rr.imag,rcond=None)[0]
rinf=cr[0]+1j*ci[0]
print('r2/n at n=100,200,340:',[f'{x:.5f}' for x in (rr[ns.index(100)],rr[ns.index(200)],rr[-1])])
Jinf=out[4]; pred=1j*np.conj(Jinf)
print('extrapolated r2/n (n->inf, fit 1, lnn/n, 1/n):',f'{rinf:.5f}','   predicted from J: i*conj(J) =',f'{pred:.5f}','   fit resid',np.abs(Am@cr-rr.real).max())
# known-bad: the same fit without the ln n / n term
A2=np.vstack([np.ones_like(nn),1/nn]).T; c2r=np.linalg.lstsq(A2,rr.real,rcond=None)[0]; c2i=np.linalg.lstsq(A2,rr.imag,rcond=None)[0]
print('KB fit without ln n/n:',f'{c2r[0]+1j*c2i[0]:.5f}','  resid',np.abs(A2@c2r-rr.real).max())
# fixed limit = prediction: fit only the corrections, check residual
for nm,lim in (('J-predicted limit',pred),('KB: limit rotated 10 degrees',pred*np.exp(1j*np.pi/18))):
    B=np.vstack([np.log(nn)/nn,1/nn]).T; cr_=np.linalg.lstsq(B,rr.real-lim.real,rcond=None)[0]; ci_=np.linalg.lstsq(B,rr.imag-lim.imag,rcond=None)[0]
    print(f'  {nm}: residual with only ln n/n, 1/n corrections: {max(np.abs(B@cr_-(rr.real-lim.real)).max(),np.abs(B@ci_-(rr.imag-lim.imag)).max()):.2e}')
json.dump(dict(J={str(k):[v.real,v.imag] for k,v in out.items()},rinf=[rinf.real,rinf.imag],r=[[n,x.real,x.imag] for n,x in zip(ns,r)]),open('J.json','w'),indent=1)

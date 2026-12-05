"""Second-order motion of the singular point, from the escape.
 Riccati with spoiler: w' = f(w,t) + b F(w),  f = a(t)(1+w^2) - w,  F = -2w(1-w^2)/(1+w^2),  a = (idc + iac sin t)/2.
 Terminal condition w(t*) = i, t* = x0 - iY*.  Expand w = w0 + b w1 + b^2 w2 and integrate from t* up to t = 0:
   w1' = f_w w1 + F(w0),   w2' = f_w w2 + f_ww w1^2/2 + F_w(w0) w1.
 Upper singular point: theta_c(b) = theta(w0) + b th' w1 + b^2 (th' w2 + th'' w1^2/2).  Lower one is its conjugate."""
import numpy as np, json, sys
sys.path.insert(0,'/home/claude/straight'); import theory as T
IAC=float(__import__('os').environ.get('IAC','1.2')); IDC=float(sys.argv[1])
T.IAC=IAC; M_,ws,lam=T.straighten(IDC); wsc=np.conj(ws)
x0=json.load(open('/home/claude/sing/pinch.json'))[str(IAC)]['t0c'][0]
a=lambda t:(IDC+IAC*np.sin(t))/2
F=lambda w:-2*w*(1-w*w)/(1+w*w)
def Fw(w): return -2*((1-3*w*w)*(1+w*w)-(w-w**3)*2*w)/(1+w*w)**2
def rhs(t,y):
    w0,w1,w2=y; A=a(t); fw=2*A*w0-1; fww=2*A
    return np.array([A*(1+w0*w0)-w0, fw*w1+F(w0), fw*w2+fww*w1*w1/2+Fw(w0)*w1])
def integrate(path,y,hmax=0.0005):
    for t_a,t_b in zip(path[:-1],path[1:]):
        L=t_b-t_a; s=0.0
        while s<1-1e-15:
            t=t_a+L*s; ds=min(hmax/max(1,abs(a(t)))/abs(L),1-s); h=L*ds
            k1=rhs(t,y); k2=rhs(t+h/2,y+h/2*k1); k3=rhs(t+h/2,y+h/2*k2); k4=rhs(t+h,y+h*k3)
            y=y+h/6*(k1+2*k2+2*k3+k4); s+=ds
    return y
th =lambda w:-1j*np.log((w-ws)/(w-wsc))
th1=lambda w:-1j*(1/(w-ws)-1/(w-wsc))
th2=lambda w:-1j*(-1/(w-ws)**2+1/(w-wsc)**2)
out={}
for Ys in (3.0,3.5,4.0,4.5):
  for dl in (1e-3,3e-4):
    ts=complex(x0,-Ys); t1=ts+1j*dl          # start a hair above t*, on the way up
    w_start=1j+(-1j)*(1j*dl)                 # w ~ i - i (t - t*)
    y=integrate([t1,complex(x0,0),0.0],np.array([w_start,0,0],dtype=complex))
    w0,w1,w2=y; c1=th1(w0)*w1; c2=th1(w0)*w2+th2(w0)*w1*w1/2
    out[f'{Ys}|{dl}']=[c1,c2,th(w0)]
    print(f'Y*={Ys} cut={dl}: theta(w0)={th(w0):.6f}  c1={c1:.6f}  c2={c2:.6f}',flush=True)
c1,c2,_=out['4.5|0.0003']
print('lower point: s1 = conj(c1) =',f'{np.conj(c1):.6f}','  (measured limit s1 = -0.47793-0.77623j)')
print('             s2 = conj(c2) =',f'{np.conj(c2):.6f}')
json.dump({k:[[v[0].real,v[0].imag],[v[1].real,v[1].imag]] for k,v in out.items()},open(f'J2_{IAC}.json','w'),indent=1)

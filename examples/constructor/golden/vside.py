"""One near-resonant mode, switched on and off: how every intermediate moves, against leading-order formulas."""
import numpy as np, json
src=open('nf_frame.py').read().split("if __name__")[0]
src=src.replace("def cNF(p,q,NMAX):","def cNF(p,q,NMAX,kill=None):")
src=src.replace("R1=S(-M,np.where(res,a,0)); u=S(-M,np.where(res,0,a/np.where(res,1,den)))",
 "R1=S(-M,np.where(res,a,0)); km=np.isin(np.abs(n),kill) if kill else np.zeros(len(n),bool); u=S(-M,np.where(res|km,0,a/np.where(res,1,den)))")
src=src.replace("R2=S(-2*M,np.where(resN,N2,0)); v=S(-2*M,np.where(resN,0,N2/np.where(resN,1,denN)))",
 "R2=S(-2*M,np.where(resN,N2,0)); kN=np.isin(np.abs(nn),kill) if kill else np.zeros(len(nn),bool); v=S(-2*M,np.where(resN|kN,0,N2/np.where(resN,1,denN)))")
src=src.replace("    x=R2.at(q)/R1.at(q); y=N3/R1.at(q)\n    return (y.real+x.imag**2/2)/q, x",
 "    x=R2.at(q)/R1.at(q); y=N3/R1.at(q)\n    uS=u.x.sum(); upS=(1j*np.arange(u.lo,u.lo+len(u.x))*u.x).sum(); vS=v.x.sum()\n    return dict(c=(y.real+x.imag**2/2)/q,X=x,y=y,u=uS,up=upS,v=vS,un=u.at(KEEP),a=a,n=n,R1q=R1.at(q))")
exec(src)
from scipy.interpolate import CubicSpline
F2=json.load(open('frame.json')); ln_=np.log(np.array(F2['lap_n'],float)); sp=CubicSpline(ln_,np.log(np.array(F2['lap'])*np.exp(2*ln_)))
h=lambda k: np.exp(sp(np.log(k))) if k>1800 else (complex(*F2['a'][str(k)])/4j).real*k*k
out=[]
for (p,q) in ((46368,75025),(75025,121393)):
    q1=p; q2=q-p
    for n0 in (q2,q1):
        KEEP=n0; on=cNF(p,q,4*q); off=cNF(p,q,4*q,kill=[n0])
        s=1 if (n0*p)%q==1 else -1
        d={k:on[k]-off[k] for k in ('u','up','v','X','y','c')}
        ut=on['un']; ut_pred=2*q*h(n0)/(n0*n0)/(np.pi*s)          # 2 q L(n)/(pi s), L = h/n^2
        dX_pred=((1j*(q-n0)*(4j*h(q-n0)/(q-n0)**2)*ut)/(4j*h(q)/q**2)).imag
        dv_lead=ut*off['up']
        print(f"q={q} mode n={n0} (s={s:+d}, q/n={q/n0:.3f}):")
        print(f"   u_n (mode's coefficient)   {ut:.4f}   predicted 2qL/(pi s) = {ut_pred:.4f}")
        print(f"   delta u(theta*)  {d['u']:.4f}   (= u_n)            delta u'(theta*) {d['up']:.3f}   predicted i n u_n = {1j*n0*ut:.3f}")
        print(f"   delta X  {d['X'].imag:+.4f}   predicted (pair n, q-n feeding the lock wave) {dX_pred:+.4f}")
        print(f"   delta v(theta*) {d['v']:.3f}   leading u_n*u'(theta*) = {dv_lead:.3f}   remainder {d['v']-dv_lead:.3f}")
        print(f"   delta (X^2/2)/q = {(on['X'].imag**2-off['X'].imag**2)/2/q:+.4f}   delta Re y/q = {d['y'].real/q:+.4f}   NET delta c/q = {d['c']:+.6f}   (cancellation 1 part in {abs((on['X'].imag**2-off['X'].imag**2)/2/q/d['c']):.0f})")
        out.append(dict(q=q,n=n0,s=s,un=[ut.real,ut.imag],un_pred=ut_pred,du=[d['u'].real,d['u'].imag],dup=[d['up'].real,d['up'].imag],dX=d['X'].imag,dX_pred=dX_pred,dv=[d['v'].real,d['v'].imag],dv_lead=[dv_lead.real,dv_lead.imag],dhalfX2=(on['X'].imag**2-off['X'].imag**2)/2/q,dRey=d['y'].real/q,dc=d['c']))
json.dump(out,open('vside.json','w'),indent=1)

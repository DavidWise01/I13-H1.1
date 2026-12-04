import numpy as np, json, theory as T
phi=(1+5**.5)/2; out={}
for iac in (1.2,1.0,0.8):
    T.IAC=iac
    target=-(1-1/phi)            # alpha/2pi at the golden current found for iac=1.2 (-0.38197 = -(2 - phi))
    rot=lambda i: np.angle(T.straighten(i)[2])/(2*np.pi)
    # scan for a bracket where rot crosses the target with elliptic (|lam|=1) map
    xs=np.linspace(0.55,1.0,181); vals=[]
    for x in xs:
        try:
            M,ws,lam=T.straighten(x); vals.append(np.angle(lam)/(2*np.pi) if abs(ws.imag)>1e-9 else np.nan)
        except Exception: vals.append(np.nan)
    vals=np.array(vals); idx=[i for i in range(len(xs)-1) if np.isfinite(vals[i]) and np.isfinite(vals[i+1]) and (vals[i]-target)*(vals[i+1]-target)<0 and abs(vals[i]-vals[i+1])<0.2]
    if not idx: print(iac,'no golden crossing in range'); continue
    a,b=xs[idx[0]],xs[idx[0]+1]
    for _ in range(50):
        m=(a+b)/2
        if (rot(m)-target)*(rot(a)-target)<=0: b=m
        else: a=m
    g=(a+b)/2; R=T.ghat(g,N=8192); G=R['G']; A=np.abs(G); floor=np.median(A[2000:4000]); qmax=int(np.arange(len(A))[A>1e3*floor].max())
    q=np.arange(len(A)); y=np.log(A); fits=[]
    for lo in (30,40):
        m=(q>=lo)&(q<=qmax); X=np.c_[np.ones(m.sum()),np.log(q[m]),-q[m]]; co=np.linalg.lstsq(X,y[m],rcond=None)[0]; fits.append((lo,float(co[1]),float(co[2]),float(np.abs(y[m]-X@co).max())))
    ang=float(np.angle(G[qmax-5]/G[qmax-6]))
    out[str(iac)]=dict(golden_current=g,qmax=qmax,fits=fits,angle=ang)
    print(f'iac {iac}: golden current {g:.7f}, usable q<={qmax}, fits (from q, c, kappa, resid): {[(f[0],round(f[1],3),round(f[2],4),round(f[3],4)) for f in fits]}, step angle {ang:+.4f}',flush=True)
json.dump(out,open('iac.json','w'),indent=1)

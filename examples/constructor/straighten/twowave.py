import numpy as np, json
from scipy.optimize import minimize
P=json.load(open('pinch.json')); out={}
for key in ('1.2','1.0'):
    H=json.load(open(f'/home/claude/hp/hpc_{key}.json'))
    q=np.arange(30,221).astype(float); G=np.array([complex(float(H[str(int(x))][0]),float(H[str(int(x))][1])) for x in q])
    # phase step of the leading wave from the data itself (circular mean of arg(g_{q+1}/g_q) over the top range)
    step=np.angle(np.mean(G[-60:][1:]/G[-60:][:-1]/np.abs(G[-60:][1:]/G[-60:][:-1])))
    k=P[key]['kappa_pred']; D=G*np.exp((k-1j*step)*q)          # normalise out z1^q
    def fit(nonlin,form):
        a,wr,wi,c2=nonlin; w=complex(wr,wi)
        if abs(w)>=0.999 or abs(w)<0.05 or not (-4<a<2) or not (-6<c2<2): return 1e9,None
        f=q**a if form=='const' else q**-2*np.log(q)**a
        X=np.c_[f,q**c2*w**q]; wt=1/np.abs(D)                 # relative error, weights from the DATA (same for every model)
        if not np.all(np.isfinite(X)) or not np.all(np.isfinite(wt)): return 1e9,None
        try: coef,*_=np.linalg.lstsq(X*wt[:,None],D*wt,rcond=None)
        except np.linalg.LinAlgError: return 1e9,None
        r=(D-X@coef)*wt; v=float(np.sqrt(np.mean(np.abs(r)**2)))
        return (v if np.isfinite(v) else 1e9),coef
    res={}
    for form,a0 in (('const',-1.92),('log',0.33)):
        best=None
        for wr0 in (0.6,0.8,0.9,0.95):
            for wi0 in (-0.4,-0.2,0.0,0.2,0.4):
                for c20 in (-2.0,-1.5):
                    r=minimize(lambda v: fit(v,form)[0],[a0,wr0,wi0,c20],method='Nelder-Mead',options=dict(xatol=1e-7,fatol=1e-12,maxiter=4000))
                    if best is None or r.fun<best.fun: best=r
        one=[]
        f1=q**best.x[0] if form=='const' else q**-2*np.log(q)**best.x[0]
        c1,*_=np.linalg.lstsq((f1/np.abs(D))[:,None],D/np.abs(D),rcond=None); r1=np.sqrt(np.mean(np.abs(D/np.abs(D)-(f1/np.abs(D))*c1[0])**2))
        w=complex(best.x[1],best.x[2])
        res[form]=dict(param=float(best.x[0]),w=[w.real,w.imag],absw=abs(w),c2=float(best.x[3]),rms_two=float(best.fun),rms_one=float(r1))
        print(f'iac {key} {form:5s}: leading param {best.x[0]:+.5f} | second wave w = {abs(w):.4f}·e^{{{np.angle(w):+.4f}i}} (kappa2 = {k-np.log(abs(w)):.4f}), c2 {best.x[3]:+.3f} | rms one-wave {r1:.2e} -> two-wave {best.fun:.2e}',flush=True)
    res['step']=float(step); out[key]=res
json.dump(out,open('twowave.json','w'),indent=1)

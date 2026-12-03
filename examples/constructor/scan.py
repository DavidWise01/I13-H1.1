# numpy reference: overdamped RSJ, d phi/dt = idc + iac sin(W t) - sin phi ; stroboscopic period T=2pi/W
import numpy as np, json
W=1.0; T=2*np.pi/W; NS=128; h=T/NS
def f(p,t,idc,iac): return idc+iac*np.sin(W*t)-np.sin(p)
def dfp(p): return -np.cos(p)     # d f / d phi : the stretch rate. MUST be replaced together with f.
def period_map(p,s,idc,iac):
    t=0.0
    for _ in range(NS):
        k1=f(p,t,idc,iac); l1=dfp(p)
        k2=f(p+h/2*k1,t+h/2,idc,iac); l2=dfp(p+h/2*k1)
        k3=f(p+h/2*k2,t+h/2,idc,iac); l3=dfp(p+h/2*k2)
        k4=f(p+h*k3,t+h,idc,iac); l4=dfp(p+h*k3)
        p=p+h/6*(k1+2*k2+2*k3+k4); s=s+h/6*(l1+2*l2+2*l3+l4); t+=h
    return p,s
def read(idc,iac,p0=0.0,trans=80,qmax=6):
    p=np.full(np.shape(idc),p0,float); s=np.zeros_like(p)
    for _ in range(trans): p,s=period_map(p,s,idc,iac)
    p0v=p.copy(); s=np.zeros_like(p); Q=np.zeros_like(p,int); P=np.zeros_like(p,int); LAM=np.full_like(p,np.nan)
    for q in range(1,qmax+1):
        p,s=period_map(p,s,idc,iac); w=(p-p0v)/(2*np.pi); hit=(Q==0)&(np.abs(w-np.round(w))<1e-6)
        Q[hit]=q; P[hit]=np.round(w[hit]).astype(int); LAM[hit]=np.exp(s[hit])
    rot=(p-p0v)/(2*np.pi)/qmax
    return Q,P,LAM,rot
if __name__=='__main__':
    iac=1.2; idc=np.linspace(0,2.5,501)
    Q,P,L,rot=read(idc,np.full_like(idc,iac))
    steps={}
    for i,(q,p) in enumerate(zip(Q,P)):
        if q: steps.setdefault(f"{p}/{q}",[]).append(idc[i])
    for k,v in sorted(steps.items(),key=lambda x:x[1][0]): print(k,len(v),round(min(v),3),round(max(v),3),'centre',round((min(v)+max(v))/2,3))
    # tongue grid for the ad
    gi=np.linspace(0,2.5,126); ga=np.linspace(0,2.5,81); I,A=np.meshgrid(gi,ga)
    Qg,Pg,Lg,_=read(I,A)
    json.dump(dict(idc=gi.tolist(),iac=ga.tolist(),q=Qg.tolist(),p=Pg.tolist(),gap=np.where(Qg>0,1-Lg,-1).round(5).tolist(),staircase=dict(iac=iac,idc=idc.tolist(),q=Q.tolist(),p=P.tolist(),rot=rot.round(5).tolist())),open('scan.json','w'))
    print('grid locked fraction',(Qg>0).mean().round(3))

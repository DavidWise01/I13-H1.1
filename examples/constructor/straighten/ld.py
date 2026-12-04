"""g's Fourier waves in 80-bit long double, to push q past the double-precision floor."""
import numpy as np, json, sys, time
L=np.longdouble; C=np.clongdouble
PI=L('3.14159265358979323846264338327950288')
def flow(p,idc,iac,NS=1024):
    h=2*PI/NS; e=np.zeros_like(p); t=L(0)
    F=lambda p,t: idc+iac*np.sin(t)-np.sin(p)
    E=lambda p,e: -np.cos(p)*e-np.sin(2*p)
    for _ in range(NS):
        k1=F(p,t); m1=E(p,e); k2=F(p+h/2*k1,t+h/2); m2=E(p+h/2*k1,e+h/2*m1)
        k3=F(p+h/2*k2,t+h/2); m3=E(p+h/2*k2,e+h/2*m2); k4=F(p+h*k3,t+h); m4=E(p+h*k3,e+h*m3)
        p=p+h/6*(k1+2*k2+2*k3+k4); e=e+h/6*(m1+2*m2+2*m3+m4); t=t+h
    return p,e
def det3(A): return A[0][0]*(A[1][1]*A[2][2]-A[1][2]*A[2][1])-A[0][1]*(A[1][0]*A[2][2]-A[1][2]*A[2][0])+A[0][2]*(A[1][0]*A[2][1]-A[1][1]*A[2][0])
def straighten(idc,iac):
    ph=np.array([L('0.3'),L('1.7'),L('-2.1')]); q,_=flow(ph.copy(),idc,iac)
    w0=np.tan(ph/2); w1=np.tan(q/2); A=[[w0[i],L(1),-w0[i]*w1[i]] for i in range(3)]; D=det3(A); sol=[]
    for j in range(3):
        Aj=[row[:] for row in A]
        for i in range(3): Aj[i][j]=w1[i]
        sol.append(det3(Aj)/D)
    a,b,c=sol; d=L(1)
    disc=C((d-a)**2+4*c*b); r=np.sqrt(disc); ws=(-(d-a)+r)/(2*c)
    if ws.imag<0: ws=(-(d-a)-r)/(2*c)
    return ws
def ghat(idc,iac,qs,N=8192,NS=1024):
    idc=L(idc); iac=L(iac); ws=straighten(idc,iac)
    th=2*PI*(np.arange(N,dtype=L)+L('0.5'))/N; u=np.exp(C(1j)*th); num=ws-np.conj(ws)*u; den=1-u; z=num*np.conj(den)
    phi=2*np.arctan2(z.real,(den*np.conj(den)).real)
    p1,eta=flow(phi.copy(),idc,iac,NS)
    s,c=np.sin(p1/2),np.cos(p1/2); ds,dc=c/2,-s/2
    hp=np.imag((ds-ws*dc)/(s-ws*c)-(ds-np.conj(ws)*dc)/(s-np.conj(ws)*c))
    g=hp*eta
    out={}
    for q in qs:
        out[int(q)]=np.sum(g*np.exp(C(-1j)*q*th))/N
    return out
if __name__=='__main__':
    res={}
    for iac,gold,kap in ((1.2,'0.8366259',0.24746),(1.0,'0.9195794',0.28102)):
        t0=time.time(); qs=np.arange(20,161); G=ghat(gold,iac,qs)
        A=np.array([float(abs(G[q])) for q in qs]); y=np.log(A)
        floor=float(np.median(A[-20:])); print(f'iac {iac}: computed in {time.time()-t0:.0f}s; |g_q| at q=87,110,130,150: {[f"{A[q-20]:.2e}" for q in (87,110,130,150)]}',flush=True)
        res[str(iac)]=dict(q=qs.tolist(),absg=A.tolist(),kappa=kap)
    json.dump(res,open('ld.json','w'))

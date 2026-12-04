import numpy as np, sys, json
sys.path.insert(0,'/home/claude/straight'); import theory as T
def rhs(w,t,idc,iac): return (1+w*w)/2*(idc+iac*np.sin(t))-w
def theta_t0(t0,idc,iac,ws,sgn,n=2000):
    h=-t0/n; w=sgn*1j+0j; t=t0+0j
    with np.errstate(all='ignore'):
        for _ in range(n):
            k1=rhs(w,t,idc,iac); k2=rhs(w+h/2*k1,t+h/2,idc,iac); k3=rhs(w+h/2*k2,t+h/2,idc,iac); k4=rhs(w+h*k3,t+h,idc,iac)
            w=w+h/6*(k1+2*k2+2*k3+k4); t+=h
    return -1j*np.log((w-ws)/(w-np.conj(ws)))
def crit(z,idc,iac,ws,sgn):
    e=1e-4
    for _ in range(40):
        f0=theta_t0(z,idc,iac,ws,sgn); fp=theta_t0(z+e,idc,iac,ws,sgn); fm=theta_t0(z-e,idc,iac,ws,sgn)
        d1=(fp-fm)/(2*e); d2=(fp-2*f0+fm)/e**2
        if not np.isfinite(d1) or not np.isfinite(d2) or d2==0: return None
        st=d1/d2; z=z-st
        if abs(st)<1e-11: return z,theta_t0(z,idc,iac,ws,sgn)
        if abs(z)>20: return None
    return None
if __name__=='__main__':
    out={}
    for iac,gold in ((1.2,0.8366259),(1.0,0.9195794)):
        T.IAC=iac; M,ws,lam=T.straighten(gold); found=[]
        for sgn in (1,-1):
            for re in np.linspace(0.2,6.2,13):
                for im in (-5,-3.5,-2,-1,1,2,3.5,5):
                    r=crit(complex(re,im),gold,iac,ws,sgn)
                    if r is None: continue
                    z,th=r; th=complex((th.real+np.pi)%(2*np.pi)-np.pi,th.imag)
                    if not any(abs(z-f[1])<1e-6 and f[0]==sgn for f in found): found.append((sgn,z,th))
        found.sort(key=lambda f:abs(f[2].imag))
        print(f'iac {iac}: {len(found)} critical points; nearest six (sign, t0, theta):')
        for sgn,z,th in found[:6]: print(f'   w={"+i" if sgn>0 else "-i"}  t0={z.real:.4f}{z.imag:+.4f}i  theta={th.real:+.5f}{th.imag:+.5f}i  |Im|={abs(th.imag):.5f}')
        out[str(iac)]=[dict(sgn=s,t0=[z.real,z.imag],theta=[th.real,th.imag]) for s,z,th in found]
    json.dump(out,open('pinches.json','w'),indent=1)

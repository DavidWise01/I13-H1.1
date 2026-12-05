"""1/1 Shapiro-step width against i_ac (noiseless RK4, vectorised over i_dc), to find a drive where the step is ~10x thinner."""
import numpy as np,math,json,sys
def vgrid(iac,idc,n=400,P=60,T0=20):
    dt=2*math.pi/n; ph=np.zeros_like(idc); t=0.0
    f=lambda t,ph: idc+iac*math.sin(t)-np.sin(ph)
    for k in range(P*n):
        if k==T0*n: p0=ph.copy()
        k1=f(t,ph);k2=f(t+dt/2,ph+dt*k1/2);k3=f(t+dt/2,ph+dt*k2/2);k4=f(t+dt,ph+dt*k3);ph=ph+dt*(k1+2*k2+2*k3+k4)/6;t+=dt
    return (ph-p0)/((P-T0)*2*math.pi)
def edges(iac,lo=0.0,hi=3.0,m=601):
    x=np.linspace(lo,hi,m); v=vgrid(iac,x); on=np.abs(v-1)<1e-4
    if not on.any(): return None
    i=np.where(on)[0]; return float(x[i[0]]),float(x[i[-1]])
if __name__=='__main__':
    out={}
    for iac in [float(a) for a in sys.argv[1:]]:
        e=edges(iac); out[iac]=e; print(iac,e,None if e is None else round(e[1]-e[0],4),flush=True)

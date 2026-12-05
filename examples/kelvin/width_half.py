"""Width of the 1/2 (fractional) step against the second harmonic b, at i_ac = 1.2 (noiseless RK4, vectorised over i_dc)."""
import numpy as np,math,sys
def vgrid(iac,b,idc,n=400,P=80,T0=20):
    dt=2*math.pi/n; ph=np.zeros_like(idc); t=0.0
    f=lambda t,ph: idc+iac*math.sin(t)-np.sin(ph)-b*np.sin(2*ph)
    for k in range(P*n):
        if k==T0*n: p0=ph.copy()
        k1=f(t,ph);k2=f(t+dt/2,ph+dt*k1/2);k3=f(t+dt/2,ph+dt*k2/2);k4=f(t+dt,ph+dt*k3);ph=ph+dt*(k1+2*k2+2*k3+k4)/6;t+=dt
    return (ph-p0)/((P-T0)*2*math.pi)
if __name__=='__main__':
    for b in [float(x) for x in sys.argv[1:]]:
        x=np.linspace(0.70,0.90,801); v=vgrid(1.2,b,x); on=np.abs(v-0.5)<1e-4; i=np.where(on)[0]
        print(b, None if not len(i) else (round(x[i[0]],5),round(x[i[-1]],5),round(x[i[-1]]-x[i[0]],5),round((x[i[0]]+x[i[-1]])/2,5)),flush=True)

import numpy as np,math
IAC=1.2
def v_det(idc,b=0.0,P=60,n=400):
    dt=2*math.pi/n; ph=0.0; t=0.0
    f=lambda t,ph: idc+IAC*math.sin(t)-math.sin(ph)-b*math.sin(2*ph)
    for k in range(P*n):
        if k==20*n: p0=ph
        k1=f(t,ph);k2=f(t+dt/2,ph+dt*k1/2);k3=f(t+dt/2,ph+dt*k2/2);k4=f(t+dt,ph+dt*k3);ph+=dt*(k1+2*k2+2*k3+k4)/6;t+=dt
    return (ph-p0)/(40*2*math.pi)
# step n=1 edges
xs=np.linspace(0.6,1.9,27); vs=[v_det(x) for x in xs]
for x,v in zip(xs,vs): print(f'{x:.3f} {v:.5f}')

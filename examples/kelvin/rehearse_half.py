import numpy as np,math,sys
n=200;dt=2*math.pi/n;P=100
def run(iac,idc,b,g,R=64,seed=5):
    rng=np.random.default_rng(seed);ph=np.zeros(R);t=0.0
    for k in range(P*n):
        ph=ph+dt*(idc+iac*math.sin(t)-np.sin(ph)-b*np.sin(2*ph))+math.sqrt(2*g*dt)*rng.standard_normal(R);t+=dt
    return ph
for b,idc in ((0.4,0.85125),(0.2,0.81188),(0.1,0.80238)):
    ref=run(1.2,idc,b,0,R=1)[0]
    for g in (0.0002,0.0005,0.001,0.002,0.005):
        s=(run(1.2,idc,b,g)-ref)/(2*math.pi); h=np.round(2*s)/2
        print(f'b {b} gamma {g}: mean|slips| {np.abs(s).mean():.3f}  share of runs moved by a half-slip or more {np.mean(np.abs(h)>=0.5):.2f}  values {sorted(set(h.tolist()))[:8]}',flush=True)

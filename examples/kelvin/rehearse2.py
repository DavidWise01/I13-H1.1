import numpy as np,math
IAC=1.2; n=200; dt=2*math.pi/n; P=100
def run(idc,g,R=40,seed=1):
    rng=np.random.default_rng(seed); ph=np.zeros(R); t=0.0
    for k in range(P*n):
        ph=ph+dt*(idc+IAC*math.sin(t)-np.sin(ph))+math.sqrt(2*g*dt)*rng.standard_normal(R); t+=dt
    v=ph/(P*2*math.pi); return v.mean(), np.abs(ph-2*math.pi*P).mean()/(2*math.pi)
for g in (0,0.01,0.03,0.1,0.2,0.3,0.5,1.0):
    v,sl=run(1.30,g); print(f'gamma {g:5.2f}: <v> {v:.4f}  mean |slips| per 100 periods {sl:.2f}',flush=True)
# deterministic EM edges check
for x in (0.92,0.94,1.66,1.68): print(x,run(x,0,R=1)[0])

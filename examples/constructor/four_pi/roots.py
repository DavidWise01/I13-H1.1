"""All singular moments that land on the same point of the up-cut: theta(t0) = theta_c + i s has many roots t0."""
import numpy as np, json, sys
sys.argv=['x']; exec(open('F2.py').read().split('# 1. identity test')[0])
def solve(t,s):
    for it in range(60):
        w,dth,_=state(t); f=th(w)-thc-1j*s; step=f/dth
        if abs(step)>0.2: step*=0.2/abs(step)
        t-=step
        if abs(step)<1e-12: return t, abs(th(state(t)[0])-thc-1j*s)
    return None,1
for s in (0.03,0.003):
    R=[]
    for x in np.linspace(x0-1.5,x0+1.5,13):
        for Y in (0.5,1.0,1.5,2.0,2.5,3.0,3.5):
            t,res=solve(complex(x,-Y),s)
            if t is not None and res<1e-10 and -t.imag<5.9 and all(abs(t-r)>1e-6 for r in R): R.append(t)
    R.sort(key=lambda z:z.real)
    print(f's={s}: {len(R)} roots'); 
    for r in R: w,d,_=state(r); print(f'   t0={r:.6f}   theta\'={d:.4e}  |.|={abs(d):.4e}')

"""Derive the limit h_inf = lim Im(theta')/s on the cut.  Deep down, theta'(t0) = e^c exp(i iac cos t0 - i idc t0) (1+...):
the drive's sine dominates, and [i,1] is an eigenvector of its part of the matrix.  On the up-cut Im ln(theta-theta_c)=pi/2,
which forces x -> pi/2 and   h_inf = Im c - idc*pi/2  (mod 2 pi).  c converges exponentially, not in 1/L."""
import numpy as np, json, sys
sys.argv=['x']; exec(open('F2.py').read().split('# 1. identity test')[0])
res=[]
for Y in (2.0,3.0,4.0,5.0,5.5,6.0):
    for x in (np.pi/2, x0):
        t=complex(x,-Y); w,d,_=state(t); c=np.log(d)-(1j*IAC*np.cos(t)-1j*IDC*t)
        res.append((Y,x,c)); print(f'Y={Y} x={x:.4f}: c = {c.real:.10f} {c.imag%(2*np.pi):+.10f}i (Im mod 2pi)')
cI=res[-2][2].imag
h=(cI-IDC*np.pi/2)%(2*np.pi); print('h_inf predicted = Im c - idc*pi/2 mod 2pi =',h,'  F_inf = 4 h_inf =',4*h)
json.dump(dict(c=[res[-2][2].real,cI%(2*np.pi)],h_inf=h,F_inf=4*h),open('hinf_derived.json','w'))

import numpy as np, json
from sums import run, s1inf
from scipy.interpolate import CubicSpline
F=json.load(open('frame.json')); ln=np.log(np.array(F['lap_n'],float)); sp=CubicSpline(ln,np.log(np.array(F['lap'])*np.exp(2*ln)))
n2L=lambda n: np.exp(sp(np.log(n)))
phi=(1+5**.5)/2
# (1) single-mode jumps of Im u'(theta*) in the golden sums vs 2*sqrt(5)*n^2 L(n)/pi
r=run(2*np.pi/phi,None,1<<18,s1inf); n=r['n']; M=120
print('golden: single Fibonacci mode n, its share Im(i n u_n) vs predicted +-2*sqrt5*n^2L(n)/pi')
fib=[233,377,610,987,1597,2584,4181,6765,10946,17711,28657,46368,75025,121393]
J=[]
for f in fib:
    val=(1j*f*r['u_seq'][f+M]).imag; pred=2*5**.5*n2L(f)/np.pi; m=round(f/phi); res=f/phi-m
    J.append([f,val,pred]); print(f'  n={f:6d}  share {val:+.5f}   predicted {np.sign(res)*-1*pred:+.5f}   ratio {abs(val)/pred:.5f}   n*|n/phi-m|*sqrt5 = {abs(res)*f*5**.5:.6f}')
json.dump(J,open('jumps.json','w'))

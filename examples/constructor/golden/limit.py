import numpy as np, json
from sums import run, s1inf
phi=(1+5**.5)/2; fib=[55,89,144,233,377,610,987,1597,2584,4181,6765,10946,17711,28657,46368,75025,121393]
out={}
# (a) truncation: rational q=1597 summed to larger cutoffs
A=json.load(open('/home/claude/q1597/phi2_1597.json')); s1q=complex(*A['s1'])
for NM in (1747,4000,16384,65536):
    r=run(2*np.pi*987/1597,1597,NM,s1q); print(f'q=1597 cutoff {NM}: K={r["K"]:.5f}  Im u*={r["u"].imag:.5f}  Im u\'*={r["up"].imag:.5f}  Im v*={r["v"].imag:.5f}')
# (b) golden limit: partial sums at Fibonacci cutoffs (one run to the largest, then cumulative)
NM=131072; r=run(2*np.pi/phi,None,NM,s1inf); n=r['n']
cu=np.cumsum(r['u_seq']); cup=np.cumsum(1j*n*r['u_seq']); cv=np.cumsum(r['v_seq'])
rows=[]
for F_ in fib:
    if F_>NM: break
    i=F_+120; us=cu[i]; ups=cup[i]; vs=cv[i]; phi1=s1inf-us; K=-vs.imag-phi1.real*ups.imag
    rows.append((F_,us,ups,vs,K)); print(f'golden, cutoff {F_:6d}: Im u*={us.imag:.5f}  Re u*={us.real:.5f}  Im u\'*={ups.imag:.5f}  Im v*={vs.imag:.5f}  Re phi1={phi1.real:.5f}  K={K:.5f}')
json.dump(dict(rows=[[F_,[a.real,a.imag],[b.real,b.imag],[c.real,c.imag],K] for F_,a,b,c,K in rows]),open('golden.json','w'),indent=1)

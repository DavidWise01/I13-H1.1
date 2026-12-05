"""Ceiling chain at one drive, all in the theta*-frame: K_inf (golden limit, Aitken per Fibonacci side), c_NF/q at Fibonacci locks, gap fits.
 env: FRAME, S1, S2.  usage: python3 lim10.py out.json"""
import numpy as np, json, sys, os
from sums import run, s1inf
from nf_frame import cNF, s1, s2
phi=(1+5**.5)/2; fib=[34,55,89,144,233,377,610,987,1597,2584,4181,6765,10946,17711,28657,46368,75025,121393,196418]
NM=131072; r=run(2*np.pi/phi,None,NM,s1inf); n=r['n']
cu=np.cumsum(r['u_seq']); cup=np.cumsum(1j*n*r['u_seq']); cv=np.cumsum(r['v_seq'])
Ks=[]
for F_ in fib:
    if F_+120>=len(cu): break
    i=F_+120; phi1=s1inf-cu[i]; Ks.append((F_,-cv[i].imag-phi1.real*cup[i].imag,cu[i].imag))
for F_,K,iu in Ks: print(f'cutoff {F_:6d}: K = {K:.6f}   Im u* = {iu:.6f} (-> Im s1 {s1.imag:.6f})')
def aitken(x): x=np.array(x); return x[2:]-(x[2:]-x[1:-1])**2/((x[2:]-x[1:-1])-(x[1:-1]-x[:-2]))
ev=[k for j,(f,k,_) in enumerate(Ks) if j%2==0]; od=[k for j,(f,k,_) in enumerate(Ks) if j%2==1]
Ae,Ao=aitken(ev),aitken(od); print('Aitken side A',Ae[-3:],' side B',Ao[-3:])
Kinf=(Ae[-1]+Ao[-1])/2; LIM=s2.imag+Kinf; print('K_inf',Kinf,' spread',abs(Ae[-1]-Ao[-1]),'  lim c_NF/q = Im s2 + K_inf =',LIM,flush=True)
g=(5**.5-1)/2; rows=[]
for i in range(1,len(fib)-1):
    p,q=fib[i-1],fib[i]
    c4=cNF(p,q,4*q)[0]; c8=cNF(p,q,8*q)[0] if q<=28657 else None
    side='above' if p/q>g else 'below'; rows.append(dict(q=q,side=side,c=c4,c8=c8,gap=LIM-c4))
    print(f'q={q:6d} {side}: c_NF/q = {c4:.6f}' + (f'  (8q {c8:.6f})' if c8 else '') + f'   gap {LIM-c4:.5f}   gap q/(ln q)^2 {(LIM-c4)*q/np.log(q)**2:.3f}',flush=True)
fits={}
for side in ('above','below'):
    R=[x for x in rows if x['side']==side and x['q']>=1597]; q=np.array([x['q'] for x in R],float); c=np.array([x['c'] for x in R])
    for nm,cols in (('L2',[np.log(q)**2/q]),('L2+L',[np.log(q)**2/q,np.log(q)/q]),('L2+1',[np.log(q)**2/q,1/q])):
        X=np.vstack([np.ones_like(q)]+cols).T; co,*_=np.linalg.lstsq(X,c,rcond=None); fits[f'{side}|{nm}']=co.tolist()
        print(f'{side} free fit {nm}: limit {co[0]:.5f}  coef {co[1]:.2f}   max resid {np.abs(X@co-c).max():.1e}')
json.dump(dict(s1=[s1.real,s1.imag],s2=[s2.real,s2.imag],K=[[a,b,c] for a,b,c in Ks],Kinf=Kinf,LIM=LIM,rows=rows,fits=fits),open(sys.argv[1],'w'),indent=1)

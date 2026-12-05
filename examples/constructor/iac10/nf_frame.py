"""Closed-form c_NF(q) in the theta*-frame (double precision, FFT), untruncated, at any Fibonacci lock.
 Tails beyond the data (n > 1800): a_n = 4i L(n) (escape Laplace); a2 = a*r2, r2/n -> -i s1; a3 = a*r3, r3 - r2^2/2 -> -i n s2."""
import numpy as np, json, sys
from scipy.interpolate import CubicSpline
F=json.load(open(__import__("os").environ.get("FRAME","frame.json"))); M=120; ND=F.get("ND",1800)
import os; s1=complex(os.environ.get("S1","-0.477930-0.776232j")); s2=complex(os.environ.get("S2","-5.92399-0.60447j"))
def seqs(NMAX):
    n=np.arange(-M,NMAX+1); a=np.zeros(len(n),complex); a2=a.copy(); a3=a.copy()
    for k in range(-M,min(ND,NMAX)+1):
        a[k+M]=complex(*F['a'][str(k)]); a2[k+M]=complex(*F['a2'][str(k)]); a3[k+M]=complex(*F['a3'][str(k)])
    if NMAX>ND:
        ks=np.arange(400,ND+1); g1=np.array([complex(*F['a'][str(k)]) for k in ks])
        r2=np.array([complex(*F['a2'][str(k)]) for k in ks])/g1; r3=np.array([complex(*F['a3'][str(k)]) for k in ks])/g1
        A=-1j*s1; X=np.vstack([np.log(ks)/ks,1/ks]).T; c2=np.linalg.lstsq(X,r2/ks-A,rcond=None)[0]
        D=-1j*s2; c3=np.linalg.lstsq(X,(r3-r2**2/2)/ks-D,rcond=None)[0]
        ln=np.log(np.array(F['lap_n'],float)); sp=CubicSpline(ln,np.log(np.array(F['lap'])*np.exp(2*ln)))
        nn=np.arange(ND+1,NMAX+1); a[nn+M]=4j*np.exp(sp(np.log(nn)))/nn**2
        R2=nn*(A+c2[0]*np.log(nn)/nn+c2[1]/nn); a2[nn+M]=a[nn+M]*R2
        a3[nn+M]=a[nn+M]*(R2**2/2+nn*(D+c3[0]*np.log(nn)/nn+c3[1]/nn))
    return n,a,a2,a3
class S:   # a sequence on integer support [lo, lo+len)
    def __init__(s,lo,x): s.lo=lo; s.x=x
    def at(s,k): i=k-s.lo; return s.x[i] if 0<=i<len(s.x) else 0j
def conv(A,B):
    L=len(A.x)+len(B.x)-1; sz=1<<int(np.ceil(np.log2(L)))
    return S(A.lo+B.lo,np.fft.ifft(np.fft.fft(A.x,sz)*np.fft.fft(B.x,sz))[:L])
def dot(A,B,k):  # (A*B)_k
    lo=max(A.lo,k-(B.lo+len(B.x)-1)); hi=min(A.lo+len(A.x)-1,k-B.lo)
    if hi<lo: return 0j
    i=np.arange(lo,hi+1); return np.sum(A.x[i-A.lo]*B.x[k-i-B.lo])
def cNF(p,q,NMAX):
    beta=2*np.pi*p/q; n,a,a2,a3=seqs(NMAX)
    res=(n%q==0); den=np.exp(1j*n*beta)-1
    d=lambda X: S(X.lo,1j*np.arange(X.lo,X.lo+len(X.x))*X.x)
    sh=lambda X: S(X.lo,np.exp(1j*np.arange(X.lo,X.lo+len(X.x))*beta)*X.x)
    g=S(-M,a); g2=S(-M,a2); g3=S(-M,a3)
    R1=S(-M,np.where(res,a,0)); u=S(-M,np.where(res,0,a/np.where(res,1,den)))
    gp=d(g); usp=sh(d(u))
    N2a=conv(gp,u); N2b=conv(usp,R1)   # supports start at -2M
    nn=np.arange(-2*M,-2*M+len(N2a.x)); N2=N2a.x.copy()
    N2[M:M+len(a2)]+=a2; N2-=np.pad(N2b.x,(0,max(0,len(N2)-len(N2b.x))))[:len(N2)]
    resN=(nn%q==0); denN=np.exp(1j*nn*beta)-1
    R2=S(-2*M,np.where(resN,N2,0)); v=S(-2*M,np.where(resN,0,N2/np.where(resN,1,denN)))
    e2=-R2.at(0); R2e=S(R2.lo,R2.x.copy()); R2e.x[0-R2e.lo]+=e2
    uu=conv(u,u); R1R1=conv(R1,R1)
    N3=(dot(gp,v,q)+0.5*dot(d(gp),uu,q)+g3.at(q)+dot(d(g2),u,q)-dot(usp,R2e,q)
        -0.5*dot(sh(d(d(u))),R1R1,q)-dot(sh(d(v)),R1,q))
    x=R2.at(q)/R1.at(q); y=N3/R1.at(q)
    return (y.real+x.imag**2/2)/q, x
if __name__=='__main__':
    c,x=cNF(987,1597,1597+150)
    print(f'VALIDATION q=1597 cutoff q+150: frame c_NF/q = {c:.6f}  (720-bit Arb: 5.350245)   X/q = {x.imag/1597:.6f} (Arb 2.292188)   Re X {x.real:.2e}')

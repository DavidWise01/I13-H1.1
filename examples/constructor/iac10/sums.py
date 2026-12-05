"""Step 2: u, u', v at theta* by summing the theta*-frame sequences (FFT convolutions, double precision).
 beta rational (validation against the 720-bit result) or golden (the q -> infinity limit)."""
import numpy as np, json, sys
from scipy.interpolate import CubicSpline
F=json.load(open(__import__("os").environ.get("FRAME","frame.json"))); M=120; ND=F.get("ND",1800)
import os; s1inf=complex(os.environ.get("S1","-0.477930-0.776232j"))
def build(NMAX):
    n=np.arange(-M,NMAX+1); a=np.zeros(len(n),complex); a2=np.zeros(len(n),complex)
    for k in range(-M,min(ND,NMAX)+1): a[k+M]=complex(*F['a'][str(k)]); a2[k+M]=complex(*F['a2'][str(k)])
    if NMAX>ND:
        ln=np.log(np.array(F['lap_n'],float)); sp=CubicSpline(ln,np.log(np.array(F['lap'])*np.exp(2*ln)))
        nn=np.arange(ND+1,NMAX+1); a[nn+M]=4j*np.exp(sp(np.log(nn)))/nn**2
        # r2 = g2/g1 tail: r2/n = A + B ln n/n + C/n, A fixed at -i s1 (escape)
        A=-1j*s1inf; ks=np.arange(400,ND+1); r=np.array([complex(*F['a2'][str(k)])/complex(*F['a'][str(k)]) for k in ks])/ks
        X=np.vstack([np.log(ks)/ks,1/ks]).T; cB=np.linalg.lstsq(X,r-A,rcond=None)[0]
        a2[nn+M]=a[nn+M]*nn*(A+cB[0]*np.log(nn)/nn+cB[1]/nn)
    return n,a,a2
def conv(x,y,n):
    Lr=2*len(n); sz=1<<int(np.ceil(np.log2(Lr)))
    z=np.fft.ifft(np.fft.fft(x,sz)*np.fft.fft(y,sz))[:len(n)+M]     # result index i <-> n = i - 2M
    out=np.zeros(len(n),complex); out[:]=z[M:M+len(n)]; return out
def run(beta,q,NMAX,s1):
    n,a,a2=build(NMAX)
    res=(n%q==0) if q else (n==0)
    den=np.exp(1j*n*beta)-1
    R1=np.where(res,a,0); u=np.where(res,0,a/np.where(res,1,den))
    N2=conv(1j*n*a,u,n)+a2-conv(np.exp(1j*n*beta)*1j*n*u,R1,n)
    R2=np.where(res,N2,0); v=np.where(res,0,(N2-R2)/np.where(res,1,den))
    us=u.sum(); ups=(1j*n*u).sum(); vs=v.sum()
    phi1=s1-us; K=-vs.imag-phi1.real*ups.imag
    return dict(u=us,up=ups,v=vs,K=K,phi1=phi1,n=n,u_seq=u,v_seq=v)
if __name__=='__main__':
    A=json.load(open('/home/claude/q1597/phi2_1597.json'))
    s1q=complex(*A['s1'])
    r=run(2*np.pi*987/1597,1597,1597+150,s1q)
    print('VALIDATION q=1597, cutoff q+150, double-precision frame vs 720-bit Arb:')
    for k,ref in (('u',A['u']),('up',A['up']),('v',A['v'])): print(f'   {k}*: frame {r[k]:.6f}   arb {complex(*ref):.6f}')
    print(f'   combination: frame {r["K"]:.5f}   arb {-A["v"][1]-A["phi1"][0]*A["up"][1]:.5f}')
    json.dump(dict(val={k:[r[k].real,r[k].imag] for k in ('u','up','v')},K=r['K']),open('val.json','w'))

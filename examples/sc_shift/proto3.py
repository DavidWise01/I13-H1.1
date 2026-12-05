# v2: (a) the change in sigma_1 is weighted by the real normal-state Drude sigma_n(w) = sig0/(1+w^2/gam^2), not a flat one
#     (the flat dirty-limit form is only valid for w << gam, and it inflated the high-frequency tail);
#     (b) the Lifshitz difference is written without cancellation: delta factored out of r_s - r_n for both polarisations.
import numpy as np, math
from scipy import integrate, special
HBAR=1.054571817e-34; C=299792458.0; EV=1.602176634e-19; KB=1.380649e-23; E0=8.8541878128e-12
WP=15*EV/HBAR; SIG0=5e7; DELTA=0.18e-3*EV; GAM=E0*WP**2/SIG0; WG=2*DELTA/HBAR; RG=GAM/WG
def s_mb(x):
    if x<=1: return 0.0
    k=(x-1)/(x+1); m=k*k; return (1+1/x)*special.ellipe(m)-(2/x)*special.ellipk(m)
def deps(xi):
    y=xi/WG; f=lambda x: (1-s_mb(x))*x*x/((x*x+y*y)*(1+(x/RG)**2))
    I=integrate.quad(f,0,1,limit=200)[0]+integrate.quad(f,1,50,limit=400)[0]+integrate.quad(f,50,np.inf,limit=400)[0]
    return (2*SIG0/(math.pi*E0))*WG*I/xi**2
def epsn(xi): return 1+SIG0/(E0*xi*(1+xi/GAM))
def dL(x,z,en,dl,pol):
    ex=math.exp(-x); Kn=math.sqrt(x*x+(en-1)*z*z); Ks=math.sqrt(Kn*Kn+dl*z*z)
    if pol=='TM':
        es=en+dl; un=2*Kn/(en*x+Kn); us=2*Ks/(es*x+Ks)
        dif=2*x*dl*(en*z*z/(Ks+Kn)-Kn)/((es*x+Ks)*(en*x+Kn))   # us - un
        num=dif*(2-us-un); den=1-ex+ex*un*(2-un)
    else:
        rn=(x-Kn)/(x+Kn); rs=(x-Ks)/(x+Ks); dr=2*x*dl*z*z/((Ks+Kn)*(x+Kn)*(x+Ks))  # rn - rs
        num=dr*(rn+rs); den=1-rn*rn*ex
    return math.log1p(ex*num/den)
def inner(z,d,pol):
    xi=z*C/(2*d); en=epsn(xi); dl=deps(xi)
    return integrate.quad(lambda x: x*dL(x,z,en,dl,pol),z,60,points=[min(1,10*z)] if z<6 else None,limit=400)[0]
def dE(d,lo,hi,n,pols=('TM','TE')):
    zg=2*d*WG/C; zs=np.logspace(math.log10(lo*zg),math.log10(hi*zg),n)
    tot={}
    for p in pols:
        v=np.array([inner(z,d,p) for z in zs]); tot[p]=HBAR*C/(32*math.pi**2*d**3)*np.trapezoid(v*zs,np.log(zs))*1e-12/KB
    return tot
if __name__=='__main__':
    print('gam/wg',RG)
    for lo,hi,n in ((1e-4,1e4,161),(1e-6,1e6,241),(1e-6,1e6,481)):
        print(f'd 1 nm, z/zg {lo:.0e}..{hi:.0e}, {n} pts:',dE(1e-9,lo,hi,n),flush=True)

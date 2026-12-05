"""Measure the 89/144 lock of the full nonlinear map in Arb. dphi/dt = idc + iac sin t - sin phi - b sin 2phi.
G(phi) = P^q(phi) - phi - 2 pi p. Locked iff 0 in range(G). Left edge: max G = 0; right edge: min G = 0."""
import flint, json, sys, time
from flint import arb, ctx
ctx.prec=int(sys.argv[1]) if len(sys.argv)>1 else 256
PI=arb.pi(); NS=1024; IAC=arb(__import__('os').environ.get('IAC','1.2'))
S=[(PI/NS*j).sin() for j in range(2*NS+1)]          # sin at half-steps of h = 2pi/NS
def period(p,e,idc,b):
    h=2*PI/NS
    def f(p,s): return idc+IAC*s-p.sin()-b*(2*p).sin()
    def v(p,e): return -(p.cos()+2*b*(2*p).cos())*e
    for j in range(NS):
        s0,s1,s2=S[2*j],S[2*j+1],S[2*j+2]
        k1=f(p,s0); m1=v(p,e)
        pa=p+h/2*k1; ea=e+h/2*m1; k2=f(pa,s1); m2=v(pa,ea)
        pb=p+h/2*k2; eb=e+h/2*m2; k3=f(pb,s1); m3=v(pb,eb)
        pc=p+h*k3; ec=e+h*m3; k4=f(pc,s2); m4=v(pc,ec)
        p=(p+h/6*(k1+2*k2+2*k3+k4)).mid(); e=(e+h/6*(m1+2*m2+2*m3+m4)).mid()
    return p,e
import os
PP,QQ=int(os.environ['P']),int(os.environ['Q']); WG=float(os.environ['WG'])
def G(phi,idc,b,p=PP,q=QQ):
    x,e=phi,arb(1)
    for _ in range(q): x,e=period(x,e,idc,b)
    return x-phi-2*PI*p, e-1
if __name__=='__main__':
    pass

from multiprocessing import Pool
def _G(a): phi,idc,b=a; g,d=G(arb(phi),arb(idc),arb(b)); return g.mid().str(60,radius=False),d.mid().str(60,radius=False)
def extremes(idc,b,P,lo=0.30,hi=0.30+1.25*6.283185307179586/QQ,n=20):
    ph=[lo+(hi-lo)*k/(n-1) for k in range(n)]
    R=P.map(_G,[(repr(x),idc,b) for x in ph]); g=[arb(r[0]) for r in R]; d=[arb(r[1]) for r in R]
    out={}
    for k in range(n-1):
        if (d[k]>0 and d[k+1]<0) or (d[k]<0 and d[k+1]>0):
            kind='max' if d[k]>0 else 'min'
            if kind in out: continue
            a,c,da,dc=arb(repr(ph[k])),arb(repr(ph[k+1])),d[k],d[k+1]
            for it in range(6):
                m=c-dc*(c-a)/(dc-da); gm,dm=G(m,arb(idc),arb(b))
                a,da,c,dc=c,dc,m,dm
                if abs(float(dm))<1e-40: break
            out[kind]=G(c,arb(idc),arb(b))[0]
    return out
def run(b,P,log):
    p,q=PP,QQ; cb=float(os.environ['IC'])+float(os.environ['SH'])*b*b; lo,hi=arb(repr(cb-float(os.environ.get("BR","1e-9")))),arb(repr(cb+float(os.environ.get("BR","1e-9"))))
    sg=lambda i: G(arb('0.3'),i,arb(b))[0]>0
    slo=sg(lo); assert slo!=sg(hi)
    while float(hi-lo)>WG/100:
        m=((lo+hi)/2).mid()
        if sg(m)==slo: lo=m
        else: hi=m
    mid=((lo+hi)/2).mid(); idc=mid.str(45,radius=False); E=extremes(idc,b,P)
    log(f'b={b}: bracket [{lo.str(30,radius=False)},{hi.str(30,radius=False)}]  extremes at mid: {{k:v.str(5,radius=False) for k,v in E.items()}}')
    edges={}
    for kind,sgn in (('max',-1),('min',1)):
        i0=arb(idc); i1=i0+sgn*arb(repr(WG)); f0=extremes(i0.str(45,radius=False),b,P)[kind]; f1=extremes(i1.str(45,radius=False),b,P)[kind]
        for it in range(10):
            i2=(i1-f1*(i1-i0)/(f1-f0)).mid(); f2=extremes(i2.str(45,radius=False),b,P)[kind]
            log(f'   {kind}-edge iter {it}: idc={i2.str(35,radius=False)}  G_{kind}={f2.str(4,radius=False)}')
            same=(i2.mid()==i1.mid()); i0,f0,i1,f1=i1,f1,i2,f2
            if abs(float(f2))<1e-40 or same: break
        edges[kind]=i2
    w=edges['min']-edges['max']; log(f'b={b}: WIDTH {w.str(12,radius=False)}')
    return dict(b=b,L=edges['max'].str(40,radius=False),R=edges['min'].str(40,radius=False),width=w.str(15,radius=False))
if __name__=='__main__' and len(sys.argv)>2:
    out={}; logf=open(f'meas{QQ}.log','a')
    def log(s): print(s,flush=True); logf.write(s+'\n'); logf.flush()
    with Pool(2) as P:
        # known-bad: b=0 should have (essentially) no lock at the b=0 centre
        E=extremes(os.environ['IC'],0.0,P); log(f'KB b=0 at centre: extremes {{k:v.str(5,radius=False) for k,v in E.items()}}  range {(E["max"]-E["min"]).str(5,radius=False) if len(E)==2 else "no extrema in window"}')
        for b in [float(x) for x in sys.argv[2].split(',')]:
            out[str(b)]=run(b,P,log); json.dump(out,open(f'meas_{QQ}.json','w'),indent=1)

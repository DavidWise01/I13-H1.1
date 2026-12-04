"""Second order of the singular point in normal-form coordinates:
 phi* (b) = theta* + b phi1 + b^2 phi2,  phi1 = s1 - u(theta*),  phi2 = s2 - v(theta*) - u'(theta*) phi1.
 s1, s2: the push's own singular-point motion, read at scale n = q from its waves:
   g2/g1 = -i n s1,  g3/g1 = (-i n s1)^2/2 - i n s2.
 Predict c_NF/q ~ Im phi2 (Im phi1 = 0 by first order)."""
import os, sys, json
src=open('/home/claude/cq/nf.py').read()
src=src.split('out={}')[0].replace("R=json.load(open(os.environ['SAMP']))['0']","R=json.load(open(os.environ['SAMP']))['0']; IDC=float(R['idc'])")
exec(src)
sys.path.insert(0,'/home/claude/blind'); import Fg
thc=Fg.build(1.2,IDC,json.load(open('/home/claude/sing/pinch.json'))['1.2']['t0c'][0])['thc']
ts=acb(arb(repr(float(thc.real))),arb(repr(float(-thc.imag))))
g=full(F[0]); g2=full(F[1]); g3=full(F[2])
R1=res(g); u=solve(nonres(g)); gp=d(g)
N2=add(conv(gp,u),g2,sc(-1,conv(sh(d(u)),R1))); v=solve(nonres(N2))
ev=lambda f: sum((f[n]*(I*n*ts).exp() for n in f if abs(f[n]).mid()>arb('1e-300')),acb(0))
uS=ev(u); vS=ev(v); upS=ev(d(u))
r2=g2[q]/g[q]; r3=g3[q]/g[q]
s1=I*r2/q; s2=I*(r3-r2*r2/2)/q
phi1=s1-uS; phi2=s2-vS-upS*phi1
nf=json.load(open(f'/home/claude/cq/nf_{q}.json')); cnf=float(nf['all']['c'])/q
c=lambda z: complex(float(z.real.mid()),float(z.imag.mid()))
print(f"q={q}: s1(q)={c(s1):.4f} s2(q)={c(s2):.4f} u*={c(uS):.4f} v*={c(vS):.4f} u'*={c(upS):.4f}  phi1={c(phi1):.4f}  Im phi2={c(phi2).imag:.4f}   c_NF/q={cnf:.4f}",flush=True)
json.dump(dict(q=q,s1=[c(s1).real,c(s1).imag],s2=[c(s2).real,c(s2).imag],u=[c(uS).real,c(uS).imag],v=[c(vS).real,c(vS).imag],up=[c(upS).real,c(upS).imag],phi1=[c(phi1).real,c(phi1).imag],imphi2=c(phi2).imag,cNFq=cnf),open(f'phi2_{q}.json','w'))

"""First-order test of the 'singular point in normal-form coordinates' picture.
u(theta) = sum_{n not = 0 mod q} ghat_n/(e^{in beta}-1) e^{in theta}, evaluated AT the push's singular point theta* = conj(theta_c).
Predict:  Im u(theta*) = Im s1  and  X/q = Re u(theta*) - Re s1,  with s1 = i*lim(g2hat/g1hat)/n = -0.4779 - 0.7762i."""
import os, sys, json, numpy as np
sys.path.insert(0,'/home/claude/blind'); import Fg
from flint import arb, acb, ctx
ctx.prec=int(os.environ.get('PREC',320)); PI=arb.pi(); I=acb(0,1)
p,q=int(os.environ['P']),int(os.environ['Q']); N=int(os.environ.get('NPTS',1024)); beta=2*PI*p/q
R=json.load(open(os.environ['SAMP'])); idc=float(R['0']['idc'])
x0=json.load(open('/home/claude/sing/pinch.json'))['1.2']['t0c'][0]
E=Fg.build(1.2,idc,x0); thc=E['thc']; ts=acb(arb(repr(float(thc.real))),arb(repr(float(-thc.imag))))   # theta* = conj(theta_c)
K=min(N//2-40,q+400)
g=[arb(x) for x in R['0']['g1']]
Ek=[acb((2*PI*(arb(k)+arb('0.5'))/N).cos(),-(2*PI*(arb(k)+arb('0.5'))/N).sin()) for k in range(N)]
G={}; cur=[acb(1)]*N
for n in range(K+1):
    G[n]=(sum((g[k]*cur[k] for k in range(N)),acb(0))/N).mid(); cur=[(cur[k]*Ek[k]).mid() for k in range(N)]
u=acb(0); part=[]
for n in range(-K,K+1):
    if n%q==0: continue
    gn=G[n] if n>=0 else G[-n].conjugate()
    u+=gn/((I*n*beta).exp()-1)*(I*n*ts).exp()
    if abs(n)%200==0 or n==K: part.append((n,complex(float(u.real.mid()),float(u.imag.mid()))))
nf=json.load(open(f'/home/claude/cq/nf_{q}.json')); X=float(nf['all']['ximag'])
s1=complex(-0.4779294548674508,-0.7762314180947616)
uu=complex(float(u.real.mid()),float(u.imag.mid()))
print(f'q={q}: theta*={complex(thc.real,-thc.imag):.6f}  u(theta*)={uu:.5f}   pred Im u = Im s1 = {s1.imag:.4f}   X/q={X/q:.4f}  vs Re u - Re s1 = {uu.real-s1.real:.4f}   (partial sums {[(a,round(b.real,4),round(b.imag,4)) for a,b in part[-3:]]})',flush=True)
json.dump(dict(q=q,u=[uu.real,uu.imag],X_over_q=X/q,thetastar=[thc.real,-thc.imag]),open(f'ustar_{q}.json','w'))

"""Step 1: the theta*-frame sequences a_n = g1hat_n e^{in theta*}, a2_n = g2hat_n e^{in theta*} from the q=1597 data (720 bits),
plus the escape's Laplace tail for a_n and a fitted tail for r2 = g2hat/g1hat. Saved as complex doubles."""
import os, sys, json, numpy as np
from flint import arb, acb, ctx
ctx.prec=720; PI=arb.pi(); I=acb(0,1); N=8192
R=json.load(open('/home/claude/q1597/s1597.json'))['0']; IDC=float(R['idc'])
sys.path.insert(0,'/home/claude/blind'); import Fg
x0=json.load(open('/home/claude/sing/pinch.json'))['1.2']['t0c'][0]
E=Fg.build(1.2,IDC,x0); thc=E['thc']; ts=acb(arb(repr(float(thc.real))),arb(repr(float(-thc.imag))))
NDATA=1800; M=120
out={}
for key in ('g1','g2'):
    f=[arb(x) for x in R[key]]
    Ek=[acb((2*PI*(arb(k)+arb('0.5'))/N).cos(),-(2*PI*(arb(k)+arb('0.5'))/N).sin()) for k in range(N)]
    cur=[acb(1)]*N; co=[]
    for n in range(NDATA+1):
        co.append((sum((f[k]*cur[k] for k in range(N)),acb(0))/N).mid()); cur=[(cur[k]*Ek[k]).mid() for k in range(N)]
    seq={}
    for n in range(-M,NDATA+1):
        c=co[n] if n>=0 else co[-n].conjugate()
        w=(c*(I*n*ts).exp())
        seq[n]=complex(float(w.real.mid()),float(w.imag.mid()))
    out[key]=seq; print(key,'done',flush=True)
# Laplace tail for a_n at this current
s,tt,D,res=Fg.cut(E); L=Fg.laplace(s,D)
ns=np.unique(np.round(np.geomspace(200,2**20,400)).astype(int))
Lv=np.array([L(int(n)) for n in ns])
json.dump(dict(idc=IDC,thc=[thc.real,thc.imag],a={str(k):[v.real,v.imag] for k,v in out['g1'].items()},a2={str(k):[v.real,v.imag] for k,v in out['g2'].items()},
               lap_n=ns.tolist(),lap=Lv.tolist()),open('frame.json','w'))
# consistency: data a_n vs 4i L(n)
for n in (300,800,1500,1800):
    print(n,'a_n',out['g1'][n],' 4iL',4j*L(n),' ratio',out['g1'][n]/(4j*L(n)))

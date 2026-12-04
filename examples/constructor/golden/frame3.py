"""Add the third-order push to the theta*-frame: a3_n = g3hat_n e^{in theta*} from the 720-bit q=1597 data."""
import json, sys
from flint import arb, acb, ctx
ctx.prec=720; PI=arb.pi(); I=acb(0,1); N=8192
R=json.load(open('/home/claude/q1597/s1597.json'))['0']; Fr=json.load(open('frame.json'))
ts=acb(arb(repr(Fr['thc'][0])),arb(repr(-Fr['thc'][1])))
NDATA=1800; M=120
f=[arb(x) for x in R['g3']]
Ek=[acb((2*PI*(arb(k)+arb('0.5'))/N).cos(),-(2*PI*(arb(k)+arb('0.5'))/N).sin()) for k in range(N)]
cur=[acb(1)]*N; co=[]
for n in range(NDATA+1):
    co.append((sum((f[k]*cur[k] for k in range(N)),acb(0))/N).mid()); cur=[(cur[k]*Ek[k]).mid() for k in range(N)]
seq={}
for n in range(-M,NDATA+1):
    c=co[n] if n>=0 else co[-n].conjugate(); w=c*(I*n*ts).exp(); seq[str(n)]=[float(w.real.mid()),float(w.imag.mid())]
Fr['a3']=seq; json.dump(Fr,open('frame.json','w')); print('a3 added')

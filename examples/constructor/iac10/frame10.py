"""The theta*-frame at any drive: a_n, a2_n, a3_n = g_k-hat_n e^{in theta*} from the 720-bit samples (fast DFT), plus the escape's Laplace tail.
 usage: IAC=1.0 python3 frame10.py s1597_10.json frame.json NDATA"""
import os, sys, json, numpy as np
from flint import arb, acb, ctx
ctx.prec=720; PI=arb.pi(); I=acb(0,1); N=8192; M=120
IAC=float(os.environ['IAC']); R=json.load(open(sys.argv[1]))['0']; IDC=float(R['idc']); NDATA=int(sys.argv[3])
sys.path.insert(0,'/home/claude/blind'); import Fg
x0=json.load(open('/home/claude/sing/pinch.json'))[str(IAC)]['t0c'][0]
E=Fg.build(IAC,IDC,x0); thc=E['thc']; ts=acb(arb(repr(float(thc.real))),arb(repr(float(-thc.imag))))
def coeffs(key):
    X=acb.dft([acb(arb(x)) for x in R[key]]); w=(-I*PI/N).exp(); out=[]; t=acb(1)
    for n in range(NDATA+1): out.append((X[n]*t/N).mid()); t=(t*w).mid()
    return out
out={}
for key,name in (('g1','a'),('g2','a2'),('g3','a3')):
    co=coeffs(key); seq={}
    for n in range(-M,NDATA+1):
        c=co[n] if n>=0 else co[-n].conjugate(); w=c*(I*n*ts).exp(); seq[str(n)]=[float(w.real.mid()),float(w.imag.mid())]
    out[name]=seq; print(key,'done',flush=True)
s,tt,D,res=Fg.cut(E); L=Fg.laplace(s,D)
ns=np.unique(np.round(np.geomspace(200,2**20,400)).astype(int)); Lv=np.array([L(int(n)) for n in ns])
json.dump(dict(iac=IAC,idc=IDC,ND=NDATA,thc=[thc.real,thc.imag],lap_n=ns.tolist(),lap=Lv.tolist(),**out),open(sys.argv[2],'w'))
for n in (300,800,1200,NDATA):
    a=complex(*out['a'][str(n)]); print(n,' a_n/(4i L(n)) =',a/(4j*L(n)))

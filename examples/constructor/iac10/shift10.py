"""Shift, drift and curvature pieces of c(q) at one lock from the 3-tag samples (fast DFT version of third.py's second-order block).
 usage: P=987 Q=1597 python3 shift10.py samples.json out.json"""
import os, sys, json
from flint import arb, acb, ctx
ctx.prec=int(os.environ.get('PREC',720)); PI=arb.pi(); I=acb(0,1); p,q=int(os.environ['P']),int(os.environ['Q']); beta=2*PI*p/q; NMAX=q+170
R=json.load(open(sys.argv[1])); N=len(R['0']['g1'])
def four(f):
    X=acb.dft([acb(arb(x)) for x in f]); w=(-I*PI/N).exp(); out=[]; t=acb(1)
    for n in range(NMAX+1): out.append((X[n]*t/N).mid()); t=(t*w).mid()
    return out
def prep(tag):
    r=R[tag]; rot=[arb(x) for x in r['rot']]; r0=rot[0]
    rot=[x-2*PI*((x-r0)/(2*PI)+arb('0.5')).floor() for x in rot]; al=sum(rot)/N
    al=al-2*PI*((al-beta)/(2*PI)+arb('0.5')).floor()
    al=al.mid(); return dict(al=al,G=[four(r[k]) for k in ('g1','g2')])
D={t:prep(t) for t in ('0','+','-')}; print('fourier done',flush=True)
h=arb('1e-7'); G1,G2=D['0']['G']
ap=(D['+']['al']-D['-']['al'])/(2*h); app=(D['+']['al']-2*D['0']['al']+D['-']['al'])/(h*h)
gc=lambda G,n: G[n] if n>=0 else G[-n].conjugate()
def C0(m,al):
    z=(I*m*al).exp(); s=acb(0); zz=acb(1)
    for d in range(1,q): zz=(zz*z).mid(); s+=(q-d)*zz
    return s
def m2(t):
    G1t,G2t=D[t]['G']; al=D[t]['al']
    return q*G2t[0].real+sum((I*m*gc(G1t,m)*gc(G1t,-m)*C0(m,al) for m in range(-150,151) if m!=0),acb(0)).real
M2={t:m2(t) for t in D}; print({t:(M2[t].mid().str(20,radius=False),M2[t].rad().str(3,radius=False)) for t in M2}); M2={t:M2[t].mid() for t in M2}; m2c=M2['0']; dm2=(M2['+']-M2['-'])/(2*h)
dlnA1=(abs(D['+']['G'][0][q])-abs(D['-']['G'][0][q]))/(2*h)/abs(G1[q])
f=lambda x: float(x.mid())
o=dict(q=q,ap=f(ap),app=f(app),m2=f(m2c),dm2=f(dm2),dlnA1=f(dlnA1),shift=f(-dlnA1*m2c/(q*ap)),drift=f(-dm2/(q*ap)),curv=f(app*m2c/(q*ap*ap)))
o['shift_over_q']=o['shift']/q; print(o); json.dump(o,open(sys.argv[2],'w'),indent=1)

"""Exact lock edges of the straightened map truncated at order K in b:  T(th) = th + alpha(idc) + sum_{k<=K} b^k g_k(th; idc).
 g_k from the Taylor-mode samples at 7 Chebyshev currents, interpolated in idc (Lagrange).  Width series: W/W1 - 1 = c b^2 + c4 b^4 + ...
 usage: SER=ser10.json P=34 Q=55 IC=<b=0 centre> SH=<b^2 centre coeff> python3 tmap.py out.json K b1,b2,..."""
import os, sys, json
from flint import arb, acb, acb_poly, ctx
from multiprocessing import Pool
ctx.prec=288; PI=arb.pi(); I=acb(0,1)
p,q=int(os.environ['P']),int(os.environ['Q']); beta=2*PI*p/q; L=300
R=json.load(open(os.environ['SER'])); nodes=sorted(R.keys(),key=float); X=[arb(n) for n in nodes]; N=len(R[nodes[0]]['g1'])
def prep(r):
    rot=[arb(x) for x in r['rot']]; r0=rot[0]; rot=[x-2*PI*((x-r0)/(2*PI)+arb('0.5')).floor() for x in rot]; al=sum(rot)/N
    al=(al-2*PI*((al-beta)/(2*PI)+arb('0.5')).floor()).mid()
    G=[]
    for k in range(1,6):
        Xf=acb.dft([acb(arb(x)) for x in r[f'g{k}']]); w=(-I*PI/N).exp(); t=acb(1); co=[]
        for n in range(L+1): co.append((Xf[n]*t/N).mid()); t=(t*w).mid()
        G.append(co)
    return al,G
PRE=[prep(R[n]) for n in nodes]
def lag(x):
    w=[]
    for j in range(len(X)):
        v=arb(1)
        for m in range(len(X)):
            if m!=j: v*=(x-X[m])/(X[j]-X[m])
        w.append(v)
    return w
K=int(sys.argv[2])
def model(idc,b):
    w=lag(idc); al=sum((w[j]*PRE[j][0] for j in range(len(X))),arb(0))
    C=[acb(0)]*(L+1)
    for k in range(1,K+1):
        bk=b**k
        for j in range(len(X)):
            wj=w[j]*bk; Gk=PRE[j][1][k-1]
            C=[C[n]+wj*Gk[n] for n in range(L+1)]
    C=[c.mid() for c in C]; c0=C[0].real
    Pl=acb_poly(C); Pd=acb_poly([n*C[n] for n in range(1,L+1)])
    return al.mid(),c0,Pl,Pd
def Fq(th,M):
    al,c0,Pl,Pd=M; x=th; d=arb(1)
    for _ in range(q):
        E=acb(x.cos(),x.sin()); v=Pl(E); G=2*v.real-c0; Gp=-2*(E*Pd(E)).imag
        x=(x+al+G).mid(); d=(d*(1+Gp)).mid()
    return x-th-2*PI*p, d-1
def extremes(M,n=20):
    lo=arb('0.0'); hi=1.25*2*PI/q; ph=[lo+(hi-lo)*k/(n-1) for k in range(n)]
    V=[Fq(x,M) for x in ph]; out={}
    for k in range(n-1):
        da,dc=V[k][1],V[k+1][1]
        if (da>0 and dc<0) or (da<0 and dc>0):
            kind='max' if da>0 else 'min'
            if kind in out: continue
            a,c=ph[k],ph[k+1]
            for it in range(40):
                m=(c-dc*(c-a)/(dc-da)).mid(); gm,dm=Fq(m,M); a,da,c,dc=c,dc,m,dm
                if abs(float(dm))<1e-70: break
            out[kind]=Fq(c,M)[0]
    return out
def edges(b):
    b=arb(b); ic=arb(os.environ['IC'])+arb(os.environ['SH'])*b*b-arb('0.48')*b**4
    res={}
    for kind,sgn in (('max',-1),('min',1)):
        i0=ic; i1=ic+sgn*arb('1e-13'); f0=extremes(model(i0,b))[kind]; f1=extremes(model(i1,b))[kind]
        for it in range(30):
            i2=(i1-f1*(i1-i0)/(f1-f0)).mid(); f2=extremes(model(i2,b))[kind]
            i0,f0,i1,f1=i1,f1,i2,f2
            if abs(float(f2))<1e-60: break
        res[kind]=i2
    return [res['max'].str(50,radius=False),res['min'].str(50,radius=False)]
if __name__=='__main__':
    bs=sys.argv[3].split(',')
    with Pool(2) as P: E=P.map(edges,bs)
    out={}
    for b,(l,r) in zip(bs,E):
        out[b]=dict(L=l,R=r,width=(arb(r)-arb(l)).str(20,radius=False),centre=((arb(r)+arb(l))/2).str(25,radius=False)); print(b,out[b],flush=True)
    json.dump(out,open(sys.argv[1],'w'),indent=1)

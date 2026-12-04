"""Lock law to next order.
 Second order exactly in Fourier (from assemble.py's formulas); third order by iterating the truncated straightened map
 T(theta) = theta + alpha + b g1 + b^2 g2 + b^3 g3 (series evaluated in C via acb_poly) on a 512-point grid, 144 times.
 W = 4|A(i*,b)| / dc0/di(i*,b).  Its b^2 coefficient c = c_A + c_shift + c_slope, compared with the measured 568.06."""
import json, sys, time
from flint import arb, acb, acb_poly, ctx
from multiprocessing import Pool
import os
ctx.prec=int(os.environ.get('PREC',320)); PI=arb.pi(); N=int(os.environ.get('NPTS',1024)); p,q=int(os.environ['P']),int(os.environ['Q']); beta=2*PI*p/q; I=acb(0,1); NMAX=q+170
R=json.load(open(os.environ['SAMP']))
def four(f,ns):
    E=[acb((2*PI*(arb(k)+arb('0.5'))/N).cos(),-(2*PI*(arb(k)+arb('0.5'))/N).sin()) for k in range(N)]
    out={}; cur=[acb(1)]*N
    for n in range(0,max(ns)+1):
        if n in ns: out[n]=(sum((f[k]*cur[k] for k in range(N)),acb(0))/N).mid()
        cur=[(cur[k]*E[k]).mid() for k in range(N)]
    return out
def prep(tag):
    r=R[tag]; rot=[arb(x) for x in r['rot']]; r0=rot[0]
    rot=[x-2*PI*((x-r0)/(2*PI)+arb('0.5')).floor() for x in rot]; al=sum(rot)/N
    al=al-2*PI*((al-beta)/(2*PI)+arb('0.5')).floor()
    ns=list(range(0,NMAX+1))
    return dict(al=al,G=[four([arb(x) for x in r[k]],ns) for k in ('g1','g2','g3')])
t0=time.time(); D={t:prep(t) for t in ('0','+','-')}; print('fourier',round(time.time()-t0),'s',flush=True)
h=arb('1e-7'); G1,G2,G3=D['0']['G']
ap=(D['+']['al']-D['-']['al'])/(2*h); app=(D['+']['al']-2*D['0']['al']+D['-']['al'])/(h*h)
ic_off=-(D['0']['al']-beta)/ap      # b=0 centre = idc0 + ic_off
gc=lambda G,n: G[n] if n>=0 else G[-n].conjugate()
print('alpha - beta at idc0',(D['0']['al']-beta).mid().str(5,radius=False),'  alpha\'',ap.mid().str(10,radius=False),'  g1hat_0',G1[0].real.mid().str(5,radius=False),'  g2hat_0',G2[0].real.mid().str(10,radius=False),flush=True)
# ---- second order, exact in Fourier, at exact resonance
def C(m):
    x=(I*m*beta).exp(); y=(I*(q-m)*beta).exp()
    S=lambda z: acb(q) if abs(z-1).mid()<arb('1e-60') else (1-z**q)/(1-z)
    if abs(y-1).mid()<arb('1e-60'): return sum((k*x**k for k in range(q)),acb(0))
    return (S(x)-S(x*y))/(1-y)
def C0(m,al):
    z=(I*m*al).exp(); return sum(((q-d)*z**d for d in range(1,q)),acb(0))
def m2(t):
    G1t,G2t,_=D[t]['G']; al=D[t]['al']
    return q*G2t[0].real+sum((I*m*gc(G1t,m)*gc(G1t,-m)*C0(m,al) for m in range(-150,151) if m!=0),acb(0)).real
M2={t:m2(t) for t in D}; m2c=M2['0']; dm2=(M2['+']-M2['-'])/(2*h)
A1=q*G1[q]; A2=q*G2[q]+sum((I*m*gc(G1,m)*gc(G1,q-m)*C(m) for m in range(-150,q+151)),acb(0))
r=A2/A1; print('second order:  m2 =',m2c.mid().str(10,radius=False),'  A2/A1 =',r.real.mid().str(5,radius=False),'+i',r.imag.mid().str(10,radius=False),flush=True)
dlnA1=(abs(D['+']['G'][0][q])-abs(D['-']['G'][0][q]))/(2*h)/abs(G1[q])
# ---- third order: iterate the truncated map
def step_poly(b):
    coef=[G1[n]*b+G2[n]*b*b+G3[n]*b**3 for n in range(NMAX+1)]
    return [coef[0].real]+[2*c for c in coef[1:]]
def Gq(args):
    j0,j1,b,al,Ng=args; b=arb(b); al=arb(al); poly=acb_poly(step_poly(b)); out=[]
    for j in range(j0,j1):
        th0=2*PI*(arb(j)+arb('0.5'))/Ng; th=th0
        for k in range(q):
            z=acb(th.cos(),th.sin()); d=(poly(z)).real; th=(th+al+d).mid()
        out.append((th-th0-2*PI*p).mid().str(100,radius=False))
    return out
def grid(b,al,Ng,P):
    chunks=[(a,min(a+Ng//8,Ng),b.mid().str(100,radius=False),al.mid().str(100,radius=False),Ng) for a in range(0,Ng,Ng//8)]
    G=[arb(x) for c in P.map(Gq,chunks) for x in c]
    mean=sum(G,arb(0))/Ng
    Aq=sum((G[j]*acb((q*2*PI*(arb(j)+arb('0.5'))/Ng).cos(),-(q*2*PI*(arb(j)+arb('0.5'))/Ng).sin()) for j in range(Ng)),acb(0))/Ng
    return mean,Aq
out={}
if __name__=='__main__':
    with Pool(2) as P:
        t=time.time(); m,_=grid(arb('1e-3'),beta,16,P); print('coarse grid',round(time.time()-t,1),'s  mean at b=1e-3',m.mid().str(8,radius=False),' (second-order m2 b^2 =',(m2c*arb('1e-6')).mid().str(8,radius=False),')',flush=True)
        res={}
        for bs in ('1e-3','-1e-3','5e-4','-5e-4'):
            b=arb(bs); al=beta-b*b*m2c/q
            for it in range(2):
                m,_=grid(b,al,32,P); al=al-m/q
            t=time.time(); m,Aq=grid(b,al,512,P)
            res[bs]=Aq; print(f'b={bs}: centred mean {m.mid().str(3,radius=False)}  |A|/(|b| |A1|) - 1 = {(abs(Aq)/(abs(b)*abs(A1))-1).mid().str(10,radius=False)}  arg(A/(b A1))/pi = {((Aq/(b*A1)).arg()/PI).mid().str(10,radius=False)}  ({round(time.time()-t)} s)',flush=True)
    # c_A from |A|: average of +b and -b, Richardson over b and b/2
    cA={}
    for bs,bm in (('1e-3','-1e-3'),('5e-4','-5e-4')):
        b=arb(bs); cA[bs]=((abs(res[bs])+abs(res[bm]))/(2*b*abs(A1))-1)/(b*b)
    cAR=(4*cA['5e-4']-cA['1e-3'])/3
    c_shift=-dlnA1*m2c/(q*ap); c_slope=-dm2/(q*ap); c_slope2=app*m2c/(q*ap*ap)
    c=cAR+c_shift+c_slope+c_slope2
    print('c_A (|A| at the centre) =',cA['1e-3'].mid().str(8,radius=False),cA['5e-4'].mid().str(8,radius=False),' Richardson',cAR.mid().str(8,radius=False))
    print('c_shift =',c_shift.mid().str(8,radius=False),' c_slope =',c_slope.mid().str(8,radius=False),' c_slope2 =',c_slope2.mid().str(8,radius=False))
    print('PREDICTED c =',c.mid().str(8,radius=False),'   measured c = 568.06 (from widths at b=1e-3, 1e-4)')
    # centre shift check: b^2 law vs the measured centres
    ic=arb('0.8366327731081151')+ic_off
    for bs,L,Rr in (('1e-3','0.83663329634604520445274530159837389','0.83663329634604520445277151472332095'),('1e-4','0.83663277834122779117198051106315504','0.83663277834122779117198313090196016643')):
        b=arb(bs); pred=-b*b*m2c/(q*ap); meas=(arb(L)+arb(Rr))/2-ic
        print(f'centre shift b={bs}: predicted {pred.mid().str(10,radius=False)}  measured {meas.mid().str(10,radius=False)}  ratio-1 {(pred/meas-1).mid().str(3,radius=False)}')
    # the escape: do g2, g3 waves die at the same rate? ratio to g1 by n
    rat=[[n,float(abs(G2[n]/G1[n])),float(abs(G3[n]/G1[n]))] for n in range(40,401,20)]
    print('|g2hat/g1hat|, |g3hat/g1hat| by n:',[(a,round(b2,3),round(b3,2)) for a,b2,b3 in rat])
    W1={bs:4*arb(bs)*abs(A1)/(q*ap) for bs in ('1e-3','1e-4')}
    meas={'1e-3':arb('2.62131249471e-23'),'1e-4':arb('2.61983880513e-24')}
    for bs in W1:
        b=arb(bs); W2=W1[bs]*(1+c*b*b)
        print(f'W b={bs}: first order {W1[bs].mid().str(12,radius=False)}  with b^2 term {W2.mid().str(12,radius=False)}  measured {meas[bs].mid().str(12,radius=False)}   miss {(W2/meas[bs]-1).mid().str(3,radius=False)} (was {(W1[bs]/meas[bs]-1).mid().str(3,radius=False)})')
    json.dump(dict(m2=m2c.mid().str(20,radius=False),A2A1=[r.real.mid().str(15,radius=False),r.imag.mid().str(15,radius=False)],cA=cAR.mid().str(15,radius=False),c_shift=c_shift.mid().str(15,radius=False),c_slope=c_slope.mid().str(15,radius=False),c_slope2=c_slope2.mid().str(15,radius=False),c=c.mid().str(15,radius=False),ratios=rat,
       W={bs:dict(W1=W1[bs].mid().str(15,radius=False),W2=(W1[bs]*(1+c*arb(bs)**2)).mid().str(15,radius=False),meas=meas[bs].mid().str(15,radius=False)) for bs in W1}),open('third.json','w'),indent=1)

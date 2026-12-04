"""Assemble the second-order lock law from the sampled g1, g2 (three currents) and test it on the measured widths.
G(theta) = q(alpha-beta) + b sum_k g1(theta+k alpha) + b^2 [ sum_k g2(theta+k alpha) + sum_k g1'(theta_k) sum_{j<k} g1(theta_j) ]
c0 = its mean (the normal-form drift), A = its e^{i q theta} coefficient.  W = 4|A(i*,b)| / dc0/di at the centre c0(i*)=0."""
import json, sys
from flint import arb, acb, ctx
ctx.prec=320; PI=arb.pi(); N=1024; p,q=89,144; beta=2*PI*p/q; I=acb(0,1)
R=json.load(open('samples.json')); M=150
def prep(tag):
    r=R[tag]; rot=[arb(x) for x in r['rot']]; r0=rot[0]
    rot=[x-2*PI*((x-r0)/(2*PI)+arb('0.5')).floor() for x in rot]
    al=sum(rot)/N; g1=[arb(x) for x in r['g1']]; g2=[arb(x) for x in r['g2']]; res=[x-al for x in rot]
    E=[acb((2*PI*(arb(k)+arb('0.5'))/N).cos(),-(2*PI*(arb(k)+arb('0.5'))/N).sin()) for k in range(N)]
    def four(f,ns):
        out={}; cur=[acb(1)]*N; Ec=[e.conjugate() for e in E]
        pos=[n for n in ns if n>=0]; neg=[-n for n in ns if n<0]
        cur=[acb(1)]*N
        for n in range(0,max(pos)+1):
            if n in pos: out[n]=sum((f[k]*cur[k] for k in range(N)),acb(0))/N
            cur=[cur[k]*E[k] for k in range(N)]
        cur=[Ec[k] for k in range(N)]
        for n in range(1,max(neg)+1 if neg else 1):
            if n in neg: out[-n]=sum((f[k]*cur[k] for k in range(N)),acb(0))/N
            cur=[cur[k]*Ec[k] for k in range(N)]
        return out
    ns=list(range(-M,q+M+1))
    return dict(idc=arb(r['idc']),al=al,G1=four(g1,ns),G2=four(g2,[0,q]),RES=four(res,[q,2*q]),resmax=max(abs(x) for x in res))
D={t:prep(t) for t in ('0','+','-')}
for t in D: print(t,'alpha-beta',(D[t]['al']-beta).mid().str(8,radius=False),' b=0 rotation residual max',D[t]['resmax'].mid().str(3,radius=False),' its q-harmonic',abs(D[t]['RES'][q]).mid().str(3,radius=False),flush=True)
def C(m,al):   # sum_{k<q} sum_{j<k} e^{i(m k + (q-m) j) al}
    x=(I*m*al).exp(); y=(I*(q-m)*al).exp()
    def S(z):  # sum_{k<q} z^k
        if abs(z-1).mid()<arb('1e-60'): return acb(q)
        return (1-z**q)/(1-z)
    if abs(y-1).mid()<arb('1e-60'):  # sum_k k x^k
        return sum(((k)*x**k for k in range(q)),acb(0))
    return (S(x)-S(x*y))/(1-y)
def C0(m,al):  # sum_{d=1}^{q-1} (q-d) e^{i m d al}
    z=(I*m*al).exp(); return sum(((q-d)*z**d for d in range(1,q)),acb(0))
def parts(t):
    d=D[t]; G1=d['G1']; al=d['al']
    ghq_res=G1[q]*sum(((I*q*k*al).exp() for k in range(q)),acb(0))       # b-order, at the actual alpha
    cross_q=sum((I*m*G1[m]*G1[q-m]*C(m,al) for m in range(-M,q+M+1) if -M<=q-m<=q+M),acb(0))
    cross_0=sum((I*m*G1[m]*G1[-m]*C0(m,al) for m in range(-M,M+1) if m!=0),acb(0))
    return dict(al=al,g0=G1[0].real,A1=ghq_res,A2=q*d['G2'][q]+cross_q,m2=q*d['G2'][0].real+cross_0.real,cross_q=cross_q,g2q=q*d['G2'][q])
P={t:parts(t) for t in D}
h=arb('1e-7')
def interp(key,x):  # quadratic through the three currents, x = offset from centre sample
    f0,fp,fm=P['0'][key],P['+'][key],P['-'][key]
    return f0+(fp-fm)/(2*h)*x+(fp-2*f0+fm)/(2*h*h)*x*x
def dinterp(key,x):
    f0,fp,fm=P['0'][key],P['+'][key],P['-'][key]
    return (fp-fm)/(2*h)+(fp-2*f0+fm)/(h*h)*x
p0=P['0']; print('g0 =',p0['g0'].mid().str(10,radius=False),' |A2/(q ghat_q)| =',abs(p0['A2']/(q*D['0']['G1'][q])).mid().str(8,radius=False),
   ' arg(A2/A1)/pi =',(((p0['A2']/(q*D['0']['G1'][q]))).arg()/PI).mid().str(8,radius=False),flush=True)
print('   parts: q g2hat_q =',abs(p0['g2q']/(q*D['0']['G1'][q])).mid().str(6,radius=False),'x A1;  cross_q =',abs(p0['cross_q']/(q*D['0']['G1'][q])).mid().str(6,radius=False),'x A1')
out={}
meas={'0.001':arb('2.62131249471e-23'),'0.0001':arb('2.61983880513e-24')}
for bs in ('0.001','0.0001'):
    b=arb(bs); x=arb(0)
    for it in range(30):   # centre: c0(x)=0
        c0=q*(interp('al',x)-beta)+b*q*interp('g0',x)+b*b*interp('m2',x)
        sl=q*dinterp('al',x)+b*q*dinterp('g0',x)+b*b*dinterp('m2',x)
        x=x-c0/sl
    A=b*interp('A1',x)+b*b*interp('A2',x); W2=4*abs(A)/sl
    W1=4*b*abs(interp('A1',arb(0)-(P['0']['al']-beta)/dinterp('al',arb(0))))/(q*dinterp('al',arb(0)-(P['0']['al']-beta)/dinterp('al',arb(0))))
    Wfirst=4*b*abs(interp('A1',x))/(q*dinterp('al',x)+b*q*dinterp('g0',x))
    print(f'b={bs}: centre shift {x.mid().str(8,radius=False)} (+idc0)   W first-order at b=0 centre {W1.mid().str(10,radius=False)}   W second-order {W2.mid().str(10,radius=False)}   measured {meas[bs].mid().str(12,radius=False)}   W2/meas-1 = {(W2/meas[bs]-1).mid().str(4,radius=False)}   W1/meas-1 = {(W1/meas[bs]-1).mid().str(4,radius=False)}',flush=True)
    out[bs]=dict(shift=x.mid().str(20,radius=False),W1=W1.mid().str(15,radius=False),W2=W2.mid().str(15,radius=False),meas=meas[bs].mid().str(15,radius=False),err2=(W2/meas[bs]-1).mid().str(6,radius=False),err1=(W1/meas[bs]-1).mid().str(6,radius=False))
r=P['0']['A2']/P['0']['A1']; out['A2_over_A1']=[r.real.mid().str(12,radius=False),r.imag.mid().str(12,radius=False)]
out['g0']=p0['g0'].mid().str(15,radius=False)
json.dump(out,open('assemble.json','w'),indent=1)

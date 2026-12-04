"""c(q) in closed form: second-order normal form of  theta -> theta + beta + eps + b g + b^2 g2 + b^3 g3.
 H(phi) = phi + b u + b^2 v,   conjugated map  phi -> phi + beta + eps + b R1 + b^2 R2 + b^3 R3, R_k resonant (multiples of q).
  b^1:  R1 = res g;                     u(.+beta) - u = g - R1
  b^2:  R2 = res N2, N2 = g'u + g2 - u'_s R1;            v(.+beta) - v = N2 - R2
  b^3:  R3 = res N3, N3 = g'v + g''u^2/2 + g3 + g2'u - u'_s (R2+e2) - u''_s R1^2/2 - v'_s R1,  e2 = -R2_0
 (f_s = f(.+beta)).  Lock: A ~ R1_q + b R2_q + b^2 R3_q, so c_NF = Re(R3_q/R1_q) + Im(R2_q/R1_q)^2/2   (Re R2_q/R1_q = 0)."""
import os, sys, json, time
from flint import arb, acb, ctx
ctx.prec=int(os.environ.get('PREC',320)); PI=arb.pi(); N=int(os.environ.get('NPTS',1024)); I=acb(0,1)
p,q=int(os.environ["P"]),int(os.environ["Q"]); beta=2*PI*p/q; L=q+150
R=json.load(open(os.environ['SAMP']))['0']
def four(f,K):
    E=[acb((2*PI*(arb(k)+arb('0.5'))/N).cos(),-(2*PI*(arb(k)+arb('0.5'))/N).sin()) for k in range(N)]
    out=[]; cur=[acb(1)]*N
    for n in range(K+1):
        out.append((sum((f[k]*cur[k] for k in range(N)),acb(0))/N).mid()); cur=[(cur[k]*E[k]).mid() for k in range(N)]
    return out
t0=time.time()
F=[four([arb(x) for x in R[k]],L) for k in ('g1','g2','g3')]
print('fourier',round(time.time()-t0),'s',flush=True)
def full(c): return {n:(c[n] if n>=0 else c[-n].conjugate()) for n in range(-L,L+1)}
Z=lambda: {n:acb(0) for n in range(-L,L+1)}
res=lambda f: {n:(f[n] if n%q==0 else acb(0)) for n in f}
nonres=lambda f: {n:(acb(0) if n%q==0 else f[n]) for n in f}
d=lambda f: {n:I*n*f[n] for n in f}
sh=lambda f: {n:f[n]*(I*n*beta).exp() for n in f}
add=lambda *fs: {n:sum((f[n] for f in fs),acb(0)) for n in fs[0]}
sc=lambda a,f: {n:a*f[n] for n in f}
den={n:((I*n*beta).exp()-1) for n in range(-L,L+1) if n%q}
solve=lambda f: {n:(acb(0) if n%q==0 else f[n]/den[n]) for n in f}
def conv(f,h,need=None):
    keys=need if need is not None else range(-L,L+1)
    nz=[(m,f[m]) for m in f if abs(f[m]).mid()>arb('1e-200')]
    return {n:sum((fm*h[n-m] for m,fm in nz if -L<=n-m<=L),acb(0)) for n in keys}
def run(k2,k3):
    g=full(F[0]); g2=sc(k2,full(F[1])); g3=sc(k3,full(F[2]))
    R1=res(g); u=solve(nonres(g))
    gp=d(g); us_p=sh(d(u))
    N2=add(conv(gp,u),g2,sc(-1,conv(us_p,R1)))
    R2=res(N2); v=solve(nonres(N2)); e2=-R2[0]
    need=[0,q]
    uu=conv(u,u); R1R1=conv(R1,R1)
    n=q
    T={"g'v":conv(gp,v,[n])[n],"g''u^2/2":conv(d(gp),uu,[n])[n]/2,"g3":g3[n],"g2'u":conv(d(g2),u,[n])[n],
       "-u'_s R2":-conv(us_p,R2,[n])[n],"-u'_s e2":-us_p[n]*e2 if False else -conv(us_p,{m:(e2 if m==0 else acb(0)) for m in R2},[n])[n],
       "-u''_s R1^2/2":-conv(sh(d(d(u))),R1R1,[n])[n]/2,"-v'_s R1":-conv(sh(d(v)),R1,[n])[n]}
    y=sum(T.values(),acb(0))/R1[q]; x=R2[q]/R1[q]
    return dict(x=x,y=y,c=y.real+x.imag**2/2,R2_0=R2[0],T={k:(t/R1[q]).real for k,t in T.items()})
out={}
def R20(bet):
    global beta,den
    b0=beta; beta=bet; den={n:((I*n*beta).exp()-1) for n in range(-L,L+1) if n%q}
    g=full(F[0]); g2=full(F[1]); R1=res(g); u=solve(nonres(g))
    val=(conv(d(g),u,[0])[0]+g2[0]-conv(sh(d(u)),R1,[0])[0]).real
    beta=b0; den={n:((I*n*beta).exp()-1) for n in range(-L,L+1) if n%q}; return val
dl=arb('1e-12'); dm2a_over_q=(R20(beta+dl)-R20(beta-dl))/(2*dl)
print('d(q R2_0)/dalpha / q =',dm2a_over_q.mid().str(10,radius=False))
out['dm2a_over_q']=dm2a_over_q.mid().str(15,radius=False)
for nm,k2,k3 in (('fold',0,0),('g12',1,0),('all',1,1)):
    t=time.time(); r=run(arb(k2),arb(k3))
    print(f'q={q} {nm}: R2_q/R1_q = {r["x"].real.mid().str(3,radius=False)} + {r["x"].imag.mid().str(10,radius=False)} i   Re R3_q/R1_q = {r["y"].real.mid().str(10,radius=False)}   c_NF = {r["c"].mid().str(10,radius=False)}   q*R2_0 = {(q*r["R2_0"].real).mid().str(10,radius=False)}  ({round(time.time()-t)} s)',flush=True)
    if nm=='all':
        print('   terms of Re R3_q/R1_q:',{k:v.mid().str(7,radius=False) for k,v in r['T'].items()},'   Im(R2/R1)^2/2 =',(r['x'].imag**2/2).mid().str(8,radius=False))
        print('   predicted edge c_W = c_NF - d(qR2_0)/dalpha/q =',(r['c']-dm2a_over_q).mid().str(10,radius=False),flush=True)
        out['terms']={k:v.mid().str(12,radius=False) for k,v in r['T'].items()}; out['cW_pred']=(r['c']-dm2a_over_q).mid().str(15,radius=False)
    out[nm]=dict(ximag=r['x'].imag.mid().str(15,radius=False),xreal=r['x'].real.mid().str(5,radius=False),yreal=r['y'].real.mid().str(15,radius=False),c=r['c'].mid().str(15,radius=False),m2=(q*r['R2_0'].real).mid().str(15,radius=False))
json.dump(out,open(f'nf_{q}.json','w'),indent=1)

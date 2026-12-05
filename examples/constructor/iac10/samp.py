"""Second-order push. phi_b = phi + b eta + b^2 zeta:
   eta'  = -cos(phi) eta - sin(2 phi)
   zeta' = -cos(phi) zeta + (1/2) sin(phi) eta^2 - 2 cos(2 phi) eta
 Straightened: theta -> theta + alpha + b g1 + b^2 g2,  g1 = h' eta,  g2 = h' zeta + (1/2) h'' eta^2.
 Same RK4 (NS=1024, tabulated drive) as the lock measurement, so the comparison is like for like."""
import flint, json, sys, time
from flint import arb, acb, ctx
from multiprocessing import Pool
import os
ctx.prec=int(os.environ.get('PREC',320)); PI=arb.pi(); NS=1024; N=int(os.environ.get('NPTS',1024)); IAC=arb(os.environ.get('IAC','1.2'))
S=[(PI/NS*j).sin() for j in range(2*NS+1)]
def flow(p,idc,var=True):
    h=2*PI/NS; X=[p,arb(0),arb(0),arb(0)]
    def F(X,s):
        p,e,z,x=X; sp,cp=p.sin(),p.cos(); s2,c2=(2*p).sin(),(2*p).cos()
        return [idc+IAC*s-sp, -cp*e-s2, -cp*z+sp*e*e/2-2*c2*e, -cp*x+sp*e*z+cp*e*e*e/6-2*c2*z+2*s2*e*e]
    ad=lambda X,K,c: [X[i]+c*K[i] for i in range(4)]
    for j in range(NS):
        s0,s1,s2=S[2*j],S[2*j+1],S[2*j+2]
        k1=F(X,s0); k2=F(ad(X,k1,h/2),s1); k3=F(ad(X,k2,h/2),s1); k4=F(ad(X,k3,h),s2)
        X=[(X[i]+h/6*(k1[i]+2*k2[i]+2*k3[i]+k4[i])).mid() for i in range(4)]
    return X
def setup(idc):
    ph=[arb('0.3'),arb('1.7'),arb('-2.1')]; w0=[(x/2).tan() for x in ph]; w1=[(flow(x,idc)[0]/2).tan() for x in ph]
    A=[[w0[i],arb(1),-w0[i]*w1[i]] for i in range(3)]
    det=lambda M: M[0][0]*(M[1][1]*M[2][2]-M[1][2]*M[2][1])-M[0][1]*(M[1][0]*M[2][2]-M[1][2]*M[2][0])+M[0][2]*(M[1][0]*M[2][1]-M[1][1]*M[2][0])
    D=det(A); sol=[]
    for j in range(3):
        Aj=[r[:] for r in A]
        for i in range(3): Aj[i][j]=w1[i]
        sol.append(det(Aj)/D)
    a,b,c=sol; d=arb(1); r=acb((d-a)**2+4*c*b).sqrt(); ws=(-(d-a)+r)/(2*c)
    if ws.imag<0: ws=(-(d-a)-r)/(2*c)
    return ws
def point(args):
    k,idc,wr,wi=args; idc=arb(idc); ws=acb(arb(wr),arb(wi)); wsc=acb(arb(wr),-arb(wi))
    th=2*PI*(arb(k)+arb('0.5'))/N; u=acb(th.cos(),th.sin()); w=((ws-wsc*u)/(1-u)).real; phi=2*w.atan()
    p1,eta,zeta,xi=flow(phi,idc)
    s,c=(p1/2).sin(),(p1/2).cos(); ds,dc=c/2,-s/2
    U=(ds-ws*dc)/(s-ws*c); V=(ds-wsc*dc)/(s-wsc*c)
    hp=(-acb(0,1)*(U-V)).real; hpp=(-acb(0,1)*(-(U*U)+V*V)).real
    th1=(-acb(0,1)*((s-ws*c)/(s-wsc*c)).log()).real
    rot=th1-th
    hppp=(-acb(0,1)*(U/2+2*U**3-V/2-2*V**3)).real
    g1=hp*eta; g2=hp*zeta+hpp*eta*eta/2; g3=hp*xi+hpp*eta*zeta+hppp*eta**3/6
    return [x.mid().str(int(ctx.prec*0.30)+8,radius=False) for x in (rot,g1,g2,g3)]
def run(idc,P):
    ws=setup(arb(idc))
    R=P.map(point,[(k,idc,ws.real.mid().str(int(ctx.prec*0.30)+8,radius=False),ws.imag.mid().str(int(ctx.prec*0.30)+8,radius=False)) for k in range(N)],chunksize=16)
    return [[arb(r[i]) for r in R] for i in range(4)]
def fourier(f,ns):
    out={}
    E=[acb(((2*PI*(arb(k)+arb('0.5'))/N)).cos(),-((2*PI*(arb(k)+arb('0.5'))/N)).sin()) for k in range(N)]
    for n in ns:
        s=acb(0)
        # e^{-i n th_k} by powers
        for k in range(N): s+=f[k]*(E[k]**n if n>=0 else E[k].conjugate()**(-n)) if False else f[k]*acb((n*2*PI*(arb(k)+arb('0.5'))/N).cos(),-(n*2*PI*(arb(k)+arb('0.5'))/N).sin())
        out[n]=s/N
    return out
if __name__=='__main__':
    idc0=sys.argv[1]; d=sys.argv[2] if len(sys.argv)>2 else '1e-7'
    res={}
    with Pool(2) as P:
        for tag,idc in (('0',idc0),('+',(arb(idc0)+arb(d)).mid().str(60,radius=False)),('-',(arb(idc0)-arb(d)).mid().str(60,radius=False))):
            t=time.time(); rot,g1,g2,g3=run(idc,P)
            res[tag]=dict(idc=idc,**{k:[x.mid().str(int(ctx.prec*0.30)+8,radius=False) for x in v] for k,v in (('rot',rot),('g1',g1),('g2',g2),('g3',g3))})
            print(tag,'done',round(time.time()-t),'s',flush=True)
    json.dump(res,open(sys.argv[3],'w'))

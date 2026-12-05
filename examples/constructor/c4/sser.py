"""Pushes g1..g5 by Taylor-mode (truncated power series in b) instead of hand-written variational equations.
 Same RK4 (NS=1024, tabulated drive), same straightening as samp.py.  usage: IAC=1.0 PREC=320 NPTS=1024 python3 sser.py out.json idc1 idc2 ..."""
import os, sys, json, time
from flint import arb, acb, ctx, arb_series, acb_series
from multiprocessing import Pool
src=open('/home/claude/iac10/samp.py').read().split('def point(args):')[0]
exec(src)          # PI, NS, N, IAC, S, flow (scalar, for setup), setup
ctx.cap=6; ORD=6
B=arb_series([0,1])
def mid(x): return arb_series([c.mid() for c in x.coeffs()])
def flows(p,idc):
    h=2*PI/NS; X=arb_series([p])
    def F(X,s):
        sn,cs=X.sin_cos(); return idc+IAC*s-sn-2*B*sn*cs
    for j in range(NS):
        s0,s1,s2=S[2*j],S[2*j+1],S[2*j+2]
        k1=F(X,s0); k2=F(X+h/2*k1,s1); k3=F(X+h/2*k2,s1); k4=F(X+h*k3,s2)
        X=mid(X+h/6*(k1+2*k2+2*k3+k4))
    return X
def point(args):
    k,idc,wr,wi=args; idc=arb(idc); ws=acb(arb(wr),arb(wi)); wsc=acb(arb(wr),-arb(wi))
    th=2*PI*(arb(k)+arb('0.5'))/N; u=acb(th.cos(),th.sin()); w=((ws-wsc*u)/(1-u)).real; phi=2*w.atan()
    P=flows(phi,idc)
    sn,cs=(P/2).sin_cos(); Sa=acb_series([acb(c) for c in sn.coeffs()]); Ca=acb_series([acb(c) for c in cs.coeffs()])
    Z=(Sa-ws*Ca)/(Sa-wsc*Ca); Lg=Z.log(); co=[c.imag for c in Lg.coeffs()]
    co=co+[arb(0)]*(ORD-len(co)); co[0]=co[0]-th
    return [x.mid().str(int(ctx.prec*0.30)+8,radius=False) for x in co]
if __name__=='__main__':
    res={}
    with Pool(2) as P:
        for idc in sys.argv[2:]:
            t=time.time(); ws=setup(arb(idc)); a=ws.real.mid().str(int(ctx.prec*0.30)+8,radius=False); b=ws.imag.mid().str(int(ctx.prec*0.30)+8,radius=False)
            R=P.map(point,[(k,idc,a,b) for k in range(N)],chunksize=16)
            res[idc]=dict(idc=idc,rot=[r[0] for r in R],**{f'g{j}':[r[j] for r in R] for j in range(1,ORD)})
            print(idc,'done',round(time.time()-t),'s',flush=True); json.dump(res,open(sys.argv[1],'w'))

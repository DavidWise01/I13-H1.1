"""g's Fourier waves at 128-bit precision (python-flint / Arb), to reach q ~ 200+."""
import flint, json, sys, time
from flint import arb, acb, ctx
from multiprocessing import Pool
ctx.prec=300
PI=arb.pi()
NS=1024; N=1024
def flow(p,idc,iac,S):
    h=2*PI/NS; e=arb(0)
    for j in range(NS):
        s0,s1,s2=S[2*j],S[2*j+1],S[2*j+2]
        sp,cp=p.sin(),p.cos(); k1=idc+iac*s0-sp; m1=-cp*e-2*sp*cp
        pa=p+h/2*k1; sa,ca=pa.sin(),pa.cos(); ea=e+h/2*m1; k2=idc+iac*s1-sa; m2=-ca*ea-2*sa*ca
        pb=p+h/2*k2; sb,cb=pb.sin(),pb.cos(); eb=e+h/2*m2; k3=idc+iac*s1-sb; m3=-cb*eb-2*sb*cb
        pc=p+h*k3; sc,cc=pc.sin(),pc.cos(); ec=e+h*m3; k4=idc+iac*s2-sc; m4=-cc*ec-2*sc*cc
        p=(p+h/6*(k1+2*k2+2*k3+k4)).mid(); e=(e+h/6*(m1+2*m2+2*m3+m4)).mid()
    return p,e
def table(): h=2*PI/NS; return [(h/2*j).sin() for j in range(2*NS+1)]
def setup(idc,iac):
    S=table(); ph=[arb('0.3'),arb('1.7'),arb('-2.1')]; w0=[(x/2).tan() for x in ph]; w1=[(flow(x,idc,iac,S)[0]/2).tan() for x in ph]
    # solve w1 = (a w0 + b)/(c w0 + 1) via Cramer
    A=[[w0[i],arb(1),-w0[i]*w1[i]] for i in range(3)]
    det=lambda M: M[0][0]*(M[1][1]*M[2][2]-M[1][2]*M[2][1])-M[0][1]*(M[1][0]*M[2][2]-M[1][2]*M[2][0])+M[0][2]*(M[1][0]*M[2][1]-M[1][1]*M[2][0])
    D=det(A); sol=[]
    for j in range(3):
        Aj=[r[:] for r in A]
        for i in range(3): Aj[i][j]=w1[i]
        sol.append(det(Aj)/D)
    a,b,c=sol; d=arb(1); r=acb((d-a)**2+4*c*b).sqrt(); ws=(-(d-a)+r)/(2*c)
    if ws.imag<0: ws=(-(d-a)-r)/(2*c)
    return S,ws
def point(args):
    k,idc,iac,wsr,wsi=args; idc=arb(idc); iac=arb(iac)
    S=table(); ws=acb(arb(wsr),arb(wsi)); wsc=acb(arb(wsr),-arb(wsi)); th=2*PI*(arb(k)+arb('0.5'))/N
    u=acb(th.cos(),th.sin()); w=((ws-wsc*u)/(1-u)).real; phi=2*w.atan()
    p1,eta=flow(phi,idc,iac,S); s,c=(p1/2).sin(),(p1/2).cos(); ds,dc=c/2,-s/2
    hp=((ds-ws*dc)/(s-ws*c)-(ds-wsc*dc)/(s-wsc*c)).imag
    return (hp*eta).mid().str(40,radius=False)
if __name__=='__main__':
    iac=arb(sys.argv[1]); idc=arb(sys.argv[2]); t0=time.time()
    S,ws=setup(idc,iac); print('ws',ws.mid().str(20),flush=True)
    with Pool(2) as P: G=P.map(point,[(k,sys.argv[2],sys.argv[1],ws.real.mid().str(45,radius=False),ws.imag.mid().str(45,radius=False)) for k in range(N)],chunksize=8)
    G=[arb(x) for x in G]; print('g computed',round(time.time()-t0),'s',flush=True)
    out={}
    for q in range(20,461):
        s=acb(0)
        for k in range(N):
            th=2*PI*(arb(k)+arb('0.5'))/N; s+=G[k]*acb((q*th).cos(),-(q*th).sin())
        z=s/N; out[q]=[z.real.mid().str(30,radius=False),z.imag.mid().str(30,radius=False)]
    json.dump(out,open(f'hp300_{sys.argv[1]}.json','w')); print('done',round(time.time()-t0),'s')

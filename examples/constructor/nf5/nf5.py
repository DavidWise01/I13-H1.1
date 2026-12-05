"""Fifth-order normal form, bivariate in (b, delta), delta = alpha - beta.  Weight: b = 1, delta = 2; everything through weight 6.
 Map: T(th) = th + beta + P(th),  P = delta + sum_k b^k g_k(th; idc(delta)).   Conjugacy T(H(phi)) = H(N(phi)), H = id + U, N = phi + beta + R(phi), R resonant.
   U(phi+beta) - U(phi) = [ P(phi+U) - (U(phi+beta+R) - U(phi+beta)) ]_w - R_w      (solved weight by weight on the grid, FFT).
 Lock: N's resonant part is q-periodic, so the lock is exactly  {R_0 + 2|R_q| cos(...) has a zero}:
   W_idc = 4|R_q(b, dc)| / d_delta R_0(b, dc) * x'(dc),   R_0(b, dc) = 0,   x(delta) = idc - idc0.
 usage: SER=ser10.json P=34 Q=55 X0=<expansion current> python3 nf5.py out.json"""
import os, sys, json, numpy as np
from math import factorial
from flint import arb, ctx
ctx.prec=320; PI=arb.pi()
p,q=int(os.environ['P']),int(os.environ['Q']); BETA=2*PI*p/q; beta=float(BETA)
R=json.load(open(os.environ['SER'])); nodes=sorted(R,key=float); X0=arb(os.environ['X0']); N=len(R[nodes[0]]['g1'])
WMAX=6; KEYS=[(i,j) for j in range(4) for i in range(WMAX+1) if i+2*j<=WMAX]; wt=lambda k:k[0]+2*k[1]
# --- node data: alpha(x) - beta in Arb, g_k grids in double; x scaled by SC
SC=1e-5; xs=[float(arb(n)-X0)/SC for n in nodes]
def alpha(r):
    rot=[arb(x) for x in r['rot']]; r0=rot[0]; rot=[x-2*PI*((x-r0)/(2*PI)+arb('0.5')).floor() for x in rot]; al=sum(rot)/N
    return al-2*PI*((al-BETA)/(2*PI)+arb('0.5')).floor()-BETA
dA=[float(alpha(R[n])) for n in nodes]
V=np.vander(np.array(xs),len(xs),increasing=True); Vi=np.linalg.inv(V)
acoef=Vi@np.array(dA)                       # delta(x) = sum a_m (x/SC)^m
# contour shift: work on Im th = -Y, where every operation of the normal form is holomorphic; inputs continued spectrally in Arb
from flint import acb
Y=float(os.environ.get('Y','0')); I_=acb(0,1)
nn=np.fft.fftfreq(N,1/N)
def contour(vals):
    X=acb.dft([acb(arb(v)) for v in vals]); w=(-I_*PI/N).exp(); out=np.zeros(N,complex); t=acb(1); tm=acb(1)
    co=[]
    for m in range(N):
        co.append(X[m]*t/N); t=t*w
    for idx in range(N):
        m=int(nn[idx]); c=co[m] if m>=0 else co[-m].conjugate()
        v=c*(arb(m)*arb(repr(Y))).exp()*((I_*PI*m)/N).exp()
        out[idx]=complex(float(v.real.mid()),float(v.imag.mid()))
    return N*np.fft.ifft(out)
G={k:Vi@np.array([contour(R[n][f'g{k}']) for n in nodes]) for k in range(1,6)}
# --- invert delta(x): x/SC = sum e_j delta^j  (series reversion, j <= 3), around delta = 0
def polyval_series(c,s,J):   # c: poly coeffs in y; s: series in delta (list); returns series truncated at J
    out=np.zeros(J+1); pw=np.zeros(J+1); pw[0]=1
    for cm in c:
        out+=cm*pw; pw=np.convolve(pw,s)[:J+1]
    return out
J=3; y=np.zeros(J+1); y[0]=-acoef[0]/acoef[1]
for it in range(40):                         # Newton on y(delta): delta(y) - delta = 0
    f=polyval_series(acoef,y,J); f[1]-=1
    dc=np.array([m*acoef[m] for m in range(1,len(acoef))]); fp=polyval_series(dc,y,J)
    # y <- y - f/fp  (series division)
    inv=np.zeros(J+1); inv[0]=1/fp[0]
    for n in range(1,J+1): inv[n]=-sum(fp[k]*inv[n-k] for k in range(1,n+1))/fp[0]
    y=y-np.convolve(f,inv)[:J+1]
e=y*SC                                       # x(delta) = sum e_j delta^j
# g_k(th; x(delta)) as series in delta
P={k:np.zeros(N,complex) for k in KEYS}; P[(0,1)]=P[(0,1)]+1.0
for k in range(1,6):
    gs=[np.zeros(N,complex) for _ in range(J+1)]; pw=np.zeros(J+1); pw[0]=1
    for m in range(len(xs)):
        for j in range(J+1): gs[j]=gs[j]+G[k][m]*pw[j]
        pw=np.convolve(pw,y)[:J+1]
    for j in range(J+1):
        if (k,j) in P: P[(k,j)]=P[(k,j)]+gs[j]
# --- series ops on grids
n=np.fft.fftfreq(N,1/N); E=np.exp(1j*n*beta); RES=(np.round(n)%q==0); DEN=np.where(RES,1,E-1)
D=lambda f: np.fft.ifft(1j*n*np.fft.fft(f)); SH=lambda f: np.fft.ifft(E*np.fft.fft(f))
def mul(A,B):
    C={}
    for a,x in A.items():
        for b,yv in B.items():
            k=(a[0]+b[0],a[1]+b[1])
            if k in P: C[k]=C.get(k,0)+x*yv
    return C
def add(A,B,s=1.0):
    C=dict(A)
    for k,v in B.items(): C[k]=C.get(k,0)+s*v
    return C
def dmap(A,f): return {k:f(v) for k,v in A.items()}
U={}; Rr={}
Pd=[P]
for m in range(1,WMAX+1): Pd.append(dmap(Pd[-1],D))
for w in range(1,WMAX+1):
    # P(phi+U)
    S={}; Um={(0,0):np.ones(N,complex)}
    for m in range(WMAX+1):
        S=add(S,mul(Pd[m],Um),1/factorial(m)); Um=mul(Um,U)
    # U(phi+beta+R) - U(phi+beta)
    Rm=dict(Rr); Ud=dmap(U,D)
    for m in range(1,WMAX+1):
        S=add(S,mul(dmap(Ud,SH),Rm),-1/factorial(m)); Ud=dmap(Ud,D); Rm=mul(Rm,Rr)
    for k in KEYS:
        if wt(k)!=w or k not in S: continue
        F=np.fft.fft(S[k]); Rr[k]=np.fft.ifft(np.where(RES,F,0)); U[k]=np.fft.ifft(np.where(RES,0,F/DEN))
ph=np.exp(-1j*np.pi*q/N)
R0={k:(np.fft.fft(v)[0]/N).real for k,v in Rr.items()}; Rq={k:ph*np.fft.fft(v)[q]/N*np.exp(-q*Y) for k,v in Rr.items()}
# --- assemble the width series in b
B=WMAX+1
def ser_delta_sub(coefs,dc,jmin=0,deriv=False):   # sum_{i,j} c_ij b^i dc(b)^j   (or d/ddelta)
    out=np.zeros(B,complex)
    for (i,j),c in coefs.items():
        if deriv:
            if j==0: continue
            t=np.zeros(B,complex); t[0]=1
            for _ in range(j-1): t=np.convolve(t,dc)[:B]
            t=j*c*t
        else:
            t=np.zeros(B,complex); t[0]=1
            for _ in range(j): t=np.convolve(t,dc)[:B]
            t=c*t
        sh=np.zeros(B,complex); sh[i:]=t[:B-i]; out+=sh
    return out
dc=np.zeros(B,complex)
for it in range(20):
    f=ser_delta_sub(R0,dc); fp=ser_delta_sub(R0,dc,deriv=True)
    inv=np.zeros(B,complex); inv[0]=1/fp[0]
    for k in range(1,B): inv[k]=-sum(fp[m]*inv[k-m] for m in range(1,k+1))/fp[0]
    dc=dc-np.convolve(f,inv)[:B]
A=ser_delta_sub(Rq,dc)                       # A = b*(a1 + a2 b + ...)
a=A[1:]; mag2=np.convolve(a,np.conj(a))[:B-1].real    # |A/b|^2
s=np.zeros(B-1); s[0]=np.sqrt(mag2[0])
for k in range(1,B-1): s[k]=(mag2[k]-sum(s[m]*s[k-m] for m in range(1,k)))/(2*s[0])
Dd=ser_delta_sub(R0,dc,deriv=True).real
Xp=np.array([e[1],2*e[2],3*e[3]]); xp=polyval_series(Xp,dc.real,B-1)
inv=np.zeros(B); inv[0]=1/Dd[0]
for k in range(1,B): inv[k]=-sum(Dd[m]*inv[k-m] for m in range(1,k+1))/Dd[0]
Wb=4*np.convolve(np.convolve(s,inv[:B-1])[:B-1],xp[:B-1])[:B-1]
c=Wb/Wb[0]
out=dict(r0=Wb[0],c1=c[1],c=c[2],c3=c[3],c4=c[4],dc=dc.real.tolist(),
  pieces=dict(A=(s/s[0]).tolist(),Dinv=(inv[:5]/inv[0]).tolist(),xp=(xp[:5]/xp[0]).tolist()),R0={str(k):v for k,v in R0.items()},absRq={str(k):abs(v) for k,v in Rq.items()})
print(json.dumps({k:out[k] for k in ('r0','c1','c','c3','c4')})); print('centre delta series',dc.real[:6])
json.dump(out,open(sys.argv[1],'w'),indent=1)
# --- anatomy: |R_q| at exact resonance (delta = 0), the centre-shift part, 1/d_delta R_0, x'(dc)
A0=np.array([Rq.get((i,0),0) for i in range(1,B)]); m0=np.convolve(A0,np.conj(A0))[:B-1].real
s0=np.zeros(B-1); s0[0]=np.sqrt(m0[0])
for k in range(1,B-1): s0[k]=(m0[k]-sum(s0[mm]*s0[k-mm] for mm in range(1,k)))/(2*s0[0])
nA=s/s[0]; nA0=s0/s0[0]; nD=inv[:B-1]/inv[0]; nX=xp[:B-1]/xp[0]
sh=np.convolve(nA,np.array([1/x if False else 0 for x in nA0]))  # placeholder
# shift factor = nA / nA0 as series
iv=np.zeros(B-1); iv[0]=1
for k in range(1,B-1): iv[k]=-sum(nA0[mm]*iv[k-mm] for mm in range(1,k+1))
nS=np.convolve(nA,iv)[:B-1]
an=dict(NF_res=[nA0[2],nA0[4]],shift=[nS[2],nS[4]],jac_drift=[nD[2],nD[4]],curv=[nX[2],nX[4]])
tot2=nA0[2]+nS[2]+nD[2]+nX[2]; print('c pieces (b^2):',{k:round(v[0],6) for k,v in an.items()},' sum',tot2)
print('c4 pieces (b^4, own):',{k:round(v[1],3) for k,v in an.items()})
f=[nA0,nS,nD,nX]; cross=sum(f[a][2]*f[b_][2] for a in range(4) for b_ in range(a+1,4))
print('c4 = own sum',sum(v[1] for v in an.values()),' + cross b^2 x b^2',cross,' =',sum(v[1] for v in an.values())+cross)
out['anatomy']=an; out['cross']=cross; json.dump(out,open(sys.argv[1],'w'),indent=1)

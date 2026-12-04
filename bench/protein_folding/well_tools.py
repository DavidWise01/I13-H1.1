"""WELL TOOLS v0 (2026-12-04): measuring a well from snapshots (data side: 900-coordinate covariance is past I-13's reach;
I-13's torus referee judges every fold these numbers come from).
floor(ref, snapdir): Jacobi-space axes of the wobble (eigen-decomposition of the displacement covariance, minimum image on the
8-torus), the score range, and the bowl exponent p in deficit ~ r^p (2 = a parabola). overlap(a, b): shared contact pairs."""
import json,glob,seqhelp,numpy as np
S=seqhelp.chain(1201,300);D=[(1,0,0),(-1,0,0),(0,1,0),(0,-1,0),(0,0,1),(0,0,-1)]
def contacts(P):
    pos={tuple(p):i for i,p in enumerate(P)}
    return {(i,j) for i,p in enumerate(P) if S[i]=='H' for d in D if (j:=pos.get(tuple((a+e)%8 for a,e in zip(p,d)))) is not None and j>i+1 and S[j]=='H'}
def load(f): return json.load(open(f))['coords']
def overlap(a,b):
    A=contacts(load(a)) if isinstance(a,str) else a;B=contacts(load(b)) if isinstance(b,str) else b
    return len(A&B),len(A),len(B)
def floor(ref,snapdir,depth=None):
    R=np.array(load(ref));X=[];E=[]
    for f in sorted(glob.glob(snapdir+'/snap*.json')):
        P=np.array(load(f));X.append(((P-R+4)%8-4).reshape(-1));E.append(len(contacts(P.tolist())))
    X=np.array(X,float);E=np.array(E);depth=depth or len(contacts(R.tolist()))
    Xc=X-X.mean(0);w=np.sort(np.linalg.eigvalsh(Xc.T@Xc/len(X)))[::-1];w=w[w>1e-9];ax=np.sqrt(w)
    r2=(X**2).sum(1);d=depth-E;m=(r2>0)&(d>0)
    p=2*np.polyfit(np.log(r2[m]),np.log(d[m]),1)[0] if m.sum()>4 else float('nan')
    moved=(np.abs(X.reshape(len(X),300,3)).sum(2)>0).sum(1)
    return dict(n=len(X),Emin=int(E.min()),Emean=float(E.mean()),Emax=int(E.max()),moved=(int(moved.min()),float(moved.mean()),int(moved.max())),
                axes=[round(float(a),3) for a in ax[:6]],ratio16=float(ax[0]/ax[5]),share1=float(w[0]/w.sum()),p=float(p),zero_deficit=int((d<=0).sum()))

# v0+1 (same day): the bowl EXPONENT is not robust. On the 0.25 snapshots it reads 1.36 when zero-deficit snapshots are clamped
# to 0.5 (v0+91) and 0.49 when they are dropped. Report the PROFILE instead: mean deficit in each quarter of distance (no logs,
# nothing clamped or dropped). A bowl's profile grows 1 : 4 : 9 : 16 across equal steps in r; a flat floor stays low, then rises.
def profile(ref,snapdir,depth=None):
    R=np.array(load(ref));r=[];d=[];depth=depth or len(contacts(R.tolist()))
    for f in sorted(glob.glob(snapdir+'/snap*.json')):
        P=np.array(load(f));x=((P-R+4)%8-4).reshape(-1);r.append(float(np.sqrt((x**2).sum())));d.append(depth-len(contacts(P.tolist())))
    r=np.array(r);d=np.array(d);q=np.quantile(r,[0,.25,.5,.75,1.0]);out=[]
    for a,b in zip(q,q[1:]):
        m=(r>=a)&(r<=b);out.append((round(float(r[m].mean()),2),round(float(d[m].mean()),2),int(m.sum())))
    return out

"""ln ln(1/|dw0/dt0|) vs depth Y, via the linear form of the Riccati equation (no cancellation).
Riccati w' = a(1+w^2) - w, a = (idc + iac sin t)/2  <->  [u,v]' = [[-1/2, a],[-a, 1/2]] [u,v],  w = u/v.
Integrate X' = M X backward from t0 (X = [i,1]) to 0 along a straight path; X(0)=U[i,1] -> second component c i + d.
dw0/dt0 = i/(c i + d)^2 (det U = 1)."""
import numpy as np, json, sys
def run(t0,idc,iac,frac=0.02):
    X=np.array([1j,1.0+0j]); lognorm=0.0; s=0.0
    def M(t):
        a=(idc+iac*np.sin(t))/2; return np.array([[-0.5,a],[-a,0.5]],dtype=complex)
    while s<1.0:
        t=t0*(1-s); a=abs((idc+iac*np.sin(t))/2)
        ds=min(frac/max(1.0,a)/abs(t0),1.0-s)
        f=lambda ss,X: (-t0)*(M(t0*(1-ss))@X)
        k1=f(s,X); k2=f(s+ds/2,X+ds/2*k1); k3=f(s+ds/2,X+ds/2*k2); k4=f(s+ds,X+ds*k3)
        X=X+ds/6*(k1+2*k2+2*k3+k4); s+=ds
        n=np.linalg.norm(X); X=X/n; lognorm+=np.log(n)
    # |c i + d| = |X[1]| * e^{lognorm}
    return lognorm+np.log(abs(X[1]))
if __name__=='__main__':
    P=json.load(open('/home/claude/sing/pinch.json')); out={}
    for iac,gold in ((1.2,0.8366259),(1.0,0.9195794)):
        x0=P[str(iac)]['t0c'][0]; sgn=-1 if P[str(iac)]['t0c'][1]<0 else 1
        Ys=np.arange(0.5,10.01,0.5); S=[]
        for Y in Ys:
            L=run(complex(x0,sgn*Y),gold,iac); S.append(2*L)      # ln(1/|dw0/dt0|) = 2 ln|c i + d|
        S=np.array(S); lnS=np.log(S); slope=np.gradient(lnS,Ys)
        print(f'iac {iac}: Y, ln(1/|dw0/dt0|), local slope of ln ln:')
        for Y,s_,sl in zip(Ys[::2],S[::2],slope[::2]): print(f'   Y={Y:5.1f}  ln(1/|d|)={s_:12.4f}  slope {sl:.4f}')
        # fit S = A e^Y + B Y + C at large Y
        m=Ys>=4; A=np.c_[np.exp(Ys[m]),Ys[m],np.ones(m.sum())]; co=np.linalg.lstsq(A,S[m],rcond=None)[0]
        print(f'   fit Y>=4: ln(1/|d|) = {co[0]:.5f} e^Y + {co[1]:.4f} Y + {co[2]:.3f}   max resid {np.abs(S[m]-A@co).max():.2e}   (iac/2 = {iac/2})')
        out[str(iac)]=dict(Y=Ys.tolist(),S=S.tolist(),slope=slope.tolist(),fit=[float(v) for v in co])
    json.dump(out,open('esc.json','w'),indent=1)

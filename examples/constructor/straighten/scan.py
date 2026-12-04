import numpy as np, sys, json
sys.path.insert(0,'/home/claude/straight'); import theory as T
NS=1024; TT=2*np.pi
def g_phi(theta,idc,iac,ws):
    """g continued to complex theta, integrating in complex phi (periodic, no w = infinity problem)"""
    u=np.exp(1j*theta); w=(ws-np.conj(ws)*u)/(1-u); phi=-1j*np.log((1+1j*w)/(1-1j*w))
    eta=np.zeros_like(phi); t=0.0; h=TT/NS
    F=lambda p,e,t:(idc+iac*np.sin(t)-np.sin(p), -np.cos(p)*e-np.sin(2*p))
    with np.errstate(all='ignore'):
        for _ in range(NS):
            a1,b1=F(phi,eta,t); a2,b2=F(phi+h/2*a1,eta+h/2*b1,t+h/2); a3,b3=F(phi+h/2*a2,eta+h/2*b2,t+h/2); a4,b4=F(phi+h*a3,eta+h*b3,t+h)
            phi=phi+h/6*(a1+2*a2+2*a3+a4); eta=eta+h/6*(b1+2*b2+2*b3+b4); t+=h
        s,c=np.sin(phi/2),np.cos(phi/2); ds,dc=c/2,-s/2
        hp=-1j*((ds-ws*dc)/(s-ws*c)-(ds-np.conj(ws)*dc)/(s-np.conj(ws)*c))
    return hp*eta
if __name__=='__main__':
    out={}
    for iac,gold,kfit in ((1.2,0.8366259,0.2475),(1.0,0.9195794,0.2791)):
        T.IAC=iac; M,ws,lam=T.straighten(gold)
        thr=np.linspace(0.1,6.0,9); R=T.ghat(gold,N=4096); grid=2*np.pi*(np.arange(4096)+0.5)/4096
        ctrl=np.max(np.abs(g_phi(thr+0j,gold,iac,ws)-np.interp(thr,grid,R['g']))); print(f'iac {iac}: control (complex g on the real line vs real g) {ctrl:.2e}',flush=True)
        X,Y=np.meshgrid(np.linspace(0,2*np.pi,721),np.linspace(-0.40,0.40,321)); G=np.abs(g_phi(X+1j*Y,gold,iac,ws))
        bad=~np.isfinite(G)|(G>1e6)
        for sgn,name in ((1,'upper'),(-1,'lower')):
            m=bad&(np.sign(Y)==sgn)
            if m.any():
                k=np.argmin(np.abs(Y[m])); print(f'   {name}: nearest blow-up at theta = {X[m][k]:.4f} {Y[m][k]:+.4f}i  (|Im| {abs(Y[m][k]):.4f})',flush=True)
        # row-max profile: largest |g| on each horizontal line
        rows=np.nanmax(np.where(np.isfinite(G),G,np.nan),axis=1)
        out[str(iac)]=dict(kfit=kfit,ctrl=float(ctrl),y=Y[:,0].tolist(),rowmax=rows.tolist(),
                          logG=np.log10(np.clip(np.where(np.isfinite(G),G,1e9),1e-6,1e9))[::4,::6].tolist())
        print('   largest |g| on lines Im theta = 0, ±0.15, ±0.24, ±0.26:',[f'{rows[np.argmin(abs(Y[:,0]-y))]:.3g}' for y in (0,0.15,-0.15,0.24,-0.24,0.26,-0.26)],flush=True)
    json.dump(out,open('scan.json','w'))

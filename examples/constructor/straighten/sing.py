"""Locate the singularities of the spoiler's push g(theta) in complex theta, all in w = tan(phi/2).
Riccati:  w' = (1+w^2)/2 (idc + iac sin t) - w      (b = 0)
variational: eta' = -cos(phi) eta - sin(2 phi),  cos phi = (1-w^2)/(1+w^2),  sin 2phi = 4w(1-w^2)/(1+w^2)^2
g singular where the trajectory hits w = +-i (phi = +-i infinity)."""
import numpy as np, sys, json
sys.path.insert(0,'/home/claude/straight'); import theory as T
NS=2048; TT=2*np.pi
def rhs(w,t,idc,iac): return (1+w*w)/2*(idc+iac*np.sin(t))-w
def back_from(t0,w_end,idc,iac,n=None):
    """integrate the Riccati equation backward from time t0 (w=w_end) to t=0"""
    n=n or max(8,int(NS*t0/TT)); h=-t0/n; w=w_end; t=t0
    for _ in range(n):
        k1=rhs(w,t,idc,iac); k2=rhs(w+h/2*k1,t+h/2,idc,iac); k3=rhs(w+h/2*k2,t+h/2,idc,iac); k4=rhs(w+h*k3,t+h,idc,iac)
        w=w+h/6*(k1+2*k2+2*k3+k4); t+=h
    return w
def theta_of_w(w,ws): return -1j*np.log((w-ws)/(w-np.conj(ws)))
def g_complex(theta,idc,iac,ws):
    """continue g to complex theta: start w0 from theta, integrate w and eta forward over one period"""
    u=np.exp(1j*theta); w=(ws-np.conj(ws)*u)/(1-u); eta=np.zeros_like(w); t=0.0; h=TT/NS
    def F(w,e,t):
        q=1+w*w; c=(1-w*w)/q; s2=4*w*(1-w*w)/q**2
        return (q/2*(idc+iac*np.sin(t))-w), (-c*e-s2)
    for _ in range(NS):
        a1,b1=F(w,eta,t); a2,b2=F(w+h/2*a1,eta+h/2*b1,t+h/2); a3,b3=F(w+h/2*a2,eta+h/2*b2,t+h/2); a4,b4=F(w+h*a3,eta+h*b3,t+h)
        w=w+h/6*(a1+2*a2+2*a3+a4); eta=eta+h/6*(b1+2*b2+2*b3+b4); t+=h
    dth_dw=-1j*(1/(w-ws)-1/(w-np.conj(ws))); dw_dphi=(1+w*w)/2
    return dth_dw*dw_dphi*eta
if __name__=='__main__':
    out={}
    for iac,gold,kfit in ((1.2,0.8366259,0.2475),(1.0,0.9195794,0.2791)):
        T.IAC=iac; M,ws,lam=T.straighten(gold)
        t0=np.linspace(1e-3,TT,600); curves={}
        for sgn in (1,-1):
            th=np.array([theta_of_w(back_from(t,sgn*1j,gold,iac),ws) for t in t0]); curves[sgn]=th
        allth=np.concatenate([curves[1],curves[-1]]); i=np.argmin(np.abs(allth.imag)); ths=allth[i]
        print(f'iac {iac}: nearest singularity at theta = {ths.real:+.5f} {ths.imag:+.5f}i  ->  predicted kappa {abs(ths.imag):.5f}   fitted kappa {kfit}',flush=True)
        # control: complex-continued g on the real line equals the real g
        thr=np.linspace(0.1,6.0,7); gr=g_complex(thr+0j,gold,iac,ws); Rg=T.ghat(gold,N=4096)
        thgrid=2*np.pi*(np.arange(4096)+0.5)/4096; greal=np.interp(thr,thgrid,Rg['g'])
        print('   control: complex g on real line vs real g, max diff',float(np.max(np.abs(gr-greal))),' max |Im g|',float(np.max(np.abs(gr.imag))),flush=True)
        # blow-up exponent: approach the singularity along the vertical line Re theta = Re ths
        ys=np.abs(ths.imag)*(1-np.logspace(-0.5,-3.5,13)); sgn=np.sign(ths.imag)
        vals=np.abs(g_complex(ths.real+1j*sgn*ys,gold,iac,ws)); d=np.abs(ths.imag)-ys
        slope=np.polyfit(np.log(d[-6:]),np.log(vals[-6:]),1)[0]
        print('   |g| near the singularity vs distance d:',[f'{x:.3g}' for x in vals[::3]],' local exponent d^beta, beta =',round(float(slope),3),flush=True)
        out[str(iac)]=dict(theta_s=[ths.real,ths.imag],kappa_pred=abs(ths.imag),kappa_fit=kfit,beta=float(slope),curve_re=np.concatenate([curves[1],curves[-1]]).real.tolist(),curve_im=np.concatenate([curves[1],curves[-1]]).imag.tolist(),d=d.tolist(),absg=vals.tolist())
    json.dump(out,open('sing.json','w'),indent=1)

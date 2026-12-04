"""Straighten the plain junction's Möbius map into a rotation and predict every lock width from first order in b.
f = idc + iac sin t - sin phi - b sin 2phi,  T = 2 pi.  At b=0 the period map is Möbius in w = tan(phi/2)."""
import numpy as np, json
IAC=1.2; NS=1024; T=2*np.pi; HS=T/NS
def flow(p,idc):
    """period map and d/db of it at b=0 (eta' = -cos phi * eta - sin 2 phi)"""
    e=np.zeros_like(p); t=0.0
    F=lambda p,t: idc+IAC*np.sin(t)-np.sin(p)
    E=lambda p,e: -np.cos(p)*e-np.sin(2*p)
    for _ in range(NS):
        k1=F(p,t); m1=E(p,e)
        k2=F(p+HS/2*k1,t+HS/2); m2=E(p+HS/2*k1,e+HS/2*m1)
        k3=F(p+HS/2*k2,t+HS/2); m3=E(p+HS/2*k2,e+HS/2*m2)
        k4=F(p+HS*k3,t+HS); m4=E(p+HS*k3,e+HS*m3)
        p=p+HS/6*(k1+2*k2+2*k3+k4); e=e+HS/6*(m1+2*m2+2*m3+m4); t+=HS
    return p,e
def mobius(idc):
    """2x2 matrix of the period map in projective coords (sin(phi/2), cos(phi/2)), from 3 points (exact for a Möbius map)"""
    ph=np.array([0.3,1.7,-2.1]); q,_=flow(ph.copy(),idc)
    w0=np.tan(ph/2); w1=np.tan(q/2)
    # solve w1 = (a w0 + b)/(c w0 + d) with d=1:  a w0 + b - c w0 w1 = w1
    A=np.c_[w0,np.ones(3),-w0*w1]; a,b,c=np.linalg.solve(A,w1); return np.array([[a,b],[c,1.0]])
def straighten(idc):
    M=mobius(idc); a,b=M[0]; c,d=M[1]
    # fixed points of w -> (a w + b)/(c w + d):  c w^2 + (d-a) w - b = 0
    ws=np.roots([c,d-a,-b]); ws=ws[np.argmax(ws.imag)]          # upper half-plane fixed point
    lam=(c*ws+d)**-2*(a*d-b*c)                                    # derivative at the fixed point = rotation factor
    return M,ws,lam
def h(phi,ws):     # theta = arg((w - ws)/(w - conj ws)), w = tan(phi/2), done projectively
    s,cc=np.sin(phi/2),np.cos(phi/2); u=(s-ws*cc)/(s-np.conj(ws)*cc); return np.angle(u)
def hinv(th,ws):   # u = e^{i th} -> w = (ws - conj(ws) u)/(1 - u) -> phi = 2 atan(w) (branch-safe via atan2)
    u=np.exp(1j*th); num=ws-np.conj(ws)*u; den=1-u; z=num*np.conj(den)
    return 2*np.arctan2(z.real,(den*np.conj(den)).real)
def ghat(idc,N=4096):
    M,ws,lam=straighten(idc); alpha=np.angle(lam)
    th=2*np.pi*(np.arange(N)+0.5)/N; phi=hinv(th,ws)
    p1,eta=flow(phi.copy(),idc)
    # g(theta) = h'(P0(phi)) * eta : derivative of h at the image point, numerically (complex-step-free central diff)
    s1,c1=np.sin(p1/2),np.cos(p1/2); ds,dc=c1/2,-s1/2      # exact dtheta/dphi, projectively (no singular point)
    hp=np.imag((ds-ws*dc)/(s1-ws*c1)-(ds-np.conj(ws)*dc)/(s1-np.conj(ws)*c1))
    g=hp*eta
    G=np.fft.rfft(g)/N*np.exp(-1j*np.pi*np.arange(N//2+1)/N)   # undo the half-step shift (phase only)
    # check: the straightened b=0 map is a pure rotation
    rot=np.angle(np.exp(1j*(h(p1,ws)-th-alpha))); return dict(alpha=alpha,ws=ws,G=G,rot_err=float(np.abs(rot).max()),g=g)
def dalpha(idc,e=1e-6):
    a1=np.angle(straighten(idc+e)[2]); a0=np.angle(straighten(idc-e)[2]); return (np.angle(np.exp(1j*(a1-a0))))/(2*e)
if __name__=='__main__':
    out={}
    gold=0.8365555
    R=ghat(gold); print('golden current',gold,': rotation alpha/2pi',R['alpha']/(2*np.pi),' straightened map = rotation to',R['rot_err'])
    print('|g_q| for q=1..8:',np.round(np.abs(R['G'][1:9]),6))
    json.dump(dict(gold=gold,absG=np.abs(R['G'][:1200]).tolist(),alpha=R['alpha'],rot_err=R['rot_err']),open('gold.json','w'))

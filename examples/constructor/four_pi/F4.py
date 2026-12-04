"""The mirror pair: singular moments t0 and pi - conj(t0) both land on the same cut point. Their jumps add as
D - conj(D) = 2i Im D.  Predicted wave:  g_hat_{-q} = -4 i e^{i q theta_c} Int_0^inf Im theta'(t0(s)) e^{-q s} ds."""
import numpy as np, json
from scipy.interpolate import CubicSpline
C=np.load('cut.npy'); s=C[:,0].real; D=C[:,2]
thc=complex(*json.load(open('F2.json'))['theta_c']); kap=thc.imag
M=json.load(open('/home/claude/hp/hp90d_1.2.json'))
u=np.log(s); h=np.imag(D)/s                       # Im theta' / s, smooth in ln s
sp=CubicSpline(u,h)
U=np.linspace(u[0],u[-1],400001); SS=np.exp(U); HH=sp(U)
def L(q):
    f=HH*SS*SS*np.exp(-q*SS); return np.sum((f[1:]+f[:-1])/2*np.diff(U))   # Int Im(theta') e^{-qs} ds, ds = s du
def pred(q): return -4j*np.exp(1j*q*thc)*L(q)
R=[];Q=list(range(40,461))
for q in Q:
    m=complex(float(M[str(q)][0]),float(M[str(q)][1])); R.append(pred(q)/np.conj(m))
R=np.array(R);Q=np.array(Q)
for lo,hi in ((40,100),(100,200),(200,300),(300,460)):
    k=(Q>=lo)&(Q<=hi); print(f'q {lo}-{hi}: |ratio|-1 in [{abs(R[k]).min()-1:+.2e},{abs(R[k]).max()-1:+.2e}]  arg/pi-1 in [{(np.angle(R[k])%(2*np.pi)).min()/np.pi-1:+.1e},{(np.angle(R[k])%(2*np.pi)).max()/np.pi-1:+.1e}]')
# coarse-grid control: the plain trapezoid that gave 7e-4
f0=np.imag(D)
print('KB coarse trapezoid at q=450:',abs(-4j*np.exp(1j*450*thc)*np.sum(((f0*np.exp(-450*s))[1:]+(f0*np.exp(-450*s))[:-1])/2*np.diff(s))/np.conj(complex(float(M['450'][0]),float(M['450'][1])))))
print('KB one branch only (no mirror) at q=450:',abs(R[Q==450][0]*0+ (2*np.exp(1j*450*thc)*np.sum(((D*np.exp(-450*s))[1:]+(D*np.exp(-450*s))[:-1])/2*np.diff(s)))/np.conj(complex(float(M['450'][0]),float(M['450'][1])))))
# F read off: F(q) = |g_hat| q^2 e^{kappa q}; out to q = 1e8
FF={}
for q in [50,100,200,450,1e3,1e4,1e5,1e6,1e7,1e8]: FF[q]=4*abs(L(q))*q*q
lnC=np.log(0.6*np.sin(1.7943))
qs=np.array(list(FF));Fv=np.array(list(FF.values()));Y=np.log(np.log(qs))-lnC
print('F(q):',{f'{k:g}':round(v,5) for k,v in FF.items()})
print('local r = dlnF/dlnY:',[round((np.log(Fv[i+1]/Fv[i]))/np.log(Y[i+1]/Y[i]),3) for i in range(len(qs)-1)])
print('local d lnF / d ln ln q:',[round((np.log(Fv[i+1]/Fv[i]))/np.log(np.log(qs[i+1])/np.log(qs[i])),3) for i in range(len(qs)-1)])
# the integrand itself: Im theta'/s against ln(1/s)
for v in (1e-2,1e-3,1e-4,1e-6,1e-8,1e-10):
    i=np.argmin(abs(s-v)); print(f'  s={v:g}: Im theta\'/s = {h[i]:.6f}   ln(1/s)={-np.log(v):.3f}   ratio to ln(1/s): {h[i]/(-np.log(v)):.5f}  t0={C[i,1]:.4f}')
json.dump(dict(ratio_abs=[float(abs(R).min()),float(abs(R).max())],F={f'{k:g}':v for k,v in FF.items()},
  integrand={f'{v:g}':float(h[np.argmin(abs(s-v))]) for v in (1e-2,1e-3,1e-4,1e-6,1e-8,1e-10)}),open('F4.json','w'),indent=1)

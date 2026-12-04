"""Predict every wave from the cut alone and compare with the 95-digit measured waves. One complex constant allowed."""
import numpy as np, json
from mpmath import mp, mpf
C=np.load('cut.npy'); s=C[:,0].real; t=C[:,1]; D=C[:,2]
thc=complex(*json.load(open('F2.json'))['theta_c'])
M=json.load(open('/home/claude/hp/hp90d_1.2.json'))
def lap(q):
    f=D*np.exp(-q*s); return np.sum((f[1:]+f[:-1])/2*np.diff(s))
def pred(q): return 2*np.exp(1j*q*thc)*lap(q)
rows=[]
for q in range(40,461):
    m=complex(float(M[str(q)][0]),float(M[str(q)][1])); r=pred(q)/np.conj(m); rows.append((q,r,abs(m)))
R=np.array([r[1] for r in rows]); Q=np.array([r[0] for r in rows])
for lo,hi in ((40,100),(100,200),(200,300),(300,460)):
    k=(Q>=lo)&(Q<=hi); print(f'q {lo}-{hi}: |ratio| {abs(R[k]).min():.9f}..{abs(R[k]).max():.9f}   arg/pi {np.angle(R[k]).min()/np.pi:+.9f}..{np.angle(R[k]).max()/np.pi:+.9f}')
print('ratio at q=450:',R[Q==450][0])
# known-bad controls: wrong theta_c by 1e-4 in Im; drop the factor e^{iq theta_c}
kb1=[pred(q)*np.exp(-1e-4*q)/np.conj(complex(float(M[str(q)][0]),float(M[str(q)][1]))) for q in (100,450)]
kb2=[2*lap(q)/np.conj(complex(float(M[str(q)][0]),float(M[str(q)][1]))) for q in (100,101)]
print('KB1 kappa off by 1e-4: |ratio| at q=100,450',[f'{abs(x):.6f}' for x in kb1])
print('KB2 no oscillating factor: arg/pi at q=100,101',[f'{np.angle(x)/np.pi:+.4f}' for x in kb2])
# F beyond the data: F(q) = |g_hat| q^2 e^{kappa q}, far out
kap=thc.imag; FF={}
for q in [50,100,200,450,1e3,3e3,1e4,3e4,1e5,3e5,1e6,1e7]:
    FF[q]=abs(2*lap(q))*q*q
print('F(q)=|g|q^2 e^(kappa q):',{int(k):f'{v:.6f}' for k,v in FF.items()})
qs=np.array(list(FF)); Fv=np.array(list(FF.values()))
lnC=np.log(1.2/2*np.sin(1.7943)); Yq=np.log(np.log(qs))-lnC
print('local power r = dlnF/dlnY:',[f'{(np.log(Fv[i+1])-np.log(Fv[i]))/(np.log(Yq[i+1])-np.log(Yq[i])):.3f}' for i in range(len(qs)-1)])
print('local slope vs ln ln q:',[f'{(np.log(Fv[i+1])-np.log(Fv[i]))/(np.log(np.log(qs[i+1]))-np.log(np.log(qs[i]))):.3f}' for i in range(len(qs)-1)])
print('local slope vs ln q:',[f'{(np.log(Fv[i+1])-np.log(Fv[i]))/(np.log(np.log(qs[i+1]))*0+np.log(qs[i+1])-np.log(qs[i])):.4f}' for i in range(len(qs)-1)])
json.dump(dict(ratio_mod=[abs(R).min(),abs(R).max()],ratio_arg=[np.angle(R).min(),np.angle(R).max()],F={str(int(k)):v for k,v in FF.items()}),open('F3.json','w'),indent=1)

import numpy as np, json, time, Fg
P=json.load(open('/home/claude/sing/pinch.json'))
C=json.load(open('centre.json')); out={}
def law(idc,q,b,dal):
    E=Fg.build(1.2,idc,P['1.2']['t0c'][0]); s,tt,D,res=Fg.cut(E); L=Fg.laplace(s,D)
    g=4*np.exp(-q*E['thc'].imag)*abs(L(q)); return dict(idc=idc,kappa=E['thc'].imag,ghat=g,F=g*q*q*np.exp(q*E['thc'].imag),ceiling=Fg.ceiling(E),width=4*b*g/abs(dal),resid=res)
import sys; sys.path.insert(0,'/home/claude/straight'); import theory as T; T.IAC=1.2
t0=time.time()
r=law(0.8367250580991805,55,0.01,T.dalpha(0.8367250580991805)); r['measured_earlier']=6.237788063856442e-12; out['34/55 (retro, measured Issue 98-era)']=r
print('34/55 retro:',r,round(time.time()-t0),'s',flush=True)
for b in (0.001,0.0001):
    r=law(C['idc'],144,b,C['dalpha']); out[f'89/144 b={b} BLIND']=r; print(f'89/144 b={b}:',r,flush=True)
out['written_before_measurement']=True; json.dump(out,open('prediction.json','w'),indent=1)

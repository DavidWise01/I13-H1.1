"""Cheap check: the ceiling and the zero-parameter wave prediction at the other drive, i_ac = 1.0."""
import numpy as np, json, Fg
P=json.load(open('/home/claude/sing/pinch.json'))['1.0']; IDC=0.9195793613504417
E=Fg.build(1.0,IDC,P['t0c'][0]); print('theta_c',E['thc'],' (pinch file: conj of',P['theta_c'],')')
h=Fg.ceiling(E); print('ceiling Im c - idc pi/2 mod 2pi =',repr(h),' minus pi:',h-np.pi)
s,tt,D,res=Fg.cut(E); L=Fg.laplace(s,D); print('cut residual',res)
M=json.load(open('/home/claude/hp/hpc_1.0.json')); thc=E['thc']; rows=[]
for q in range(60,241,10):
    m=complex(float(M[str(q)][0]),float(M[str(q)][1])); r=-4j*np.exp(1j*q*thc)*L(q)/np.conj(m); rows.append((q,abs(r-1),abs(m)))
    print(f'  q={q}: |pred/meas - 1| = {abs(r-1):.2e}   |meas| {abs(m):.2e}')
# known-bad: use the 1.2 drive's ceiling phase constant (wrong drive) -> should miss
json.dump(dict(ceiling=h,theta_c=[thc.real,thc.imag],rows=rows),open('iac10.json','w'),indent=1)

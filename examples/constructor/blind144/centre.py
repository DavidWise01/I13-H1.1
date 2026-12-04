import numpy as np, json, sys
sys.path.insert(0,'/home/claude/straight'); import theory as T
T.IAC=1.2; p,q=89,144; tgt=2*np.pi*p/q
f=lambda i: np.angle(np.exp(1j*(np.angle(T.straighten(i)[2])-tgt)))
a,b=0.8366,0.8368; print('signs',f(a),f(b))
for _ in range(60):
    m=(a+b)/2
    if np.sign(f(m))==np.sign(f(a)): a=m
    else: b=m
print('centre idc for 89/144 at b=0:',repr((a+b)/2), ' f=',f((a+b)/2),' dalpha/didc',T.dalpha((a+b)/2))
json.dump(dict(idc=(a+b)/2,dalpha=T.dalpha((a+b)/2)),open('centre.json','w'))

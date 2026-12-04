import numpy as np, sys
sys.path.insert(0,'/home/claude/straight'); import theory as T
T.IAC=1.2
for p,q,a,b in ((34,55,0.8366,0.8368),(55,89,0.8365,0.8369)):
    tgt=2*np.pi*p/q; f=lambda i: np.angle(np.exp(1j*(np.angle(T.straighten(i)[2])-tgt)))
    assert np.sign(f(a))!=np.sign(f(b))
    for _ in range(60):
        m=(a+b)/2
        if np.sign(f(m))==np.sign(f(a)): a=m
        else: b=m
    print(p,q,repr((a+b)/2))

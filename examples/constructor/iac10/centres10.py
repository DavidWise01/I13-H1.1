import numpy as np, sys
sys.path.insert(0,'/home/claude/straight'); import theory as T
T.IAC=float(sys.argv[1])
for pq in sys.argv[2:]:
    p,q=map(int,pq.split('/')); tgt=2*np.pi*p/q; f=lambda i: np.angle(np.exp(1j*(np.angle(T.straighten(i)[2])-tgt)))
    xs=np.linspace(0.7,1.1,81); fv=[f(x) for x in xs]; k=[j for j in range(80) if np.sign(fv[j])!=np.sign(fv[j+1]) and abs(fv[j]-fv[j+1])<1]
    a,b=xs[k[0]],xs[k[0]+1]
    for _ in range(60):
        m=(a+b)/2
        if np.sign(f(m))==np.sign(f(a)): a=m
        else: b=m
    print(pq,repr((a+b)/2))

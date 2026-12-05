import json,math
mir=json.load(open('/home/claude/melt/mirror.json')); dt=0.02; nu=0.01; out={}
for j in ['bel','belbad','hill','swirl']:
    d=json.load(open(j+'.json')); h=d['h']; t=[r[0]*dt for r in h]; E=[r[1] for r in h]; ep=[r[2] for r in h]; zc=[r[3] for r in h]
    n=len(h)-1; diss=sum((ep[i]+ep[i+1])/2*dt for i in range(n))
    o=dict(steps=h[-1][0],E0=E[0],E1=E[-1],ratio=E[-1]/E[0],dE=E[0]-E[-1],diss=diss,budget=(E[0]-E[-1]-diss)/(E[0]-E[-1]) if E[0]!=E[-1] else None,vm=d['vm'])
    X0,X=d['X0'],d['X']; c=sum(a*b for a,b in zip(X,X0))/sum(a*a for a in X0)
    o['shape']=max(abs(a-c*b) for a,b in zip(X,X0))/max(abs(a) for a in X); o['amp']=c
    if j in mir and n==40: o['mirror']=max(abs(E[i*10]-mir[j][i])/mir[j][i] for i in range(5))
    if j in('hill','swirl'): o['zc']=[zc[i] for i in range(0,n+1,5)]
    out[j]=o
lam2=3.831705970207512**2+math.pi**2; out['exact_bel_ratio']=math.exp(-2*nu*lam2*0.8)
# discrete lambda^2: 2nd-order FD eigenvalue of the same mode
out['bel_rate_meas']=-math.log(out['bel']['ratio'])/(2*nu*0.8); out['lam2']=lam2
json.dump(out,open('analysis.json','w'),indent=1); print(json.dumps(out,indent=1))

import json,math,wide
out={}
for j,dt in [('nh',.02),('ns',.02),('wh',.02),('ws',.02),('nd',.01)]:
    d=json.load(open(j+'.json')); h=d['h']; E=[r[1] for r in h]; D=[r[2] for r in h]; P=[r[3] for r in h]; Z=[r[4] for r in h]
    n=len(h)-1; diss=sum((D[i]+D[i+1])/2*dt for i in range(n)); dE=E[0]-E[-1]
    stride=int(round(0.1/dt)); zs=[Z[i] for i in range(0,n+1,stride)]
    out[j]=dict(E0=E[0],E1=E[-1],ratio=E[-1]/E[0],dE=dE,diss=diss,gap=(dE-diss)/dE,maxpow=max(abs(p+q) for p,q in zip(P,D)),
      zc=zs,v=[(b-a)/0.1 for a,b in zip(zs,zs[1:])],vm=d['vm'],peak=d['peak'])
X=json.load(open('ns.json'))['X']
out['pow_good']=wide.power_at(15,32,0.01,X,False); out['pow_bad']=wide.power_at(15,32,0.01,X,True)
out['pow_good_inv']=wide.power_at(15,32,0.0,X,False); out['pow_bad_inv']=wide.power_at(15,32,0.0,X,True)
json.dump(out,open('analysis.json','w'),indent=1)
for k,v in out.items(): print(k,{a:(b if not isinstance(b,list) else [round(x,3) for x in b]) for a,b in v.items()})

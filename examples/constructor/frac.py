import numpy as np, scan, json
def with_b(b):
    def f(p,t,idc,iac): return idc+iac*np.sin(scan.W*t)-np.sin(p)-b*np.sin(2*p)
    return f
out={}
for b in (0.0,0.6):
    scan.f=with_b(b); found={}
    for iac in (0.6,1.0,1.4,1.8,2.2):
        idc=np.linspace(0,2.5,1201); Q,P,L,_=scan.read(idc,np.full_like(idc,iac))
        for q,p in zip(Q,P):
            if q: found[f"{p}/{q}"]=found.get(f"{p}/{q}",0)+1
    out[b]=found; print('second harmonic b =',b,':',dict(sorted(found.items())))
json.dump({str(k):v for k,v in out.items()},open('frac.json','w'))

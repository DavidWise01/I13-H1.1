import josephson as J, scan, numpy as np, math, json
from concurrent.futures import ThreadPoolExecutor
scan.NS=64; scan.h=scan.T/64
cases=[('planted i=0.5, no drive',0.5,0.0,0),('planted i=0.9, no drive',0.9,0.0,0),('planted i=0.99, no drive',0.99,0.0,0),
       ('step 0/1 centre',0.35,1.2,0),('step 1/1 centre',1.29,1.2,1),('step 2/1 centre',2.26,1.2,2),
       ('KB i=1.5, no drive (runs free, never locks)',1.5,0.0,None),('KB step 1/1 point claimed as 0/1',1.29,1.2,0)]
def job(a):
    name,idc,iac,cp,p0=a; return J.run(idc,iac,p0,cp,path=f'/tmp/j_{abs(hash((name,p0)))}.i13')
jobs=[(n,i,a,c,p0) for n,i,a,c in cases for p0 in (0.0,2.0)]
with ThreadPoolExecutor(8) as ex: res=list(ex.map(job,jobs))
out=[]
for k,(n,idc,iac,cp) in enumerate(cases):
    m,j=res[2*k],res[2*k+1]
    Q,P,L,_=scan.read(np.array([idc]),np.array([iac])); ref=float(L[0]) if Q[0] else None
    exact=math.exp(-math.sqrt(1-idc**2)*2*math.pi) if iac==0 and idc<1 else None
    row=dict(name=n,idc=idc,iac=iac,mandel=m,julia=j,numpy=ref,exact=exact)
    if 'error' not in m and m['Q']>0: row['routes_agree']=abs(m['LAM']-j['LAM'])
    if exact and 'error' not in m: row['err_exact']=abs(m['LAM']-exact)
    if ref and 'error' not in m and m['Q']>0: row['err_numpy']=abs(m['LAM']-ref)
    out.append(row); print(json.dumps(row))
json.dump(out,open('josephson.json','w'),indent=1)

"""Fibonacci locks 8/13 and 13/21: find each by bisecting on the SIDE of the lock (range of P^q - phi - 2 pi p:
all > 0 means rotation above p/q, all < 0 below, straddling 0 means inside), then bisect both edges."""
import numpy as np, json, sys, time
sys.path.insert(0,'/home/claude/thirds'); import rangetest as RT
def side(idc,p,q):
    lo,hi=RT.extremes(idc,p,q)
    return 0 if lo<=0<=hi else (1 if lo>0 else -1)
def find(p,q,a,b):          # side(a) = -1, side(b) = +1
    sa,sb=side(a,p,q),side(b,p,q); assert sa==-1 and sb==1,(sa,sb)
    for _ in range(60):
        m=(a+b)/2; s=side(m,p,q)
        if s==0: return m
        if s<0: a=m
        else: b=m
    return None
def edge(i,o,p,q):
    for _ in range(50):
        m=(i+o)/2
        if side(m,p,q)==0: i=m
        else: o=m
    return i
if __name__=='__main__':
    prev=json.load(open('fibsteps.json')); out={}
    jobs=[(8,13,0.075),(13,21,0.075),(8,13,0.0375)]
    for p,q,b in jobs:
        RT.S.B[0]=b; t0=time.time(); i=[0,0.075,0.0375,0.01875].index(b)-1
        cen=lambda k:(prev[k][i]['L']+prev[k][i]['R'])/2
        a,c=(cen('3/5'),cen('5/8')) if (p,q)==(8,13) else (out[f'8/13@{b}']['mid'],cen('5/8'))
        m=find(p,q,a,c)
        if m is None: print(p,q,b,'not found',flush=True); continue
        L=edge(m,a,p,q); R=edge(m,c,p,q)
        ok=side(L+1e-9*0+ (R-L)*0.01,p,q)==0 and side(R-(R-L)*0.01,p,q)==0 and side(L-(R-L)*0.05,p,q)==-1 and side(R+(R-L)*0.05,p,q)==1
        out[f'{p}/{q}@{b}']=dict(p=p,q=q,b=b,L=L,R=R,w=R-L,mid=(L+R)/2,edge_check=bool(ok),secs=round(time.time()-t0))
        print(f'{p}/{q} b {b}: [{L:.12f}, {R:.12f}] width {R-L:.5e} edges ok {ok} ({time.time()-t0:.0f}s)',flush=True)
        json.dump(out,open('fibdeep.json','w'),indent=1)

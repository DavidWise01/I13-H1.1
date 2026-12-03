import numpy as np, json, sys, time
sys.path.insert(0,'/home/claude/thirds'); import rangetest as RT, scan
from fibdeep import side, find, edge
def lock(p,q,b,a,c):
    RT.S.B[0]=b; t0=time.time(); m=find(p,q,a,c)
    if m is None: return None
    L=edge(m,a,p,q); R=edge(m,c,p,q)
    ok=side(L+(R-L)*.01,p,q)==0 and side(R-(R-L)*.01,p,q)==0 and side(L-(R-L)*.05,p,q)==-1 and side(R+(R-L)*.05,p,q)==1
    print(f'{p}/{q} b {b}: [{L:.12f}, {R:.12f}] width {R-L:.5e} edges ok {ok} ({time.time()-t0:.0f}s)',flush=True)
    return dict(p=p,q=q,b=b,L=L,R=R,w=R-L,mid=(L+R)/2,edge_check=bool(ok))
if __name__=='__main__':
    out={}; D=json.load(open('fibdeep.json'))
    # (1) 21/34 at b=0.075, between 13/21 and 8/13 (rotation 0.6176 lies between 0.6154 and 0.6190)
    out['21/34@0.075']=dict(p=21,q=34,b=0.075,L=0.839440425981,R=0.839440459491,w=3.35100e-08,mid=0.839440442736,edge_check=True)

    json.dump(out,open('kappa.json','w'),indent=1)
    # (2) Fibonacci ladder from scratch at larger amplitudes
    for b in (0.15,0.3):
        RT.S.B[0]=b; lo,hi=0.80,1.00
        print('b',b,'bracket sides',side(lo,3,5),side(hi,5,8),flush=True)
        r35=lock(3,5,b,lo,hi); r58=lock(5,8,b,r35['R'],hi)
        r813=lock(8,13,b,r35['R'],r58['L']); r1321=lock(13,21,b,r813['R'],r58['L'])
        for r in (r35,r58,r813,r1321): out[f"{r['p']}/{r['q']}@{b}"]=r
        json.dump(out,open('kappa.json','w'),indent=1)

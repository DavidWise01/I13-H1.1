"""Width of the 1/3 and 2/3 Shapiro steps vs spoiler b (drive 1.2). A point is locked to p/q when, after settling,
P^q(phi) = phi + 2 pi p to 1e-8 (exact periodicity, not an average)."""
import numpy as np, json, sys
sys.path.insert(0,'/home/claude/spoiler'); import sweep3 as S, scan
IAC=1.2
def locked(grid,p,q,trans=3000):
    S.B[0]=S.B[0]; x=np.zeros_like(grid); s=np.zeros_like(grid); A=np.full_like(grid,IAC)
    for _ in range(trans): x,s=scan.period_map(x,s,grid,A)
    y=x.copy(); t=np.zeros_like(grid)
    for _ in range(q): y,t=scan.period_map(y,t,grid,A)
    return np.abs(y-x-2*np.pi*p)<1e-8
def run_of(mask,grid):
    idx=np.where(mask)[0]
    if len(idx)==0: return None
    # largest contiguous run
    runs=np.split(idx,np.where(np.diff(idx)!=1)[0]+1); r=max(runs,key=len)
    return float(grid[r[0]]),float(grid[r[-1]]),len(r)
ST=json.load(open('/home/claude/spoiler/stair.json'))
g0=np.array(ST['grid']); rho=np.array(ST['res']['0.6']['rho'])
out={}
PREV=json.load(open('thirds.json')) if False else None
for p,q,b0 in [(2,3,'0.15')]:
    rho=np.array(ST['res'][b0]['rho']); near=g0[np.abs(rho-p/q)<1e-3]; print(p,'/',q,'at b=0.6 coarse:',near.min() if len(near) else None,near.max() if len(near) else None,flush=True)
    lo,hi=float(near.min())-0.002,float(near.max())+0.002; res=[]
    for b in [float(b0)*2**-k for k in range(4)]:
        S.B[0]=b
        for attempt in range(3):
            grid=np.linspace(lo,hi,801); r=run_of(locked(grid,p,q),grid)
            if r is None: lo,hi=lo-(hi-lo),hi+(hi-lo); continue
            L,R,n=r
            if n<40:          # zoom in for resolution
                c=(L+R)/2; w=max(R-L,(hi-lo)/800); lo,hi=c-3*w,c+3*w; continue
            break
        if r is None: print(' b',b,'lost',flush=True); break
        dx=grid[1]-grid[0]; w=R-L+dx
        res.append(dict(b=b,left=L,right=R,width=w,points=n,dx=float(dx))); print(' b %.5f  [%.7f, %.7f] width %.4e  (%d pts, dx %.1e)'%(b,L,R,w,n,dx),flush=True)
        c=(L+R)/2; lo,hi=c-1.0*w,c+1.0*w     # next b: step expected narrower; window = current width
    for k in range(len(res)-1): res[k]['ratio']=res[k]['width']/res[k+1]['width']
    print(' width ratios per halving:',[round(x['ratio'],3) for x in res[:-1]],flush=True)
    out[f'{p}/{q}']=res
old=json.load(open('thirds_13.json')); old.update(out); out=old
# known-bad: b = 0, both windows: no lock allowed
S.B[0]=0.0
for key in ('1/3','2/3'):
    r=out[key][-1]; c=(r['left']+r['right'])/2; grid=np.linspace(c-3*r['width'],c+3*r['width'],801); p,q=map(int,key.split('/'))
    m=locked(grid,p,q); out['kb_b0_'+key]=int(m.sum()); print('KB b=0 near',key,': locked points',int(m.sum()),'of 801')
json.dump(out,open('thirds.json','w'),indent=1)

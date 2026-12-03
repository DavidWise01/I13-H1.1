"""q-cycle with p turns exists at idc  <=>  0 lies in the range of G(phi) = P^q(phi) - phi - 2 pi p  (G is periodic).
Range from a 720-point phase grid, each extremum polished by secant on G' = exp(s) - 1 (the stretch with the CORRECT dfp)."""
import numpy as np, json, sys
sys.path.insert(0,'/home/claude/spoiler'); import sweep3 as S, scan
IAC=1.2; PH=np.linspace(-np.pi,np.pi,720,endpoint=False)
def G(ph,idc,p,q):
    y=ph.copy(); t=np.zeros_like(ph)
    for _ in range(q): y,t=scan.period_map(y,t,idc,IAC)
    return y-ph-2*np.pi*p, np.exp(t)-1
def extremes(idc,p,q):
    g,d=G(PH,idc,p,q); n=len(PH)
    sc=np.where(np.sign(d)!=np.sign(np.roll(d,-1)))[0]        # G' changes sign between k and k+1
    if len(sc)==0: return float(g.min()), float(g.max())      # extremum narrower than the grid: grid range is a safe side test only far from the lock
    a=PH[sc]; b=np.where(sc+1<n,PH[(sc+1)%n],PH[0]+2*np.pi); da=d[sc]; db=d[(sc+1)%n]
    for _ in range(44):                                        # vectorised bisection on G' (cannot stall)
        m=(a+b)/2; _,dm=G(m,idc,p,q)
        left=np.sign(dm)==np.sign(da); a=np.where(left,m,a); da=np.where(left,dm,da); b=np.where(left,b,m); db=np.where(left,db,dm)
    gm,_=G(m,idc,p,q); return min(gm.min(),g.min()), max(gm.max(),g.max())
def inside(idc,p,q):
    lo,hi=extremes(idc,p,q); return lo<=0<=hi
def edge(i,o,p,q):
    for _ in range(46):
        m=(i+o)/2
        if inside(m,p,q): i=m
        else: o=m
    return i
if __name__=='__main__':
    D=json.load(open('thirds.json')); out={}
    for key,bs in (('1/3',[0.075,0.0375,0.01875,0.009375,0.0046875]),('2/3',[0.075,0.0375,0.01875,0.009375,0.0046875])):
        p,q=map(int,key.split('/')); rows=[]; c=None; w=None
        for b in bs:
            S.B[0]=b
            g=[r for r in D[key] if abs(r['b']-b)<1e-12]
            if g: c=(g[0]['left']+g[0]['right'])/2; w=g[0]['right']-g[0]['left']
            if not inside(c,p,q):
                hit=[x for x in np.linspace(c-2*w,c+2*w,81) if inside(x,p,q)]
                if not hit: print(key,b,'lost'); break
                c=hit[len(hit)//2]
            L=edge(c,c-4*w,p,q); R=edge(c,c+4*w,p,q); rows.append(dict(b=b,L=L,R=R,w=R-L))
            print(key,'b %.7f  [%.11f, %.11f]  width %.6e'%(b,L,R,R-L),flush=True); c=(L+R)/2; w=R-L
        for k in range(len(rows)-1): rows[k]['ratio']=rows[k]['w']/rows[k+1]['w']
        print(key,'ratios per halving',[round(x['ratio'],4) for x in rows[:-1]],flush=True); out[key]=rows
    S.B[0]=0.0
    for key in list(out):
        p,q=map(int,key.split('/')); r=out[key][-1]; c=(r['L']+r['R'])/2; out['kb_b0_'+key]=bool(inside(c,p,q)); print('KB b=0 at the',key,'centre: lock exists?',out['kb_b0_'+key])
    json.dump(out,open('range.json','w'),indent=1)

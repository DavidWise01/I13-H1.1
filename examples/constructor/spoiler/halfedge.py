import numpy as np, json, sys, math
import sweep3 as S, scan
sys.path.insert(0,'/home/claude/josephson'); import josephson as JJ
sys.path.insert(0,'/home/claude/edge')
B=0.6; S.B[0]=B; IAC=S.IAC
def P2(p,idc):
    q,s=scan.period_map(np.array([p]),np.zeros(1),idc,IAC); q2,s2=scan.period_map(q.copy(),s,idc,IAC); return float(q2[0]),float(s2[0])
def root(idc,p):
    for _ in range(200):
        q,s=P2(p,idc); F=q-p-2*np.pi; d=math.exp(s)-1
        if abs(F)<1e-12: return p,math.exp(s)
        if abs(d)<1e-14: d=1e-14 if d>=0 else -1e-14
        p=p-max(-0.2,min(0.2,F/d))
    return None,None
if True:
    pass
def settle(idc):
    p=np.array([0.0]);s=np.zeros(1)
    for _ in range(1500): p,s=scan.period_map(p,s,idc,IAC)
    return float(np.mod(p[0]+np.pi,2*np.pi)-np.pi)
def edge(inside,outside):
    p,_=root(inside,settle(inside))
    for _ in range(48):
        m=(inside+outside)/2; r,_=root(m,p)
        if r is not None: inside=m; p=r
        else: outside=m
    return inside,p
if __name__!='__main__': raise SystemExit
EL,pL=edge(0.8470,0.8440); ER,pR=edge(0.9935,0.9965)
print('half step at b=0.6: left edge',repr(EL),' right edge',repr(ER))
# stable cycle point near an edge: settle by dynamics from the stored root then polish
def stable(idc,p):
    r,lam=root(idc,p)
    if lam is not None and lam<1: return r
    # we landed on the unstable partner: step to the other side of the bottleneck and polish
    for d in np.linspace(-1.5,1.5,61):
        r,lam=root(idc,p+d)
        if lam is not None and lam<1: return r
    return None
I13BODY=JJ.BODY.replace("def fp(I p, I d, I idc, I iac) { -> idc + iac * d - sin(p) }","def fp(I p, I d, I idc, I iac) { -> idc + iac * d - sin(p) - BB * sin(2 * p) }\ndef dfp(I p) { -> 0 - cos(p) - 2 * BB * cos(2 * p) }")
for a in ["p","p + H / 2 * k1","p + H / 2 * k2","p + H * k3"]: I13BODY=I13BODY.replace(f"0 - cos({a})\n",f"dfp({a})\n")
assert I13BODY.count("dfp(")==5, I13BODY.count("dfp(")
def jprog(idc,p0):
    s=I13BODY+"I ZERO <- ["+", ".join(["0"]*129)+"]\n"+f"""I NS <- 64
I H <- 2 * PI / NS
I QMAX <- 2
I BB <- {B!r}
I DRV <- table(ZERO, 0, 2 * NS)
I A <- many(fold([{p0!r}, 0, 0, 0]), {idc!r}, {IAC!r}, 2)
I L <- lock(A[0], [A[0], 0, 0, 0], {idc!r}, {IAC!r}, 1)
I Q <- L[0]
I P <- L[1]
I LAM <- expo(L[2])
I GAP <- 1 - LAM
if Q == 0 {{ GAP <- 0 - 1 }}
"""
    return s
import edge_lib as E_   # reuse run()
def fd_lam(idc,p,d=1e-6):
    a,_=P2(p+d,idc); b,_=P2(p-d,idc); return (a-b)/(2*d)
EPS=[0.01/4**k for k in range(8)]
out=dict(b=B,iac=IAC,left=EL,right=ER,sides=[])
for name,E,sgn,p in [('left edge (approached from above)',EL,+1,pL),('right edge (approached from below)',ER,-1,pR)]:
    gaps=[];Qs=[]
    for k,e in enumerate(EPS):
        idc=E+sgn*e; ps=stable(idc,p); p=ps if ps is not None else p
        v=E_.run(jprog(idc,ps),f'/tmp/half_{k}.i13'); gaps.append(v['GAP']); Qs.append((int(v['Q']),int(v['P'])))
        if k in (0,len(EPS)-1): fd=fd_lam(idc,ps); print('   control: I-13 lambda %.10f  vs finite-difference slope of the map %.10f'%(1-v['GAP'],fd)); out.setdefault('fd',[]).append(dict(eps=e,i13=1-v['GAP'],fd=fd))
    rate=[-math.log(1-g) for g in gaps]; rr=[rate[k]/rate[k+1] for k in range(len(rate)-1)]
    print(name,'Q,P',Qs[-1],'\n gaps',['%.3e'%g for g in gaps],'\n rate ratios',['%.4f'%x for x in rr])
    out['sides'].append(dict(name=name,eps=EPS,gap=gaps,QP=Qs,rate=rate,rate_ratio=rr))
# known-bad: just outside the left edge -> no half lock in I-13
idc=EL-1e-3; v=E_.run(jprog(idc,settle(idc)),'/tmp/half_kb.i13'); out['kb_outside']=dict(Q=int(v['Q']),P=int(v['P']),GAP=v['GAP']); print('KB outside left edge',out['kb_outside'])
json.dump(out,open('halfedge.json','w'),indent=1)

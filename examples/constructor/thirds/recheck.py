"""Slope control over every multiplier in Issues 86-90: finite difference of the map round the cycle,
which never uses a derivative formula, vs the house language's lambda."""
import json, math, cmath, sys, numpy as np
sys.path.insert(0,'/home/claude/josephson'); import scan
rows=[]
def mfd(c, z0=0j, n=20000):
    z=z0
    for _ in range(n):
        z=z*z+c
        if abs(z)>4: return None,None
    w=z; p=0
    for k in range(1,25):
        w=w*w+c
        if abs(w-z)<1e-9: p=k; break
    if not p: return None,None
    def Fp(x):
        for _ in range(p): x=x*x+c
        return x
    d=1e-6; return (Fp(z+d)-Fp(z-d))/(2*d), p
# Issue 86 planted + named
P=json.load(open('/home/claude/primitive/primitive.json'))
for r in P['planted']:
    c=(lambda l:l/2-l*l/4)(complex(*r['planted'])); fd,p=mfd(c); lam=complex(*r['mandel'])
    rows.append(('86 planted λ='+f"{complex(*r['planted']):.3f}",abs(lam),abs(fd),abs(lam-fd)))
for r in P['named']:
    if r['p']<=0: continue
    c=complex(*r['c']); fd,p=mfd(c, n=4000)
    if fd is None: print('skip (no clean cycle within 1e-9, slow rim):',r['name']); continue
    rows.append(('86 '+r['name'][:30],r['abs'],abs(fd),abs(r['abs']-abs(fd))))
# Issue 90 Mandelbrot ladders (start on the cycle; fd from the same n of settle)
E=json.load(open('/home/claude/edge/edge.json'))
th=2*math.pi*0.3; lr=cmath.exp(1j*th); crim=lr/2-lr*lr/4; nrm=lr*(1-lr)/2; nrm/=abs(nrm)
fs=[lambda e:complex(0.25-e,0),lambda e:complex(-0.75+e,0),lambda e:complex(-0.75-e,0),lambda e:crim-e*nrm]
for a,blk in enumerate(E['mandel']):
    for k,e in enumerate(E['eps']):
        c=fs[a](e); fix=(1-cmath.sqrt(1-4*c))/2 if a!=2 else (-1+cmath.sqrt(-3-4*c))/2
        fd,p=mfd(c,fix,n=4000); rows.append((f'90 {blk["name"][:22]} ε={e:.1e}',1-blk['gap'][k],abs(fd),abs(1-blk['gap'][k]-abs(fd))))
# Issue 89 junction (plain f; NS=64 like the house language)
scan.NS=64; scan.h=scan.T/64
def jfd(idc,iac,q=1):
    p=np.array([0.0]); s=np.zeros(1)
    for _ in range(3000): p,s=scan.period_map(p,s,idc,iac)
    x=float(p[0]); d=1e-6
    def Pq(y):
        y=np.array([y]); t=np.zeros(1)
        for _ in range(q): y,t=scan.period_map(y,t,idc,iac)
        return float(y[0])
    return (Pq(x+d)-Pq(x-d))/(2*d)
for r in json.load(open('/home/claude/josephson/josephson.json')):
    if r['mandel']['Q']<=0 or r['name'].startswith('KB'): continue
    fd=jfd(r['idc'],r['iac']); rows.append(('89 '+r['name'][:30],r['mandel']['LAM'],fd,abs(r['mandel']['LAM']-fd)))
for blk in E['junction']:
    for k,e in enumerate(blk['eps'][:5]):
        idc,iac=((1-e,0.0) if 'no drive' in blk['name'] else (E['step1_edge']-e,1.2))
        fd=jfd(idc,iac); rows.append((f'90 junction {"no-drive" if iac==0 else "step-1"} ε={e:.1e}',1-blk['gap'][k],fd,abs(1-blk['gap'][k]-fd)))
worst=max(r[3] for r in rows)
for r in rows: print(f'{r[0]:<46} λ {r[1]:.9f}  slope {r[2]:.9f}  diff {r[3]:.1e}')
print('checked',len(rows),'worst diff',worst)
# known-bad: the Issue 92 bug re-planted: spoiler f with the old stretch rate must disagree with the slope
scan.f=lambda p,t,idc,iac: idc+iac*np.sin(t)-np.sin(p)-0.6*np.sin(2*p)
p=np.array([0.0]); s=np.zeros(1)
for _ in range(2000): p,s=scan.period_map(p,s,0.92,1.2)
x=float(p[0]); y,t=scan.period_map(np.array([x]),np.zeros(1),0.92,1.2); y2,t2=scan.period_map(y.copy(),t,0.92,1.2)
d=1e-6; a,_=scan.period_map(np.array([x+d]),np.zeros(1),0.92,1.2); a,_=scan.period_map(a,np.zeros(1),0.92,1.2); b_,_=scan.period_map(np.array([x-d]),np.zeros(1),0.92,1.2); b_,_=scan.period_map(b_,np.zeros(1),0.92,1.2)
kb=dict(old_rate_lambda=float(np.exp(t2[0])),slope=float((a[0]-b_[0])/(2*d)))
print('KB old stretch rate with spoiler: λ',kb['old_rate_lambda'],' slope',kb['slope'])
json.dump(dict(rows=rows,worst=worst,kb=kb),open('recheck.json','w'),indent=1)

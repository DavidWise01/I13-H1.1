"""How fast does the gap close at the edge of a lock?  Quarter the distance eps to the edge, read gap(eps)/gap(eps/4).
4 = linear (exponent 1), 2 = square root (exponent 1/2). All gaps computed in I-13."""
import sys, re, subprocess, math, json, cmath
sys.path.insert(0,'/home/claude/primitive'); sys.path.insert(0,'/home/claude/brackets'); sys.path.insert(0,'/home/claude/josephson')
from primitive import BODY as MB
from brackets import EXTRA, card
import josephson as JJ, scan, numpy as np
I13='/home/claude/i13-h1.1/target/release/i13'
def run(src,path):
    open(path,'w').write(src); r=subprocess.run([I13,'run',path],capture_output=True,text=True)
    if r.returncode: raise SystemExit((r.stdout+r.stderr)[-800:])
    return {k:float(x) for k,x in re.findall(r'^([A-Z_][A-Z_\d]*) = (-?[\d.e+-]+)$',r.stdout,re.M)}
if __name__=="__main__":
    EPS=[0.04/4**k for k in range(6)]
    # ---------- Mandelbrot: start ON the cycle, found by I-13's own algebra (csqrt), then let dynamics confirm and measure
    MEXTRA=r'''
    def fix1(I cx, I cy) {
        I s <- csqrt(1 - 4 * cx, 0 - 4 * cy)
        -> [(1 - s[0]) / 2, (0 - s[1]) / 2]
    }
    def fix2(I cx, I cy) {
        I s <- csqrt(0 - 3 - 4 * cx, 0 - 4 * cy)
        -> [(0 - 1 + s[0]) / 2, s[1] / 2]
    }
    def gapat(I cx, I cy, I z) {
        I L <- lam(cx, cy, z[0], z[1])
        if L[2] <= 0 { -> 0 - 1 }
        -> 1 - sqrt(L[0] * L[0] + L[1] * L[1])
    }
    def slow(I cx, I cy, I chunks) {
        I z <- burn([0, 0], cx, cy, chunks)
        I m <- mult(z[0], z[1], cx, cy, 2, 1, 0)
        -> 1 - sqrt(m[0] * m[0] + m[1] * m[1])
    }
    '''
    th=2*math.pi*0.3; lr=cmath.exp(1j*th); crim=card(lr); nrm=lr*(1-lr)/2; nrm/=abs(nrm)
    MC=[('M-cusp c = 1/4 - eps (where the two fixed points meet)',lambda e:complex(0.25-e,0),'fix1'),
        ('M-rim c = -3/4 + eps (main rim, period-doubling side)',lambda e:complex(-0.75+e,0),'fix1'),
        ('M-bulb c = -3/4 - eps (inside the 2-bulb, at its root)',lambda e:complex(-0.75-e,0),'fix2'),
        ('M-rim generic, angle 0.3 turn, straight in along the normal',lambda e:crim-e*nrm,'fix1')]
    src=MB+EXTRA+MEXTRA
    for a,(n,f,fx) in enumerate(MC):
        for k,e in enumerate(EPS):
            c=f(e); src+=f"I G{a}_{k} <- gapat({c.real!r}, {c.imag!r}, {fx}({c.real!r}, {c.imag!r}))\n"
        for k in range(len(EPS)-1): src+=f"I R{a}_{k} <- G{a}_{k} / G{a}_{k+1}\n"
    # known-bad: the cusp from OUTSIDE (c = 1/4 + eps): must escape, no gap
    src+="I KB_OUT <- gapat(0.2501, 0.0, [0, 0])\n"
    # Issue 86 leftover: exactly ON the rim c = -3/4, from 0, longer and longer: gap left after n steps
    NCH=[2,8,32,128]
    for k,ch in enumerate(NCH): src+=f"I S{k} <- slow(0 - 0.75, 0.0, {ch})\n"
    for k in range(len(NCH)-1): src+=f"I SR{k} <- S{k} / S{k+1}\n"
    V=run(src,'/home/claude/edge/edge_mandel.i13')
    R=dict(eps=EPS,mandel=[],junction=[])
    for a,(n,f,fx) in enumerate(MC):
        g=[V[f'G{a}_{k}'] for k in range(len(EPS))]; r=[V[f'R{a}_{k}'] for k in range(len(EPS)-1)]
        R['mandel'].append(dict(name=n,gap=g,ratio=r,exponent=[math.log(x,4) for x in r])); print(n,'\n  gaps',['%.3e'%x for x in g],'\n  ratios',['%.4f'%x for x in r])
    R['kb_outside']=V['KB_OUT']; print('KB cusp from outside:',V['KB_OUT'])
    R['onrim']=dict(steps=[500*c for c in NCH],gap=[V[f'S{k}'] for k in range(len(NCH))],ratio=[V[f'SR{k}'] for k in range(len(NCH)-1)])
    print('on the rim c=-3/4, gap left after n steps',R['onrim'])
    # ---------- Josephson: start at the lock (found by numpy bisection on the step edge, then handed over); I-13 confirms the lock and measures
    scan.NS=64; scan.h=scan.T/64
    def lockpt(idc,iac):
        p=np.array([0.0]);s=np.zeros(1)
        for _ in range(200): p,s=scan.period_map(p,s,idc,iac)
        p=np.array([float(np.mod(p[0]+np.pi,2*np.pi)-np.pi)])
        for _ in range(60):   # Newton on  P(p) - p - 2 pi k = 0,  P'(p) = exp(s)
            q,s=scan.period_map(p.copy(),np.zeros(1),idc,iac); k=np.round((q-p)/(2*np.pi)); F=q-p-2*np.pi*k
            p=p-F/(np.exp(s)-1)
            if abs(F[0])<1e-15: break
        return float(p[0])
    def newton_lock(idc,iac):
        p=np.array([0.0]);s=np.zeros(1)
        for _ in range(100): p,s=scan.period_map(p,s,idc,iac)
        p=np.array([float(np.mod(p[0]+np.pi,2*np.pi)-np.pi)])
        for _ in range(80):
            q,s=scan.period_map(p.copy(),np.zeros(1),idc,iac); k=np.round((q-p)/(2*np.pi)); F=q-p-2*np.pi*k
            if abs(F[0])<1e-13 and np.exp(s[0])<1 and k[0]==1: return True
            d=np.exp(s)-1
            if abs(d[0])<1e-14: return False
            p=p-F/d
        return False
    def edge(iac,lo,hi):
        for _ in range(55):
            m=(lo+hi)/2
            if newton_lock(m,iac): lo=m
            else: hi=m
        return lo
    def edge_old(iac,lo,hi):   # last locked idc on the step's low side... find upper edge of the 1/1 step
        for _ in range(60):
            m=(lo+hi)/2; Q,P,L,_=scan.read(np.array([m]),np.array([iac]),trans=300,qmax=1)
            if Q[0]==1 and P[0]==1: lo=m
            else: hi=m
        return lo
    JC=[('J-no drive, i = 1 - eps (where the locked and unlocked angles meet)',lambda e:(1-e,0.0)),
        ('J-driven, upper edge of step 1 (wobble 1.2), idc = edge - eps',None)]
    ed=edge(1.2,1.5,1.8); print('step-1 upper edge (numpy, NS=64):',repr(ed)); R['step1_edge']=ed
    JEPS=[0.04/4**k for k in range(8)]
    JC[1]=(JC[1][0],lambda e:(ed-e,1.2))
    def jprog(idc,iac,p0):
        s=JJ.program(idc,iac,p0,None).replace(f"{idc!r}, {iac!r}, 20)",f"{idc!r}, {iac!r}, 3)").replace('I QMAX <- 4','I QMAX <- 1')
        return s
    for n,f in JC:
        g=[]
        for k,e in enumerate(JEPS):
            idc,iac=f(e); p0=lockpt(idc,iac); v=run(jprog(idc,iac,p0),f'/tmp/edge_j{k}.i13'); g.append(v['GAP'])
        r=[g[k]/g[k+1] for k in range(len(g)-1)]
        R['junction'].append(dict(name=n,eps=JEPS,gap=g,ratio=r,exponent=[math.log(x,4) for x in r])); print(n,'\n  gaps',['%.3e'%x for x in g],'\n  ratios',['%.4f'%x for x in r])
    # exact law for the no-drive edge
    R['junction'][0]['exact']=[1-math.exp(-2*math.pi*math.sqrt(1-(1-e)**2)) for e in JEPS]
    R['junction'][0]['err_exact']=max(abs(a-b) for a,b in zip(R['junction'][0]['gap'],R['junction'][0]['exact']))
    # KB: just past the edge -> no lock
    idc=ed+1e-3; v=run(jprog(idc,1.2,lockpt(idc,1.2)),'/tmp/edge_kb.i13'); R['kb_past_edge']=v['GAP']; print('KB past step edge: GAP',v['GAP'],'Q',v['Q'])
    print('no-drive vs exact max err',R['junction'][0]['err_exact'])
    json.dump(R,open('edge.json','w'),indent=1)
    for blk in R['mandel']+R['junction']:
        rate=[-math.log(1-g) for g in blk['gap']]; blk['rate']=rate; blk['rate_ratio']=[rate[k]/rate[k+1] for k in range(len(rate)-1)]
        print(blk['name'][:40],'rate ratios',['%.4f'%x for x in blk['rate_ratio']])
    print('gap x steps on the rim:',[g*n for g,n in zip(R['onrim']['gap'],R['onrim']['steps'])])
    json.dump(R,open('edge.json','w'),indent=1)

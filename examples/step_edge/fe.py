"""step_edge v0 (from faster_step/fs.py): final-value negatives only; stage B has no scan.
faster_step v0: a real faster minmod Heun step from the 8A input, omega and psi scaled by lam = c * lambda*(8A) (computed in-program).
Usage: fs.py lo|hi   (c = 0.95 | 1.05). Stage A (+ hscan for lambda*), psi(X1), stage B (+ hscan of the stage-B input)."""
import sys,json,re
sys.path.insert(0,'../ring_wide'); sys.path.insert(0,'../machina'); sys.path.insert(0,'../driven')
from wide import arr,rd; from launch import Ledger
MN=960
def grab(path,start,end):
    s=open(path).read(); i=s.find(start)+len(start); return s[i:s.find(end,i)]
SK=grab('../slope_k/sk.py',"SK='''","'''\nL=")
VM=grab('../value_margin/vm.py',"VM='''","'''\nL=")
HR=grab('../headroom/hr.py',"HR='''","'''\nLH=")
dsrc=open('../driven/driven.py').read(); ns={'__name__':'fs'}
exec(dsrc[:dsrc.find("job=sys.argv[1]")],ns)   # driven's L(dt), psi(), go(); nothing launched here
LG=Ledger('se_ledger.json',48.0e6,1.0e6); ns['LG']=LG
DT=ns['DT']; LIB=ns['L'](DT)+SK+VM+HR+'''def sclw(I X, I c, I O, I k) { if k >= 2 * MN { -> O } I f <- 1  if k < MN { f <- c } O[k] <- f * X[k] -> sclw(X, c, O, k + 1) }
'''
ns['L']=lambda dt: LIB   # psi() runs through go() with this library (driven's lib plus the scan defs; psi uses only fwd/inv)
job=sys.argv[1]; c={'c125':1.25,'c150':1.5,'c1375':1.375,'c115':1.15,'kb':1.05}[job]
d=json.load(open('../driven/step7.json')); X0,P0=d['X2'],d['P2']
outs2=lambda nm,arrn,n:''.join(f'I {nm}{q} <- {arrn}[{q}]\n' for q in range(n))
def run(stem,src,price):
    f=f'{stem}.out'
    try:
        t=open(f).read()
        if 'RUN OK' in t: print('reused',f); return dict(re.findall(r'^(\w+) = (\S+)$',t,re.M))
    except FileNotFoundError: pass
    v,_=LG.launch(stem,LIB+src,price); return v
srcA=f'''I XI <- {arr(X0)}
I PI0 <- {arr(P0)}
I HA <- hscan(XI, PI0, 0, 1000000, 0 - 1, 1000000, 0)
I LSA <- HA[0]
I LAM <- {c} * LSA
I X <- sclw(XI, LAM, {arr([0.0]*(2*MN))}, 0)
I P <- scl(PI0, LAM, {arr([0.0]*MN)}, 0)
I R <- rhs(X, P, gq(X, Z1, 0), Y, 0, MN)
I N <- ax2(X, R, DT, Y, 0, MN)
I NG <- nneg(N, 0, 0, 1000000)
I NNEG <- NG[0]
I NMIN <- NG[1]
I MARG <- marg(P, 0, 1000000)
'''+''.join(f'I r{q} <- R[{q}]\nI n{q} <- N[{q}]\nI x{q} <- X[{q}]\n' for q in range(2*MN))
vA=run(f'fsA_{job}',srcA,5.7e6) if job!='kb' else dict(re.findall(r'^(\w+) = (\S+)$',open('../faster_step/fsA_hi.out').read(),re.M))
print('A',{k:vA[k] for k in ('LSA','LAM','NNEG','NMIN','MARG')},flush=True)
R1=rd(vA,'r',2*MN); X1=rd(vA,'n',2*MN); Xs=rd(vA,'x',2*MN)
P1=ns['psi'](X1,f'p_{job}') if job!='kb' else rd(dict(re.findall(r'^(\w+) = (\S+)$',open('../faster_step/p_hi_inv.out').read(),re.M)),'p',MN)
srcB=f'''I X <- {arr(X1)}
I P <- {arr(P1)}
I X0 <- {arr(Xs)}
I R1 <- {arr(R1)}
I R <- rhs(X, P, gq(X, Z1, 0), Y, 0, MN)
I N <- ax2(ax2(X0, R1, DT / 2, Y, 0, MN), R, DT / 2, Y, 0, MN)
I NG <- nneg(N, 0, 0, 1000000)
I NNEG <- NG[0]
I NMIN <- NG[1]
I MARG <- marg(P, 0, 1000000)
'''
vB=run(f'feB_{job}',srcB,4.4e6)
print('B',{k:vB[k] for k in ('NNEG','NMIN','MARG')})

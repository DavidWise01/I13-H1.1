"""fine_step v0: one full Heun step on the fine grid (15 x 64, H 0.0625, nu 0.01) with wide.lib(lim='minmod') at DT 0.0166.
Stage A from leak_scale's stored start state and its stored psi; fresh psi at X1 for stage B; fresh psi at X2 for the final energy.
Every program runs through launch.py; every number below is printed by I-13. Reuses a finished stage's .out when rerun."""
import sys,json,os,re
sys.path.insert(0,'../ring_wide'); sys.path.insert(0,'../machina'); import wide; from wide import arr,outs,rd; from launch import Ledger
M,NZ=15,64; MN=M*NZ; DT=0.0166
LG=Ledger("fs_ledger.json",18.0e6,0.5e6)
PRICE=json.load(open('price.json')) if os.path.exists('price.json') else {'stA':3.0e6,'stB':3.1e6,'fwd':1.5e6,'inv':2.2e6,'efin':0.1e6,'kb':0.3e6}
NNEG='def nneg(I N, I k, I c, I m) { if k >= MN { -> [c, m] } I v <- N[MN + k]  I cc2 <- c  if v < 0 { cc2 <- c + 1 } -> nneg(N, k + 1, cc2, mn(m, v)) }\n'
def L(dt): return wide.lib(M,NZ,0.01,dt,lim='minmod')+wide.SQ+NNEG
def go(stem,src,kind,dt=DT):
    f=f'{stem}.out'
    if os.path.exists(f) and 'RUN OK' in open(f).read():
        print('reused',f,flush=True); return dict(re.findall(r'^(\w+) = (\S+)$',open(f).read(),re.M))
    v,n=LG.launch(stem,L(dt)+src,PRICE[kind]); return v
def psi(Xs,tag):
    v=go(f'{tag}_fwd',f'I X <- {arr(Xs)}\nI D <- fwd(src(X, Z1, 0), Z2, CT, ST, 0, M * NH)\n'+outs('d','D',2*MN),'fwd'); D=rd(v,'d',2*MN)
    v=go(f'{tag}_inv',f'I D <- {arr(D)}\nI P <- inv(tri(D, Z2, Q, KT, 0), Z1, CT, ST, 0, MN)\n'+outs('p','P',MN),'inv'); return rd(v,'p',MN)
def stage(Xs,P,st,X=None,R1=None):
    src=f'I X <- {arr(Xs)}\nI P <- {arr(P)}\nI R <- rhs(X, P, gq(X, Z1, 0), Y, 0, MN)\n'
    if st=='A': src+='I N <- ax2(X, R, DT, Y, 0, MN)\nI SE <- esum(X, P, 0, 0, MN)\nI E <- PI * SE * H * H\n'
    else: src+=f'I X0 <- {arr(X)}\nI R1 <- {arr(R1)}\nI N <- ax2(ax2(X0, R1, DT / 2, Y, 0, MN), R, DT / 2, Y, 0, MN)\n'
    src+='I NG <- nneg(N, 0, 0, 1000000)\nI NNEG <- NG[0]\nI NMIN <- NG[1]\nI MARG <- marg(P, 0, 1000000)\n'
    src+=''.join(f'I r{q} <- R[{q}]\nI n{q} <- N[{q}]\n' for q in range(2*MN))
    v=go(f'st{st}',src,'st'+st)
    return [float(v[f'r{q}']) for q in range(2*MN)],[float(v[f'n{q}']) for q in range(2*MN)],{k:v.get(k) for k in ('NNEG','NMIN','MARG','E')}
X0=json.load(open('../leak_scale/fine_init.json')); P0=json.load(open('../leak_scale/fine_inv.json'))
job=sys.argv[1]
if job=='kb':
    v=go('kb_dt02',f'I P <- {arr(P0)}\nI MARG <- marg(P, 0, 1000000)\n','kb',0.02); print('kb',v['MARG'])
if job in ('A','all'):
    R1,X1,dA=stage(X0,P0,'A'); print('A',dA,flush=True); json.dump(dict(R1=R1,X1=X1),open('stA.json','w'))
if job in ('B','all'):
    d=json.load(open('stA.json')); P1=psi(d['X1'],'p1')
    _,X2,dB=stage(d['X1'],P1,'B',X0,d['R1']); print('B',dB,flush=True); json.dump(dict(X2=X2),open('stB.json','w'))
if job in ('F','all'):
    X2=json.load(open('stB.json'))['X2']; P2=psi(X2,'p2')
    v=go('efin',f'I X <- {arr(X2)}\nI P <- {arr(P2)}\nI SE <- esum(X, P, 0, 0, MN)\nI E2 <- PI * SE * H * H\n','efin'); print('E2',v['E2'])

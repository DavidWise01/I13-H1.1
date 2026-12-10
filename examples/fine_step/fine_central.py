"""fine_step v0+1: the central control. fine_step.py's full Heun step on the fine grid at DT 0.0166 with wide.lib(lim='central')
(Arakawa advection for both fields, no limiter, no gauge). Stage A from leak_scale's stored start state and its stored psi; fresh psi at X1
and X2. Then one diagnosis program: energy change, viscous share from dsm at both ends, non-viscous residual (sign as corrected in diag3),
and the limiter's own cost against the minmod run's residual. Every number is printed by I-13; every program goes through launch.py."""
import sys,json,os,re
sys.path.insert(0,'../ring_wide'); sys.path.insert(0,'../machina'); import wide; from wide import arr,outs,rd; from launch import Ledger
M,NZ=15,64; MN=M*NZ; DT=0.0166
LG=Ledger('fc_ledger.json',18.0e6,0.5e6)
PRICE=json.load(open('c_price.json')) if os.path.exists('c_price.json') else {'stA':3.5e6,'stB':3.6e6,'fwd':1.5e6,'inv':2.2e6,'efin':0.13e6,'diag':0.45e6}
NNEG='def mn(I a, I b) { if a < b { -> a } -> b }\ndef nneg(I N, I k, I c, I m) { if k >= MN { -> [c, m] } I v <- N[MN + k]  I cc2 <- c  if v < 0 { cc2 <- c + 1 } -> nneg(N, k + 1, cc2, mn(m, v)) }\n'
LIB=wide.lib(M,NZ,0.01,DT,lim='central')+wide.SQ+NNEG
def go(stem,src,kind):
    f=f'{stem}.out'
    if os.path.exists(f) and 'RUN OK' in open(f).read():
        print('reused',f,flush=True); return dict(re.findall(r'^(\w+) = (\S+)$',open(f).read(),re.M))
    v,n=LG.launch(stem,LIB+src,PRICE[kind]); return v
def psi(Xs,tag):
    v=go(f'{tag}_fwd',f'I X <- {arr(Xs)}\nI D <- fwd(src(X, Z1, 0), Z2, CT, ST, 0, M * NH)\n'+outs('d','D',2*MN),'fwd'); D=rd(v,'d',2*MN)
    v=go(f'{tag}_inv',f'I D <- {arr(D)}\nI P <- inv(tri(D, Z2, Q, KT, 0), Z1, CT, ST, 0, MN)\n'+outs('p','P',MN),'inv'); return rd(v,'p',MN)
def stage(Xs,P,st,X=None,R1=None):
    src=f'I X <- {arr(Xs)}\nI P <- {arr(P)}\nI R <- rhs(X, P, gq(X, Z1, 0), Y, 0, MN)\n'
    if st=='A': src+='I N <- ax2(X, R, DT, Y, 0, MN)\nI SE <- esum(X, P, 0, 0, MN)\nI E <- PI * SE * H * H\n'
    else: src+=f'I X0 <- {arr(X)}\nI R1 <- {arr(R1)}\nI N <- ax2(ax2(X0, R1, DT / 2, Y, 0, MN), R, DT / 2, Y, 0, MN)\n'
    src+='I NG <- nneg(N, 0, 0, 1000000)\nI NNEG <- NG[0]\nI NMIN <- NG[1]\n'
    src+=''.join(f'I r{q} <- R[{q}]\nI n{q} <- N[{q}]\n' for q in range(2*MN))
    v=go(f'c_st{st}',src,'st'+st)
    return [float(v[f'r{q}']) for q in range(2*MN)],[float(v[f'n{q}']) for q in range(2*MN)],{k:v.get(k) for k in ('NNEG','NMIN','E')}
X0=json.load(open('../leak_scale/fine_init.json')); P0=json.load(open('../leak_scale/fine_inv.json'))
job=sys.argv[1]
if job=='A':
    R1,X1,dA=stage(X0,P0,'A'); print('A',dA,flush=True); json.dump(dict(R1=R1,X1=X1),open('c_stA.json','w'))
if job=='B':
    d=json.load(open('c_stA.json')); P1=psi(d['X1'],'c_p1')
    _,X2,dB=stage(d['X1'],P1,'B',X0,d['R1']); print('B',dB,flush=True); json.dump(dict(X2=X2),open('c_stB.json','w'))
if job=='F':
    X2=json.load(open('c_stB.json'))['X2']; P2=psi(X2,'c_p2')
    v=go('c_efin',f'I X <- {arr(X2)}\nI P <- {arr(P2)}\nI SE <- esum(X, P, 0, 0, MN)\nI E2 <- PI * SE * H * H\n','efin'); print('E2',v['E2'])
if job=='D':
    X2=json.load(open('c_stB.json'))['X2']
    E0=re.search(r'^E = (\S+)$',open('c_stA.out').read(),re.M).group(1); E2=re.search(r'^E2 = (\S+)$',open('c_efin.out').read(),re.M).group(1)
    src=f'''I XA <- {arr(X0)}
I XB <- {arr(X2)}
I E0 <- {E0}
I E2 <- {E2}
I MM_NUM_PCT <- -0.05762950375370046
I DIS0 <- 2 * PI * NU * dsm(XA, 0, 0, MN) * H * H
I DIS2 <- 2 * PI * NU * dsm(XB, 0, 0, MN) * H * H
I VISC_PCT <- 100 * DT * (DIS0 + DIS2) / 2 / E0
I DE_PCT <- 100 * (E2 - E0) / E0
I NUM_PCT <- DE_PCT + VISC_PCT
I VISC_SHARE <- VISC_PCT / (0 - DE_PCT)
I LIMITER_PCT <- MM_NUM_PCT - NUM_PCT
'''
    v=go('c_diag',src,'diag'); print({k:v[k] for k in ('DE_PCT','VISC_PCT','NUM_PCT','VISC_SHARE','LIMITER_PCT')})

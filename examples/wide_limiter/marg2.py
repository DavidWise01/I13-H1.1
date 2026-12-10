"""wide_limiter v0+2: minmod-only stage on leak_scale's fine grid at DT 0.0166 and 0.02 using wide.lib(lim='minmod')'s own marg();
then a tiny-grid smoke run of wide.Sim(lim='minmod') to show Sim.margins fills. All arithmetic in I-13."""
import sys,json,itertools
sys.path.insert(0,'../ring_wide'); sys.path.insert(0,'../machina'); import wide; from launch import Ledger
LG=Ledger('marg2_ledger.json',4.0e6,0.3e6)
import os,re
M,NZ=15,64; MN=M*NZ
X=json.load(open('../leak_scale/fine_init.json')); P=json.load(open('../leak_scale/fine_inv.json'))
for tag,dt in (('a',0.0166),('b',0.02)):
    if os.path.exists(f'marg2_{tag}.out') and 'RUN OK' in open(f'marg2_{tag}.out').read(): print(tag,'kept'); continue
    L=wide.lib(M,NZ,0.01,dt,lim='minmod')+wide.SQ
    L+='''def run(I X, I P, I k, I R) { if k >= MN { -> R } I i <- (k - k % NZ) / NZ  I j <- k % NZ  I s <- sv(i)
 I gm <- X[MN + k] + DT * (madv(X, P, i, j, s) + NU * e2(X, MN, i, j))
 I n <- 0  if gm < 0 { n <- 1 } R[0] <- R[0] + n  R[1] <- mn(R[1], gm) -> run(X, P, k + 1, R) }
'''
    L+=f'I X <- {wide.arr(X)}\nI P <- {wide.arr(P)}\nI R <- run(X, P, 0, [0, 1000000])\nI NNEG <- R[0]\nI NMIN <- R[1]\nI MARG <- marg(P, 0, 1000000)\n'
    v,_=LG.launch(f'marg2_{tag}',L,1650000); print(tag,dt,{k:v[k] for k in ('NNEG','NMIN','MARG')},flush=True)
# smoke: tiny Sim, minmod, through the launcher
cnt=itertools.count()
def run(src):
    return LG.launch(f'marg2_smokeB_{next(cnt)}',src,130000)
wide.run=run
S=wide.Sim(3,8,0.01,0.02,lim='minmod'); Xs=[0.1*(k%5+1) for k in range(24)]+[0.05*(k%3+1) for k in range(24)]
S.stage(Xs,'A'); print('smoke margins',S.margins)
Sc=wide.Sim(3,8,0.01,0.02); print('central has MARG text:', 'marg(' in Sc.L)
json.dump(dict(smoke=S.margins),open('marg2_smoke.json','w'))

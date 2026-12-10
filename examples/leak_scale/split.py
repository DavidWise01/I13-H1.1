"""leak_scale v0+1: advective vs viscous birth of the swirl undershoot on both grids, at edge-adjacent outside nodes only,
plus the mean G on the support boundary (alignment). Ratios in a final I-13 combine. Python copies arrays only."""
import sys,json,re
sys.path.insert(0,'../ring_wide'); sys.path.insert(0,'../machina'); import wide; from launch import Ledger
led=Ledger('split_ledger.json',1.0e6,0.2e6)
BODY='''def mx(I a, I b) { if a > b { -> a } -> b }
def mn(I a, I b) { if a < b { -> a } -> b }
def ab(I x) { if x < 0 { -> 0 - x } -> x }
def sp(I X, I i, I j) { if i < 0 { -> 0 } if i >= M { -> 0 } if X[MN + i * NZ + (j + NZ) % NZ] > 0 { -> 1 } -> 0 }
def nr(I X, I i, I j, I c) { if c >= 9 { -> 0 } if sp(X, i + (c - c % 3) / 3 - 1, j + c % 3 - 1) > 0 { -> 1 } -> nr(X, i, j, c + 1) }
def bd(I X, I i, I j) { I e <- 0  if sp(X, i + 1, j) == 0 { e <- 1 } if sp(X, i, j + 1) == 0 { e <- 1 } if sp(X, i, j - 1) == 0 { e <- 1 } if i > 0 { if sp(X, i - 1, j) == 0 { e <- 1 } } -> e }
def go(I X, I P, I k, I R) { if k >= MN { -> R } I i <- (k - k % NZ) / NZ  I j <- k % NZ  I g <- X[MN + k]
 if g > 0 { if bd(X, i, j) > 0 { R[6] <- R[6] + g  R[7] <- R[7] + 1 } -> go(X, P, k + 1, R) }
 if nr(X, i, j, 0) == 0 { -> go(X, P, k + 1, R) }
 I s <- sv(i)  I a <- 0 - ja(P, 0, X, MN, i, j) / s  I v <- NU * e2(X, MN, i, j)  I f <- DT * (a + v)
 if f < R[0] { R[0] <- f  R[2] <- a  R[3] <- v }
 R[1] <- mn(R[1], DT * a)  R[8] <- R[8] + 1 -> go(X, P, k + 1, R) }
I R <- go(X, P, 0, [1000000, 1000000, 0, 0, 0, 0, 0, 0, 0])
I FULLMIN <- R[0]
I ADVMIN <- R[1]
I A_AT <- R[2]
I V_AT <- R[3]
I VSHARE <- R[3] / ab(R[2])
I EDGEMEAN <- R[6] / R[7]
I NEDGE <- R[7]
I NNEAR <- R[8]
'''
T0=json.load(open('../keep_spinning/q_pair_L.json'))['snaps'][0]; P0=json.load(open('../ns_review/psi0.json'))
Lc=wide.lib(7,32,0.01,0.04).replace('I H <- 0.0625','I H <- 0.125')
vc,_=led.launch('split_coarse',Lc+f'I X <- {wide.arr(T0)}\nI P <- {wide.arr(P0)}\n'+BODY,200000)
Xf=json.load(open('fine_init.json')); Pf=json.load(open('fine_inv.json'))
Lf=wide.lib(15,64,0.01,0.02)
vf,_=led.launch('split_fine',Lf+f'I X <- {wide.arr(Xf)}\nI P <- {wide.arr(Pf)}\n'+BODY,450000)
K=('FULLMIN','ADVMIN','A_AT','V_AT','VSHARE','EDGEMEAN','NEDGE','NNEAR')
print('coarse',{k:vc[k] for k in K}); print('fine',{k:vf[k] for k in K})
src=''.join(f'I C_{k} <- {vc[k]}\nI F_{k} <- {vf[k]}\n' for k in ('FULLMIN','ADVMIN','EDGEMEAN','VSHARE'))
src+='I R_FULL <- C_FULLMIN / F_FULLMIN\nI R_ADV <- C_ADVMIN / F_ADVMIN\nI R_EDGE <- C_EDGEMEAN / F_EDGEMEAN\nI C1_DEV <- R_ADV / R_EDGE - 1\nI VS_GROW <- F_VSHARE - C_VSHARE\n'
v,_=led.launch('split_combine',src,5000)
print({k:v[k] for k in ('R_FULL','R_ADV','R_EDGE','C1_DEV','VS_GROW')})

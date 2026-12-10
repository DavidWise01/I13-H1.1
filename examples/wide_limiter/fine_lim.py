"""wide_limiter v0+1: one Euler stage of G on leak_scale's fine grid (stored start state and psi), central / minmod / Fromm,
negatives, minima, minmod margin, and minmod's value at central's deepest node. All arithmetic in I-13."""
import sys,json
sys.path.insert(0,'../ring_wide'); sys.path.insert(0,'../machina'); import wide; from launch import Ledger
M,NZ=15,64; MN=M*NZ
X=json.load(open('../leak_scale/fine_init.json')); P=json.load(open('../leak_scale/fine_inv.json'))
L=wide.lib(M,NZ,0.01,0.02,lim='minmod')+wide.SQ
L+='''def slsF(I A, I i, I j) { -> (g(A, i + 1, j) - g(A, i - 1, j)) / (2 * H) }
def slzF(I A, I i, I j) { -> (g(A, i, j + 1) - g(A, i, j - 1)) / (2 * H) }
def gxsF(I A, I u, I i, I j) { if u > 0 { -> ((g(A, i, j) + slsF(A, i, j) * H / 2) - (g(A, i - 1, j) + slsF(A, i - 1, j) * H / 2)) / H }
  -> ((g(A, i + 1, j) - slsF(A, i + 1, j) * H / 2) - (g(A, i, j) - slsF(A, i, j) * H / 2)) / H }
def gxzF(I A, I u, I i, I j) { if u > 0 { -> ((g(A, i, j) + slzF(A, i, j) * H / 2) - (g(A, i, j - 1) + slzF(A, i, j - 1) * H / 2)) / H }
  -> ((g(A, i, j + 1) - slzF(A, i, j + 1) * H / 2) - (g(A, i, j) - slzF(A, i, j) * H / 2)) / H }
def fadv(I X, I P, I i, I j, I s) {
  I uz <- (at(P, 0, i + 1, j) - at(P, 0, i - 1, j)) / (2 * H) / s  I us <- 0 - (at(P, 0, i, j + 1) - at(P, 0, i, j - 1)) / (2 * H) / s
  -> 0 - (us * gxsF(X, us, i, j) + uz * gxzF(X, uz, i, j)) }
def run(I X, I P, I k, I R) { if k >= MN { -> R }
 I i <- (k - k % NZ) / NZ  I j <- k % NZ  I s <- sv(i)  I g0 <- X[MN + k]  I v <- NU * e2(X, MN, i, j)
 I gc <- g0 + DT * (0 - ja(P, 0, X, MN, i, j) / s + v)
 I gm <- g0 + DT * (madv(X, P, i, j, s) + v)
 I gf <- g0 + DT * (fadv(X, P, i, j, s) + v)
 I uz <- (at(P, 0, i + 1, j) - at(P, 0, i - 1, j)) / (2 * H) / s  I us <- 0 - (at(P, 0, i, j + 1) - at(P, 0, i, j - 1)) / (2 * H) / s
 I cfl <- (ab(us) + ab(uz)) * DT / H  I visc <- NU * DT * (ca(i) + cc(i) + 2 / (H * H))
 I nc <- 0  if gc < 0 { nc <- 1 } I nm <- 0  if gm < 0 { nm <- 1 } I nf <- 0  if gf < 0 { nf <- 1 }
 I kk <- R[3]  I gmk <- R[9]  if gc < R[4] { kk <- k  gmk <- gm }
 R[0] <- R[0] + nc  R[1] <- R[1] + nm  R[2] <- R[2] + nf  R[3] <- kk  R[4] <- mn(R[4], gc)  R[5] <- mn(R[5], gm)  R[6] <- mn(R[6], gf)
 R[7] <- mn(R[7], 1 - 1.5 * cfl - visc)  R[8] <- mx(R[8], cfl)  R[9] <- gmk  R[10] <- mx(R[10], visc)
 -> run(X, P, k + 1, R) }
'''
L+=f'I X <- {wide.arr(X)}\nI P <- {wide.arr(P)}\n'
L+='I R <- run(X, P, 0, [0, 0, 0, -1, 1000000, 1000000, 1000000, 1000000, -1000000, 0, -1000000])\n'
names=['NC','NM','NF','KMIN','MINC','MINM','MINF','MARGM','CMAX','GM_AT_KMIN','VMAX']
for q,nm in enumerate(names): L+=f'I {nm} <- R[{q}]\n'
L+='I IMIN <- (KMIN - KMIN % NZ) / NZ\nI JMIN <- KMIN % NZ\n'
v,_=Ledger('fine_ledger.json',4.5e6,0.4e6).launch('fine_lim',L,3700000)
print({k:v.get(k) for k in names+['IMIN','JMIN']})

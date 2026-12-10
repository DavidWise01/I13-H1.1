"""thin_ring v0: a thin Gaussian vortex ring (R 0.45, a 0.11, cut at 3a) in the unforced minmod swirl solver; its speed from one Euler stage.
Usage: tr.py psi (set-up + psi solve, prints eta and psi); tr.py stage (one stage A, impulse centroids, Gamma, axis checks)."""
import sys,re
sys.path.insert(0,'../ring_wide'); sys.path.insert(0,'../machina')
import wide; from wide import arr,rd; from launch import Ledger
MN=960; LG=Ledger('tr_ledger.json',9.0e6,0.5e6)
L=wide.lib(15,64,0.01,0.0166,lim='minmod')+wide.SQ+'''I RR <- 0.45
I AA <- 0.11
I Z0 <- 1.0
def ex(I x) { if x < 0 - 0.5 { I h <- ex(x / 2) -> h * h } -> 1 + x * (1 + x / 2 * (1 + x / 3 * (1 + x / 4 * (1 + x / 5 * (1 + x / 6 * (1 + x / 7)))))) }
def ring(I X, I k) { if k >= MN { -> X } I i <- (k - k % NZ) / NZ  I j <- k % NZ  I s <- sv(i)
  I r2 <- (s - RR) * (s - RR) + (j * H - Z0) * (j * H - Z0)  I w <- 0
  if r2 < 9 * AA * AA { w <- ex(0 - r2 / (AA * AA)) / (PI * AA * AA) }
  X[k] <- w / s -> ring(X, k + 1) }
def gam(I X, I k, I acc) { if k >= MN { -> acc } I s <- sv((k - k % NZ) / NZ) -> gam(X, k + 1, acc + s * X[k] * H * H) }
def axmax(I X, I j, I m) { if j >= NZ { -> m } -> axmax(X, j + 1, mx(m, ab(X[j] * sv(0)))) }
'''
job=sys.argv[1]
if job=='psi':
    src=f'''I X <- ring({arr([0.0]*(2*MN))}, 0)
I D <- fwd(src(X, {arr([0.0]*MN)}, 0), {arr([0.0]*(2*MN))}, CT, ST, 0, M * NH)
I P <- inv(tri(D, {arr([0.0]*(2*MN))}, Q, KT, 0), {arr([0.0]*MN)}, CT, ST, 0, MN)
I EX1 <- ex(0 - 1)
'''+''.join(f'I x{q} <- X[{q}]\nI p{q} <- P[{q}]\n' for q in range(MN))
    v,_=LG.launch('tr_psi',L+src,3.9e6); print('EX1',v['EX1'],'x(6,16)',v[f'x{6*64+16}'],'p(6,16)',v[f'p{6*64+16}'])
else:
    v=dict(re.findall(r'^(\w+) = (\S+)$',open('tr_psi.out').read(),re.M))
    X=rd(v,'x',MN)+[0.0]*MN; P=rd(v,'p',MN)
    src=f'''I X <- {arr(X)}
I P <- {arr(P)}
I GAM <- gam(X, 0, 0)
I AXW <- axmax(X, 0, 0)
I UZAX <- (at(P, 0, 1, 16) - at(P, 0, 0 - 1, 16)) / (2 * H) / sv(0)
I C0 <- zc(X, 0, 0, 0, MN)
I ZB0 <- C0[0] / C0[1]
I R <- rhs(X, P, gq(X, Z1, 0), Y, 0, MN)
I N <- ax2(X, R, DT, Y, 0, MN)
I C1 <- zc(N, 0, 0, 0, MN)
I ZB1 <- C1[0] / C1[1]
I U <- (ZB1 - ZB0) / DT
I UG <- U / GAM
'''
    v2,_=LG.launch('tr_stage',L+src,2.5e6); print({k:v2[k] for k in ('GAM','AXW','UZAX','ZB0','ZB1','U','UG')})

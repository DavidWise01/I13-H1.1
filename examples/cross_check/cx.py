"""cross_check v0: Heun's exact factor F = 1 + z + z^2/2 (z = nu DT lambda) on a diffusion eigenmode, in both solvers.
Usage: cx.py ns8 | ns16 | ns8kb   (2D solver, Taylor-Green, one Heun step)
       cx.py sw | swkb            (swirl solver, lowest radial eigenvector x sin(2 pi j/NZ), one Heun step, psi held at 0)"""
import sys
sys.path.insert(0,'../navier_stokes'); sys.path.insert(0,'../ring_wide'); sys.path.insert(0,'../machina')
import ns, wide
from launch import Ledger
LG=Ledger('cx_ledger.json',36.0e6,1.0e6)
job=sys.argv[1]
if job.startswith('ns'):
    N=16 if job=='ns16' else 8; NN=N*N; nu_true=0.1; nu_prog=0.101 if job.endswith('kb') else 0.1
    z=ns.zarr
    src=ns.lib(N,nu_prog,0.05,'arakawa')+f'''I CS <- ctab({z(N)}, 0)
I SN <- stab({z(N)}, 0)
I LI <- linv(CS, {z(NN)}, 0)
I Z1 <- {z(NN)}
I Z2 <- {z(2*NN)}
I G <- gtg(CS, SN, {z(NN)}, 0)
I W1 <- heun(G, CS, SN, LI, Z1, Z2)
I A0 <- dot(G, G, 0, 0)
I A1 <- dot(W1, G, 0, 0)
I RAT <- A1 / A0
I S1 <- sinr(H / 2)
I LAM <- 0 - 8 / (H * H) * S1 * S1
I NUT <- {nu_true}
I ZZ <- NUT * DT * LAM
I F <- 1 + ZZ + ZZ * ZZ / 2
I MISS <- RAT - F
I MABS <- MISS
if MISS < 0 {{ MABS <- 0 - MISS }}
'''
    v,_=LG.launch('cx_'+job,src,{8:0.9e6,16:3.3e6}[N]); print({k:v[k] for k in ('LAM','F','RAT','MISS','MABS')})
else:
    nu_prog=0.0101 if job=='swkb' else 0.01; M=15; NZ=64; MN=M*NZ; z=wide.zarr
    src=wide.lib(M,NZ,nu_prog,0.0166,lim='minmod')+f'''I EPS <- 0.00000001
I NUT <- 0.01
def tfw(I B, I T, I i) {{ if i >= M {{ -> T }} I a <- 0  if i > 0 {{ a <- ca(i) }} I c <- 0  if i < M - 1 {{ c <- cc(i) }}
  I d <- 0 - ca(i) - cc(i)  I cpp <- 0  I dpp <- 0  if i > 0 {{ cpp <- T[i - 1]  dpp <- T[M + i - 1] }}
  I m <- d - a * cpp  T[i] <- c / m  T[M + i] <- (B[i] - a * dpp) / m -> tfw(B, T, i + 1) }}
def tbk(I T, I X, I i) {{ if i < 0 {{ -> X }} I nx <- 0  if i < M - 1 {{ nx <- X[i + 1] }} X[i] <- T[M + i] - T[i] * nx -> tbk(T, X, i - 1) }}
def tsol(I B, I Z2M, I ZM) {{ -> tbk(tfw(B, Z2M, 0), ZM, M - 1) }}
def tnrm(I X, I k, I m) {{ if k >= M {{ -> m }} -> tnrm(X, k + 1, mx(m, ab(X[k]))) }}
def tscl(I X, I c, I k) {{ if k >= M {{ -> X }} X[k] <- X[k] * c -> tscl(X, c, k + 1) }}
def iit(I V, I n, I Z2M, I ZM) {{ if n >= 80 {{ -> V }} I Yv <- tsol(V, Z2M, ZM)  I m <- tnrm(Yv, 0, 0) -> iit(tscl(Yv, 1 / m, 0), n + 1, Z2M, ZM) }}
def tav(I V, I i) {{ I lo <- 0  if i > 0 {{ lo <- V[i - 1] }} I hi <- 0  if i < M - 1 {{ hi <- V[i + 1] }} -> ca(i) * lo + cc(i) * hi - (ca(i) + cc(i)) * V[i] }}
def targ(I V, I k, I b, I m) {{ if k >= M {{ -> b }} if ab(V[k]) > m {{ -> targ(V, k + 1, k, ab(V[k])) }} -> targ(V, k + 1, b, m) }}
def tres(I V, I l, I k, I m) {{ if k >= M {{ -> m }} -> tres(V, l, k + 1, mx(m, ab(tav(V, k) - l * V[k]))) }}
def snh(I x2, I k, I n) {{ if k >= n {{ -> 1 }} -> 1 - x2 / ((2 * k) * (2 * k + 1)) * snh(x2, k + 1, n) }}
def snz(I t) {{ I x <- t  if x > PI {{ x <- x - 2 * PI }} -> x * snh(x * x, 1, 30) }}
def mkg(I V, I X, I k) {{ if k >= MN {{ -> X }} I i <- (k - k % NZ) / NZ  I j <- k % NZ  X[MN + k] <- EPS * V[i] * snz(2 * PI * j / NZ) -> mkg(V, X, k + 1) }}
def gmax(I X, I k, I m) {{ if k >= MN {{ -> m }} -> gmax(X, k + 1, mx(m, ab(X[MN + k]))) }}
def gmiss(I A, I B, I f, I k, I m) {{ if k >= MN {{ -> m }} -> gmiss(A, B, f, k + 1, mx(m, ab(A[MN + k] - f * B[MN + k]))) }}
I V0 <- {z(M)}
I V0[0] <- 1
'''
    src=src.replace("I V0[0] <- 1\n","")+f'''def ones(I V, I k) {{ if k >= M {{ -> V }} V[k] <- 1 -> ones(V, k + 1) }}
I V <- iit(ones(V0, 0), 0, {z(2*M)}, {z(M)})
I IM <- targ(V, 0, 0, 0)
I LS <- tav(V, IM) / V[IM]
I RES <- tres(V, LS, 0, 0) / tnrm(V, 0, 0)
I S1 <- snz(PI / NZ)
I LZ <- 0 - 4 / (H * H) * S1 * S1
I ZZ <- NUT * DT * (LS + LZ)
I F <- 1 + ZZ + ZZ * ZZ / 2
I X0 <- mkg(V, {z(2*MN)}, 0)
I P0 <- {z(MN)}
'''
    import re
    from wide import arr,rd
    A=src+'''I R1 <- rhs(X0, P0, gq(X0, Z1, 0), Y, 0, MN)
I X1 <- ax2(X0, R1, DT, Y, 0, MN)
'''+''.join(f'I r{q} <- R1[{q}]\nI x{q} <- X1[{q}]\n' for q in range(2*MN))
    vA,_=LG.launch('cx_'+job+'A',A,4.5e6); print({k:vA[k] for k in ('LS','RES','LZ','ZZ','F')})
    R1=rd(vA,'r',2*MN); X1=rd(vA,'x',2*MN)
    B=src+f'''I R1 <- {arr(R1)}
I X1 <- {arr(X1)}
I R2 <- rhs(X1, P0, gq(X1, Z1, 0), Y, 0, MN)
I XN <- ax2(ax2(X0, R1, DT / 2, Y, 0, MN), R2, DT / 2, Y, 0, MN)
I GM <- gmax(X0, 0, 0)
I MISS <- gmiss(XN, X0, F, 0, 0) / GM
I V7 <- V[7]
'''
    vB,_=LG.launch('cx_'+job+'B',B,4.5e6); print({k:vB[k] for k in ('LS','RES','ZZ','F','GM','MISS','V7')})

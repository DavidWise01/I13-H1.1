r"""The ring melts: axisymmetric Navier-Stokes with swirl, in I-13, with a fast solver for the stream function.
 Domain: cylinder 0 <= s <= 1 (wall), z periodic with period 2; grid 16 x 32 (15 interior rows x 32 columns), h = 1/16.
 Fields: azimuthal vorticity w = omega_phi, circulation G = s u_phi; stream function psi with u_s = -psi_z/s, u_z = psi_s/s.
   E^2 psi = -s w,   E^2 = d2/ds2 - (1/s) d/ds + d2/dz2
   dw/dt = -u.grad w + u_s w / s + SG * d(G^2)/dz / s^3 + nu (w_ss + w_s/s - w/s^2 + w_zz)
   dG/dt = -u.grad G + nu (G_ss - G_s/s + G_zz)
 Walls (axis and s = 1): psi = w = G = 0. Central differences, Heun in time.
 Fast solve: DFT in z (direct, 32 points, cos/sin tables) then one tridiagonal (Thomas) solve in s per mode,
 with the modified wavenumber (2 - 2 cos(k h))/h^2, so the solve inverts the discrete operator exactly.
 Energy E = pi (sum psi w + sum G^2/s) h^2 ; dissipation eps = 2 pi nu sum (w^2 + (G_s^2 + G_z^2)/s^2) s h^2.
 SG = +1 is the physics; SG = -1 (swirl-tilting term with the wrong sign) is the known-bad."""
import subprocess,re,sys,json,os,math
sys.path.insert(0,'/home/claude/infer'); from gen import lit
I13='/home/claude/i13-h1.1/target/release/i13'
M,NZ=15,32; MN=M*NZ
def lib(nu,dt,sg):
    return f'''
I PI <- 3.141592653589793
I M <- {M}
I NZ <- {NZ}
I MN <- {MN}
I HS <- 0.0625
I HZ <- 0.0625
I NU <- {lit(nu)}
I DT <- {lit(dt)}
I SG <- {sg}
def cos_h(I x2, I k, I n) {{ if k >= n {{ -> 1 }} -> 1 - x2 / ((2 * k - 1) * (2 * k)) * cos_h(x2, k + 1, n) }}
def sin_h(I x2, I k, I n) {{ if k >= n {{ -> 1 }} -> 1 - x2 / ((2 * k) * (2 * k + 1)) * sin_h(x2, k + 1, n) }}
def red(I t) {{ if t > PI {{ -> t - 2 * PI }} -> t }}
def cosr(I t) {{ I x <- red(t)  -> cos_h(x * x, 1, 16) }}
def sinr(I t) {{ I x <- red(t)  -> x * sin_h(x * x, 1, 16) }}
def ctab(I T, I m) {{ if m >= NZ {{ -> T }} T[m] <- cosr(2 * PI * m / NZ) -> ctab(T, m + 1) }}
def stab(I T, I m) {{ if m >= NZ {{ -> T }} T[m] <- sinr(2 * PI * m / NZ) -> stab(T, m + 1) }}
def ktab(I CT, I T, I m) {{ if m >= NZ {{ -> T }} T[m] <- (2 - 2 * CT[m]) / (HZ * HZ) -> ktab(CT, T, m + 1) }}
def at(I A, I o, I i, I j) {{ if i < 0 {{ -> 0 }} if i >= M {{ -> 0 }} -> A[o + i * NZ + (j + NZ) % NZ] }}
def negsw(I W, I O, I k) {{ if k >= MN {{ -> O }} I i <- (k - k % NZ) / NZ  O[k] <- 0 - (i + 1) * HS * W[k] -> negsw(W, O, k + 1) }}
def dsum(I F, I CT, I ST, I b, I m, I j, I ar, I ai) {{ if j >= NZ {{ -> [ar, ai] }} I q <- (m * j) % NZ  I f <- F[b + j] -> dsum(F, CT, ST, b, m, j + 1, ar + f * CT[q], ai - f * ST[q]) }}
def fwd(I F, I O, I CT, I ST, I k) {{ if k >= MN {{ -> O }} I i <- (k - k % NZ) / NZ  I R <- dsum(F, CT, ST, i * NZ, k % NZ, 0, 0, 0)  O[k] <- R[0]  O[MN + k] <- R[1] -> fwd(F, O, CT, ST, k + 1) }}
def isum(I P, I CT, I ST, I b, I j, I m, I acc) {{ if m >= NZ {{ -> acc }} I q <- (m * j) % NZ -> isum(P, CT, ST, b, j, m + 1, acc + P[b + m] * CT[q] - P[MN + b + m] * ST[q]) }}
def inv(I P, I O, I CT, I ST, I k) {{ if k >= MN {{ -> O }} I i <- (k - k % NZ) / NZ  O[k] <- isum(P, CT, ST, i * NZ, k % NZ, 0, 0) / NZ -> inv(P, O, CT, ST, k + 1) }}
def thf(I D, I Q, I KT, I m, I i, I cp, I dr, I di) {{
  if i >= M {{ -> Q }}
  I s <- (i + 1) * HS
  I a <- 1 / (HS * HS) + 1 / (2 * s * HS)
  I c <- 1 / (HS * HS) - 1 / (2 * s * HS)
  I den <- 0 - 2 / (HS * HS) - KT[m] - a * cp
  I c2 <- c / den
  I r2 <- (D[i * NZ + m] - a * dr) / den
  I i2 <- (D[MN + i * NZ + m] - a * di) / den
  Q[i] <- c2  Q[M + i] <- r2  Q[2 * M + i] <- i2
  -> thf(D, Q, KT, m, i + 1, c2, r2, i2)
}}
def thb(I Q, I P, I m, I i, I xr, I xi) {{
  if i < 0 {{ -> P }}
  I r <- Q[M + i] - Q[i] * xr
  I im <- Q[2 * M + i] - Q[i] * xi
  P[i * NZ + m] <- r  P[MN + i * NZ + m] <- im
  -> thb(Q, P, m, i - 1, r, im)
}}
def tri(I D, I P, I Q, I KT, I m) {{ if m >= NZ {{ -> P }} I Q2 <- thf(D, Q, KT, m, 0, 0, 0, 0) -> tri(D, thb(Q2, P, m, M - 1, 0, 0), Q, KT, m + 1) }}
def solve(I F, I CT, I ST, I KT, I Z1, I Z2, I Q) {{ -> inv(tri(fwd(F, Z2, CT, ST, 0), Z2, Q, KT, 0), Z1, CT, ST, 0) }}
def pois(I X, I CT, I ST, I KT, I Z1, I Z2, I Q) {{ -> solve(negsw(X, Z1, 0), CT, ST, KT, Z1, Z2, Q) }}
def ds(I A, I o, I i, I j) {{ -> (at(A, o, i + 1, j) - at(A, o, i - 1, j)) / (2 * HS) }}
def dss(I A, I o, I i, I j) {{ -> (at(A, o, i + 1, j) - 2 * at(A, o, i, j) + at(A, o, i - 1, j)) / (HS * HS) }}
def dz(I A, I o, I i, I j) {{ -> (at(A, o, i, j + 1) - at(A, o, i, j - 1)) / (2 * HZ) }}
def dzz(I A, I o, I i, I j) {{ -> (at(A, o, i, j + 1) - 2 * at(A, o, i, j) + at(A, o, i, j - 1)) / (HZ * HZ) }}
def e2(I A, I i, I j) {{ -> dss(A, 0, i, j) - ds(A, 0, i, j) / ((i + 1) * HS) + dzz(A, 0, i, j) }}
def rhs(I X, I P, I O, I k) {{
  if k >= MN {{ -> O }}
  I i <- (k - k % NZ) / NZ  I j <- k % NZ  I s <- (i + 1) * HS
  I us <- 0 - dz(P, 0, i, j) / s  I uz <- ds(P, 0, i, j) / s
  I gp <- at(X, MN, i, j + 1)  I gm <- at(X, MN, i, j - 1)
  I wsd <- ds(X, 0, i, j)
  O[k] <- 0 - us * wsd - uz * dz(X, 0, i, j) + us * X[k] / s + SG * (gp * gp - gm * gm) / (2 * HZ) / (s * s * s) + NU * (dss(X, 0, i, j) + wsd / s - X[k] / (s * s) + dzz(X, 0, i, j))
  I gsd <- ds(X, MN, i, j)
  O[MN + k] <- 0 - us * gsd - uz * dz(X, MN, i, j) + NU * (dss(X, MN, i, j) - gsd / s + dzz(X, MN, i, j))
  -> rhs(X, P, O, k + 1)
}}
def axpy(I A, I B, I c, I O, I k) {{ if k >= 2 * MN {{ -> O }} O[k] <- A[k] + c * B[k] -> axpy(A, B, c, O, k + 1) }}
def heun(I X, I CT, I ST, I KT, I Z1, I Z2, I Q, I Y) {{
  I R1 <- rhs(X, pois(X, CT, ST, KT, Z1, Z2, Q), Y, 0)
  I X1 <- axpy(X, R1, DT, Y, 0)
  I R2 <- rhs(X1, pois(X1, CT, ST, KT, Z1, Z2, Q), Y, 0)
  -> axpy(axpy(X, R1, DT / 2, Y, 0), R2, DT / 2, Y, 0)
}}
def steps(I X, I CT, I ST, I KT, I Z1, I Z2, I Q, I Y, I n) {{ if n <= 0 {{ -> X }} -> steps(heun(X, CT, ST, KT, Z1, Z2, Q, Y), CT, ST, KT, Z1, Z2, Q, Y, n - 1) }}
def esum(I X, I P, I k, I acc) {{ if k >= MN {{ -> acc }} I i <- (k - k % NZ) / NZ -> esum(X, P, k + 1, acc + P[k] * X[k] + X[MN + k] * X[MN + k] / ((i + 1) * HS)) }}
def dsum2(I X, I k, I acc) {{ if k >= MN {{ -> acc }} I i <- (k - k % NZ) / NZ  I j <- k % NZ  I s <- (i + 1) * HS  I a <- ds(X, MN, i, j)  I b <- dz(X, MN, i, j)
  -> dsum2(X, k + 1, acc + (X[k] * X[k] + (a * a + b * b) / (s * s)) * s) }}
def zc(I X, I k, I a, I b) {{ if k >= MN {{ -> a / b }} I i <- (k - k % NZ) / NZ  I s <- (i + 1) * HS  I q <- X[k] * s * s -> zc(X, k + 1, a + (k % NZ) * HZ * q, b + q) }}
def rres(I P, I F, I k, I acc) {{ if k >= MN {{ -> acc }} I i <- (k - k % NZ) / NZ  I d <- e2(P, i, k % NZ) - F[k]  if d < 0 {{ d <- 0 - d }} if d > acc {{ -> rres(P, F, k + 1, d) }} -> rres(P, F, k + 1, acc) }}
def mxa(I A, I k, I acc) {{ if k >= MN {{ -> acc }} I d <- A[k] if d < 0 {{ d <- 0 - d }} if d > acc {{ -> mxa(A, k + 1, d) }} -> mxa(A, k + 1, acc) }}
I CT <- ctab({zarr(NZ)}, 0)
I ST <- stab({zarr(NZ)}, 0)
I KT <- ktab(CT, {zarr(NZ)}, 0)
I Z1 <- {zarr(MN)}
I Z2 <- {zarr(2*MN)}
I Q <- {zarr(3*M)}
I Y <- {zarr(2*MN)}
'''
def zarr(n): return '['+', '.join(['0']*n)+']'
def run(src):
    fn=f'/tmp/claude-0/melt_{os.getpid()}.i13'; open(fn,'w').write(src); r=subprocess.run([I13,'run',fn],capture_output=True,text=True)
    if 'RUN OK' not in r.stdout: raise RuntimeError(r.stdout[-900:]+r.stderr[-900:])
    return dict(re.findall(r'^(\w+) = (\S+)$',r.stdout,re.M)),int(re.search(r'(\d+) step',r.stdout).group(1))
def outs(name,n): return ''.join(f'I {name}{q} <- R[{q}]\n' for q in range(n))
def arr(X): return '['+', '.join(lit(x) for x in X)+']'
DIAG='''I P <- pois(X, CT, ST, KT, Z1, Z2, Q)
I E <- PI * esum(X, P, 0, 0) * HS * HZ
I EPS <- 2 * PI * NU * dsum2(X, 0, 0) * HS * HZ
I ZC <- zc(X, 0, 0, 0)
'''
# initial fields, built in I-13
INIT_BEL='''
I AL <- 3.831705970207512
I KZ <- PI
I LAM <- sqrtz(AL * AL + KZ * KZ)
I AMP <- 0.5
def bj(I x, I m, I t, I acc) { if m >= 30 { -> acc } I t2 <- t * (0 - x * x / 4) / ((m + 1) * (m + 2)) -> bj(x, m + 1, t2, acc + t2) }
def J1(I x) { -> bj(x, 0, x / 2, x / 2) }
def ib(I X, I k) { if k >= MN { -> X } I i <- (k - k % NZ) / NZ  I s <- (i + 1) * HS  I p <- AMP * s * J1(AL * s) * CT[k % NZ]
  X[k] <- LAM * LAM * p / s  X[MN + k] <- LAM * p -> ib(X, k + 1) }
I X <- ib(Y, 0)
'''
SQ='''def newton(I x, I y, I i) { if i >= 8 { -> y } -> newton(x, (y + x / y) / 2, i + 1) }
def scale(I y, I k) { if k == 0 { -> y } if k > 0 { -> scale(y * 2, k - 1) } -> scale(y / 2, k + 1) }
def sq4(I x, I k) { if x < 1 { -> sq4(x * 4, k - 1) } if x >= 4 { -> sq4(x / 4, k + 1) } -> scale(newton(x, 1.5, 0), k) }
def sqrtz(I x) { if x <= 0 { -> 0 } -> sq4(x, 0) }
'''
def INIT_RING(K,a=0.6,z0=1.0):
    g = ('I C <- 7.5\ndef g(I r) { -> 0.75 * (1 - r * r) }' if K==0 else
         'def j1(I x) { if x < 0.3 { I x2 <- x * x  -> x / 3 - x * x2 / 30 + x * x2 * x2 / 840 - x * x2 * x2 * x2 / 45360 } -> sinr(x) / (x * x) - cosr(x) / x }\n'
         'I C <- 0.75 * KK * KK / (KK / (3 * j1(KK)) - 1)\ndef g(I r) { -> (C / (KK * KK)) * ((j1(KK * r) / (KK * r)) / (j1(KK) / KK) - 1) }')
    return f'''
I KK <- {lit(K)}
I RA <- {lit(a)}
I Z0 <- {lit(z0)}
{g}
def ir(I X, I k) {{ if k >= MN {{ -> X }} I i <- (k - k % NZ) / NZ  I sp <- (i + 1) * HS / RA  I zp <- ((k % NZ) * HZ - Z0) / RA  I r <- sqrtz(sp * sp + zp * zp)
  if r >= 1 {{ X[k] <- 0  X[MN + k] <- 0 -> ir(X, k + 1) }}
  I p <- sp * sp * g(r)
  X[k] <- (KK * KK * p + C * sp * sp) / sp / RA  X[MN + k] <- RA * KK * p -> ir(X, k + 1) }}
I X <- ir(Y, 0)
'''
def simulate(nu,dt,nsteps,per,init,sg=1,tag=''):
    L=lib(nu,dt,sg)+SQ; vm=0
    v,s=run(L+init+'I R <- X\n'+DIAG+outs('x',2*MN)); vm+=s
    X=[float(v[f'x{q}']) for q in range(2*MN)]; hist=[(0,float(v['E']),float(v['EPS']),float(v['ZC']))]; X0=X[:]
    n=0
    while n<nsteps:
        k=min(per,nsteps-n)
        v,s=run(L+f'I X0 <- {arr(X)}\nI X <- steps(X0, CT, ST, KT, Z1, Z2, Q, Y, {k})\nI R <- X\n'+DIAG+outs('x',2*MN)); vm+=s
        X=[float(v[f'x{q}']) for q in range(2*MN)]; n+=k; hist.append((n,float(v['E']),float(v['EPS']),float(v['ZC'])))
        print(tag,n,hist[-1][1:],s,flush=True)
        if not all(math.isfinite(x) for x in X) or abs(hist[-1][1])>1e6: break
    return dict(h=hist,vm=vm,X0=X0,X=X)
def poisson_check(bad=False):
    """Solve E^2 psi = F for a smooth F, then apply the 5-point E^2 back: residual must sit at rounding.
       Known-bad: the same solve with the -(1/s) d/ds term dropped from the tridiagonal (a Cartesian Laplacian)."""
    L=lib(0,0,1)
    if bad: L=L.replace('+ 1 / (2 * s * HS)\n','\n').replace('- 1 / (2 * s * HS)\n','\n')
    src=L+'''def ff(I O, I k) { if k >= MN { -> O } I i <- (k - k % NZ) / NZ  I s <- (i + 1) * HS  O[k] <- s * s * (1 - s) * (CT[k % NZ] + 0.5 * ST[(3 * k) % NZ]) -> ff(O, k + 1) }
I F <- ff(Z1, 0)
I P <- solve(F, CT, ST, KT, Z1, Z2, Q)
I RES <- rres(P, F, 0, 0)
I FM <- mxa(F, 0, 0)
'''
    v,s=run(src); return float(v['RES']),float(v['FM']),s
if __name__=='__main__':
    job=sys.argv[1]; out={}
    if job=='pois':
        out['good']=poisson_check(False); out['bad']=poisson_check(True); print(out)
    if job=='bel': out=simulate(0.01,0.02,40,1,INIT_BEL,1,'bel')
    if job=='belbad': out=simulate(0.01,0.02,40,1,INIT_BEL,-1,'belbad')
    if job=='hill': out=simulate(0.01,0.02,40,1,INIT_RING(0),1,'hill')
    if job=='swirl': out=simulate(0.01,0.02,40,1,INIT_RING(3),1,'swirl')
    json.dump(out,open(f'{job}.json','w'))

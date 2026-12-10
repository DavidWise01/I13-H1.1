r"""Energy-conserving axisymmetric Navier-Stokes with swirl, in I-13, in a narrow and a wide tube.
 Variables: eta = omega_phi / s and G = s u_phi; stream function psi with E^2 psi = -s^2 eta.
   eta_t = -(1/s) J(psi, eta) + (1/s) J(G, G/s^2) + nu (1/s^2) E^2(s^2 eta)
   G_t   = -(1/s) J(psi, G) + nu E^2 G
 J is Arakawa's Jacobian (average of three central forms); with all fields zero outside the interior it keeps
 sum a J(a,b) = sum b J(a,b) = 0 and J(a,b) = -J(b,a). E^2 is discretized in conservative form,
 s [ d/ds ((1/s) d/ds) ] with s at half-points, so (1/s) E^2 is a symmetric matrix. With these two choices:
   E = pi h^2 sum (psi s eta + G^2 / s)  obeys  dE/dt = -D  exactly on the grid, where
   D = 2 pi nu h^2 [ sum s^3 eta^2 + sum_faces (dG)^2 / (s_face h^2) + sum (dzG)^2 / (s h^2) ].
 The swirl-to-roll exchange cancels only because the tilting term is written as J(G, G/s^2): the adjoint of
 the swirl advection. Known-bad: swirl advection with the plain central form J++ instead of Arakawa's.
 Poisson: real DFT in z (modes 0..NZ/2, direct sums), one tridiagonal (Thomas) solve in s per mode."""
import subprocess,re,sys,json,os,math
sys.path.insert(0,'/home/claude/infer'); from gen import lit
I13='/home/claude/i13-h1.1/target/release/i13'
def zarr(n): return '['+', '.join(['0']*n)+']'
def arr(X): return '['+', '.join(lit(x) for x in X)+']'
def lib(M,NZ,nu,dt,bad=False,lim='central'):
    if lim not in ('central','minmod'): raise ValueError(f"lim must be 'central' or 'minmod', got {lim!r}")
    if lim=='minmod' and bad: raise ValueError("lim='minmod' with bad=True has no meaning (bad swaps the central Jacobian)")
    if lim=='minmod': return _lib(M,NZ,nu,dt,False).replace(_GCENT,_GMM)+_MMDEFS
    return _lib(M,NZ,nu,dt,bad)
def _lib(M,NZ,nu,dt,bad=False):
    MN=M*NZ; NH=NZ//2+1
    jsw='jpp(P, 0, X, MN, i, j)' if bad else 'ja(P, 0, X, MN, i, j)'
    return f'''
I PI <- 3.141592653589793
I M <- {M}
I NZ <- {NZ}
I NH <- {NH}
I MN <- {MN}
I H <- 0.0625
I NU <- {lit(nu)}
I DT <- {lit(dt)}
def cos_h(I x2, I k, I n) {{ if k >= n {{ -> 1 }} -> 1 - x2 / ((2 * k - 1) * (2 * k)) * cos_h(x2, k + 1, n) }}
def sin_h(I x2, I k, I n) {{ if k >= n {{ -> 1 }} -> 1 - x2 / ((2 * k) * (2 * k + 1)) * sin_h(x2, k + 1, n) }}
def red(I t) {{ if t > PI {{ -> t - 2 * PI }} -> t }}
def cosr(I t) {{ I x <- red(t)  -> cos_h(x * x, 1, 16) }}
def sinr(I t) {{ I x <- red(t)  -> x * sin_h(x * x, 1, 16) }}
def ctab(I T, I m) {{ if m >= NZ {{ -> T }} T[m] <- cosr(2 * PI * m / NZ) -> ctab(T, m + 1) }}
def stab(I T, I m) {{ if m >= NZ {{ -> T }} T[m] <- sinr(2 * PI * m / NZ) -> stab(T, m + 1) }}
def ktab(I CT, I T, I m) {{ if m >= NZ {{ -> T }} T[m] <- (2 - 2 * CT[m]) / (H * H) -> ktab(CT, T, m + 1) }}
def sv(I i) {{ -> (i + 1) * H }}
def ca(I i) {{ -> sv(i) / ((i + 0.5) * H * H * H) }}
def cc(I i) {{ -> sv(i) / ((i + 1.5) * H * H * H) }}
def at(I A, I o, I i, I j) {{ if i < 0 {{ -> 0 }} if i >= M {{ -> 0 }} -> A[o + i * NZ + (j + NZ) % NZ] }}
def dsum(I F, I CT, I ST, I b, I m, I j, I ar, I ai) {{ if j >= NZ {{ -> [ar, ai] }} I q <- (m * j) % NZ  I f <- F[b + j] -> dsum(F, CT, ST, b, m, j + 1, ar + f * CT[q], ai - f * ST[q]) }}
def fwd(I F, I O, I CT, I ST, I k, I ke) {{ if k >= ke {{ -> O }} I i <- (k - k % NH) / NH  I R <- dsum(F, CT, ST, i * NZ, k % NH, 0, 0, 0)  O[k] <- R[0]  O[MN + k] <- R[1] -> fwd(F, O, CT, ST, k + 1, ke) }}
def isum(I P, I CT, I ST, I b, I j, I m, I acc) {{ if m >= NH {{ -> acc }} I q <- (m * j) % NZ  I w <- 2  if m == 0 {{ w <- 1 }} if m == NH - 1 {{ w <- 1 }}
  -> isum(P, CT, ST, b, j, m + 1, acc + w * (P[b + m] * CT[q] - P[MN + b + m] * ST[q])) }}
def inv(I P, I O, I CT, I ST, I k, I ke) {{ if k >= ke {{ -> O }} I i <- (k - k % NZ) / NZ  O[k] <- isum(P, CT, ST, i * NH, k % NZ, 0, 0) / NZ -> inv(P, O, CT, ST, k + 1, ke) }}
def thf(I D, I Q, I KT, I m, I i, I cp, I dr, I di) {{
  if i >= M {{ -> Q }}
  I a <- ca(i)  I c <- cc(i)
  I den <- 0 - a - c - KT[m] - a * cp
  I c2 <- c / den  I r2 <- (D[i * NH + m] - a * dr) / den  I i2 <- (D[MN + i * NH + m] - a * di) / den
  Q[i] <- c2  Q[M + i] <- r2  Q[2 * M + i] <- i2
  -> thf(D, Q, KT, m, i + 1, c2, r2, i2)
}}
def thb(I Q, I P, I m, I i, I xr, I xi) {{ if i < 0 {{ -> P }} I r <- Q[M + i] - Q[i] * xr  I im <- Q[2 * M + i] - Q[i] * xi
  P[i * NH + m] <- r  P[MN + i * NH + m] <- im -> thb(Q, P, m, i - 1, r, im) }}
def tri(I D, I P, I Q, I KT, I m) {{ if m >= NH {{ -> P }} I Q2 <- thf(D, Q, KT, m, 0, 0, 0, 0) -> tri(D, thb(Q2, P, m, M - 1, 0, 0), Q, KT, m + 1) }}
def solve(I F, I CT, I ST, I KT, I Z1, I Z2, I Q) {{ -> inv(tri(fwd(F, Z2, CT, ST, 0, M * NH), Z2, Q, KT, 0), Z1, CT, ST, 0, MN) }}
def src(I X, I O, I k) {{ if k >= MN {{ -> O }} I s <- sv((k - k % NZ) / NZ)  O[k] <- 0 - s * s * X[k] -> src(X, O, k + 1) }}
def e2(I A, I o, I i, I j) {{ I a <- ca(i)  I c <- cc(i)  I x <- at(A, o, i, j)
  -> a * at(A, o, i - 1, j) + c * at(A, o, i + 1, j) - (a + c) * x + (at(A, o, i, j + 1) - 2 * x + at(A, o, i, j - 1)) / (H * H) }}
def q2(I A, I i, I j) {{ -> at(A, 0, i, j) * sv(i) * sv(i) }}
def e2w(I A, I i, I j) {{ I a <- ca(i)  I c <- cc(i)  I x <- q2(A, i, j)
  -> a * q2(A, i - 1, j) + c * q2(A, i + 1, j) - (a + c) * x + (q2(A, i, j + 1) - 2 * x + q2(A, i, j - 1)) / (H * H) }}
def jpp(I P, I p, I W, I w, I i, I j) {{ -> ((at(P, p, i + 1, j) - at(P, p, i - 1, j)) * (at(W, w, i, j + 1) - at(W, w, i, j - 1)) - (at(P, p, i, j + 1) - at(P, p, i, j - 1)) * (at(W, w, i + 1, j) - at(W, w, i - 1, j))) / (4 * H * H) }}
def jpx(I P, I p, I W, I w, I i, I j) {{ -> (at(P, p, i + 1, j) * (at(W, w, i + 1, j + 1) - at(W, w, i + 1, j - 1)) - at(P, p, i - 1, j) * (at(W, w, i - 1, j + 1) - at(W, w, i - 1, j - 1)) - at(P, p, i, j + 1) * (at(W, w, i + 1, j + 1) - at(W, w, i - 1, j + 1)) + at(P, p, i, j - 1) * (at(W, w, i + 1, j - 1) - at(W, w, i - 1, j - 1))) / (4 * H * H) }}
def jxp(I P, I p, I W, I w, I i, I j) {{ -> (at(W, w, i, j + 1) * (at(P, p, i + 1, j + 1) - at(P, p, i - 1, j + 1)) - at(W, w, i, j - 1) * (at(P, p, i + 1, j - 1) - at(P, p, i - 1, j - 1)) - at(W, w, i + 1, j) * (at(P, p, i + 1, j + 1) - at(P, p, i + 1, j - 1)) + at(W, w, i - 1, j) * (at(P, p, i - 1, j + 1) - at(P, p, i - 1, j - 1))) / (4 * H * H) }}
def ja(I P, I p, I W, I w, I i, I j) {{ -> (jpp(P, p, W, w, i, j) + jpx(P, p, W, w, i, j) + jxp(P, p, W, w, i, j)) / 3 }}
def gq(I X, I O, I k) {{ if k >= MN {{ -> O }} I s <- sv((k - k % NZ) / NZ)  O[k] <- X[MN + k] / (s * s) -> gq(X, O, k + 1) }}
def rhs(I X, I P, I GQ, I O, I k, I ke) {{
  if k >= ke {{ -> O }}
  I i <- (k - k % NZ) / NZ  I j <- k % NZ  I s <- sv(i)
  O[k] <- (0 - ja(P, 0, X, 0, i, j) + ja(X, MN, GQ, 0, i, j)) / s + NU * e2w(X, i, j) / (s * s)
  O[MN + k] <- 0 - {jsw} / s + NU * e2(X, MN, i, j)
  -> rhs(X, P, GQ, O, k + 1, ke)
}}
def ax2(I A, I B, I c, I O, I k, I ke) {{ if k >= ke {{ -> O }} O[k] <- A[k] + c * B[k]  O[MN + k] <- A[MN + k] + c * B[MN + k] -> ax2(A, B, c, O, k + 1, ke) }}
def esum(I X, I P, I k, I acc, I ke) {{ if k >= ke {{ -> acc }} I s <- sv((k - k % NZ) / NZ) -> esum(X, P, k + 1, acc + P[k] * s * X[k] + X[MN + k] * X[MN + k] / s, ke) }}
def psum(I X, I P, I R, I k, I acc, I ke) {{ if k >= ke {{ -> acc }} I s <- sv((k - k % NZ) / NZ) -> psum(X, P, R, k + 1, acc + P[k] * s * R[k] + X[MN + k] * R[MN + k] / s, ke) }}
def dsm(I X, I k, I acc, I ke) {{ if k >= ke {{ -> acc }} I i <- (k - k % NZ) / NZ  I j <- k % NZ  I s <- sv(i)  I g <- at(X, MN, i, j)
  I df <- at(X, MN, i + 1, j) - g  I dz <- at(X, MN, i, j + 1) - g  I e <- X[k]
  I t <- s * s * s * e * e + df * df / ((i + 1.5) * H * H * H) + dz * dz / (s * H * H)
  if i == 0 {{ t <- t + g * g / (0.5 * H * H * H) }}
  -> dsm(X, k + 1, acc + t, ke) }}
def zc(I X, I k, I a, I b, I ke) {{ if k >= ke {{ -> [a, b] }} I s <- sv((k - k % NZ) / NZ)  I q <- X[k] * s * s * s -> zc(X, k + 1, a + (k % NZ) * H * q, b + q, ke) }}
I CT <- ctab({zarr(NZ)}, 0)
I ST <- stab({zarr(NZ)}, 0)
I KT <- ktab(CT, {zarr(NZ)}, 0)
I Z1 <- {zarr(MN)}
I Z2 <- {zarr(2*MN)}
I Q <- {zarr(3*M)}
I Y <- {zarr(2*MN)}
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
def ir(I X, I k) {{ if k >= MN {{ -> X }} I i <- (k - k % NZ) / NZ  I sp <- sv(i) / RA  I zp <- ((k % NZ) * H - Z0) / RA  I r <- sqrtz(sp * sp + zp * zp)
  if r >= 1 {{ X[k] <- 0  X[MN + k] <- 0 -> ir(X, k + 1) }}
  I p <- sp * sp * g(r)
  X[k] <- (KK * KK * p + C * sp * sp) / sp / RA / sv(i)  X[MN + k] <- RA * KK * p -> ir(X, k + 1) }}
I X <- ir(Y, 0)
'''
def run(src):
    fn=f'/tmp/claude-0/wide_{os.getpid()}.i13'; open(fn,'w').write(src); r=subprocess.run([I13,'run',fn],capture_output=True,text=True)
    if 'RUN OK' not in r.stdout: raise RuntimeError(r.stdout[-900:]+r.stderr[-900:])
    return dict(re.findall(r'^(\w+) = (\S+)$',r.stdout,re.M)),int(re.search(r'(\d+) step',r.stdout).group(1))
def outs(name,arrname,n): return ''.join(f'I {name}{q} <- {arrname}[{q}]\n' for q in range(n))

def rd(v,name,n): return [float(v[f'{name}{q}']) for q in range(n)]
# minmod MUSCL for G's advection (wide_limiter v0, 2026-12-10; from upwind_order v0+7/v0+8): u from centred differences of psi,
# slopes limited per direction, face values taken upwind by the sign of u. Off unless lib(..., lim='minmod').
_GCENT='O[MN + k] <- 0 - ja(P, 0, X, MN, i, j) / s + NU * e2(X, MN, i, j)'
_GMM='O[MN + k] <- madv(X, P, i, j, s) + NU * e2(X, MN, i, j)'
_MMDEFS='''def mx(I a, I b) { if a > b { -> a } -> b }
def mn(I a, I b) { if a < b { -> a } -> b }
def ab(I x) { if x < 0 { -> 0 - x } -> x }
def mm(I a, I b) { if a * b <= 0 { -> 0 } if ab(a) < ab(b) { -> a } -> b }
def g(I A, I i, I j) { -> at(A, MN, i, j) }
def sls(I A, I i, I j) { -> mm((g(A, i, j) - g(A, i - 1, j)) / H, (g(A, i + 1, j) - g(A, i, j)) / H) }
def slz(I A, I i, I j) { -> mm((g(A, i, j) - g(A, i, j - 1)) / H, (g(A, i, j + 1) - g(A, i, j)) / H) }
def gxs(I A, I u, I i, I j) { if u > 0 { -> ((g(A, i, j) + sls(A, i, j) * H / 2) - (g(A, i - 1, j) + sls(A, i - 1, j) * H / 2)) / H }
  -> ((g(A, i + 1, j) - sls(A, i + 1, j) * H / 2) - (g(A, i, j) - sls(A, i, j) * H / 2)) / H }
def gxz(I A, I u, I i, I j) { if u > 0 { -> ((g(A, i, j) + slz(A, i, j) * H / 2) - (g(A, i, j - 1) + slz(A, i, j - 1) * H / 2)) / H }
  -> ((g(A, i, j + 1) - slz(A, i, j + 1) * H / 2) - (g(A, i, j) - slz(A, i, j) * H / 2)) / H }
def madv(I X, I P, I i, I j, I s) {
  I uz <- (at(P, 0, i + 1, j) - at(P, 0, i - 1, j)) / (2 * H) / s  I us <- 0 - (at(P, 0, i, j + 1) - at(P, 0, i, j - 1)) / (2 * H) / s
  -> 0 - (us * gxs(X, us, i, j) + uz * gxz(X, uz, i, j)) }
def marg(I P, I k, I m) { if k >= MN { -> m } I i <- (k - k % NZ) / NZ  I j <- k % NZ  I s <- sv(i)
  I uz <- (at(P, 0, i + 1, j) - at(P, 0, i - 1, j)) / (2 * H) / s  I us <- 0 - (at(P, 0, i, j + 1) - at(P, 0, i, j - 1)) / (2 * H) / s
  -> marg(P, k + 1, mn(m, 1 - 1.5 * (ab(us) + ab(uz)) * DT / H - NU * DT * (ca(i) + cc(i) + 2 / (H * H)))) }
'''
class Sim:
    def __init__(s,M,NZ,nu,dt,bad=False,nsl=1,lim='central'):
        s.M,s.NZ,s.MN,s.NH=M,NZ,M*NZ,NZ//2+1; s.L=lib(M,NZ,nu,dt,bad,lim)+SQ; s.vm=0; s.nsl=nsl; s.peak=0; s.lim=lim; s.margins=[]  # margins: minmod mode's worst-node positivity margin per stage (>= 0 guarantees no new negatives; wide_limiter v0+2)
    def go(s,src):
        v,n=run(s.L+src); s.vm+=n; s.peak=max(s.peak,n); return v
    def psi(s,Xs):
        MN,NH,M=s.MN,s.NH,s.M
        v=s.go(f'I X <- {arr(Xs)}\nI D <- fwd(src(X, Z1, 0), Z2, CT, ST, 0, M * NH)\n'+outs('d','D',2*MN))
        D=rd(v,'d',2*MN)
        v=s.go(f'I D <- {arr(D)}\nI P <- inv(tri(D, Z2, Q, KT, 0), Z1, CT, ST, 0, MN)\n'+outs('p','P',MN))
        return rd(v,'p',MN)
    def stage(s,Xs,mode,X=None,R1=None):
        """mode A: R1 = F(Xs), X1 = Xs + dt R1, plus diagnostics. mode B: XN = X + dt/2 (R1 + F(Xs))."""
        MN=s.MN; P=s.psi(Xs); bounds=[round(MN*q/s.nsl) for q in range(s.nsl+1)]
        R=[0.0]*(2*MN); N=[0.0]*(2*MN); parts=[]
        for a,b in zip(bounds,bounds[1:]):
            src=f'I X <- {arr(Xs)}\nI P <- {arr(P)}\nI R <- rhs(X, P, gq(X, Z1, 0), Y, {a}, {b})\n'
            if mode=='A':
                src+=f'I N <- ax2(X, R, DT, Y, {a}, {b})\nI E <- esum(X, P, {a}, 0, {b})\nI POW <- psum(X, P, R, {a}, 0, {b})\nI DIS <- dsm(X, {a}, 0, {b})\nI ZZ <- zc(X, {a}, 0, 0, {b})\nI ZA <- ZZ[0]\nI ZB <- ZZ[1]\n'
            else:
                src+=f'I X0 <- {arr(X)}\nI R1 <- {arr(R1)}\nI N <- ax2(ax2(X0, R1, DT / 2, Y, {a}, {b}), R, DT / 2, Y, {a}, {b})\n'
            if s.lim=='minmod' and a==0: src+='I MARG <- marg(P, 0, 1000000)\n'
            idx=list(range(a,b))+list(range(MN+a,MN+b))
            src+=''.join(f'I r{q} <- R[{q}]\nI n{q} <- N[{q}]\n' for q in idx)
            v=s.go(src)
            for q in idx: R[q]=float(v[f'r{q}']); N[q]=float(v[f'n{q}'])
            if s.lim=='minmod' and a==0: s.margins.append(float(v['MARG']))
            if mode=='A': parts.append([float(v[k]) for k in ('E','POW','DIS','ZA','ZB')])
        if mode=='A':
            # reduce the partial sums in I-13
            src='\n'.join(f'I q{k}_{c} <- {lit(p[c])}' for k,p in enumerate(parts) for c in range(5))+'\n'
            for c,nm in enumerate(['E','POW','DIS','ZA','ZB']): src+=f'I S{nm} <- '+' + '.join(f'q{k}_{c}' for k in range(len(parts)))+'\n'
            src+='I E <- PI * SE * H * H\nI POW <- 2 * PI * SPOW * H * H\nI DIS <- 2 * PI * NU * SDIS * H * H\nI ZC <- SZA / SZB\n'
            v=s.go(src); return R,N,tuple(float(v[k]) for k in ('E','DIS','POW','ZC'))
        return R,N
def simulate(M,NZ,nu,dt,nsteps,init,bad=False,tag='',nsl=1):
    S=Sim(M,NZ,nu,dt,bad,nsl); MN=M*NZ
    X=rd(S.go(init+outs('x','X',2*MN)),'x',2*MN); X0=X[:]; hist=[]
    for n in range(nsteps+1):
        R1,X1,d=S.stage(X,'A'); hist.append((n,)+d); print(tag,hist[-1],S.peak,flush=True)
        if n==nsteps or not all(math.isfinite(x) for x in X1): break
        _,X=S.stage(X1,'B',X,R1)
    return dict(h=hist,vm=S.vm,peak=S.peak,X0=X0,X=X,M=M,NZ=NZ)
def power_at(M,NZ,nu,X,bad):
    S=Sim(M,NZ,nu,0.02,bad,1 if M<20 else 4); _,_,d=S.stage(X,'A'); return dict(E=d[0],DIS=d[1],POW=d[2],gap=d[2]+d[1],vm=S.vm)
def poisson_check(M,NZ):
    L=lib(M,NZ,0,0)
    v,s=run(L+'''def ff(I O, I k) { if k >= MN { -> O } I s <- sv((k - k % NZ) / NZ)  O[k] <- s * s * (M * H + H - s) * (CT[k % NZ] + 0.5 * ST[(3 * k) % NZ]) -> ff(O, k + 1) }
def rr(I P, I F, I k, I acc) { if k >= MN { -> acc } I d <- e2(P, 0, (k - k % NZ) / NZ, k % NZ) - F[k]  if d < 0 { d <- 0 - d } if d > acc { -> rr(P, F, k + 1, d) } -> rr(P, F, k + 1, acc) }
I F <- ff(Z1, 0)
I P <- solve(F, CT, ST, KT, Z1, Z2, Q)
I RES <- rr(P, F, 0, 0)
'''); return float(v['RES']),s
if __name__=='__main__':
    job=sys.argv[1]
    if job=='checks':
        out=dict(pois_n=poisson_check(15,32),pois_w=poisson_check(31,64)); print(out)
    else:
        geo={'n':(15,32,1),'w':(31,64,5)}[job[0]]; K={'h':0,'s':3}[job[1]]
        out=simulate(geo[0],geo[1],0.01,0.02,40,INIT_RING(K),False,job,geo[2])
    json.dump(out,open(f'{job}.json','w'))

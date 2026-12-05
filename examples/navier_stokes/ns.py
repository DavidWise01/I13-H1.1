r"""2D Navier-Stokes in I-13, vorticity-streamfunction form on the periodic square [0, 2 pi)^2, N x N grid:
   d omega/dt = J(psi, omega) + nu lap(omega),   lap(psi) = -omega,   u = d psi/dy, v = -d psi/dx.
 J: Arakawa's Jacobian (energy- and enstrophy-conserving); or, as the known-bad, the plain central J(++) alone.
 lap: 5-point. Poisson: exact in Fourier space, psi_hat = omega_hat / L, L = (4/h^2)(sin^2(pi kx/N) + sin^2(pi ky/N)),
 by a separable complex DFT written in I-13 (cos/sin tables by Taylor series). Time: Heun (explicit trapezoid).
 Diagnostics: energy E = (1/2) sum psi omega h^2, enstrophy Z = (1/2) sum omega^2 h^2, and the Taylor-Green amplitude
 A = sum omega g / sum g^2 with g = 2 sin x sin y."""
import subprocess,re,math,os,sys,json
sys.path.insert(0,'/home/claude/infer'); from gen import lit
I13='/home/claude/i13-h1.1/target/release/i13'
def lib(N,nu,dt,jac):
    return f'''
I N <- {N}
I NN <- {N*N}
I PI <- 3.141592653589793
I H <- 2 * PI / N
I NU <- {lit(nu)}
I DT <- {lit(dt)}
def cos_h(I x2, I k, I n) {{ if k >= n {{ -> 1 }} -> 1 - x2 / ((2 * k - 1) * (2 * k)) * cos_h(x2, k + 1, n) }}
def sin_h(I x2, I k, I n) {{ if k >= n {{ -> 1 }} -> 1 - x2 / ((2 * k) * (2 * k + 1)) * sin_h(x2, k + 1, n) }}
def red(I t) {{ if t > PI {{ -> t - 2 * PI }} -> t }}
def cosr(I t) {{ I x <- red(t)  -> cos_h(x * x, 1, 24) }}
def sinr(I t) {{ I x <- red(t)  -> x * sin_h(x * x, 1, 24) }}
def ctab(I T, I m) {{ if m >= N {{ -> T }} T[m] <- cosr(2 * PI * m / N) -> ctab(T, m + 1) }}
def stab(I T, I m) {{ if m >= N {{ -> T }} T[m] <- sinr(2 * PI * m / N) -> stab(T, m + 1) }}
def zeros(I n) {{ -> zr([0], n) }}
def zr(I A, I n) {{ -> A }}
def linv(I CS, I T, I k) {{
  if k >= NN {{ -> T }}
  I kx <- (k - k % N) / N  I ky <- k % N
  I L <- (4 / (H * H)) * ((1 - CS[kx]) / 2 + (1 - CS[ky]) / 2)
  if k == 0 {{ T[k] <- 0 -> linv(CS, T, k + 1) }}
  T[k] <- 1 / L
  -> linv(CS, T, k + 1)
}}
def ssum(I A, I CS, I SN, I b0, I st, I k, I j, I sg, I ar, I ai) {{
  if j >= N {{ -> [ar, ai] }}
  I m <- (j * k) % N  I c <- CS[m]  I s <- SN[m]  I xr <- A[b0 + j * st]  I xi <- A[NN + b0 + j * st]
  -> ssum(A, CS, SN, b0, st, k, j + 1, sg, ar + xr * c + sg * xi * s, ai + xi * c - sg * xr * s)
}}
def tr(I A, I O, I CS, I SN, I a, I k, I bs, I st, I sg) {{
  if a >= N {{ -> O }}
  if k >= N {{ -> tr(A, O, CS, SN, a + 1, 0, bs, st, sg) }}
  I R <- ssum(A, CS, SN, a * bs, st, k, 0, sg, 0, 0)
  O[a * bs + k * st] <- R[0]
  O[NN + a * bs + k * st] <- R[1]
  -> tr(A, O, CS, SN, a, k + 1, bs, st, sg)
}}
def scl(I A, I O, I LI, I k) {{ if k >= NN {{ -> O }} O[k] <- A[k] * LI[k]  O[NN + k] <- A[NN + k] * LI[k] -> scl(A, O, LI, k + 1) }}
def cpx(I W, I Z2, I k) {{ if k >= NN {{ -> Z2 }} Z2[k] <- W[k] -> cpx(W, Z2, k + 1) }}
def rea(I A, I O, I k) {{ if k >= NN {{ -> O }} O[k] <- A[k] / NN -> rea(A, O, k + 1) }}
def poisson(I W, I CS, I SN, I LI, I Z1, I Z2) {{
  I F <- tr(tr(cpx(W, Z2, 0), Z2, CS, SN, 0, 0, N, 1, 1), Z2, CS, SN, 0, 0, 1, N, 1)
  I G <- scl(F, Z2, LI, 0)
  I B <- tr(tr(G, Z2, CS, SN, 0, 0, N, 1, 0 - 1), Z2, CS, SN, 0, 0, 1, N, 0 - 1)
  -> rea(B, Z1, 0)
}}
def ix(I i, I j) {{ -> ((i + N) % N) * N + (j + N) % N }}
def jpp(I P, I W, I i, I j) {{ -> ((P[ix(i + 1, j)] - P[ix(i - 1, j)]) * (W[ix(i, j + 1)] - W[ix(i, j - 1)]) - (P[ix(i, j + 1)] - P[ix(i, j - 1)]) * (W[ix(i + 1, j)] - W[ix(i - 1, j)])) / (4 * H * H) }}
def jpx(I P, I W, I i, I j) {{ -> (P[ix(i + 1, j)] * (W[ix(i + 1, j + 1)] - W[ix(i + 1, j - 1)]) - P[ix(i - 1, j)] * (W[ix(i - 1, j + 1)] - W[ix(i - 1, j - 1)]) - P[ix(i, j + 1)] * (W[ix(i + 1, j + 1)] - W[ix(i - 1, j + 1)]) + P[ix(i, j - 1)] * (W[ix(i + 1, j - 1)] - W[ix(i - 1, j - 1)])) / (4 * H * H) }}
def jxp(I P, I W, I i, I j) {{ -> (W[ix(i, j + 1)] * (P[ix(i + 1, j + 1)] - P[ix(i - 1, j + 1)]) - W[ix(i, j - 1)] * (P[ix(i + 1, j - 1)] - P[ix(i - 1, j - 1)]) - W[ix(i + 1, j)] * (P[ix(i + 1, j + 1)] - P[ix(i + 1, j - 1)]) + W[ix(i - 1, j)] * (P[ix(i - 1, j + 1)] - P[ix(i - 1, j - 1)])) / (4 * H * H) }}
def jac(I P, I W, I i, I j) {{ {'-> (jpp(P, W, i, j) + jpx(P, W, i, j) + jxp(P, W, i, j)) / 3' if jac=='arakawa' else '-> jpp(P, W, i, j)'} }}
def lap(I W, I i, I j) {{ -> (W[ix(i + 1, j)] + W[ix(i - 1, j)] + W[ix(i, j + 1)] + W[ix(i, j - 1)] - 4 * W[ix(i, j)]) / (H * H) }}
def rhs(I P, I W, I O, I k) {{ if k >= NN {{ -> O }} I i <- (k - k % N) / N  I j <- k % N  O[k] <- jac(P, W, i, j) + NU * lap(W, i, j) -> rhs(P, W, O, k + 1) }}
def axpy(I A, I B, I c, I O, I k) {{ if k >= NN {{ -> O }} O[k] <- A[k] + c * B[k] -> axpy(A, B, c, O, k + 1) }}
def heun(I W, I CS, I SN, I LI, I Z1, I Z2) {{
  I R1 <- rhs(poisson(W, CS, SN, LI, Z1, Z2), W, Z1, 0)
  I W1 <- axpy(W, R1, DT, Z1, 0)
  I R2 <- rhs(poisson(W1, CS, SN, LI, Z1, Z2), W1, Z1, 0)
  -> axpy(axpy(W, R1, DT / 2, Z1, 0), R2, DT / 2, Z1, 0)
}}
def steps(I W, I CS, I SN, I LI, I Z1, I Z2, I n) {{ if n <= 0 {{ -> W }} -> steps(heun(W, CS, SN, LI, Z1, Z2), CS, SN, LI, Z1, Z2, n - 1) }}
def dot(I A, I B, I k, I acc) {{ if k >= NN {{ -> acc }} -> dot(A, B, k + 1, acc + A[k] * B[k]) }}
def gtg(I CS, I SN, I O, I k) {{ if k >= NN {{ -> O }} I i <- (k - k % N) / N  I j <- k % N  O[k] <- 2 * SN[i] * SN[j] -> gtg(CS, SN, O, k + 1) }}
'''
def zarr(n): return '['+', '.join(['0']*n)+']'
def run(src):
    fn=f'/tmp/claude-0/ns_{os.getpid()}.i13'; open(fn,'w').write(src); r=subprocess.run([I13,'run',fn],capture_output=True,text=True)
    if 'RUN OK' not in r.stdout: raise RuntimeError(r.stdout[-600:]+r.stderr[-600:])
    return dict(re.findall(r'^(\w+) = (\S+)$',r.stdout,re.M)),int(re.search(r'(\d+) step',r.stdout).group(1))
def simulate(N,nu,dt,nsteps,per,init,jac='arakawa',tag=''):
    L=lib(N,nu,dt,jac); NN=N*N
    pre=L+f'I CS <- ctab({zarr(N)}, 0)\nI SN <- stab({zarr(N)}, 0)\nI LI <- linv(CS, {zarr(NN)}, 0)\nI Z1 <- {zarr(NN)}\nI Z2 <- {zarr(2*NN)}\nI G <- gtg(CS, SN, Z1, 0)\n'
    # initial field built in I-13 from the sine table
    v,s=run(pre+f'I W0 <- {init}\n'+''.join(f'I w{k} <- W0[{k}]\n' for k in range(NN))); vm=s
    W=[float(v[f'w{k}']) for k in range(NN)]; hist=[]
    def diag(W):
        nonlocal vm
        v,s=run(pre+f'I W <- [{", ".join(lit(x) for x in W)}]\nI P <- poisson(W, CS, SN, LI, Z1, Z2)\nI E <- 0.5 * dot(P, W, 0, 0) * H * H\nI ZZ <- 0.5 * dot(W, W, 0, 0) * H * H\nI A <- dot(W, G, 0, 0) / dot(G, G, 0, 0)\n'); vm+=s
        return float(v['E']),float(v['ZZ']),float(v['A'])
    hist.append((0,)+diag(W)); n=0
    while n<nsteps:
        k=min(per,nsteps-n)
        v,s=run(pre+f'I W <- [{", ".join(lit(x) for x in W)}]\nI R <- steps(W, CS, SN, LI, Z1, Z2, {k})\n'+''.join(f'I w{q} <- R[{q}]\n' for q in range(NN))); vm+=s
        W=[float(v[f'w{q}']) for q in range(NN)]; n+=k; hist.append((n,)+diag(W)); print(tag,n,hist[-1][1:],flush=True)
    return hist,vm
def fill(expr,N):  # an I-13 expression filling an N x N array from SN/CS tables, i -> x, j -> y
    return f'fillw({expr})'

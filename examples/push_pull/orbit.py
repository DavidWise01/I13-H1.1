r"""gravity /\ void: pull and push on the three bodies (I-13).
 Pull: gravity of everything in the galaxy (Sgr A* + disk + bulge + halo, enclosed mass treated spherically).
 Push: the void, a uniform energy of empty space whose push grows with distance, a = +L c^2 r / 3 (L = 1.1e-52 m^-2, input).
 1. Where the push wins: the radius at which push = pull, for the flat-curve halo and for a halo cut at 1e12 Msun.
 2. The Sun's orbit around Sgr A* for two galactic years (leapfrog, kick-drift-kick), started with today's ~242 km/s along
    and 11 km/s outward at 8.2 kpc. Energy (kinetic + potential of pull + potential of push) checked every step.
    Known-bad: forward Euler on the same orbit, whose energy must drift. Same start with the halo removed: is the Sun bound?
 3. Earth around the Sun, 100 years, in the Sun's frame with the galaxy's tide (pull difference across 1 AU) and the
    void's push included; energy checked. The tide's size against the Sun's pull is printed."""
import subprocess,re,json,os,sys
sys.path.insert(0,'/home/claude/infer'); from gen import lit
I13='/home/claude/i13-h1.1/target/release/i13'
def run(s):
    fn=f'/tmp/claude-0/pp_{os.getpid()}.i13'; open(fn,'w').write(s); r=subprocess.run([I13,'run',fn],capture_output=True,text=True)
    if 'RUN OK' not in r.stdout: raise RuntimeError(r.stdout[-700:]+r.stderr[-700:])
    return {k:float(v) for k,v in re.findall(r'^(\w+) = (\S+)$',r.stdout,re.M)},int(re.search(r'(\d+) step',r.stdout).group(1))
MATH=r'''
I L10 <- 2.302585092994046
def ehalf(I x, I k, I t, I s) { if k > 30 { -> s } I t2 <- t * x / k -> ehalf(x, k + 1, t2, s + t2) }
def expz(I x) { if x < 0 { -> 1 / expz(0 - x) } if x > 1 { I h <- expz(x / 2) -> h * h } -> ehalf(x, 1, 1, 1) }
def lnr(I y, I k, I t, I s) { if k > 60 { -> s } -> lnr(y, k + 2, t * y * y, s + t / k) }
def lnz(I x) { if x > 2 { -> lnz(x / 2) + 0.6931471805599453 } if x < 1 { -> lnz(x * 2) - 0.6931471805599453 } I y <- (x - 1) / (x + 1) -> 2 * lnr(y, 1, y, 0) }
def p10(I n) { -> expz(n * L10) }
def nt(I x, I y, I i) { if i >= 8 { -> y } -> nt(x, (y + x / y) / 2, i + 1) }
def sq(I x) { if x <= 0 { -> 0 } if x > 4 { -> 2 * sq(x / 4) } if x < 1 { -> sq(x * 4) / 2 } -> nt(x, 1.5, 0) }
def cb(I x, I y, I i) { if i >= 40 { -> y } -> cb(x, (2 * y + x / (y * y)) / 3, i + 1) }
def cbrt(I x) { if x <= 0 { -> 0 } if x > 8 { -> 2 * cbrt(x / 8) } if x < 1 { -> cbrt(x * 8) / 2 } -> cb(x, 1.4, 0) }
'''
# galactic units: kpc, Myr, Msun. G = 4.49850215e-12 kpc^3 / (Msun Myr^2); 1 km/s = 1.02271216e-3 kpc/Myr
GAL=MATH+r'''
I G <- 0.00000000000449850215
I KV <- 0.00102271216
I V0 <- 230 * KV
I MBH <- 4300000
I LAMC2 <- 1.1 * p10(0 - 52) * 299792458 * 299792458 * 3.0856775814913673 * p10(19) * 3.0856775814913673 * p10(19) * 3.15576 * p10(13) * 3.15576 * p10(13) / (3.0856775814913673 * p10(19) * 3.0856775814913673 * p10(19))
I HALO <- HALOFLAG
def mvis(I r) { I x <- r / 2.6 -> 50000000000 * (1 - (1 + x) * expz(0 - x)) + 10000000000 * r * r / ((r + 0.5) * (r + 0.5)) + MBH }
def menc(I r) { I mv <- mvis(r)  I mf <- V0 * V0 * r / G  if HALO > 0 { if mf > mv { -> mf } } -> mv }
def gr(I r) { -> 0 - G * menc(r) / (r * r) + LAMC2 * r / 3 }
def phiint(I r, I R, I n, I k, I acc) { if k >= n { -> acc } I a <- r * expz(k * lnz(R / r) / n)  I b <- r * expz((k + 1) * lnz(R / r) / n)  I m <- sq(a * b)
  -> phiint(r, R, n, k + 1, acc + G * menc(m) / (m * m) * (b - a)) }
def phig(I r) { I R <- 3000 -> 0 - phiint(r, R, 400, 0, 0) - G * menc(R) / R }
def phi(I r) { -> phig(r) - LAMC2 * r * r / 6 }
def acc(I x, I y) { I r <- sq(x * x + y * y)  I g <- gr(r) -> [g * x / r, g * y / r] }
def kdk(I S, I dt, I n) { if n <= 0 { -> S } I A <- acc(S[0], S[1])  I vx <- S[2] + dt / 2 * A[0]  I vy <- S[3] + dt / 2 * A[1]
  I x <- S[0] + dt * vx  I y <- S[1] + dt * vy  I B <- acc(x, y) -> kdk([x, y, vx + dt / 2 * B[0], vy + dt / 2 * B[1]], dt, n - 1) }
def eul(I S, I dt, I n) { if n <= 0 { -> S } I A <- acc(S[0], S[1]) -> eul([S[0] + dt * S[2], S[1] + dt * S[3], S[2] + dt * A[0], S[3] + dt * A[1]], dt, n - 1) }
def en(I S) { I r <- sq(S[0] * S[0] + S[1] * S[1]) -> (S[2] * S[2] + S[3] * S[3]) / 2 + phi(r) }
'''
def gal_run(halo,method,nchunks,per,dt):
    S0='[8.2, 0, 11 * KV, 242 * KV]'
    src=GAL.replace('HALOFLAG',str(halo))+f'I S0 <- {S0}\nI E0 <- en(S0)\n'
    # chained chunks inside one program (each chunk is a shallow recursion)
    src+='def chain(I S, I c, I rmin, I rmax) { if c >= NCH { -> [S[0], S[1], S[2], S[3], rmin, rmax] } I T <- STEP(S, DT, PER)  I r <- sq(T[0] * T[0] + T[1] * T[1])  I a <- rmin  I b <- rmax  if r < a { a <- r } if r > b { b <- r } -> chain(T, c + 1, a, b) }\n'
    src=src.replace('NCH',str(nchunks)).replace('STEP',method).replace('DT',repr(dt)).replace('PER',str(per))
    src+='I F <- chain(S0, 0, 8.2, 8.2)\nI SF <- [F[0], F[1], F[2], F[3]]\nI E1 <- en(SF)\nI DRIFT <- (E1 - E0) / ab(E0)\nI RMIN <- F[4]\nI RMAX <- F[5]\nI XF <- F[0]\nI YF <- F[1]\nI ANG <- 0\n'
    src=src.replace('def en(I S)','def ab(I x) { if x < 0 { -> 0 - x } -> x }\ndef en(I S)')
    return run(src)
EARTH=MATH+r'''
I GM <- 4 * 3.141592653589793 * 3.141592653589793
I TIDE <- TIDEVAL
I PUSH <- PUSHVAL
def acc(I x, I y) { I r2 <- x * x + y * y  I r <- sq(r2)  I g <- 0 - GM / (r2 * r) -> [g * x + TIDE * x + PUSH * x, g * y - TIDE * 0 * y + PUSH * y] }
def kdk(I S, I dt, I n) { if n <= 0 { -> S } I A <- acc(S[0], S[1])  I vx <- S[2] + dt / 2 * A[0]  I vy <- S[3] + dt / 2 * A[1]
  I x <- S[0] + dt * vx  I y <- S[1] + dt * vy  I B <- acc(x, y) -> kdk([x, y, vx + dt / 2 * B[0], vy + dt / 2 * B[1]], dt, n - 1) }
def en(I S) { I r <- sq(S[0] * S[0] + S[1] * S[1]) -> (S[2] * S[2] + S[3] * S[3]) / 2 - GM / r - TIDE * S[0] * S[0] / 2 - PUSH * r * r / 2 }
def yrs(I S, I k) { if k >= 10 { -> S } -> yrs(kdk(S, 0.005, 200), k + 1) }
def ab(I x) { if x < 0 { -> 0 - x } -> x }
I S0 <- SINIT
I E0 <- en([1, 0, 0, 2 * 3.141592653589793])
I SF <- yrs(S0, 0)
I DRIFT <- (en(SF) - E0) / ab(E0)
I VXF <- SF[2]
I VYF <- SF[3]
I XF <- SF[0]
I YF <- SF[1]
'''
if __name__=='__main__':
    out={}; vm=0
    # 1. where the push wins
    v,n=run(MATH+r'''
I LAM <- 1.1 * p10(0 - 52)
I C <- 299792458
I G <- 6.6743 * p10(0 - 11)
I MSUN <- 1.98847 * p10(30)
I KPC <- 3.0856775814913673 * p10(19)
I V0 <- 230000
I R_FLAT_MPC <- V0 * sq(3 / (LAM * C * C)) / KPC / 1000
I R_1E12_MPC <- cbrt(3 * G * 1000000000000 * MSUN / (LAM * C * C)) / KPC / 1000
I PUSH_OVER_PULL_SUN <- (LAM * C * C * 8.2 * KPC / 3) / (V0 * V0 / (8.2 * KPC))
I PUSH_OVER_PULL_EARTH <- (LAM * C * C * 149597870700 / 3) / (G * MSUN / (149597870700 * 149597870700))
I TIDE_OVER_SUN <- (V0 * V0 / (8.2 * KPC * 8.2 * KPC)) * 149597870700 / (G * MSUN / (149597870700 * 149597870700))
'''); vm+=n; out['where']=v; print(v,flush=True)
    # 2. the Sun's orbit: 2 galactic years ~ 438 Myr; dt = 0.5 Myr, 876 steps = 73 chunks x 12
    for tag,halo,meth in (('lf_halo',1,'kdk'),('euler_halo',1,'eul'),('lf_nohalo',0,'kdk')):
        v,n=gal_run(halo,meth,73,12,0.5); vm+=n; out[tag]=v; print(tag,{k:v[k] for k in ('E0','E1','DRIFT','RMIN','RMAX','XF','YF')},n,flush=True)
    # 3. Earth: 100 years, units AU and yr; tide and push in yr^-2
    tide=out['where']['TIDE_OVER_SUN']*4*3.141592653589793**2; push=out['where']['PUSH_OVER_PULL_EARTH']*4*3.141592653589793**2
    for tag,t,p in (('earth_full',tide,push),('earth_bare',0.0,0.0)):
        S='[1, 0, 0, 2 * 3.141592653589793]'
        for c in range(10):
            v,n=run(EARTH.replace('TIDEVAL',lit(t)).replace('PUSHVAL',lit(p)).replace('SINIT',S)); vm+=n
            S='['+', '.join(lit(v[k]) for k in ('XF','YF','VXF','VYF'))+']'
        out[tag]=v; print(tag,{k:v[k] for k in ('E0','DRIFT','XF','YF')},flush=True)
    out['vm']=vm; json.dump(out,open('orbit.json','w'),indent=1)

r"""The real superconducting shift of the vacuum energy across a junction gap, in I-13.
 Normal electrode: Drude, eps_n(i xi) = 1 + sig0 / (eps0 xi (1 + xi/gam)), gam = eps0 wp^2 / sig0.
 Superconducting electrode (T = 0, dirty limit): Mattis-Bardeen sigma_1s/sigma_n = s(x) = (1 + 1/x) E(k) - (2/x) K(k),
 x = hbar w / 2 Delta, k = (x-1)/(x+1) (s = 0 below the gap); the lost weight goes to a delta at w = 0. Weighted by the real
 normal-state sigma_n(w), so: eps_s - eps_n = (2 sig0 wg / (pi eps0 xi^2)) int (1 - s) x^2 / ((x^2 + y^2)(1 + x^2/R^2)) dx,
 y = xi/wg, R = gam/wg. K and E by the arithmetic-geometric mean (20 rounds). Lifshitz difference written without
 cancellation (delta factored out of r_s - r_n). Grids: s(x) tabulated at 401 points, ln x in [0, ln 1e5]; the zeta
 integral is a trapezoid in ln zeta over 1e-6..1e6 zeta_g (241 points); each x integral is Simpson in ln x from zeta to
 60 (300 panels; 300 vs 1200 agree to 1e-11 at zeta_g). Control: the sum rule int_0^inf (1 - s) dx = pi^2/4.
 Inputs (stated): wp 15 eV, sig0 = 5e7 S/m, Delta = 0.18 meV (aluminium), vacuum gap, 1 um^2."""
import subprocess,re,math,sys,json,os
sys.path.insert(0,'/home/claude/infer'); from gen import lit
I13='/home/claude/i13-h1.1/target/release/i13'
K=dict(HBAR=1.054571817e-34,C=299792458.0,EV=1.602176634e-19,KB=1.380649e-23,E0=8.8541878128e-12,PI=3.141592653589793,SIG0=5e7)
LIB='''
def hor(I x, I k) { if k > 18 { -> 1 } -> 1 + x / k * hor(x, k + 1) }
def sqr(I y, I k) { if k <= 0 { -> y } -> sqr(y * y, k - 1) }
def ehalf(I x, I k) { if x > 0.5 { -> ehalf(x / 2, k + 1) } -> sqr(hor(x, 1), k) }
def expz(I x) { if x < 0 { -> 1 / ehalf(0 - x, 0) } -> ehalf(x, 0) }
def newton(I x, I y, I i) { if i >= 8 { -> y } -> newton(x, (y + x / y) / 2, i + 1) }
def scale(I y, I k) { if k == 0 { -> y } if k > 0 { -> scale(y * 2, k - 1) } -> scale(y / 2, k + 1) }
def sq4(I x, I k) { if x < 1 { -> sq4(x * 4, k - 1) } if x >= 4 { -> sq4(x / 4, k + 1) } -> scale(newton(x, 1.5, 0), k) }
def sqrtz(I x) { if x <= 0 { -> 0 } -> sq4(x, 0) }
def ath(I y2, I k, I acc, I p) { if k > 25 { -> acc } -> ath(y2, k + 2, acc + p / k, p * y2) }
I LN2 <- 2 * ath(1 / 9, 1, 0, 1 / 3)
def lnk(I x, I k) { if x > 1.5 { -> lnk(x / 2, k + 1) } if x < 0.75 { -> lnk(x * 2, k - 1) } I y <- (x - 1) / (x + 1)  -> k * LN2 + 2 * ath(y * y, 1, 0, y) }
def ln1p(I u) { if u > 0.5 { -> lnk(1 + u, 0) } if u < 0 - 0.25 { -> lnk(1 + u, 0) } I y <- u / (2 + u)  -> 2 * ath(y * y, 1, 0, y) }
def sw(I j, I n) { if j == 0 { -> 1 } if j == n { -> 1 } if j % 2 == 1 { -> 4 } -> 2 }
'''
CONST=''.join(f'I {k} <- {lit(v)}\n' for k,v in K.items())+'I WP <- 15 * EV / HBAR\nI WG <- 2 * 0.00018 * EV / HBAR\nI GAM <- E0 * WP * WP / SIG0\nI RG <- GAM / WG\n'
NT=400; LX=math.log(1e5)
TAB='''
def agm(I a, I b, I c, I p2, I acc, I n) { if n >= 20 { -> [a, acc] } -> agm((a + b) / 2, sqrtz(a * b), (a - b) / 2, p2 * 2, acc + p2 * ((a - b) / 2) * ((a - b) / 2), n + 1) }
def onems(I x) {
  if x <= 1 { -> 1 }
  I k <- (x - 1) / (x + 1)
  I R <- agm(1, sqrtz(1 - k * k), k, 1, 0.5 * k * k, 0)
  I KK <- PI / (2 * R[0])
  I EE <- KK * (1 - R[1])
  -> 1 - ((1 + 1 / x) * EE - (2 / x) * KK)
}
def tab(I T, I i) { if i > NT { -> T } T[i] <- onems(expz(i * LX / NT)) -> tab(T, i + 1) }
def srule(I T, I i, I acc) { if i > NT { -> acc * (LX / NT) / 3 } I x <- expz(i * LX / NT)  -> srule(T, i + 1, acc + sw(i, NT) * T[i] * x) }
'''
DEPS='''
def d01(I y, I j, I acc) { if j > 40 { -> acc * (1 / 40) / 3 } I x <- j / 40  -> d01(y, j + 1, acc + sw(j, 40) * x * x / ((x * x + y * y) * (1 + x * x / (RG * RG)))) }
def dhi(I T, I y, I i, I acc) { if i > NT { -> acc * (LX / NT) / 3 } I x <- expz(i * LX / NT)  -> dhi(T, y, i + 1, acc + sw(i, NT) * T[i] * x * x * x / ((x * x + y * y) * (1 + x * x / (RG * RG)))) }
def deps(I T, I xi) { I y <- xi / WG  -> (2 * SIG0 / (PI * E0)) * WG * (d01(y, 0, 0) + dhi(T, y, 0, 0)) / (xi * xi) }
def epsn(I xi) { -> 1 + SIG0 / (E0 * xi * (1 + xi / GAM)) }
def dtm(I x, I z, I en, I dl) {
  I ex <- expz(0 - x)  I Kn <- sqrtz(x * x + (en - 1) * z * z)  I Ks <- sqrtz(Kn * Kn + dl * z * z)  I es <- en + dl
  I un <- 2 * Kn / (en * x + Kn)  I us <- 2 * Ks / (es * x + Ks)
  I dif <- 2 * x * dl * (en * z * z / (Ks + Kn) - Kn) / ((es * x + Ks) * (en * x + Kn))
  -> ln1p(ex * (dif * (2 - us - un)) / (1 - ex + ex * un * (2 - un)))
}
def dte(I x, I z, I en, I dl) {
  I ex <- expz(0 - x)  I Kn <- sqrtz(x * x + (en - 1) * z * z)  I Ks <- sqrtz(Kn * Kn + dl * z * z)
  I rn <- (x - Kn) / (x + Kn)  I rs <- (x - Ks) / (x + Ks)  I dr <- 2 * x * dl * z * z / ((Ks + Kn) * (x + Kn) * (x + Ks))
  -> ln1p(ex * (dr * (rn + rs)) / (1 - rn * rn * ex))
}
def xint(I z, I en, I dl, I L, I j, I M, I am, I ae) {
  if j > M { -> [am * (L / M) / 3, ae * (L / M) / 3] }
  I x <- z * expz(j * L / M)  I w <- sw(j, M) * x * x
  -> xint(z, en, dl, L, j + 1, M, am + w * dtm(x, z, en, dl), ae + w * dte(x, z, en, dl))
}
def zsum(I T, I D, I z0, I lz, I i, I e, I n, I am, I ae) {
  if i >= e { -> [am, ae] }
  I z <- z0 * expz(i * lz / n)  I xi <- z * C / (2 * D)  I en <- epsn(xi)  I dl <- deps(T, xi)
  I R <- xint(z, en, dl, lnk(60 / z, 0), 0, 300, 0, 0)
  I w <- 1
  if i == 0 { w <- 0.5 }
  if i == n { w <- 0.5 }
  -> zsum(T, D, z0, lz, i + 1, e, n, am + w * z * R[0], ae + w * z * R[1])
}
'''
def run(src,keys):
    fn=f'/tmp/claude-0/sc_{os.getpid()}.i13'; open(fn,'w').write(src); r=subprocess.run([I13,'run',fn],capture_output=True,text=True)
    if 'RUN OK' not in r.stdout: raise RuntimeError(r.stdout[-600:]+r.stderr[-600:])
    v=dict(re.findall(r'^(\w+) = (\S+)$',r.stdout,re.M)); return v,int(re.search(r'(\d+) step',r.stdout).group(1))
if __name__=='__main__':
    vm=0; head=CONST+LIB+f'I NT <- {NT}\nI LX <- {lit(LX)}\n'
    v,s=run(head+TAB+f'I T <- tab([{", ".join(["0"]*(NT+1))}], 0)\nI SUMRULE <- 1 + srule(T, 0, 0)\nI TARGET <- PI * PI / 4\n'+''.join(f'I t{i} <- T[{i}]\n' for i in range(NT+1)),['x']) if False else (None,0)
    src=head+TAB+f'I T <- tab([{", ".join(["0"]*(NT+1))}], 0)\nI SUMRULE <- 1 + srule(T, 0, 0)\nI TARGET <- PI * PI / 4\n'+''.join(f'I t{i} <- T[{i}]\n' for i in range(NT+1))
    v,s=run(src,None); vm+=s; T=[float(v[f't{i}']) for i in range(NT+1)]
    print('sum rule in I-13:',v['SUMRULE'],'target pi^2/4 =',v['TARGET'],'| table steps',s,flush=True)
    TL='['+', '.join(lit(t) for t in T)+']'
    res=dict(sumrule=float(v['SUMRULE']))
    N=240; CH=int(os.environ.get('CH','12'))
    for dn,d in [x for x in (('1nm','0.000000001'),('2nm','0.000000002')) if x[0] in os.environ.get('GAPS','1nm,2nm')]:
        am,ae='0','0'
        for a in range(0,N+1,CH):
            b=min(a+CH,N+1)
            src=head+DEPS+f'I T <- {TL}\nI D <- {d}\nI ZG <- 2 * D * WG / C\nI Z0 <- ZG * 0.000001\nI LZ <- lnk(1000000000000, 0)\nI R <- zsum(T, D, Z0, LZ, {a}, {b}, {N}, {am}, {ae})\nI AM <- R[0]\nI AE <- R[1]\n'
            v,s=run(src,None); vm+=s; am,ae=lit(float(v['AM'])),lit(float(v['AE']))
        src=head+f'I D <- {d}\nI LZ <- 27.631021115928547\nI PRE <- HBAR * C / (32 * PI * PI * D * D * D) * (LZ / {N}) * 0.000000000001 / KB\nI TM_K <- PRE * {am}\nI TE_K <- PRE * {ae}\nI TOT_K <- TM_K + TE_K\nI EJ_K <- HBAR * 0.000001 / (2 * EV * KB)\nI RATIO <- TOT_K / EJ_K\n'
        v,s=run(src,None); vm+=s; res[dn]={k:float(v[k]) for k in ('TM_K','TE_K','TOT_K','EJ_K','RATIO')}; print(dn,res[dn],flush=True)
    res['vm']=vm; json.dump(res,open(os.environ.get('OUT','scshift.json'),'w'),indent=1); print('VM',vm)

r"""The junction in the glass house, in I-13. A Josephson junction's two electrodes are a plate pair across a nanometre
 oxide gap. (1) The Casimir ENERGY across the gap, Lifshitz with plasma-model electrodes, vacuum gap (the oxide's own
 permittivity is not modelled; a filling dielectric weakens the pull): E/A = (hbar c / (32 pi^2 d^3)) I,
 I = int_0^inf dx x [ x ln(1 - rTE^2 e^-x) + int_0^x ln(1 - rTM^2 e^-x) dz ].  Quadrature: x = t^2 (Simpson, 800 panels,
 t to sqrt 40); TM inner z = zmax u^2 (Simpson, 60 panels), zmax = min(x, 25 W) (beyond it rTM^2 < 1e-6).
 Control: W -> 1e4 must give the perfect-mirror value I = -4 pi^4 / 90. Checked against scipy (ref.py).
 (2) The junction's coupling energy E_J = hbar I_c / (2e) for J_c = 100 A/cm^2 over 1 um^2 (I_c = 1 uA): stated inputs.
 (3) The ceiling on what superconductivity can touch: the share of the Casimir energy carried by frequencies below the
 pair-breaking edge 2 Delta / hbar (aluminium, Delta = 0.18 meV, stated input), z < zD = 2 d (2 Delta / hbar) / c,
 estimated as zD * g(0), g(0) = int x ln(1 - e^-x) dx + TE(0) term at z = 0 (rTM = 1 there)."""
import subprocess,re,math,sys,json
sys.path.insert(0,'/home/claude/infer'); from gen import lit
I13='/home/claude/i13-h1.1/target/release/i13'
K=dict(HBAR=1.054571817e-34,C=299792458.0,EV=1.602176634e-19,KB=1.380649e-23,PI=3.141592653589793)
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
def lnm(I m) { I y <- (m - 1) / (m + 1)  -> 2 * ath(y * y, 1, 0, y) }
I LN2 <- 2 * ath(1 / 9, 1, 0, 1 / 3)
def lnk(I x, I k) { if x > 1.5 { -> lnk(x / 2, k + 1) } if x < 0.75 { -> lnk(x * 2, k - 1) } -> k * LN2 + lnm(x) }
def lnz(I x) { -> lnk(x, 0) }
def sw(I j, I n) { if j == 0 { -> 1 } if j == n { -> 1 } if j % 2 == 1 { -> 4 } -> 2 }
def ltm(I x, I z, I W, I K, I emx) { if z == 0 { -> lnz(1 - emx) } I e <- 1 + W * W / (z * z)  I r <- (e * x - K) / (e * x + K)  -> lnz(1 - r * r * emx) }
def inner(I x, I W, I K, I emx, I zm, I j, I M, I acc) {
  if j > M { -> acc * (1 / M) / 3 }
  I u <- j / M
  -> inner(x, W, K, emx, zm, j + 1, M, acc + sw(j, M) * ltm(x, zm * u * u, W, K, emx) * 2 * zm * u)
}
def mn(I a, I b) { if a < b { -> a } -> b }
def outer(I i, I E, I N, I T, I W, I M, I acc) {
  if i >= E { -> acc }
  if i == 0 { -> outer(i + 1, E, N, T, W, M, acc) }
  I t <- i * T / N  I x <- t * t
  I emx <- expz(0 - x)  I K <- sqrtz(x * x + W * W)  I rte <- (x - K) / (x + K)
  I te <- x * lnz(1 - rte * rte * emx)
  I tm <- inner(x, W, K, emx, mn(x, 25 * W), 0, M, 0)
  -> outer(i + 1, E, N, T, W, M, acc + sw(i, N) * x * (te + tm) * 2 * t)
}
def g0(I i, I N, I T, I W, I acc) {
  if i > N { -> acc * (T / N) / 3 }
  if i == 0 { -> g0(i + 1, N, T, W, acc) }
  I t <- i * T / N  I x <- t * t  I emx <- expz(0 - x)  I K <- sqrtz(x * x + W * W)  I rte <- (x - K) / (x + K)
  -> g0(i + 1, N, T, W, acc + sw(i, N) * x * (lnz(1 - emx) + lnz(1 - rte * rte * emx)) * 2 * t)
}
'''
CONST=''.join(f'I {k} <- {lit(v)}\n' for k,v in K.items())
TS=lit(math.sqrt(40))
def run(src,keys):
    open('/tmp/claude-0/jn.i13','w').write(src); r=subprocess.run([I13,'run','/tmp/claude-0/jn.i13'],capture_output=True,text=True)
    if 'RUN OK' not in r.stdout: raise RuntimeError(r.stdout[-500:]+r.stderr[-500:])
    v=dict(re.findall(r'^(\w+) = (\S+)$',r.stdout,re.M)); return {k:float(v[k]) for k in keys},int(re.search(r'(\d+) step',r.stdout).group(1))
res={}; vm=0
def chunked(Wexpr,pre=''):
    global vm
    acc='0'
    for a in range(0,801,201):
        b=min(a+201,801)
        v,s=run(CONST+LIB+pre+f'I W <- {Wexpr}\nI ACC <- outer({a}, {b}, 800, {TS}, W, 60, {acc})\n',['ACC']); vm+=s; acc=lit(v['ACC'])
    return acc
acc=chunked('10000'); v,s=run(CONST+LIB+f'I IC <- {acc} * ({TS} / 800) / 3\nI RATIO <- IC / (0 - 4 * PI * PI * PI * PI / 90)\n',['IC','RATIO']); vm+=s
res['control_ideal']=v; print('control (W = 1e4):',v,flush=True)
for name,wp in (('Al',15),('electrum',9)):
    for dn,d in (('1nm','0.000000001'),('2nm','0.000000002')):
        acc=chunked(f'2 * {d} * {wp} * EV / HBAR / C')
        src=CONST+LIB+f'''I D <- {d}
I W <- 2 * D * {wp} * EV / HBAR / C
I IE <- {acc} * ({TS} / 800) / 3
I EA <- HBAR * C / (32 * PI * PI * D * D * D) * IE
I E_1UM2_K <- EA * 0.000000000001 / KB
I EJ_K <- HBAR * 0.000001 / (2 * EV * KB)
I RATIO_CAS_EJ <- (0 - E_1UM2_K) / EJ_K
I ZD <- 2 * D * (2 * 0.00018 * EV / HBAR) / C
I G0 <- g0(0, 800, {TS}, W, 0)
I TOUCH_K <- (0 - HBAR * C / (32 * PI * PI * D * D * D) * ZD * G0) * 0.000000000001 / KB
I TOUCH_EJ <- TOUCH_K / EJ_K
'''
        v,s=run(src,['W','IE','EA','E_1UM2_K','EJ_K','RATIO_CAS_EJ','ZD','G0','TOUCH_K','TOUCH_EJ']); vm+=s; res[f'{name}_{dn}']=v
        print(name,dn,{k:(f'{x:.6g}') for k,x in v.items()},flush=True)
res['vm']=vm; json.dump(res,open('junction.json','w'),indent=1); print('VM',vm)

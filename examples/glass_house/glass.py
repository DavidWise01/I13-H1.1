r"""The glass house, in I-13. Two electrum plates (a 'diatomic' pair) seen at -1 K, 0 and +1 K, and absolute zero seen
 through two ices. All arithmetic in I-13; checked against independent scipy quadrature (ref.py), not bit-mirrored.
 (1) Casimir pressure between electrum plates at T = 0, Lifshitz, plasma model eps(i xi) = 1 + wp^2/xi^2,
     wp = 9.0 eV (stated input: gold and silver both sit near 9 eV; the alloy is assumed to as well).
     eta = P / P_ideal = I / (2 pi^4 / 15),  I = int_0^inf x^3 F_TE(x) dx + int_0^inf x^2 int_0^x F_TM(x,z) dz dx,
     F_p = 1 / (r_p^-2 e^x - 1),  K = sqrt(x^2 + W^2),  W = 2 d wp / c,  r_TE = (x - K)/(x + K),
     r_TM = (e x - K)/(e x + K),  e = 1 + W^2 / z^2.  Composite Simpson, x in [0, 60] (600 panels), z in [0, x] (40).
 (2) +1 K: the zero-frequency TE term that separates the Drude and plasma descriptions of the same metal,
     dP = (kT / (8 pi d^3)) (1/2) int x^2 F_TE dx, as a fraction of the ideal pressure, at d = 1 um (and 300 K for scale).
 (3) -1 K: a field mode (hbar w = k * 1 K) has occupation 1/(e^(hbar w / kT) - 1); a two-level pair (splitting k * 1 K)
     has upper population 1/(1 + e^(dE / kT)). Known-bad: the field at -1 K must come out negative (no such state).
 (4) 0 K, ice: Pauling's residual entropy of proton-disordered ice, R ln(3/2), against ice IX (proton-ordered: 0)."""
import subprocess,re,math,sys,json
sys.path.insert(0,'/home/claude/infer'); from gen import lit
I13='/home/claude/i13-h1.1/target/release/i13'
K=dict(HBAR=1.054571817e-34,C=299792458.0,EV=1.602176634e-19,KB=1.380649e-23,NA=6.02214076e23,PI=3.141592653589793)
LIB='''
def hor(I x, I k) { if k > 18 { -> 1 } -> 1 + x / k * hor(x, k + 1) }
def sqr(I y, I k) { if k <= 0 { -> y } -> sqr(y * y, k - 1) }
def ehalf(I x, I k) { if x > 0.5 { -> ehalf(x / 2, k + 1) } -> sqr(hor(x, 1), k) }
def expz(I x) { if x < 0 { -> 1 / ehalf(0 - x, 0) } -> ehalf(x, 0) }
def newton(I x, I y, I i) { if i >= 8 { -> y } -> newton(x, (y + x / y) / 2, i + 1) }
def scale(I y, I k) { if k == 0 { -> y } if k > 0 { -> scale(y * 2, k - 1) } -> scale(y / 2, k + 1) }
def sq4(I x, I k) { if x < 1 { -> sq4(x * 4, k - 1) } if x >= 4 { -> sq4(x / 4, k + 1) } -> scale(newton(x, 1.5, 0), k) }
def sqrtz(I x) { if x <= 0 { -> 0 } -> sq4(x, 0) }
def ath(I y, I y2, I k, I acc, I p) { if k > 60 { -> acc } -> ath(y, y2, k + 2, acc + p / k, p * y2) }
def lnz(I x) { I y <- (x - 1) / (x + 1)  -> 2 * ath(y, y * y, 1, 0, y) }
def fr(I r, I ex) { if r == 0 { -> 0 } -> 1 / (ex / (r * r) - 1) }
def fte(I x, I W, I ex) { I K <- sqrtz(x * x + W * W)  -> fr((x - K) / (x + K), ex) }
def ftm(I x, I z, I W, I K, I ex) { if z == 0 { -> 1 / (ex - 1) } I e <- 1 + W * W / (z * z)  -> fr((e * x - K) / (e * x + K), ex) }
def sw(I j, I n) { if j == 0 { -> 1 } if j == n { -> 1 } if j % 2 == 1 { -> 4 } -> 2 }
def inner(I x, I W, I K, I ex, I j, I M, I acc) { if j > M { -> acc * (x / M) / 3 } -> inner(x, W, K, ex, j + 1, M, acc + sw(j, M) * ftm(x, j * x / M, W, K, ex)) }
def outer(I i, I N, I H, I W, I M, I ate, I atm) {
  if i > N { -> [ate * H / 3, atm * H / 3] }
  I x <- i * H
  if i == 0 { -> outer(i + 1, N, H, W, M, ate, atm) }
  I ex <- expz(x)  I K <- sqrtz(x * x + W * W)  I w <- sw(i, N)
  -> outer(i + 1, N, H, W, M, ate + w * x * x * x * fte(x, W, ex), atm + w * x * x * inner(x, W, K, ex, 0, M, 0))
}
def jte(I i, I N, I H, I W, I acc) { if i > N { -> acc * H / 3 } if i == 0 { -> jte(i + 1, N, H, W, acc) } I x <- i * H  -> jte(i + 1, N, H, W, acc + sw(i, N) * x * x * fte(x, W, expz(x))) }
'''
CONST=''.join(f'I {k} <- {lit(v)}\n' for k,v in K.items())+'I WP <- 9 * EV / HBAR\n'
def run(src,keys):
    open('/tmp/claude-0/glass.i13','w').write(src); r=subprocess.run([I13,'run','/tmp/claude-0/glass.i13'],capture_output=True,text=True)
    if 'RUN OK' not in r.stdout: raise RuntimeError(r.stdout[-500:]+r.stderr[-500:])
    v=dict(re.findall(r'^(\w+) = (\S+)$',r.stdout,re.M)); return {k:float(v[k]) for k in keys},int(re.search(r'(\d+) step',r.stdout).group(1))
out={}; vm=0
for tag,d in (('d100nm','0.0000001'),('d300nm','0.0000003'),('d1um','0.000001')):
    src=CONST+LIB+f'I D <- {d}\nI W <- 2 * D * WP / C\nI R <- outer(0, 600, 0.1, W, 40, 0, 0)\nI ETA <- (R[0] + R[1]) / (2 * PI * PI * PI * PI / 15)\nI ETA_TE <- R[0] / (2 * PI * PI * PI * PI / 15)\n'
    v,s=run(src,['ETA','ETA_TE']); vm+=s; out[tag]=v; print(tag,v,s,flush=True)
src=CONST+LIB+'''I D <- 0.000001
I W <- 2 * D * WP / C
I J <- jte(0, 600, 0.1, W, 0)
I PID <- PI * PI * HBAR * C / (240 * D * D * D * D)
I GAP_1K <- (KB * 1 / (8 * PI * D * D * D)) * 0.5 * J / PID
I GAP_300K <- (KB * 300 / (8 * PI * D * D * D)) * 0.5 * J / PID
I N_FIELD_PLUS1K <- 1 / (expz(1) - 1)
I N_FIELD_MINUS1K <- 1 / (expz(0 - 1) - 1)
I N_FIELD_TINY_T <- 1 / (expz(100) - 1)
I P_UP_PLUS1K <- 1 / (1 + expz(1))
I P_UP_MINUS1K <- 1 / (1 + expz(0 - 1))
I P_UP_TINY_T <- 1 / (1 + expz(100))
I S_PAULING <- NA * KB * lnz(1.5)
I LN2_CHECK <- lnz(2)
'''
keys=['GAP_1K','GAP_300K','N_FIELD_PLUS1K','N_FIELD_MINUS1K','N_FIELD_TINY_T','P_UP_PLUS1K','P_UP_MINUS1K','P_UP_TINY_T','S_PAULING','LN2_CHECK']
v,s=run(src,keys); vm+=s; out['temps']=v; print(json.dumps(v,indent=1)); print('VM',vm)
json.dump(dict(out=out,vm=vm),open('glass_i13.json','w'),indent=1)

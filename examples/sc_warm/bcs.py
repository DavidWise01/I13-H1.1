r"""BCS gap Delta(T), weak coupling, in I-13:  ln(D0/D) = 2 int_0^inf f(E)/E de,  E = sqrt(e^2 + D^2), f = 1/(e^(E/kT) + 1),
 with D0 = pi e^-gammaE k Tc = 1.76388 k Tc.  Units of kT: delta = D/kT, delta0 = 1.76388 Tc/T.  One program per temperature. Bisection (34 rounds) on delta;
 the integral is taken in w with e = D sinh w (so de/E = dw), Simpson on [0, asinh(40 kT/D)] (160 panels).  Superfluid factor (dirty limit, exact for the weight):
 S(T) = (D/D0) tanh(D / 2kT).  Checked against scipy (brentq + quad)."""
import subprocess,re,math,sys,json
sys.path.insert(0,'/home/claude/infer'); from gen import lit
from scipy import integrate, optimize
I13='/home/claude/i13-h1.1/target/release/i13'
LIB=open('/home/claude/scshift/scshift.py').read().split("LIB='''")[1].split("'''")[0]
SRC=LIB+'''
def tanhz(I x) { I e <- expz(0 - 2 * x)  -> (1 - e) / (1 + e) }
def fint(I dl, I j, I W, I acc) { if j > 160 { -> acc * (W / 160) / 3 } I w <- j * W / 160  I ew <- expz(w)  I E <- dl * (ew + 1 / ew) / 2  -> fint(dl, j + 1, W, acc + sw(j, 160) * 2 / (expz(E) + 1)) }
def asinhz(I x) { -> lnk(x + sqrtz(x * x + 1), 0) }
def bis(I d0, I lo, I hi, I n) { if n >= 34 { -> (lo + hi) / 2 } I m <- (lo + hi) / 2  if lnk(d0 / m, 0) > fint(m, 0, asinhz(40 / m), 0) { -> bis(d0, m, hi, n + 1) } -> bis(d0, lo, m, n + 1) }
def gap(I t) { if t >= 1 { -> 0 } I d0 <- 1.76388 / t  -> bis(d0, 0, d0, 0) * t / 1.76388 }
'''
TS=[0.1,0.3,0.5,0.7,0.85,0.95,0.99]
v={}; steps=0
for i,t in enumerate(TS):
    src=SRC+f'I G{i} <- gap({t})\nI S{i} <- G{i} * tanhz(G{i} * 1.76388 / (2 * {t}))\n'
    open('/tmp/claude-0/bcs.i13','w').write(src); r=subprocess.run([I13,'run','/tmp/claude-0/bcs.i13'],capture_output=True,text=True)
    v.update(dict(re.findall(r'^(\w+) = (\S+)$',r.stdout,re.M))); steps+=int(re.search(r'(\d+) step',r.stdout).group(1))
def ref(t):
    d0=1.76388/t; F=lambda dl: math.log(d0/dl)-integrate.quad(lambda u: 2/((math.exp(math.sqrt(u*u+dl*dl))+1)*math.sqrt(u*u+dl*dl)),0,50,limit=200)[0]
    return optimize.brentq(F,1e-9,d0)*t/1.76388
out=[]
for i,t in enumerate(TS):
    g=float(v[f'G{i}']); s=float(v[f'S{i}']); rf=ref(t); out.append(dict(t=t,gap=g,S=s,ref=rf)); print(f'T/Tc {t}: D/D0 I-13 {g:.6f}  scipy {rf:.6f}  near-Tc law 1.7367 sqrt(1-t) {1.7367*math.sqrt(1-t):.4f}  S {s:.5f}')
print('steps',steps); json.dump(dict(rows=out,steps=steps),open('bcs.json','w'),indent=1)

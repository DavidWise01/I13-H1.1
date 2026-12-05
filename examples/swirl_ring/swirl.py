r"""A swirling Hill's vortex, in I-13: an exact steady vortex ring with swirl, inside a sphere (slip wall at r = 1).
 Axisymmetric steady Euler with swirl s u_phi = K psi reduces (Bragg-Hawthorne) to  E^2 psi + K^2 psi = -C s^2,
 E^2 = d2/ds2 - (1/s) d/ds + d2/dz2. Solution regular on the axis and zero on the sphere:
   psi = s^2 g(r),  g(r) = (C/K^2) [ (j1(K r)/(K r)) / (j1(K)/K) - 1 ],   j1(x) = sin x / x^2 - cos x / x
 (series below x = 0.3; sin and cos by 14-term Taylor, error < 1e-12 for x <= 3). Residual scan 16 x 16 inside r^2 < 0.95; quads by 24 x 24 midpoint sums. C is set so the core jet matches Hill's: u_z(0,0) = 2 g(0) = 3/2. K -> 0 gives Hill's vortex back.
 Checks in I-13 by central differences (h = 1e-3): the Bragg-Hawthorne residual, and the K = 0 limit against Hill.
 Known-bad: Hill's psi with swirl simply bolted on (u_phi = K psi / s, psi not re-solved); its residual must be K^2 psi.
 Then the quads of the cut y = 0: right half x = s (u_y = +u_phi), left half x = -s (u_y = -u_phi)."""
import subprocess,re,sys,json,math
sys.path.insert(0,'/home/claude/infer'); from gen import lit
I13='/home/claude/i13-h1.1/target/release/i13'
def lib(K,bad=False):
    j1f='''def j1(I x) { if x < 0.3 { I x2 <- x * x  -> x / 3 - x * x2 / 30 + x * x2 * x2 / 840 - x * x2 * x2 * x2 / 45360 } -> sinr(x) / (x * x) - cosr(x) / x }'''
    g_good='I C <- 0.75 * KK * KK / (KK / (3 * j1(KK)) - 1)\ndef g(I r) { -> (C / (KK * KK)) * ((j1(KK * r) / (KK * r)) / (j1(KK) / KK) - 1) }'
    g_bad='I C <- 7.5\ndef g(I r) { -> 0.75 * (1 - r * r) }'
    return f'''
I PI <- 3.141592653589793
I KK <- {lit(K)}
I HH <- 0.001
def cos_h(I x2, I k, I n) {{ if k >= n {{ -> 1 }} -> 1 - x2 / ((2 * k - 1) * (2 * k)) * cos_h(x2, k + 1, n) }}
def sin_h(I x2, I k, I n) {{ if k >= n {{ -> 1 }} -> 1 - x2 / ((2 * k) * (2 * k + 1)) * sin_h(x2, k + 1, n) }}
def red(I t) {{ if t > PI {{ -> t - 2 * PI }} -> t }}
def cosr(I t) {{ I x <- red(t)  -> cos_h(x * x, 1, 14) }}
def sinr(I t) {{ I x <- red(t)  -> x * sin_h(x * x, 1, 14) }}
def newton(I x, I y, I i) {{ if i >= 8 {{ -> y }} -> newton(x, (y + x / y) / 2, i + 1) }}
def scale(I y, I k) {{ if k == 0 {{ -> y }} if k > 0 {{ -> scale(y * 2, k - 1) }} -> scale(y / 2, k + 1) }}
def sq4(I x, I k) {{ if x < 1 {{ -> sq4(x * 4, k - 1) }} if x >= 4 {{ -> sq4(x / 4, k + 1) }} -> scale(newton(x, 1.5, 0), k) }}
def sqrtz(I x) {{ if x <= 0 {{ -> 0 }} -> sq4(x, 0) }}
def ab(I x) {{ if x < 0 {{ -> 0 - x }} -> x }}
def mx(I a, I b) {{ if a > b {{ -> a }} -> b }}
{j1f}
{g_bad if bad else g_good}
def psi(I s, I z) {{ -> s * s * g(sqrtz(s * s + z * z)) }}
def us(I s, I z) {{ -> 0 - (psi(s, z + HH) - psi(s, z - HH)) / (2 * HH) / s }}
def uz(I s, I z) {{ -> (psi(s + HH, z) - psi(s - HH, z)) / (2 * HH) / s }}
def uphi(I s, I z) {{ -> KK * psi(s, z) / s }}
def e2(I s, I z) {{ -> (psi(s + HH, z) - 2 * psi(s, z) + psi(s - HH, z)) / (HH * HH) - (psi(s + HH, z) - psi(s - HH, z)) / (2 * HH) / s + (psi(s, z + HH) - 2 * psi(s, z) + psi(s, z - HH)) / (HH * HH) }}
def resid(I s, I z) {{ -> e2(s, z) + KK * KK * psi(s, z) + C * s * s }}
def scan(I i, I j, I n, I a) {{
  if i >= n {{ -> a }}
  if j >= n {{ -> scan(i + 1, 0, n, a) }}
  I s <- 0.05 + 0.9 * i / n  I z <- 0 - 0.9 + 1.8 * j / n
  if s * s + z * z < 0.95 {{ -> scan(i, j + 1, n, mx(a, ab(resid(s, z)))) }}
  -> scan(i, j + 1, n, a)
}}
def qsum(I sx, I sz, I i, I j, I n, I ax, I ay, I az, I c) {{
  if i >= n {{ -> [ax / c, ay / c, az / c] }}
  if j >= n {{ -> qsum(sx, sz, i + 1, 0, n, ax, ay, az, c) }}
  I s <- (i + 0.5) / n  I z <- sz * (j + 0.5) / n
  if s * s + z * z < 1 {{ -> qsum(sx, sz, i, j + 1, n, ax + sx * us(s, z), ay + sx * uphi(s, z), az + uz(s, z), c + 1) }}
  -> qsum(sx, sz, i, j + 1, n, ax, ay, az, c)
}}
'''
def run(src):
    open('/tmp/claude-0/sw.i13','w').write(src); r=subprocess.run([I13,'run','/tmp/claude-0/sw.i13'],capture_output=True,text=True)
    if 'RUN OK' not in r.stdout: raise RuntimeError(r.stdout[-500:]+r.stderr[-500:])
    return dict(re.findall(r'^(\w+) = (\S+)$',r.stdout,re.M)),int(re.search(r'(\d+) step',r.stdout).group(1))
out={}; vm=0
for K in (0.05,3.0):
    v,s=run(lib(K)+'I RES <- scan(0, 0, 16, 0)\nI G0 <- g(0.000001)\nI CC <- C\nI HILLDIFF <- ab(g(0.5) - 0.75 * (1 - 0.25))\n'); vm+=s
    out[f'K{K}']=dict(resid=float(v['RES']),g0=float(v['G0']),C=float(v['CC']),hill_diff=float(v['HILLDIFF']))
    print(f'K = {K}: max steady-Euler residual {v["RES"]}  | C {float(v["CC"]):.6f} | g(0) {float(v["G0"]):.6f} | |g(0.5) - Hill| {float(v["HILLDIFF"]):.2e}',flush=True)
v,s=run(lib(3.0,bad=True)+'I RES <- scan(0, 0, 16, 0)\n'); vm+=s; out['bad']=float(v['RES']); print('known-bad (Hill psi + bolted-on swirl, K = 3): max residual',v['RES'],flush=True)
v={}
for lab,sx,sz in (('a',1,1),('b',-1,1),('c',-1,-1),('d',1,-1)):
    vv,s=run(lib(3.0)+f'I Q{lab} <- qsum({sx}, {sz}, 0, 0, 24, 0, 0, 0, 0)\nI {lab}X <- Q{lab}[0]\nI {lab}Y <- Q{lab}[1]\nI {lab}Z <- Q{lab}[2]\n'); vm+=s; v.update(vv)
out['quads']={}
for lab in 'abcd':
    q=[float(v[f'{lab}{c}']) for c in 'XYZ']; out['quads'][lab]=q; print(f'quad {lab}: u_x {q[0]:+.5f}  u_y (swirl) {q[1]:+.5f}  u_z {q[2]:+.5f}')
out['vm']=vm; json.dump(out,open('swirl.json','w'),indent=1); print('VM',vm)

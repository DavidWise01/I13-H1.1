r"""Hill's spherical vortex in I-13: the exact steady toroidal (vortex-ring) flow of an ideal fluid. Units: radius a = 1,
 far-field speed U = 1, density 1, in the frame moving with the vortex. Axisymmetric; s = distance from the axis, z along it.
 Stokes stream function:  inside r < 1:  psi = (3/4) s^2 (1 - r^2);  outside:  psi = -(1/2) s^2 (1 - 1/r^3).
 Velocity from psi by central differences in I-13 (h = 1e-4): u_s = -(1/s) dpsi/dz, u_z = (1/s) dpsi/ds.
 Checks in I-13: (1) against the closed form u_s = (3/2) s z, u_z = (3/2)(1 - z^2 - 2 s^2) inside; (2) divergence
 (1/s) d(s u_s)/ds + du_z/dz = 0; (3) steady Euler: inside, the swirl per radius omega/s must be the same everywhere
 (15/2), outside omega = 0.  Then: the flow direction in each quadrant of the cut through the axis, and at one point per
 quadrant the ten numbers of the flow's energy-momentum tensor (energy 1/2 u^2, momentum u_i, momentum flux
 u_i u_j + p delta_ij, with p from Bernoulli: p = 1 - (15/2) psi - u^2/2), laid out as rows 4, 3, 2, 1, and rotated
 to principal axes by Jacobi sweeps in I-13."""
import subprocess,re,sys,json,math
sys.path.insert(0,'/home/claude/infer'); from gen import lit
I13='/home/claude/i13-h1.1/target/release/i13'
LIB='''
I HH <- 0.0001
def psi(I s, I z) { I r2 <- s * s + z * z  if r2 < 1 { -> 0.75 * s * s * (1 - r2) } I r <- sqrtz(r2)  -> 0 - 0.5 * s * s * (1 - 1 / (r2 * r)) }
def us(I s, I z) { -> 0 - (psi(s, z + HH) - psi(s, z - HH)) / (2 * HH) / s }
def uz(I s, I z) { -> (psi(s + HH, z) - psi(s - HH, z)) / (2 * HH) / s }
def div(I s, I z) { -> ((s + HH) * us(s + HH, z) - (s - HH) * us(s - HH, z)) / (2 * HH) / s + (uz(s, z + HH) - uz(s, z - HH)) / (2 * HH) }
def om(I s, I z) { -> (us(s, z + HH) - us(s, z - HH)) / (2 * HH) - (uz(s + HH, z) - uz(s - HH, z)) / (2 * HH) }
def newton(I x, I y, I i) { if i >= 8 { -> y } -> newton(x, (y + x / y) / 2, i + 1) }
def scale(I y, I k) { if k == 0 { -> y } if k > 0 { -> scale(y * 2, k - 1) } -> scale(y / 2, k + 1) }
def sq4(I x, I k) { if x < 1 { -> sq4(x * 4, k - 1) } if x >= 4 { -> sq4(x / 4, k + 1) } -> scale(newton(x, 1.5, 0), k) }
def sqrtz(I x) { if x <= 0 { -> 0 } -> sq4(x, 0) }
def ab(I x) { if x < 0 { -> 0 - x } -> x }
def mx(I a, I b) { if a > b { -> a } -> b }
def scan(I i, I j, I n, I a0, I a1, I a2, I a3, I a4) {
  if i >= n { -> [a0, a1, a2, a3, a4] }
  if j >= n { -> scan(i + 1, 0, n, a0, a1, a2, a3, a4) }
  I s <- 0.05 + 1.9 * i / n  I z <- 0 - 0.95 + 1.9 * j / n  I r2 <- s * s + z * z
  if r2 < 0.98 {
    I e1 <- mx(ab(us(s, z) - 1.5 * s * z), ab(uz(s, z) - 1.5 * (1 - z * z - 2 * s * s)))
    -> scan(i, j + 1, n, mx(a0, e1), mx(a1, ab(div(s, z))), mx(a2, ab(om(s, z) / s - 7.5)), a3, a4)
  }
  if r2 > 1.02 { -> scan(i, j + 1, n, a0, mx(a1, ab(div(s, z))), a2, mx(a3, ab(om(s, z))), a4 + 1) }
  -> scan(i, j + 1, n, a0, a1, a2, a3, a4)
}
'''
def run(src):
    open('/tmp/claude-0/hill.i13','w').write(src); r=subprocess.run([I13,'run','/tmp/claude-0/hill.i13'],capture_output=True,text=True)
    if 'RUN OK' not in r.stdout: raise RuntimeError(r.stdout[-500:]+r.stderr[-500:])
    return dict(re.findall(r'^(\w+) = (\S+)$',r.stdout,re.M)),int(re.search(r'(\d+) step',r.stdout).group(1))
v,s=run(LIB+'I R <- scan(0, 0, 40, 0, 0, 0, 0, 0)\nI ERR_U <- R[0]\nI MAX_DIV <- R[1]\nI ERR_OM_IN <- R[2]\nI MAX_OM_OUT <- R[3]\nI N_OUT <- R[4]\n')
print('checks over a 40 x 40 grid of the cut (s in 0.05..1.95, z in -0.95..0.95):',{k:v[k] for k in ('ERR_U','MAX_DIV','ERR_OM_IN','MAX_OM_OUT','N_OUT')},'steps',s)
json.dump(dict(checks={k:float(v[k]) for k in ('ERR_U','MAX_DIV','ERR_OM_IN','MAX_OM_OUT','N_OUT')},steps=s),open('hill_checks.json','w'),indent=1)

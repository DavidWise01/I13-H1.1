r"""Inner shell, (( galactic ; einstein / HAWKING \ rosen )), at physics level 0, in I-13:
 T_H = hbar c^3 / (8 pi G M k_B). Inputs (stated, not derived): hbar, c, G, k_B (SI), solar mass, and the mass of the
 galactic-centre black hole taken as 4.3 million solar masses. Control: one solar mass must give about 6.2e-8 K.
 Also the Casimir pressure between ideal plates, pi^2 hbar c / (240 d^4), at d = 1 micrometre (middle shell), and the
 c = 0 Julia boundary (outer shell): z -> z^2 keeps |z| = 1 on the circle, and 1.001 escapes."""
import subprocess,re,math,sys
sys.path.insert(0,'/home/claude/infer'); from gen import lit
I13='/home/claude/i13-h1.1/target/release/i13'
K=dict(HBAR=1.054571817e-34,C=299792458.0,G=6.6743e-11,KB=1.380649e-23,MSUN=1.98847e30,PI=3.141592653589793,MSGR=4.3e6,D=1e-6)
src=''.join(f'I {k} <- {lit(v)}\n' for k,v in K.items())+'''
def th(I m) { -> HBAR * C * C * C / (8 * PI * G * m * KB) }
I T_SUN_K_E8 <- th(MSUN) * 100000000
I T_SGR_K_E14 <- th(MSGR * MSUN) * 100000000000000
I CASIMIR_PA <- PI * PI * HBAR * C / (240 * D * D * D * D)
def it(I z, I n) { if n <= 0 { -> z } -> it(z * z, n - 1) }
I JULIA_ON <- it(1, 60)
I JULIA_OUT_ESC <- it(1.001, 14)
'''
open('/tmp/claude-0/hk.i13','w').write(src); r=subprocess.run([I13,'run','/tmp/claude-0/hk.i13'],capture_output=True,text=True)
v=dict(re.findall(r'^(\w+) = (\S+)$',r.stdout,re.M)); print({k:v[k] for k in ('T_SUN_K_E8','T_SGR_K_E14','CASIMIR_PA','JULIA_ON','JULIA_OUT_ESC')})
th=lambda m: K['HBAR']*K['C']**3/(8*math.pi*K['G']*m*K['KB'])
print('python: T_sun',th(K['MSUN']),'K | T_SgrA*',th(K['MSGR']*K['MSUN']),'K | Casimir',math.pi**2*K['HBAR']*K['C']/(240*K['D']**4),'Pa | CMB 2.7255 K is',2.7255/th(K['MSGR']*K['MSUN']),'x hotter than SgrA*')

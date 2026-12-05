r"""Scale to a real hot proton, in I-13 (inputs stated, AMBER): kT = 1.353 keV (solar-core temperature, from examples/sc_warm),
 B = 5 T, major radius R = 1.65 m, minor radius a = 0.5 m. Thermal average of (v_par^2 + v_perp^2/2) = 2 kT/m, so the
 average vertical drift is 2 kT / (q B R); ions go one way, electrons the other."""
import subprocess,re,sys
sys.path.insert(0,'/home/claude/infer'); from gen import lit
src=f'''I KT_EV <- 1352.921322156793
I B <- 5
I R <- 1.65
I A <- 0.5
I VD <- 2 * KT_EV / (B * R)
I T_CROSS_MS <- A / VD * 1000
'''
open('/tmp/claude-0/sc.i13','w').write(src); r=subprocess.run(['/home/claude/i13-h1.1/target/release/i13','run','/tmp/claude-0/sc.i13'],capture_output=True,text=True)
print('\n'.join(l for l in r.stdout.splitlines() if l.startswith(('VD','T_CROSS'))))

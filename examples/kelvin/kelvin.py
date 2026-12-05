"""Turn the dimensionless noise gamma = k_B T / E_J into kelvin, in I-13: E_J / k_B = hbar I_c / (2 e k_B).
 I_c (the junction's critical current) is a stated input: 1 uA and 100 uA. Constants SI (e and k_B exact by definition)."""
import subprocess,re,sys
sys.path.insert(0,'/home/claude/infer'); from gen import lit
K=dict(HBAR=1.054571817e-34,E=1.602176634e-19,KB=1.380649e-23,IC1=1e-6,IC2=1e-4)
src=''.join(f'I {k} <- {lit(v)}\n' for k,v in K.items())+'''
def ej(I ic) { -> HBAR * ic / (2 * E * KB) }
I EJ_1UA <- ej(IC1)
I EJ_100UA <- ej(IC2)
I T_G01_1UA <- 0.1 * ej(IC1)
I T_G02_1UA <- 0.2 * ej(IC1)
I T_G01_100UA <- 0.1 * ej(IC2)
I T_G02_100UA <- 0.2 * ej(IC2)
'''
open('/tmp/claude-0/kv.i13','w').write(src); r=subprocess.run(['/home/claude/i13-h1.1/target/release/i13','run','/tmp/claude-0/kv.i13'],capture_output=True,text=True)
print('\n'.join(l for l in r.stdout.splitlines() if l.startswith(('EJ','T_'))))

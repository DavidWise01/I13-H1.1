r"""Level-0 dip toward the toroidal, gyroscopic, solar direction, in I-13. Inputs stated (AMBER): solar-core temperature
 15.7 MK, a toroidal-device field of 5 T. Physics constants SI / CODATA.
 (1) p + p in the solar core: Gamow energy E_G = 2 mu c^2 (pi alpha)^2 (mu = m_p / 2), Gamow peak E0 = (E_G (kT)^2 / 4)^(1/3),
     width 4 sqrt(E0 kT / 3), suppression exp(-3 E0 / kT).
 (2) Gyration: a thermal proton at the same kT in 5 T: cyclotron frequency eB/m, Larmor radius sqrt(kT/m) / (eB/m)."""
import subprocess,re,sys
sys.path.insert(0,'/home/claude/infer'); from gen import lit
LIB=open('/home/claude/scshift/scshift.py').read().split("LIB='''")[1].split("'''")[0]
K=dict(KB=1.380649e-23,EV=1.602176634e-19,MPC2=938.27208816e6,ALPHA=0.0072973525693,PI=3.141592653589793,MP=1.67262192369e-27,T=15.7e6,B=5.0)
src=''.join(f'I {k} <- {lit(v)}\n' for k,v in K.items())+LIB+'''
def cbrt(I x, I y, I i) { if i >= 60 { -> y } -> cbrt(x, (2 * y + x / (y * y)) / 3, i + 1) }
I KT_EV <- KB * T / EV
I EG_EV <- 2 * (MPC2 / 2) * (PI * ALPHA) * (PI * ALPHA)
I E0_EV <- cbrt(EG_EV * KT_EV * KT_EV / 4, 1000, 0)
I WIDTH_EV <- 4 * sqrtz(E0_EV * KT_EV / 3)
I SUPPRESS <- expz(0 - 3 * E0_EV / KT_EV)
I PEAK_OVER_KT <- E0_EV / KT_EV
I WC <- EV * B / MP
I VTH <- sqrtz(KB * T / MP)
I RL_MM <- VTH / WC * 1000
'''
open('/tmp/claude-0/dip.i13','w').write(src); r=subprocess.run(['/home/claude/i13-h1.1/target/release/i13','run','/tmp/claude-0/dip.i13'],capture_output=True,text=True)
print('\n'.join(l for l in r.stdout.splitlines() if re.match(r'^(KT_EV|EG_EV|E0_EV|WIDTH_EV|SUPPRESS|PEAK_OVER_KT|WC|VTH|RL_MM) =',l)))
import math
kT=1.380649e-23*15.7e6/1.602176634e-19; EG=938.27208816e6*(math.pi*0.0072973525693)**2; E0=(EG*kT*kT/4)**(1/3)
print('python check: kT',kT,'EG',EG,'E0',E0,'width',4*math.sqrt(E0*kT/3),'suppression',math.exp(-3*E0/kT))

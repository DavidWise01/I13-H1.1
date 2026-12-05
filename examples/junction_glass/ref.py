# scipy references: Lifshitz Casimir ENERGY per area, plasma model, vacuum gap.
# E/A = (hbar c / (32 pi^2 d^3)) * I,  I = int_0^inf dx x int_0^x dz sum_p ln(1 - r_p^2 e^-x);  ideal: I = -4 pi^4 / 90.
import math
from scipy import integrate
HBAR=1.054571817e-34; C=299792458.0; EV=1.602176634e-19; KB=1.380649e-23
def I_E(Om):
    def lte(x): K=math.sqrt(x*x+Om*Om); r=(x-K)/(x+K); return math.log1p(-r*r*math.exp(-x))
    def ltm(x,z):
        K=math.sqrt(x*x+Om*Om); e=1+Om*Om/(z*z) if z>0 else float('inf')
        r=1.0 if z==0 else (e*x-K)/(e*x+K); return math.log1p(-r*r*math.exp(-x))
    te=integrate.quad(lambda x: x*x*lte(x),0,60,limit=500,points=[Om,10*Om])[0]
    tm=integrate.quad(lambda x: x*integrate.quad(lambda z: ltm(x,z),0,x,limit=300,points=[min(x,Om)] if Om<x else None)[0],0,60,limit=500,points=[Om,10*Om])[0]
    return te+tm
ideal=-4*math.pi**4/90
for name,wp in (('Al 15 eV',15.0),('electrum 9 eV',9.0)):
    for d in (1e-9,2e-9):
        Om=2*d*wp*EV/HBAR/C; I=I_E(Om); E=HBAR*C/(32*math.pi**2*d**3)*I
        print(f'{name} d={d*1e9:.0f} nm  Omega={Om:.4f}  I={I:.6f}  I/ideal={I/ideal:.6f}  E/A={E:.6e} J/m^2  E(1um^2)/k={E*1e-12/KB:.4e} K')

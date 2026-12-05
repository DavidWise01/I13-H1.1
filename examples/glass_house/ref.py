# independent references (scipy) for the electrum Casimir numbers, plasma model, before any I-13 code
import numpy as np, math
from scipy import integrate
HBAR=1.054571817e-34; C=299792458.0; EV=1.602176634e-19; KB=1.380649e-23
WP=9.0*EV/HBAR
def eta(d):
    Om=2*d*WP/C
    def FTE(x): K=math.sqrt(x*x+Om*Om); r=(x-K)/(x+K); return 1/(math.exp(x)/r**2-1) if r!=0 else 0
    def FTM(x,z):
        if z==0: return 1/(math.exp(x)-1)
        e=1+Om*Om/(z*z); K=math.sqrt(x*x+Om*Om); r=(e*x-K)/(e*x+K); return 1/(math.exp(x)/r**2-1)
    te=integrate.quad(lambda x: x**3*FTE(x),0,80,limit=400)[0]
    tm=integrate.quad(lambda x: x**2*integrate.quad(lambda z: FTM(x,z),0,x,limit=200)[0],0,80,limit=400)[0]
    return (te+tm)/(2*math.pi**4/15)
for d in (1e-7,3e-7,1e-6): print('d',d,'eta (plasma, wp 9 eV)',eta(d))
Om=2*1e-6*WP/C
J=integrate.quad(lambda x: x*x/(math.exp(x)/((x-math.sqrt(x*x+Om*Om))/(x+math.sqrt(x*x+Om*Om)))**2-1),0,80,limit=400)[0]
for T in (1.0,300.0):
    d=1e-6; dP=(KB*T/(8*math.pi*d**3))*0.5*J; Pid=math.pi**2*HBAR*C/(240*d**4)
    print('T',T,'Drude-plasma gap (l=0 TE) / ideal pressure at 1 um:',dP/Pid)

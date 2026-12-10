"""fine_step v0 diagnosis 2: the solver's own viscous dissipation rate DIS = 2*PI*NU*H^2*dsm(X) (as in wide.Sim stage A) at X0 and X2;
trapezoid over one step gives the viscous energy change; compare with the measured change (E0, E2 copied from stA.out / efin.out)."""
import sys,json; sys.path.insert(0,'../ring_wide'); sys.path.insert(0,'../machina'); import wide; from wide import arr; from launch import Ledger
LG=Ledger('fs_ledger.json',18.0e6,0.5e6)
X0=json.load(open('../leak_scale/fine_init.json')); X2=json.load(open('stB.json'))['X2']
src=wide.lib(15,64,0.01,0.0166,lim='minmod')+wide.SQ+f'''I XA <- {arr(X0)}
I XB <- {arr(X2)}
I E0 <- 0.5583544251787753
I E2 <- 0.5519150865649819
I DIS0 <- 2 * PI * NU * dsm(XA, 0, 0, MN) * H * H
I DIS2 <- 2 * PI * NU * dsm(XB, 0, 0, MN) * H * H
I VISC <- DT * (DIS0 + DIS2) / 2
I VISC_PCT <- 100 * VISC / E0
I DE_PCT <- 100 * (E2 - E0) / E0
I VISC_SHARE <- VISC / (E2 - E0)
I REST_PCT <- DE_PCT - VISC_PCT
'''
v,n=LG.launch('diag2',src,250000); print({k:v[k] for k in ('DIS0','DIS2','VISC_PCT','DE_PCT','VISC_SHARE','REST_PCT')})

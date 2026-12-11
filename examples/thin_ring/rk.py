"""thin_ring v0+7: the impulse centroid's speed of the free-space Gaussian ring, with no grid. The filament-ring velocity
kernel (K, E by rq.py's AGM) summed over equal-mass core pieces (n_u midpoints in u = exp(-rho^2/a^2) on [e^-9, 1], n_t
angles); dZ/dt = sum m m' (2 zeta s u_s + s^2 u_z) / sum m s^2 over the upper-half targets (the mirror makes the lower half equal).
Usage: rk.py chk | part TAG A NU NT C0 C1 | cmb"""
import sys,re,json
sys.path.insert(0,'../ring_wide'); sys.path.insert(0,'../machina')
from launch import Ledger
src0=open('rq.py').read(); ns={}; exec(src0[:src0.find("if job in ('leg','legkb')")],ns); BASE=ns['BASE']
import os
LG=Ledger(*{'tr6':('tr6_ledger.json',34.0e6,1.0e6),'tr7':('tr7_ledger.json',18.0e6,1.0e6),'tr9':('tr9_ledger.json',9.5e6,0.3e6)}[os.environ.get('RKL','tr6')])   # v0+8: RKL=tr7
LIB=BASE+'''def cos_h(I x2, I k, I n) { if k >= n { -> 1 } -> 1 - x2 / ((2 * k - 1) * (2 * k)) * cos_h(x2, k + 1, n) }
def sin_h(I x2, I k, I n) { if k >= n { -> 1 } -> 1 - x2 / ((2 * k) * (2 * k + 1)) * sin_h(x2, k + 1, n) }
def red(I t) { if t > PI { -> t - 2 * PI } -> t }
def cs(I t) { I x <- red(t)  -> cos_h(x * x, 1, 16) }
def sn(I t) { I x <- red(t)  -> x * sin_h(x * x, 1, 16) }
def ath(I y, I y2, I t, I k, I acc) { if k > 60 { -> acc } -> ath(y, y2, t * y2, k + 2, acc + t / k) }
def lnm(I m) { I y <- (m - 1) / (m + 1) -> 2 * ath(y, y * y, y, 1, 0) }
def lnx(I x, I k) { if x >= 2 { -> lnx(x / 2, k + 1) } -> k * lnm(2) + lnm(x) }
def ln1(I x) { if x >= 1 { -> lnx(x, 0) } -> 0 - lnx(1 / x, 0) }
def ks(I a) { -> (lnx(8 * RR / a, 0) - 0.558) / (4 * PI * RR) }
def kv(I s, I z, I sp, I zp) { I dz <- z - zp  I A <- (s + sp) * (s + sp) + dz * dz  I B <- (s - sp) * (s - sp) + dz * dz
  I k2 <- 4 * s * sp / A  I R <- agm(1, sqrtz(1 - k2), sqrtz(k2), 1, 0.5 * k2, 0)  I KK <- PI / (2 * R[0])  I EE <- KK * (1 - R[1])
  I q <- 2 * PI * sqrtz(A)  I uz <- (KK + (sp * sp - s * s - dz * dz) / B * EE) / q
  I us <- dz * (0 - KK + (sp * sp + s * s + dz * dz) / B * EE) / (q * s)  -> [us, uz] }
'''
UL=1/2.718281828459045**9
def nodes(a,nu,nt):
    return LIB+f'''I CA <- {a}
I NUU <- {nu}
I NT <- {nt}
I N <- {nu*nt}
I UL <- {UL!r}
I DU <- (1 - UL) / NUU
I MM <- DU / NT
def rh(I j) {{ I ku <- (j - j % NT) / NT  I u <- UL + (ku + 0.5) * DU  -> CA * sqrtz(0 - ln1(u)) }}
def th(I j) {{ -> (j % NT + 0.5) * 2 * PI / NT }}
def ms(I T, I j) {{ if j >= N {{ -> T }} T[j] <- RR + rh(j) * cs(th(j)) -> ms(T, j + 1) }}
def mz(I T, I j) {{ if j >= N {{ -> T }} T[j] <- Z0 + rh(j) * sn(th(j)) -> mz(T, j + 1) }}
I S <- ms({'['+', '.join(['0']*(nu*nt))+']'}, 0)
I ZS <- mz({'['+', '.join(['0']*(nu*nt))+']'}, 0)
def vel(I S, I ZS, I i, I j, I us, I uz) {{ if j >= N {{ -> [us, uz] }} if j == i {{ -> vel(S, ZS, i, j + 1, us, uz) }}
  I v <- kv(S[i], ZS[i], S[j], ZS[j]) -> vel(S, ZS, i, j + 1, us + v[0], uz + v[1]) }}
def tg(I S, I ZS, I c, I c1, I num, I numz, I den) {{ if c >= c1 {{ -> [num, numz, den] }}
  I HT <- NT / 2  I i <- (c - c % HT) / HT * NT + c % HT  I s <- S[i]  I ze <- ZS[i] - Z0  I v <- vel(S, ZS, i, 0, 0, 0)
  -> tg(S, ZS, c + 1, c1, num + MM * MM * (2 * ze * s * v[0] + s * s * v[1]), numz + MM * MM * s * s * v[1], den + MM * s * s) }}
'''
job=sys.argv[1]
if job=='chk':
    src=LIB+'''I D <- 0.0001
def rel(I x, I y) { I r <- (x - y) / y  if r < 0 { -> 0 - r } -> r }
I P1 <- kv(0.43, 1.05, 0.47, 0.98)
I UZ1D <- (kf(0.43 + D, 1.05, 0.47, 0.98) - kf(0.43 - D, 1.05, 0.47, 0.98)) / (2 * D) / 0.43
I US1D <- 0 - (kf(0.43, 1.05 + D, 0.47, 0.98) - kf(0.43, 1.05 - D, 0.47, 0.98)) / (2 * D) / 0.43
I P2 <- kv(0.2, 1.3, 0.45, 1.0)
I UZ2D <- (kf(0.2 + D, 1.3, 0.45, 1.0) - kf(0.2 - D, 1.3, 0.45, 1.0)) / (2 * D) / 0.2
I US2D <- 0 - (kf(0.2, 1.3 + D, 0.45, 1.0) - kf(0.2, 1.3 - D, 0.45, 1.0)) / (2 * D) / 0.2
I UZ1 <- P1[1]
I US1 <- P1[0]
I UZ2 <- P2[1]
I US2 <- P2[0]
I E1 <- rel(UZ1, UZ1D) + rel(US1, US1D)
I E2 <- rel(UZ2, UZ2D) + rel(US2, US2D)
I E_E9 <- (E1 + E2) * 1000000000
I K1OK <- 0
if E1 < 0.000001 { if E2 < 0.000001 { K1OK <- 1 } }
I KS11 <- ks(0.11)
'''
    v,_=LG.launch('rk_chk',src,60000); print({k:v[k] for k in ('UZ1','UZ1D','US1','US1D','UZ2','UZ2D','US2','US2D','E_E9','K1OK','KS11')})
elif job=='part':
    tag,a,nu,nt,c0,c1=sys.argv[2],sys.argv[3],int(sys.argv[4]),int(sys.argv[5]),int(sys.argv[6]),int(sys.argv[7])
    calls=(c1-c0)*(nu*nt-1)
    src=nodes(a,nu,nt)+f'''I R <- tg(S, ZS, {c0}, {c1}, 0, 0, 0)
I NUM <- R[0]
I NUMZ <- R[1]
I DEN <- R[2]
'''
    v,n=LG.launch(f'rk_{tag}',src,calls*3200+100000); print(tag,v['NUM'],v['NUMZ'],v['DEN'],'steps/call',round(n/calls))
else:
    P=lambda f:dict(re.findall(r'^(\w+) = (\S+)$',open(f).read(),re.M))
    groups=json.load(open(os.environ.get('RKG','rk_groups.json')))   # {name: [a, [part tags]]}
    src=LIB+'I GAM <- 1 - '+repr(UL)+'\n'
    for g,(a,tags) in groups.items():
        for q in ('NUM','NUMZ','DEN'):
            src+=f'I {q}_{g} <- '+' + '.join(P(f'rk_{t}.out')[q] for t in tags)+'\n'
        src+=f'''I U_{g} <- NUM_{g} / DEN_{g}
I UZO_{g} <- NUMZ_{g} / DEN_{g}
I K_{g} <- ks({a})
I RAT_{g} <- U_{g} / GAM / K_{g}
I RATZ_{g} <- UZO_{g} / GAM / K_{g}
'''
    if os.environ.get('RKC')=='rk_cmb8': src+='''def ab(I x) { if x < 0 { -> 0 - x } -> x }
I G1D <- ab(RAT_T812 - 1)
I G1OK <- 0
if G1D < 0.01 { G1OK <- 1 }
I G2D <- RAT_T812 - RAT_T612
I G2OK <- 0
if G2D > 0.002 { if G2D < 0.006 { G2OK <- 1 } }
I SHARE <- RAT_M812 / RAT_T812
I KBD <- ab(RATZ_T812 - RAT_T812) / RAT_T812
I KBOK <- 0
if KBD > 0.01 { KBOK <- 1 }
'''
    else: src+='''def ab(I x) { if x < 0 { -> 0 - x } -> x }
I F0D <- ab(RAT_T612 - 1)
I F0OK <- 0
if F0D < 0.01 { F0OK <- 1 }
I F1D <- ab(RAT_M812 - RAT_M612) / RAT_M812
I F1OK <- 0
if F1D < 0.005 { F1OK <- 1 }
I F2D <- ab(RAT_M812 - 1)
I F2OK <- 0
if F2D < 0.03 { F2OK <- 1 }
I KBD <- ab(RATZ_M812 - RAT_M812) / RAT_M812
I KBOK <- 0
if KBD > 0.01 { KBOK <- 1 }
I EXT_M <- RAT_M812 + (RAT_M812 - RAT_M612) * (1 / 64) / (1 / 36 - 1 / 64)
I GRIDW <- 0.8282113519427158 / RAT_M812
'''
    stem=os.environ.get('RKC','rk_cmb'); open(stem+'.i13','w').write(src)
    v,_=LG.launch(stem,src,200000); print({k:v[k] for k in v if k.startswith(('U_','K_','RAT','F0','F1','F2','KB','EXT','GRIDW','G1','G2','SHARE'))})

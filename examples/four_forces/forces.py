r"""Four forces at the primitive level, and the fusion/fission principle built from them (I-13).
 Glyphs: --&-- weak, --@-- electromagnetic, --#-- strong, --~-- fusion/fission.
 Part 1, the forces as exchange potentials V(r) = -alpha_eff hbar c e^{-r/lambda} / r, lambda = hbar/(m c) of the carrier:
   @ photon (massless, alpha = 1/137.036), # pion (139.57 MeV, g^2/4pi = 13.6), & W (80379 MeV, g_w = 0.65 -> alpha_w = g_w^2/4pi).
   Dimensionless strength at distance r: alpha_eff(r) = r |V| / (hbar c). Ranges, and where each pair of curves crosses (bisection in log r).
   Gravity between two protons (G m_p^2 / hbar c) is printed once for scale; it was not asked for.
 Part 2, ~ from the forces: a nucleus as A nucleons packed face-centred-cubic with a nearest-neighbour bond eps (# short range,
   saturating), bond count measured on spherical fcc clusters and fitted as 6A - c A^{2/3}; the Coulomb self-energy of a
   uniform sphere (@), its 3/5 found by numerical integration; the Pauli cost of N != Z from two Fermi seas (exact 5/3 powers)
   at nuclear density 0.16 fm^-3. One calibration: eps from the binding of 16O (127.62 MeV, a measured value).
   B(A, Z) maximised over Z for every A; then the peak of B/A, and Q of a fusion (12C + 12C -> 24Mg) and a fission (236 -> 2 x 118).
   Known-bad: the Coulomb term switched off; fission must then stop releasing energy."""
import subprocess,re,json,os,sys
I13='/home/claude/i13-h1.1/target/release/i13'
def run(src):
    fn=f'/tmp/claude-0/ff_{os.getpid()}.i13'; open(fn,'w').write(src); r=subprocess.run([I13,'run',fn],capture_output=True,text=True)
    if 'RUN OK' not in r.stdout: raise RuntimeError(r.stdout[-900:]+r.stderr[-900:])
    return {k:float(v) for k,v in re.findall(r'^(\w+) = (\S+)$',r.stdout,re.M)},int(re.search(r'(\d+) step',r.stdout).group(1))
MATH=r'''
I LN2 <- 0.6931471805599453
def ehalf(I x, I k, I t, I s) { if k > 30 { -> s } I t2 <- t * x / k -> ehalf(x, k + 1, t2, s + t2) }
def expz(I x) { if x < 0 { -> 1 / expz(0 - x) } if x > 1 { I h <- expz(x / 2) -> h * h } -> ehalf(x, 1, 1, 1) }
def lnr(I y, I k, I t, I s) { if k > 60 { -> s } -> lnr(y, k + 2, t * y * y, s + t / k) }
def lnz(I x) { if x > 2 { -> lnz(x / 2) + LN2 } if x < 1 { -> lnz(x * 2) - LN2 } I y <- (x - 1) / (x + 1) -> 2 * lnr(y, 1, y, 0) }
def cb(I x, I y, I i) { if i >= 7 { -> y } -> cb(x, (2 * y + x / (y * y)) / 3, i + 1) }
def cbrt(I x) { if x <= 0 { -> 0 } if x > 8 { -> 2 * cbrt(x / 8) } if x < 1 { -> cbrt(x * 8) / 2 } -> cb(x, 1.4, 0) }
I CHK_CBRT <- cbrt(1000) - 10
def ab(I x) { if x < 0 { -> 0 - x } -> x }
'''
P1=MATH+r'''
I HC <- 197.3269804
I AEM <- 1 / 137.035999
I AS <- 13.6
I AW <- 0.65 * 0.65 / (4 * 3.141592653589793)
I LPI <- HC / 139.57
I LW <- HC / 80379
I LEM <- 1000000000000
def ae(I a, I lam, I r) { -> a * expz(0 - r / lam) }
def cross(I a1, I l1, I a2, I l2, I lo, I hi, I i) { if i >= 200 { -> (lo + hi) / 2 } I mid <- expz((lnz(lo) + lnz(hi)) / 2)
  if ae(a1, l1, mid) > ae(a2, l2, mid) { -> cross(a1, l1, a2, l2, mid, hi, i + 1) } -> cross(a1, l1, a2, l2, lo, mid, i + 1) }
I RANGE_PI <- LPI
I RANGE_W <- LW
I X_SEM <- cross(AS, LPI, AEM, LEM, 0.001, 1000, 0)
I X_WEM <- cross(AW, LW, AEM, LEM, 0.0000001, 1, 0)
I X_SW <- cross(AS, LPI, AW, LW, 0.0000001, 10, 0)
I S_0001 <- ae(AS, LPI, 0.001)
I W_0001 <- ae(AW, LW, 0.001)
I S_1 <- ae(AS, LPI, 1)
I W_1 <- ae(AW, LW, 1)
I W_0p01 <- ae(AW, LW, 0.01)
I S_10 <- ae(AS, LPI, 10)
I GRAV <- 6.6743 * 1.67262192 * 1.67262192 / (1.054571817 * 2.99792458) * expz(0 - 39 * lnz(10))
I CHK_E1 <- expz(1)
I CHK_LN10 <- lnz(10)
'''
GEO=MATH+r'''
def par(I x) { -> x % 2 }
def inb(I i, I j, I k, I R2) { if par(i + j + k + 30) == 1 { -> 0 } if i * i + j * j + k * k <= R2 { -> 1 } -> 0 }
def nb(I i, I j, I k, I R2) { -> inb(i + 1, j + 1, k, R2) + inb(i + 1, j - 1, k, R2) + inb(i - 1, j + 1, k, R2) + inb(i - 1, j - 1, k, R2) + inb(i + 1, j, k + 1, R2) + inb(i + 1, j, k - 1, R2) + inb(i - 1, j, k + 1, R2) + inb(i - 1, j, k - 1, R2) + inb(i, j + 1, k + 1, R2) + inb(i, j + 1, k - 1, R2) + inb(i, j - 1, k + 1, R2) + inb(i, j - 1, k - 1, R2) }
def ck(I R2, I L, I i, I j, I k, I a, I b) { if k > L { -> [a, b] } if inb(i, j, k, R2) == 1 { -> ck(R2, L, i, j, k + 1, a + 1, b + nb(i, j, k, R2)) } -> ck(R2, L, i, j, k + 1, a, b) }
def cj(I R2, I L, I i, I j, I a, I b) { if j > L { -> [a, b] } I T <- ck(R2, L, i, j, 0 - L, 0, 0) -> cj(R2, L, i, j + 1, a + T[0], b + T[1]) }
def cnt(I R2, I L, I i, I j, I k, I a, I b) { if i > L { -> [a, b / 2] } I T <- cj(R2, L, i, 0 - L, 0, 0) -> cnt(R2, L, i + 1, j, k, a + T[0], b + T[1]) }
def coul(I n, I k, I acc) { if k >= n { -> acc } I r <- (k + 0.5) / n -> coul(n, k + 1, acc + r * r * r / r * 3 * r * r / n) }
'''
def p2(K):
    lines=''.join(f'I C{q} <- cnt({q}, 7, 0 - 7, 0 - 7, 0 - 7, 0, 0)\nI A{q} <- C{q}[0]\nI B{q} <- C{q}[1]\n' for q in K)
    return GEO+lines+'I U35 <- coul(4000, 0, 0)\n'
P3=MATH+r'''
I HC <- 197.3269804
I RHO <- 0.16
I EF <- (HC * HC / (2 * 938.92)) * cbrt(3 * 3.141592653589793 * 3.141592653589793 * RHO / 2) * cbrt(3 * 3.141592653589793 * 3.141592653589793 * RHO / 2)
I R0 <- cbrt(3 / (4 * 3.141592653589793 * RHO))
I AC <- U35 * 1.439964548 / R0 * KC
def p23(I x) { I c <- cbrt(x) -> c * c }
def bind(I A, I Z) { I N <- A - Z
  I kin <- 0.6 * EF * (N * p23(2 * N / A) + Z * p23(2 * Z / A)) - 0.6 * EF * A
  -> EPS * (6 * A - CS * p23(A)) - kin - ASP * (N - Z) * (N - Z) / A - AC * Z * (Z - 1) / cbrt(A) }
def bestz(I A, I Z, I bz, I bb) { if Z > A / 2 + 2 { -> [bz, bb] } I b <- bind(A, Z) if b > bb { -> bestz(A, Z + 1, Z, b) } -> bestz(A, Z + 1, bz, bb) }
def bmax(I A) { I R <- bestz(A, (A - A % 3) / 3, 0, 0 - 1000000) -> R[1] }
def peak(I A, I amax, I pa, I pb) { if A > amax { -> [pa, pb] } I b <- bmax(A) / A if b > pb { -> peak(A + 1, amax, A, b) } -> peak(A + 1, amax, pa, pb) }
I EPS <- (127.62 + AC * 8 * 7 / cbrt(16)) / (6 * 16 - CS * p23(16))
I PK <- peak(4, 260, 0, 0)
I PEAK_A <- PK[0]
I PEAK_BA <- PK[1]
I Z56 <- bestz(56, 18, 0, 0 - 1000000)[0]
I Z238 <- bestz(238, 79, 0, 0 - 1000000)[0]
I Q_FUS <- bmax(24) - 2 * bmax(12)
I Q_FIS <- 2 * bmax(118) - bmax(236)
I BA_4 <- bmax(4) / 4
I BA_16 <- bmax(16) / 16
I BA_120 <- bmax(120) / 120
I BA_238 <- bmax(238) / 238
I E_F <- EF
I A_C <- AC
I EPS_OUT <- EPS
'''
if __name__=='__main__' and len(sys.argv)==1:
    out={}
    v,s=run(P1); out['forces']=v; vm=s; print({k:f'{x:.4g}' for k,x in v.items()},s,flush=True)
    K=[2,4,6,8,10,12,14,16,18,20,22,24,26,28,30,32,34,36,38,40,42,44,46,48,50]
    pts=[]
    for q in K:
        L=int(q**0.5)+1
        v,s=run(GEO+f'I C <- cnt({q}, {L}, 0 - {L}, 0 - {L}, 0 - {L}, 0, 0)\nI AA <- C[0]\nI BB <- C[1]\n'); vm+=s; pts.append((v['AA'],v['BB']))
    v,s=run(GEO+'I U35 <- coul(4000, 0, 0)\n'); vm+=s
    out['cluster']=pts; out['U35']=v['U35']; print(pts,flush=True); print('coulomb 3/5 ->',v['U35'],flush=True)
    # fit bonds = 6A - c A^{2/3} in I-13 (least squares for c over clusters with A >= 13)
    fit=MATH+''.join(f'I a{i} <- {a}\nI b{i} <- {b}\n' for i,(a,b) in enumerate(pts))+'def p23(I x) { I c <- cbrt(x) -> c * c }\n'
    sel=[i for i,(a,b) in enumerate(pts) if a>=13]
    fit+='I NUM <- '+' + '.join(f'(6 * a{i} - b{i}) * p23(a{i})' for i in sel)+'\nI DEN <- '+' + '.join(f'p23(a{i}) * p23(a{i})' for i in sel)+'\nI CS <- NUM / DEN\n'
    fit+='I RMS <- '+' + '.join(f'(6 * a{i} - CS * p23(a{i}) - b{i}) * (6 * a{i} - CS * p23(a{i}) - b{i}) / (b{i} * b{i})' for i in sel)+'\n'
    v,s=run(fit); vm+=s; out['CS']=v['CS']; out['fit_rel_rms']=(v['RMS']/len(sel))**0.5; print('surface coefficient c',v['CS'],'rel rms',out['fit_rel_rms'],flush=True)
    hdr=lambda kc,asp: f'I U35 <- {out["U35"]!r}\nI KC <- {kc}\nI CS <- {out["CS"]!r}\nI ASP <- {asp!r}\n'
    light=P3[:P3.index('I PK <- ')]+'I ZZ <- bestz(56, 18, 0, 0 - 1000000)[0]\n'
    def z56(asp):
        nonlocal_vm[0]+=0
        v,s=run(hdr(1,asp)+light); nonlocal_vm[0]+=s; return v['ZZ']
    nonlocal_vm=[0]
    def edge(target):
        lo,hi=0.0,60.0
        for _ in range(30):
            m=(lo+hi)/2
            if z56(m)>=target: hi=m
            else: lo=m
        return hi
    e26,e27=edge(26),edge(27); asp=(e26+e27)/2; vm+=nonlocal_vm[0]
    out['ASP_window']=[e26,e27]; out['ASP']=asp; print('ASP window for Z*(56)=26:',e26,e27,'->',asp,flush=True)
    for tag,kc,a in (('kinetic_only',1,0.0),('good',1,asp),('bad_no_coulomb',0,asp)):
        v,s=run(hdr(kc,a)+P3); vm+=s; out[tag]=v; print(tag,{k:round(x,4) for k,x in v.items() if k in ('EPS','PEAK_A','PEAK_BA','Z56','Z238','Q_FUS','Q_FIS','BA_4','BA_16','BA_120','BA_238')},flush=True)
    out['vm']=vm; json.dump(out,open('forces.json','w'),indent=1)

def curve(out):
    hdr=lambda kc,asp: f'I U35 <- {out["U35"]!r}\nI KC <- {kc}\nI CS <- {out["CS"]!r}\nI ASP <- {asp!r}\n'
    base=P3[:P3.index('I PK <- ')]; res={}; vm=0
    for tag,kc,a in (('good',1,out['ASP']),('bad_no_coulomb',0,out['ASP'])):
        As=list(range(4,261,4)); v,s=run(hdr(kc,a)+base+''.join(f'I c{A} <- bmax({A}) / {A}\n' for A in As)); vm+=s
        res[tag]=[[A,v[f'c{A}']] for A in As]
    return res,vm
if __name__=='__main__' and len(sys.argv)>1 and sys.argv[1]=='curve':
    out=json.load(open('forces.json')); c,vm=curve(out); out['curve']=c; out['vm']+=vm; json.dump(out,open('forces.json','w'),indent=1); print('curve vm',vm)

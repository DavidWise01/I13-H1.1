r"""v0+1: the scale {{ plank [[ earth (( sag a )) ]] }}, three bodies, and a halo for the toroid (I-13).
 1. Three bodies on one ladder, from G, hbar, c only plus each body's mass and size:
    Planck body (m_P = sqrt(hbar c / G)), Earth (5.972e24 kg, 6.371e6 m), Sgr A* (4.3e6 Msun).
    For each: Schwarzschild radius r_s = 2 G M / c^2, Compton wavelength hbar / (M c), compactness r_s / size.
 2. The galaxy with all three: Sgr A* at the centre, the Sun (and Earth) at 8.2 kpc, the halo that holds 230 km/s.
    Sphere of influence of Sgr A* (where its pull equals the flat curve's): r = G M / v0^2. Halo density from the
    unseen mass, rho = (1 / 4 pi r^2) dM/dr, against the flat-curve law v0^2 / (4 pi G r^2). Galactic year at 8.2 kpc,
    with and without the halo; Earth's year about the Sun for the nesting.
 3. The toroid's halo: outside the ring, a swirl u_phi(s) that holds the rim speed. Steady for any u_phi(s) (pressure
    balances it); circulation G(s) = s u_phi plays the enclosed mass. Flat halo: G grows like s, as M(<r) grows like r.
    Known-bad: a halo with constant circulation (a free vortex), whose speed falls as 1/s."""
import subprocess,re,json,os
I13='/home/claude/i13-h1.1/target/release/i13'
def run(s):
    fn=f'/tmp/claude-0/sc_{os.getpid()}.i13'; open(fn,'w').write(s); r=subprocess.run([I13,'run',fn],capture_output=True,text=True)
    if 'RUN OK' not in r.stdout: raise RuntimeError(r.stdout[-700:]+r.stderr[-700:])
    return {k:float(v) for k,v in re.findall(r'^(\w+) = (\S+)$',r.stdout,re.M)},int(re.search(r'(\d+) step',r.stdout).group(1))
SRC=r'''
I L10 <- 2.302585092994046
def ehalf(I x, I k, I t, I s) { if k > 30 { -> s } I t2 <- t * x / k -> ehalf(x, k + 1, t2, s + t2) }
def expz(I x) { if x < 0 { -> 1 / expz(0 - x) } if x > 1 { I h <- expz(x / 2) -> h * h } -> ehalf(x, 1, 1, 1) }
def lnr(I y, I k, I t, I s) { if k > 60 { -> s } -> lnr(y, k + 2, t * y * y, s + t / k) }
def lnz(I x) { if x > 2 { -> lnz(x / 2) + 0.6931471805599453 } if x < 1 { -> lnz(x * 2) - 0.6931471805599453 } I y <- (x - 1) / (x + 1) -> 2 * lnr(y, 1, y, 0) }
def lg(I x) { -> lnz(x) / L10 }
def p10(I n) { -> expz(n * L10) }
def nt(I x, I y, I i) { if i >= 60 { -> y } -> nt(x, (y + x / y) / 2, i + 1) }
def sq(I x) { if x <= 0 { -> 0 } if x > 4 { -> 2 * sq(x / 4) } if x < 1 { -> sq(x * 4) / 2 } -> nt(x, 1.5, 0) }
I G <- 6.6743 * p10(0 - 11)
I HB <- 1.054571817 * p10(0 - 34)
I C <- 299792458
I MSUN <- 1.98847 * p10(30)
I KPC <- 3.0856775814913673 * p10(19)
I MP <- sq(HB * C / G)
I LP <- sq(HB * G / (C * C * C))
I ME <- 5.972 * p10(24)
I RE <- 6371000
I MS <- 4300000 * MSUN
def rs(I M) { -> 2 * G * M / (C * C) }
def lc(I M) { -> HB / (M * C) }
I LOGM_P <- lg(MP)
I LOGM_E <- lg(ME)
I LOGM_S <- lg(MS)
I RS_P_OVER_LP <- rs(MP) / LP
I LC_P_OVER_LP <- lc(MP) / LP
I RS_E_MM <- rs(ME) * 1000
I COMPACT_E <- rs(ME) / RE
I RS_S_AU <- rs(MS) / 149597870700
I LOG_RE_OVER_LP <- lg(RE / LP)
I LOG_RGAL_OVER_RSS <- lg(8.2 * KPC / rs(MS))
I LOG_RSS_OVER_RE <- lg(rs(MS) / RE)
I GK <- 0.00000430091
I V0 <- 230
I MB <- 4300000
I RINFL_PC <- GK * MB / (V0 * V0) * 1000
def mvis(I r) { I x <- r / 2.6 -> 50000000000 * (1 - (1 + x) * expz(0 - x)) + 10000000000 * r * r / ((r + 0.5) * (r + 0.5)) + MB }
def mh(I r) { -> V0 * V0 * r / GK - mvis(r) }
def rho(I r) { I h <- 0.001 -> (mh(r + h) - mh(r - h)) / (2 * h) / (4 * 3.141592653589793 * r * r) }
def iso(I r) { -> V0 * V0 / (4 * 3.141592653589793 * GK * r * r) }
I RATIO_8 <- rho(8.2) / iso(8.2)
I RATIO_15 <- rho(15) / iso(15)
I RATIO_30 <- rho(30) / iso(30)
I RATIO_60 <- rho(60) / iso(60)
I VNOHALO_8 <- sq(GK * mvis(8.2) / 8.2)
I GALYR_MYR <- 2 * 3.141592653589793 * 8.2 * KPC / 1000 / V0 / (3.15576 * p10(13))
I GALYR_NOHALO_MYR <- 2 * 3.141592653589793 * 8.2 * KPC / 1000 / VNOHALO_8 / (3.15576 * p10(13))
I EARTH_YR_D <- 2 * 3.141592653589793 * sq(149597870700 * 149597870700 * 149597870700 / (G * MSUN)) / 86400
I EARTH_V_KMS <- sq(G * MSUN / 149597870700) / 1000
I ORBITS_PER_GALYR <- GALYR_MYR * 1000000
def halo(I s, I flat) { if s <= 1 { -> 0.148 } if flat > 0 { -> 0.148 } -> 0.148 / s }
I HFLAT_2 <- halo(2, 1)
I HFLAT_4 <- halo(4, 1)
I HFREE_2 <- halo(2, 0)
I HFREE_4 <- halo(4, 0)
I CIRC_FLAT_4_OVER_2 <- 4 * halo(4, 1) / (2 * halo(2, 1))
I CIRC_FREE_4_OVER_2 <- 4 * halo(4, 0) / (2 * halo(2, 0))
I MASS_4_OVER_2 <- (V0 * V0 * 4 / GK) / (V0 * V0 * 2 / GK)
'''
if __name__=='__main__':
    v,n=run(SRC); v['vm']=n; json.dump(v,open('scale.json','w'),indent=1)
    for k,x in v.items():
        if k not in ('L10','G','HB','C','MSUN','KPC','MP','LP','ME','RE','MS','GK','V0','MB'): print(k,f'{x:.5g}')

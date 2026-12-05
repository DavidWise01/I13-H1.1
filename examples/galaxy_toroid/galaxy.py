r"""The toroid as a galaxy analog, merged with the four forces (I-13).
 A. The swirling ring (issue 197, K = 3) read as a galaxy: its swirl u_phi along the midplane z = 0 is the analog's
    rotation curve; its poloidal flow up the core and down the outside is the analog's fountain. Control: K -> 0.05
    (almost no swirl) must give an almost flat-zero rotation curve.
 B. Gravity, the force left out last issue, on a Milky-Way-like visible mass: an exponential disk (5e10 Msun, scale
    2.6 kpc, enclosed mass treated spherically: v^2 = G M(<r)/r) plus a bulge (1e10 Msun, Hernquist a = 0.5 kpc).
    Its curve falls; holding the curve flat at 230 km/s needs extra unseen mass, computed at each radius.
 C. The forces sorted by scale inside the galaxy: the lightest ball of hydrogen whose centre can reach fusion
    temperature. Virial balance of a uniform ball, ions and electrons thermal plus electron degeneracy (Pauli, the
    same rule as the Fermi seas of the nucleus): kT(R) = G M m_p/(10 R) - E_F/5, maximised over R. Ignition input:
    T = 3e6 K. Known-bad: degeneracy removed; then kT grows without limit as the ball shrinks, and every mass ignites."""
import subprocess,re,json,os,sys
src=open('../swirl_ring/swirl.py').read(); exec(src[src.index('import subprocess'):src.index('def run(src)')])
def run(s):
    fn=f'/tmp/claude-0/gal_{os.getpid()}.i13'; open(fn,'w').write(s); r=subprocess.run([I13,'run',fn],capture_output=True,text=True)
    if 'RUN OK' not in r.stdout: raise RuntimeError(r.stdout[-700:]+r.stderr[-700:])
    return {k:float(v) for k,v in re.findall(r'^(\w+) = (\S+)$',r.stdout,re.M)},int(re.search(r'(\d+) step',r.stdout).group(1))
SS=[0.05*k for k in range(1,20)]
def partA(K):
    body=''.join(f'I v{k} <- uphi({lit(s)}, 0)\nI w{k} <- uz({lit(s)}, 0)\n' for k,s in enumerate(SS))
    v,n=run(lib(K)+body); return [v[f'v{k}'] for k in range(len(SS))],[v[f'w{k}'] for k in range(len(SS))],n
MATH=r'''
def nt(I x, I y, I i) { if i >= 40 { -> y } -> nt(x, (y + x / y) / 2, i + 1) }
def sq(I x) { if x <= 0 { -> 0 } -> nt(x, x / 2 + 0.5, 0) }
def ehalf(I x, I k, I t, I s) { if k > 30 { -> s } I t2 <- t * x / k -> ehalf(x, k + 1, t2, s + t2) }
def expz(I x) { if x < 0 { -> 1 / expz(0 - x) } if x > 1 { I h <- expz(x / 2) -> h * h } -> ehalf(x, 1, 1, 1) }
def cb(I x, I y, I i) { if i >= 7 { -> y } -> cb(x, (2 * y + x / (y * y)) / 3, i + 1) }
def cbrt(I x) { if x <= 0 { -> 0 } if x > 8 { -> 2 * cbrt(x / 8) } if x < 1 { -> cbrt(x * 8) / 2 } -> cb(x, 1.4, 0) }
'''
RR=[1,2,4,6,8,8.2,10,12,15,20,25,30]
B=MATH+r'''
I G <- 0.00000430091
I MD <- 50000000000
I RD <- 2.6
I MB <- 10000000000
I AB <- 0.5
I V0 <- 230
def mvis(I r) { I x <- r / RD -> MD * (1 - (1 + x) * expz(0 - x)) + MB * r * r / ((r + AB) * (r + AB)) }
def vvis(I r) { -> sq(G * mvis(r) / r) }
def mneed(I r) { -> V0 * V0 * r / G }
'''+''.join(f'I v{k} <- vvis({r})\nI f{k} <- 1 - mvis({r}) / mneed({r})\n' for k,r in enumerate(RR))
def C(deg):
    return MATH+f'''
I G <- 6.6743 * expz(0 - 11 * 2.302585092994046)
I HB <- 1.054571817 * expz(0 - 34 * 2.302585092994046)
I MP <- 1.67262192 * expz(0 - 27 * 2.302585092994046)
I ME <- 9.1093837 * expz(0 - 31 * 2.302585092994046)
I KB <- 1.380649 * expz(0 - 23 * 2.302585092994046)
I MSUN <- 1.98847 * expz(30 * 2.302585092994046)
I TIGN <- 3000000
I DEG <- {deg}
def cf(I M) {{ I N <- M / MP  I c <- cbrt(3 * 3.141592653589793 * 3.141592653589793 * N / (4 * 3.141592653589793 / 3)) -> DEG * HB * HB / (2 * ME) * c * c }}
def ktmax(I M) {{ I A <- G * M * MP / 10  I Bc <- cf(M) / 5  if Bc <= 0 {{ -> 1 }} -> A * A / (4 * Bc) }}
def bis(I lo, I hi, I i) {{ if i >= 80 {{ -> (lo + hi) / 2 }} I m <- (lo + hi) / 2  if ktmax(m * MSUN) > KB * TIGN {{ -> bis(lo, m, i + 1) }} -> bis(m, hi, i + 1) }}
I MMIN <- bis(0.000001, 10, 0)
I TSUN_MAX <- ktmax(MSUN) / KB
I RJUP_OPT <- 0
'''
if __name__=='__main__':
    out={}; vm=0
    for K in (3.0,0.05):
        v,w,n=partA(K); vm+=n; out[f'A_K{K}']=dict(s=SS,uphi=v,uz=w); print('A',K,[round(x,3) for x in v],flush=True)
    v,n=run(B); vm+=n; out['B']=dict(r=RR,vvis=[v[f'v{k}'] for k in range(len(RR))],halo_frac=[v[f'f{k}'] for k in range(len(RR))]); print('B',out['B'],flush=True)
    for tag,deg in (('good',1),('bad_no_degeneracy',0)):
        v,n=run(C(deg)); vm+=n; out['C_'+tag]=v; print('C',tag,{k:v[k] for k in ('MMIN','TSUN_MAX')},flush=True)
    out['vm']=vm; json.dump(out,open('galaxy.json','w'),indent=1)

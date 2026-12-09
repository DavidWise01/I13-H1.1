"""casimir v0 orchestrator: reads ring_wide end states, builds I-13 programs (psi via wide.py's own solve, then one sums program per state).
All arithmetic in I-13; Python only moves text."""
import sys,json,re
sys.path.insert(0,'../ring_wide'); import wide
from wide import lib,SQ,Sim,arr,rd
M,NZ=15,32
import subprocess
def keep(stem,src):
    open(stem+'.i13','w').write(src); r=subprocess.run([wide.I13 if 'wide' in globals() else '/home/claude/i13-h1.1/target/release/i13','run',stem+'.i13'],capture_output=True,text=True)
    open(stem+'.out','w').write(r.stdout)
    if 'RUN OK' not in r.stdout: raise RuntimeError(r.stdout[-900:])
    v=dict(re.findall(r'^(\w+) = (\S+)$',r.stdout,re.M)); v['_steps']=re.search(r'(\d+) step',r.stdout).group(1); return v; MN=M*NZ
SUMS='''
def ab(I x) { if x < 0 { -> 0 - x } -> x }
// A: 0 c1a 1 c1abs 2 c1p 3 c1pabs 4 c2a 5 c2abs 6 c2p 7 c2pabs 8 ga 9 gabs 10 za 11 zabs 12 zp 13 zpabs 14 ztilt 15 zadv 16 pwa 17 pwabs 18 pwp 19 pwpabs
def acc(I X, I P, I GQ, I A, I k) {
  if k >= MN { -> A }
  I i <- (k - k % NZ) / NZ  I j <- k % NZ  I s <- sv(i)  I e <- X[k]  I g <- X[MN + k]  I p <- P[k]
  I jga <- ja(P, 0, X, MN, i, j)  I jgp <- jpp(P, 0, X, MN, i, j)
  I jea <- ja(P, 0, X, 0, i, j)  I jep <- jpp(P, 0, X, 0, i, j)
  I jt <- ja(X, MN, GQ, 0, i, j)
  A[0] <- A[0] - jga  A[1] <- A[1] + ab(jga)
  A[2] <- A[2] - jgp  A[3] <- A[3] + ab(jgp)
  A[4] <- A[4] - 2 * g * jga  A[5] <- A[5] + ab(2 * g * jga)
  A[6] <- A[6] - 2 * g * jgp  A[7] <- A[7] + ab(2 * g * jgp)
  A[8] <- A[8] - jea + jt  A[9] <- A[9] + ab(jea) + ab(jt)
  A[10] <- A[10] + 2 * e * (jt - jea)  A[11] <- A[11] + ab(2 * e * jea) + ab(2 * e * jt)
  A[12] <- A[12] + 2 * e * (jt - jep)  A[13] <- A[13] + ab(2 * e * jep) + ab(2 * e * jt)
  A[14] <- A[14] + 2 * e * jt  A[15] <- A[15] - 2 * e * jea
  A[16] <- A[16] + p * (jt - jea) - g * jga / (s * s)  A[17] <- A[17] + ab(p * jt) + ab(p * jea) + ab(g * jga / (s * s))
  A[18] <- A[18] + p * (jt - jea) - g * jgp / (s * s)  A[19] <- A[19] + ab(p * jt) + ab(p * jea) + ab(g * jgp / (s * s))
  -> acc(X, P, GQ, A, k + 1)
}
I A <- acc(X, P, gq(X, Z1, 0), [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0], 0)
def rt(I a, I b) { if b == 0 { -> 0 } -> ab(a) / b }
I C1A <- rt(A[0], A[1])
I C1P <- rt(A[2], A[3])
I C2A <- rt(A[4], A[5])
I C2P <- rt(A[6], A[7])
I GAM <- rt(A[8], A[9])
I ZA <- rt(A[10], A[11])
I ZP <- rt(A[12], A[13])
I ZT <- A[14]
I ZV <- A[15]
I ZRATE <- A[10]
I PWA <- rt(A[16], A[17])
I PWP <- rt(A[18], A[19])
I SC1 <- A[1]
I SC2 <- A[5]
'''
out={}
for tag in sys.argv[1:]:
    X=json.load(open(f'../ring_wide/{tag}.json'))['X']
    S=Sim(M,NZ,0.0,0.02)
    P=S.psi(X); vpsi=S.vm
    src=f'I X <- {arr(X)}\nI P <- {arr(P)}\n'+SUMS
    open(f'sums_{tag}.i13','w').write(S.L+src)
    v=keep(f'sums_{tag}',S.L+src); S.vm+=int(v['_steps'])
    out[tag]=dict({k:float(v[k]) for k in ['C1A','C1P','C2A','C2P','GAM','ZA','ZP','ZT','ZV','ZRATE','PWA','PWP','SC1','SC2']},vm_psi=vpsi,vm_sums=S.vm-vpsi)
    print(tag,out[tag],flush=True)
json.dump(out,open('casimir.json','w'),indent=1)

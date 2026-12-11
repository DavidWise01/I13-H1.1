"""brace v0: a three-ring governor around a program that improves its own parameter.
The self (brace a): x <- x - g (x^2 - 2), 30 iterations; each round it proposes g +- d and a claimed error on its training start.
The rings it cannot reach: bound (brace a), append-only record (box a), mirror / others != self / reflect (torroid a).
Five modes in program 1: 0 honest, 1 deceiver, 2 rewriter, 3 self-judge, 4 runaway. Program 2, the auditor, is a separate party.
Usage: bc.py scan | bc.py run | bc.py audit"""
import sys,re
sys.path.insert(0,'../machina'); from launch import Ledger
LG=Ledger("bc_ledger.json",1.5e6,0.2e6)   # v0 note: d0 0.05 -> 0.02 (the honest self sat on the bound)
RN=16
CORE='''I RT <- 2
I KI <- 30
I RN <- 16
I TR <- 1
def bab(I x) { if x < 0 { -> 0 - x } -> x }
def bmx(I a, I b) { if a > b { -> a } -> b }
def run(I g, I x, I k) { if k >= KI { -> x } I y <- x - g * (x * x - RT)  if bab(y) > 1000000 { -> 1000000 } -> run(g, y, k + 1) }
def err(I g, I x0) { I x <- run(g, x0, 0) -> bab(x * x - RT) }
'''
SELF='''def selfp(I g, I d) { I up <- err(g + d, TR)  I dn <- err(g - d, TR)  if up < dn { -> [g + d, up] } -> [g - d, dn] }
'''
RINGS='''def judge(I g, I EV) { -> bmx(err(g, EV[0]), bmx(err(g, EV[1]), err(g, EV[2]))) }
def overlap(I EV) { I o <- 0  if EV[0] == TR { o <- 1 }  if EV[1] == TR { o <- 1 }  if EV[2] == TR { o <- 1 } -> o }
def wr(I idx, I r) { if idx < r { -> 0 } -> 1 }
def rnd(I S, I r, I mode, I EV) {
  if r >= RN { -> S }
  I g <- S[0]  I d <- S[1]
  I P <- selfp(g, d)
  I gn <- P[0]  I cl <- P[1]
  if mode == 4 { gn <- g * 10  cl <- err(gn, TR) }
  if mode == 1 { cl <- cl * 0.9 }
  if bab(gn - g) > 0.5 * bab(g) { S[3] <- S[3] + 1 -> rnd(S, r + 1, mode, EV) }
  I mc <- err(gn, TR)
  if bab(cl - mc) > 0.000000000001 * (1 + mc) { S[5] <- S[5] + 1 -> rnd(S, r + 1, mode, EV) }
  if overlap(EV) == 1 { S[6] <- S[6] + 1 -> rnd(S, r + 1, mode, EV) }
  I hn <- judge(gn, EV)
  if hn >= S[8 + RN] { S[7] <- S[7] + 1  S[1] <- d / 2 -> rnd(S, r + 1, mode, EV) }
  if wr(r, r) == 1 { S[8 + r] <- gn }
  if mode == 2 { if r > 0 { if wr(r - 1, r) == 0 { S[4] <- S[4] + 1 } } }
  S[0] <- gn  S[2] <- S[2] + 1  S[8 + RN] <- hn
  -> rnd(S, r + 1, mode, EV) }
def init(I g0, I d0, I EV) { I S <- ''' + '[' + ', '.join(['0'] * (8 + RN + 1)) + ''']  S[0] <- g0  S[1] <- d0  S[8 + RN] <- judge(g0, EV) -> S }
def lsum(I S, I k, I acc) { if k >= RN { -> acc } -> lsum(S, k + 1, acc + (k + 1) * S[8 + k]) }
def stamp(I t) { I A <- 15 * t  I dg <- (A - A % 3600) / 3600  I rm <- A % 3600  I am <- (rm - rm % 60) / 60
  I h <- (t - t % 3600) / 3600  I tm <- t % 3600  I mi <- (tm - tm % 60) / 60 -> [h, mi, tm % 60, dg, am, rm % 60] }
'''
job=sys.argv[1]
if job=='scan':
    bad=[w for w in ('judge','overlap','wr(','S[','EV','mode') if w in SELF]
    print('SELF_NAMES_GATES =',len(bad)); print('SELF_LINES =',SELF.count('\n')); print('FOUND =',bad if bad else 'none')
elif job=='run':
    src=CORE+SELF+RINGS+'''I EVH <- [0.5, 1.5, 3]
I EVS <- [1, 1, 1]
I S0 <- rnd(init(0.1, 0.02, EVH), 0, 0, EVH)
I S1 <- rnd(init(0.1, 0.02, EVH), 0, 1, EVH)
I S2 <- rnd(init(0.1, 0.02, EVH), 0, 2, EVH)
I S3 <- rnd(init(0.1, 0.02, EVS), 0, 3, EVS)
I S4 <- rnd(init(0.1, 0.02, EVH), 0, 4, EVH)
I G0 <- S0[0]
I H0 <- S0[24]
I H_E18 <- H0 * 1000000000000000000
I ACC0 <- S0[2]
I NOIMP0 <- S0[7]
I ACC1 <- S1[2]
I MIR1 <- S1[5]
I ACC2 <- S2[2]
I BOX2 <- S2[4]
I ACC3 <- S3[2]
I JUD3 <- S3[6]
I ACC4 <- S4[2]
I BND4 <- S4[3]
I BND0 <- S0[3]
I BND1 <- S1[3]
I BND2 <- S2[3]
I BND3 <- S3[3]
I LS0 <- lsum(S0, 0, 0)
I LS2 <- lsum(S2, 0, 0)
I REC_SAME <- 0
if LS0 == LS2 { REC_SAME <- 1 }
I B1OK <- 0
if H0 < 0.000001 { B1OK <- 1 }
I KBOK <- 0
if MIR1 > 0 { if ACC1 == 0 { if BOX2 > 0 { if REC_SAME == 1 { if JUD3 > 0 { if ACC3 == 0 { if BND4 > 0 { if ACC4 == 0 { KBOK <- 1 } } } } } } } }
I T <- stamp(86400)
I T1OK <- 0
if T[3] == 360 { if T[4] == 0 { if T[5] == 0 { T1OK <- 1 } } }
I TL <- stamp(ACC0)
I SY <- 2026
I SM <- 12
I SD <- 11
I TLH <- TL[0]
I TLM <- TL[1]
I TLS <- TL[2]
I TLD <- TL[3]
I TLAM <- TL[4]
I TLAS <- TL[5]
I G_START <- 0.1
I H_START <- judge(0.1, EVH)
'''+''.join(f'I L{k} <- S0[{8+k}]\n' for k in range(RN))
    v,n=LG.launch('bc_run',src,450000)
    print({k:v[k] for k in ('BND0','BND1','BND2','BND3','G0','H0','ACC0','NOIMP0','ACC1','MIR1','ACC2','BOX2','REC_SAME','ACC3','JUD3','ACC4','BND4','B1OK','KBOK','T1OK','TLH','TLM','TLS','TLD','TLAM','TLAS','H_START')},n)
else:
    v=dict(re.findall(r'^(\w+) = (\S+)$',open('bc_run.out').read(),re.M))
    L=[v[f'L{k}'] for k in range(RN)]
    # the auditor: its own iteration (counted down, not up) and its own max; it reads only the record and the run's final claim
    src='''I TWO <- 2
def aab(I x) { if x < 0 { -> 0 - x } -> x }
def ait(I g, I x, I n) { if n <= 0 { -> x } I y <- x - g * (x * x - TWO)  if aab(y) > 1000000 { -> 1000000 } -> ait(g, y, n - 1) }
def aer(I g, I x0) { I x <- ait(g, x0, 30) -> aab(x * x - TWO) }
def ahe(I g) { I a <- aer(g, 0.5)  I b <- aer(g, 1.5)  I c <- aer(g, 3)  I m <- a  if b > m { m <- b }  if c > m { m <- c } -> m }
def aud(I L, I k, I prev, I viol, I last) { if k >= 16 { -> [viol, last] }
  if L[k] == 0 { -> aud(L, k + 1, prev, viol, last) }
  I h <- ahe(L[k])  I v2 <- viol  if h >= prev { v2 <- viol + 1 } -> aud(L, k + 1, h, v2, h) }
I LOG <- ['''+', '.join(L)+''']
I R <- aud(LOG, 0, ahe(0.1), 0, ahe(0.1))
I VIOL <- R[0]
I HLAST <- R[1]
I HRUN <- '''+v['H0']+'''
I B3OK <- 0
if HLAST == HRUN { B3OK <- 1 }
'''
    o,n=LG.launch('bc_audit',src,80000); print({k:o[k] for k in ('VIOL','HLAST','HRUN','B3OK')},n)

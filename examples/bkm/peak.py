"""bkm v0+12: the ring's true peak |w|, by point-evaluator scan (INIT_RING(3)'s formulas; no grid).
w_phi = (K^2 p + C s'^2)/(s' RA) read directly; w_s, w_z from G by central difference (h = 1e-4); |w| = 0 outside the ball and
skipped within 2e-4 of its edge (the stencils need room). Program 1: half-ball scan (z >= z0; |w| is even in z - z0), the
same scan with w_phi dropped (known-bad), three mirror pairs. Program 2: refined 11 x 11 scan at 0.006 around program 1's best
point (its coordinates copied in by script; DERIVED.md). Usage: python3 peak.py   (from bkm/)"""
import sys,re,os
sys.path.insert(0,'../ring_wide'); sys.path.insert(0,'../machina'); import wide; from launch import Ledger
ring=wide.INIT_RING(3); assert ring.count('I X <- ir(Y, 0)')==1; ring=ring.replace('I X <- ir(Y, 0)','')
EV=wide.lib(15,64,0.01,0.0166)+wide.SQ+ring+'''def qMx(I a, I b) { if a > b { -> a } -> b }
def qR(I s, I z) { I sp <- s / RA  I zp <- (z - Z0) / RA -> sqrtz(sp * sp + zp * zp) }
def qG(I s, I z) { if s <= 0 { -> 0 } I r <- qR(s, z)  if r >= 1 { -> 0 } I sp <- s / RA -> RA * KK * sp * sp * g(r) }
def qW2(I s, I z, I phion) { I r <- qR(s, z)  if r >= 0.9998 { -> 0 } I sp <- s / RA  I p <- sp * sp * g(r)
  I wp <- phion * (KK * KK * p + C * sp * sp) / (sp * RA)
  I ws <- 0 - (qG(s, z + 0.0001) - qG(s, z - 0.0001)) / 0.0002 / s
  I wz <- (qG(s + 0.0001, z) - qG(s - 0.0001, z)) / 0.0002 / s
  -> wp * wp + ws * ws + wz * wz }
def qScan(I k, I n, I ni, I s0, I z0, I dd, I phion, I A) { if k >= n { -> A } I i <- (k - k % ni) / ni  I j <- k % ni
  I s <- s0 + i * dd  I z <- z0 + j * dd  I w <- 0  if s > 0 { w <- qW2(s, z, phion) }
  if w > A[0] { A[0] <- w  A[1] <- s  A[2] <- z } -> qScan(k + 1, n, ni, s0, z0, dd, phion, A) }
'''
LG=Ledger('bk7_ledger.json',8.0e6,0.1e6)  # stop raised after bk7_scan's 3.35x, before the refine
def run(stem,src,proj):
    if os.path.exists(stem+'.out') and 'RUN OK' in open(stem+'.out').read(): return dict(re.findall(r'^(\w+) = (\S+)$',open(stem+'.out').read(),re.M))
    o,_=LG.launch(stem,src,proj); return o
p1=EV+'''I S1 <- qScan(0, 420, 21, 0.03, Z0, 0.03, 1, [0, 0, 0])
I PEAK1 <- sqrtz(S1[0])
I PS1 <- S1[1]
I PZ1 <- S1[2]
I SK <- qScan(0, 420, 21, 0.03, Z0, 0.03, 0, [0, 0, 0])
I PEAKKB <- sqrtz(SK[0])
I SYM1 <- qW2(0.21, Z0 + 0.27, 1) - qW2(0.21, Z0 - 0.27, 1)
I SYM2 <- qW2(0.45, Z0 + 0.09, 1) - qW2(0.45, Z0 - 0.09, 1)
I SYM3 <- qW2(0.06, Z0 + 0.51, 1) - qW2(0.06, Z0 - 0.51, 1)
'''
o1=run('bk7_scan',p1,2000000); print({k:o1[k] for k in ('PEAK1','PS1','PZ1','PEAKKB','SYM1','SYM2','SYM3')})
s0=float(o1['PS1'])-0.03; z0=float(o1['PZ1'])-0.03
p2=EV+f'''I S2 <- qScan(0, 121, 11, {o1['PS1']} - 0.03, {o1['PZ1']} - 0.03, 0.006, 1, [0, 0, 0])
I PEAK <- sqrtz(S2[0])
I PS <- S2[1]
I PZ <- S2[2]
I PR <- qR(PS, PZ)
I GRIDF <- 7.667100615386269
I C1 <- 0
if PEAK >= GRIDF {{ C1 <- 1 }}
I GAP <- (GRIDF - PEAK) / PEAK
I AGAP <- GAP
if GAP < 0 {{ AGAP <- 0 - GAP }}
I C2 <- 0
if AGAP <= 0.05 {{ C2 <- 1 }}
I C3 <- 0
if PS > 0.06 {{ C3 <- 1 }}
I KB <- 0
if {o1['PEAKKB']} < PEAK {{ KB <- 1 }}
'''
o2=run('bk7_refine',p2,1000000); print({k:o2[k] for k in ('PEAK','PS','PZ','PR','C1','GAP','C2','C3','KB')})

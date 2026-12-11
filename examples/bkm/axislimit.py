"""bkm v0+10: the axis limit of w_z, estimated from each grid's own innermost nodes (s = H, 2H at z = z0) with the v0+8 point
evaluator (identical to the grids). One-node 2 G(H)/H^2; two-node (16 G(H) - G(2H)) / (6 H^2). The truth (2 K g(0)/RA) and
the innermost readings are computed in the same program. The grids' total peaks (bk2_coarse2.out, bk2_fine.out) are copied
in for A2b (DERIVED.md). Usage: python3 axislimit.py   (from bkm/)"""
import sys,re
sys.path.insert(0,'../ring_wide'); sys.path.insert(0,'../machina'); import wide; from launch import Ledger
ring=wide.INIT_RING(3); assert ring.count('I X <- ir(Y, 0)')==1; ring=ring.replace('I X <- ir(Y, 0)','')
TC=re.search(r'^W = (\S+)$',open('bk2_coarse2.out').read(),re.M).group(1); TF=re.search(r'^W = (\S+)$',open('bk2_fine.out').read(),re.M).group(1)
src=wide.lib(15,64,0.01,0.0166)+wide.SQ+ring+'''def pAb(I x) { if x < 0 { -> 0 - x } -> x }
def pMx(I a, I b) { if a > b { -> a } -> b }
def pG(I s, I z) { if s <= 0 { -> 0 } I sp <- s / RA  I zp <- (z - Z0) / RA  I r <- sqrtz(sp * sp + zp * zp)  if r >= 1 { -> 0 } -> RA * KK * sp * sp * g(r) }
def pWz(I s, I z, I h) { -> (pG(s + h, z) - pG(s - h, z)) / (2 * h) / s }
def one(I h) { -> 2 * pG(h, Z0) / (h * h) }
def two(I h) { -> (16 * pG(h, Z0) - pG(2 * h, Z0)) / (6 * h * h) }
I TRUE <- 2 * KK * g(0.000001) / RA
I ONEC <- one(0.125)
I ONEF <- one(0.0625)
I TWOC <- two(0.125)
I TWOF <- two(0.0625)
I EONEC <- pAb(ONEC - TRUE) / TRUE
I EONEF <- pAb(ONEF - TRUE) / TRUE
I ETWOC <- pAb(TWOC - TRUE) / TRUE
I ETWOF <- pAb(TWOF - TRUE) / TRUE
I A1 <- 0
if ETWOC <= 0.01 { if ETWOF <= 0.01 { A1 <- 1 } }
I INC <- pWz(0.125, Z0, 0.125)
I INF <- pWz(0.0625, Z0, 0.0625)
I ZC <- pMx(INC, TWOC)
I ZF <- pMx(INF, TWOF)
I A2A <- 0
if pAb(ZC - TRUE) / TRUE <= 0.01 { if pAb(ZF - TRUE) / TRUE <= 0.01 { A2A <- 1 } }
I TOTC <- pMx(''' + TC + ''', TWOC)
I TOTF <- pMx(''' + TF + ''', TWOF)
I KBC <- pAb(INC - TRUE) / TRUE
I KBF <- pAb(INF - TRUE) / TRUE
I KB <- 0
if KBC > 0.05 { if KBF > 0.05 { KB <- 1 } }
def fl(I x) { -> x - x % 1 }
I ETWOC_PPM <- fl(ETWOC * 1000000)
I ETWOF_PPM <- fl(ETWOF * 1000000)
I EONEC_PPM <- fl(EONEC * 1000000)
I EONEF_PPM <- fl(EONEF * 1000000)
I KBC_PM <- fl(KBC * 1000)
I KBF_PM <- fl(KBF * 1000)
'''
o,n=Ledger('bk6_ledger.json',0.2e6,0.05e6).launch('bk6_axis',src,80000)
for k in ('TRUE','ONEC','ONEF','TWOC','TWOF','EONEC_PPM','EONEF_PPM','ETWOC_PPM','ETWOF_PPM','A1','INC','INF','ZC','ZF','A2A','TOTC','TOTF','KBC_PM','KBF_PM','KB'): print(k,o[k])

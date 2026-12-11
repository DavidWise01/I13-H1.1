"""bkm v0+8: a point evaluator for INIT_RING(3)'s swirl G(s, z) (the ring's own g; no grid is built), and w_z = (1/s) dG/ds by
central difference with any step h. Matched point (s = 0.125, z = z0) with the coarse and fine steps and h = 1e-4; the
innermost-node readings of both grids (mismatched, the known-bad); the axis limit two ways. All in one I-13 program.
v0+4's grid values (5.806127019760168, 7.058457780066215) are copied in for the X0 check (DERIVED.md).
Usage: python3 axis.py   (from bkm/)"""
import sys
sys.path.insert(0,'../ring_wide'); sys.path.insert(0,'../machina'); import wide; from launch import Ledger
ring=wide.INIT_RING(3); assert ring.count('I X <- ir(Y, 0)')==1; ring=ring.replace('I X <- ir(Y, 0)','')
src=wide.lib(15,64,0.01,0.0166)+wide.SQ+ring+'''def pAb(I x) { if x < 0 { -> 0 - x } -> x }
def pG(I s, I z) { if s <= 0 { -> 0 } I sp <- s / RA  I zp <- (z - Z0) / RA  I r <- sqrtz(sp * sp + zp * zp)  if r >= 1 { -> 0 } -> RA * KK * sp * sp * g(r) }
def pWz(I s, I z, I h) { -> (pG(s + h, z) - pG(s - h, z)) / (2 * h) / s }
I WCOARSE <- pWz(0.125, Z0, 0.125)
I WFINEM <- pWz(0.125, Z0, 0.0625)
I WREF <- pWz(0.125, Z0, 0.0001)
I WFINEIN <- pWz(0.0625, Z0, 0.0625)
I X0C <- pAb(WCOARSE - 5.806127019760168)
I X0F <- pAb(WFINEIN - 7.058457780066215)
I X0 <- 0
if X0C < 0.000000001 { if X0F < 0.000000001 { X0 <- 1 } }
I GAPM <- pAb(WFINEM - WCOARSE) / WFINEM
I X1 <- 0
if GAPM <= 0.05 { X1 <- 1 }
I ERRC <- pAb(WCOARSE - WREF) / WREF
I ERRF <- pAb(WFINEM - WREF) / WREF
I AXF <- 2 * KK * g(0.000001) / RA
I AXD <- pWz(0.001, Z0, 0.0001)
I X2 <- 0
if AXF > WCOARSE { if AXF > WFINEIN { X2 <- 1 } }
I GAPKB <- pAb(WFINEIN - WCOARSE) / WFINEIN
I KB <- 0
if GAPKB > 0.05 { KB <- 1 }
'''
o,n=Ledger('bk5_ledger.json',0.3e6,0.05e6).launch('bk5_axis',src,100000)
for k in ('WCOARSE','WFINEM','WREF','WFINEIN','X0C','X0F','X0','GAPM','X1','ERRC','ERRF','AXF','AXD','X2','GAPKB','KB'): print(k,o[k])

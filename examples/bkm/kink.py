"""bkm v0+4 follow-up: does the ring's swirl have a kink at its edge? g(1) and the one-sided slope (g(1) - g(1 - e))/e from
INIT_RING(3)'s own g, in I-13 (the ring build itself is cut off before it runs). Outside the ball G = 0, so a nonzero slope
means dG jumps at r = 1, so w_s and w_z jump. Usage: python3 kink.py"""
import sys
sys.path.insert(0,'../ring_wide'); sys.path.insert(0,'../machina'); import wide; from launch import Ledger
ring=wide.INIT_RING(3); assert ring.count('I X <- ir(Y, 0)')==1; ring=ring.replace('I X <- ir(Y, 0)','')
src=wide.lib(15,64,0.01,0.0166)+wide.SQ+ring+'I G1 <- g(1)\nI GE <- g(1 - 0.000001)\nI SLOPE <- (G1 - GE) / 0.000001\nI GMID <- g(0.5)\nI KINK <- 0\nif SLOPE * SLOPE > 0.0001 { KINK <- 1 }\n'
o,n=Ledger('bk3_ledger.json',1.6e6,0.1e6).launch('bk3_kink',src,20000); print({k:o[k] for k in ('G1','SLOPE','GMID','KINK')},n)

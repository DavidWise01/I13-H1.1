"""axiswin v0: for K in (3, 4, 5, 6), one I-13 program on the fine grid (15 x 64, H 0.0625; central library, which leak_scale
used for INIT_RING): build INIT_RING(K); W = ||w||_inf over nodes (bkm v0's formula, G read with at()); the two-node axis
estimate (16 G1 - G2)/(6 H^2) maximised over z; Wc = max(W, axis). Usage: python3 kring.py   (from axiswin/)"""
import sys,re,os
sys.path.insert(0,'../ring_wide'); sys.path.insert(0,'../machina'); import wide; from launch import Ledger
W2='''def kMx(I a, I b) { if a > b { -> a } -> b }
def kAb(I x) { if x < 0 { -> 0 - x } -> x }
def kW2(I X, I k, I m) { if k >= MN { -> m } I i <- (k - k % NZ) / NZ  I j <- k % NZ  I s <- sv(i)
  I wp <- s * X[k]  I ws <- 0 - (at(X, MN, i, j + 1) - at(X, MN, i, j - 1)) / (2 * H) / s  I wz <- (at(X, MN, i + 1, j) - at(X, MN, i - 1, j)) / (2 * H) / s
  -> kW2(X, k + 1, kMx(m, wp * wp + ws * ws + wz * wz)) }
def kAx(I X, I j, I m) { if j >= NZ { -> m } -> kAx(X, j + 1, kMx(m, kAb(16 * X[MN + j] - X[MN + NZ + j]) / (6 * H * H))) }
'''
LG=Ledger('aw_ledger.json',4.0e6,0.1e6)
for K in (3,4,5,6):
    stem=f'aw_k{K}'
    if os.path.exists(stem+'.out') and 'RUN OK' in open(stem+'.out').read(): o=dict(re.findall(r'^(\w+) = (\S+)$',open(stem+'.out').read(),re.M))
    else:
        src=wide.lib(15,64,0.01,0.0166)+wide.SQ+W2+wide.INIT_RING(K)+f'''I W <- sqrtz(kW2(X, 0, 0))
I AX <- kAx(X, 0, 0)
I WC <- kMx(W, AX)
I RATIO <- AX / W
I GAIN <- (WC - W) / WC
I AXTRUE <- 2 * KK * 0.75 / RA
I AXERR <- kAb(AX - AXTRUE) / AXTRUE
I SAME <- 0
if WC == W {{ SAME <- 1 }}
'''
        o,_=LG.launch(stem,src,850000)
    print(K,{k:o[k] for k in ('H','KK','C','W','AX','WC','RATIO','GAIN','AXTRUE','AXERR','SAME')})

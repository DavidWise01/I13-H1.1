"""bkm v0+14: the corrected monitor on driven's 8 saved states. Per state, at every z (j = 0..63): the axis estimate of w_z
from the first two radial nodes (two-node, O(H^4)), plus one-node (O(H^2)) and three-node (O(H^6), the known-bad's reference:
a H^2 = (3/2) G1 - (3/20) G2 + (1/90) G3). Corrected peak Wc = max(W, max_j two-node); W from bk_run.out (copied; DERIVED.md).
Trapezoid running integral of Wc. A polynomial test checks the three-node formula first. No solver library is needed.
Usage: python3 corrected.py   (from bkm/)"""
import sys,json,re
sys.path.insert(0,'../ring_wide'); sys.path.insert(0,'../machina'); from wide import arr; from launch import Ledger
S=[json.load(open('../driven/step2A.json'))['X']]+[json.load(open(f'../driven/step{n}.json'))['X2'] for n in range(2,9)]
B=dict(re.findall(r'^(\w+) = (\S+)$',open('bk_run.out').read(),re.M))
src='''I MN <- 960
I NZ <- 64
I H <- 0.0625
I DT <- 0.0166
def cAb(I x) { if x < 0 { -> 0 - x } -> x }
def cMx(I a, I b) { if a > b { -> a } -> b }
def a1(I g1) { -> cAb(2 * g1 / (H * H)) }
def a2(I g1, I g2) { -> cAb(16 * g1 - g2) / (6 * H * H) }
def a3(I g1, I g2, I g3) { -> cAb(2 * (1.5 * g1 - 0.15 * g2 + g3 / 90)) / (H * H) }
def cAx(I X, I j, I R) { if j >= NZ { -> R } I g1 <- X[MN + j]  I g2 <- X[MN + NZ + j]  I g3 <- X[MN + 2 * NZ + j]  I v <- a2(g1, g2)
  if v > R[0] { R[0] <- v  R[1] <- j  R[2] <- a1(g1)  R[3] <- a3(g1, g2, g3) } -> cAx(X, j + 1, R) }
def cTrap(I W, I k, I n, I acc) { if k >= n - 1 { -> acc } -> cTrap(W, k + 1, n, acc + (W[k] + W[k + 1]) / 2 * DT) }
I TA <- 1.3
I TB <- 0 - 0.7
I TC <- 0.4
def tp(I s) { -> TA * s * s + TB * s * s * s * s + TC * s * s * s * s * s * s }
I TEST3 <- a3(tp(H), tp(2 * H), tp(3 * H)) / 2
I TESTERR <- cAb(TEST3 - TA)
I T <- 0
if TESTERR < 0.000000001 { T <- 1 }
'''
for k,X in enumerate(S):
    src+=f"I X{k} <- {arr(X)}\nI R{k} <- cAx(X{k}, 0, [0, 0, 0, 0])\nI AX{k} <- R{k}[0]\nI W{k} <- {B[f'W{k}']}\nI WC{k} <- cMx(W{k}, AX{k})\nI KB{k} <- 0\nif cAb(R{k}[2] - R{k}[3]) > cAb(R{k}[0] - R{k}[3]) {{ KB{k} <- 1 }}\nI GE{k} <- 0\nif WC{k} >= W{k} {{ GE{k} <- 1 }}\nI UP{k} <- 0\nif WC{k} > W{k} {{ UP{k} <- 1 }}\n"
src+="I WC <- ["+", ".join(f"WC{k}" for k in range(8))+"]\nI IC7 <- cTrap(WC, 0, 8, 0)\nI LIN <- IC7 / (WC0 * 7 * DT)\nI M2 <- 0\nif LIN <= 1.15 { M2 <- 1 }\n"
src+="I M1 <- "+" * ".join(f"GE{k}" for k in range(8))+"\nI KBALL <- "+" * ".join(f"KB{k}" for k in range(8))+"\nI M3 <- "+" + ".join(f"UP{k}" for k in range(8))+"\n"
o,n=Ledger('bk8_ledger.json',1.2e6,0.1e6).launch('bk8_corr',src,600000)
for k in range(8): print(k,'W',o[f'W{k}'],'AX',o[f'AX{k}'],'j*',o[f'R{k}'] if f'R{k}' in o else '', 'KB',o[f'KB{k}'])
for k in ('T','TESTERR','M1','M2','M3','LIN','IC7','KBALL'): print(k,o[k])

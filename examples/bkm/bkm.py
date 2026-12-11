"""bkm v0: the blow-up monitor. For each of driven's 8 saved states (step2A X, then step2..8 X2; DT 0.0166 apart), I-13 computes
||w||_inf = sqrt(max over nodes of w_s^2 + w_phi^2 + w_z^2), with w_phi = s*eta, w_s = -(1/s) dG/dz, w_z = (1/s) dG/ds
(central differences; G = 0 at s = 0 and outside the tube; periodic in z), then the trapezoid running integral.
The known-bad feeds W = 1/(T - t), T = 1, at n = 8 and n = 1024 uniform samples through the SAME integrator (bkTrap).
Python reads the JSON states and writes the program. Usage: python3 bkm.py   (from bkm/)"""
import sys,json
sys.path.insert(0,'../ring_wide'); sys.path.insert(0,'../machina'); import wide; from wide import arr; from launch import Ledger
MN=960; DT=0.0166
S=[json.load(open('../driven/step2A.json'))['X']]+[json.load(open(f'../driven/step{n}.json'))['X2'] for n in range(2,9)]
L=wide.lib(15,64,0.01,DT,lim='minmod')+wide.SQ+'''def bkW2(I X, I k, I m) { if k >= MN { -> m } I i <- (k - k % NZ) / NZ  I j <- k % NZ  I s <- sv(i)
  I wp <- s * X[k]  I ws <- 0 - (g(X, i, j + 1) - g(X, i, j - 1)) / (2 * H) / s  I wz <- (g(X, i + 1, j) - g(X, i - 1, j)) / (2 * H) / s
  -> bkW2(X, k + 1, mx(m, wp * wp + ws * ws + wz * wz)) }
def bkTrap(I W, I k, I n, I dt, I acc) { if k >= n - 1 { -> acc } -> bkTrap(W, k + 1, n, dt, acc + (W[k] + W[k + 1]) / 2 * dt) }
def bkSyn(I A, I k, I n) { if k >= n { -> A } A[k] <- 1 / (1 - k / n) -> bkSyn(A, k + 1, n) }
'''
src=L
for k,X in enumerate(S): src+=f'I X{k} <- {arr(X)}\nI W{k} <- sqrtz(bkW2(X{k}, 0, 0))\n'
src+='I W <- ['+', '.join(f'W{k}' for k in range(8))+']\n'
src+=''.join(f'I I{k} <- bkTrap(W, 0, {k+1}, {DT}, 0)\n' for k in range(1,8))
src+=f'I RATIO <- W7 / W0\nI LIN <- I7 / (W0 * {7*DT})\n'
src+=f'I KS8 <- bkTrap(bkSyn({arr([0.0]*8)}, 0, 8), 0, 8, 1 / 8, 0)\nI KS1024 <- bkTrap(bkSyn({arr([0.0]*1024)}, 0, 1024), 0, 1024, 1 / 1024, 0)\nI KRISE <- KS1024 - KS8\n'
LG=Ledger('bk_ledger.json',0.8e6,0.1e6); o,n=LG.launch('bk_run',src,350000)
for k in ['W0','W1','W2','W3','W4','W5','W6','W7','I7','RATIO','LIN','KS8','KS1024','KRISE']: print(k,o[k])

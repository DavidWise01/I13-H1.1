"""leak_scale B: birth amplitude of the swirl undershoot on the refined grid (H = 0.0625, M = 15, NZ = 64, DT = 0.02),
one Euler stage from t = 0 with the solver's own terms. Four I-13 programs through launch.py (with its post-run check);
Python only copies arrays between programs. Stage names let a re-run resume from saved arrays."""
import sys,json,os
sys.path.insert(0,'../ring_wide'); sys.path.insert(0,'../machina'); import wide; from launch import Ledger
M,NZ=15,64; MN=M*NZ; NH=NZ//2+1
L=wide.lib(M,NZ,0.01,0.02)+wide.SQ
led=Ledger('fine_ledger.json',11e6,1.5e6)
def stage(name,src,proj,key,n):
    if os.path.exists(name+'.json'): return json.load(open(name+'.json'))
    v,_=led.launch(name,L+src,proj); A=wide.rd(v,key,n); json.dump(A,open(name+'.json','w')); return A
X=stage('fine_init',wide.INIT_RING(3)+wide.outs('x','X',2*MN),400000,'x',2*MN)
D=stage('fine_fwd',f'I X <- {wide.arr(X)}\nI D <- fwd(src(X, Z1, 0), Z2, CT, ST, 0, M * NH)\n'+wide.outs('d','D',2*MN),1750000,'d',2*MN)
P=stage('fine_inv',f'I D <- {wide.arr(D)}\nI P <- inv(tri(D, Z2, Q, KT, 0), Z1, CT, ST, 0, MN)\n'+wide.outs('p','P',MN),2500000,'p',MN)
C=json.load(open('../keep_spinning/q_pair_L.json'))['snaps'][0]
src=f'I X <- {wide.arr(X)}\nI P <- {wide.arr(P)}\nI C <- {wide.arr(C)}\nI CM <- 224\nI CNZ <- 32\n'
src+='''def mx(I a, I b) { if a > b { -> a } -> b }
def mn(I a, I b) { if a < b { -> a } -> b }
def ab(I x) { if x < 0 { -> 0 - x } -> x }
def tg(I X, I P, I k, I R) { if k >= MN { -> R } I i <- (k - k % NZ) / NZ  I j <- k % NZ  I s <- sv(i)
 I gs <- X[MN + k] + DT * (0 - ja(P, 0, X, MN, i, j) / s + NU * e2(X, MN, i, j))
 I neg <- 0  if gs < 0 { neg <- 1 } I kk <- R[2]  if gs < R[1] { kk <- k }
 R[0] <- R[0] + neg  R[2] <- kk  R[1] <- mn(R[1], gs)  R[3] <- mx(R[3], X[MN + k]) -> tg(X, P, k + 1, R) }
def nest(I X, I C, I c, I sh, I d) { if c >= CM { -> d } I ic <- (c - c % CNZ) / CNZ  I jc <- c % CNZ
 I f <- (2 * ic + 1) * NZ + (2 * jc + sh) % NZ -> nest(X, C, c + 1, sh, mx(d, mx(ab(X[MN + f] - C[CM + c]), ab(X[f] - C[c])))) }
I R <- tg(X, P, 0, [0, 1000000, -1, -1000000])
I NNEG <- R[0]
I MINF <- R[1]
I KMIN <- R[2]
I IMIN <- (KMIN - KMIN % NZ) / NZ
I JMIN <- KMIN % NZ
I GMAX0 <- R[3]
I NESTDIFF <- nest(X, C, 0, 0, 0)
I KB_NESTDIFF <- nest(X, C, 0, 1, 0)
'''
v,_=led.launch('fine_tend',L+src,3500000)
print({k:v.get(k) for k in ('NNEG','MINF','IMIN','JMIN','GMAX0','NESTDIFF','KB_NESTDIFF')})

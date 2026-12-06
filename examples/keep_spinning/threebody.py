r"""v0+17: three bodies through the held toroid. Each body: drag toward the local flow (u - v)/TAU (if KF = 1) plus
softened Newtonian gravity GM / (r^2 + EPS^2)^(3/2) from the other two. RK2 midpoint, dt 0.01, t = 30.
Args: tag GM KF. Path curvature kappa = |v x a| / |v|^3. All arithmetic in the house language."""
import sys,json,math
sys.path.insert(0,'/home/claude/i13-inference/examples/ring_wide'); import wide
M,NZ=7,16; MN=M*NZ
tag=sys.argv[1]; GM=float(sys.argv[2]); KF=int(sys.argv[3])
X=json.load(open('q_zero_4.json'))['X']
base=(wide.lib(M,NZ,0.01,0.04)+wide.SQ).replace('I H <- 0.0625','I H <- 0.125')
S=wide.Sim(M,NZ,0.01,0.04); S.L=base
P=S.psi(X)
def num(v): return f'0 - {-v}' if v<0 else f'{v}'
Z18='['+', '.join(['0']*18)+']'
NW=50+2700
prog=f'''I MM <- {M}
I NN <- {NZ}
I HH <- 0.125
I ZL <- 2
I P <- {wide.arr(P)}
I X <- {wide.arr(X)}
I GG <- {num(GM)}
I KF <- {KF}
I TAU <- 0.05
I EP2 <- 0.0001
I TD <- 0.01
def wr(I j) {{ -> ((j % NN) + NN) % NN }}
def pp(I i, I j) {{ if i < 0 {{ -> 0 }} if i >= MM {{ -> 0 }} -> P[i * NN + wr(j)] }}
def vel(I O, I k) {{ if k >= MM * NN {{ -> O }} I i <- (k - k % NN) / NN  I j <- k % NN  I s <- (i + 1) * HH
  O[k] <- 0 - (pp(i, j + 1) - pp(i, j - 1)) / (2 * HH) / s
  O[MM * NN + k] <- (pp(i + 1, j) - pp(i - 1, j)) / (2 * HH) / s
  O[2 * MM * NN + k] <- X[MM * NN + k] / s -> vel(O, k + 1) }}
I U <- vel({wide.arr([0]*(3*MN))}, 0)
def amax(I k, I b, I bv) {{ if k >= MM * NN {{ -> b }} I v <- P[k] if v < 0 {{ v <- 0 - v }} if v > bv {{ -> amax(k + 1, k, v) }} -> amax(k + 1, b, bv) }}
I KC <- amax(0, 0, 0)
I SC <- ((KC - KC % NN) / NN + 1) * HH
I ZC <- (KC % NN) * HH
def atv(I c, I i, I j) {{ -> U[c * MM * NN + i * NN + wr(j)] }}
def itp(I c, I s, I z) {{ I a <- s / HH - 1  if a < 0 {{ a <- 0 }} if a > MM - 1.000001 {{ a <- MM - 1.000001 }}
  I zz <- ((z % ZL) + ZL) % ZL  I b <- zz / HH  I fa <- a % 1  I fb <- b % 1  I i <- a - fa  I j <- b - fb
  -> (1 - fa) * (1 - fb) * atv(c, i, j) + fa * (1 - fb) * atv(c, i + 1, j) + (1 - fa) * fb * atv(c, i, j + 1) + fa * fb * atv(c, i + 1, j + 1) }}
def fl(I c, I x, I y, I z) {{ I s <- sqrtz(x * x + y * y)  if c > 1.5 {{ -> itp(1, s, z) }}
  I us <- itp(0, s, z)  I up <- itp(2, s, z)  if c < 0.5 {{ -> (us * x - up * y) / s }} -> (us * y + up * x) / s }}
def gr(I B, I i, I j, I c) {{ if i == j {{ -> 0 }} I dx <- B[6 * j] - B[6 * i]  I dy <- B[6 * j + 1] - B[6 * i + 1]  I dz <- B[6 * j + 2] - B[6 * i + 2]
  I q <- dx * dx + dy * dy + dz * dz + EP2  I f <- GG / (q * sqrtz(q))  if c < 0.5 {{ -> f * dx }} if c < 1.5 {{ -> f * dy }} -> f * dz }}
def acc(I B, I i, I c) {{ I g <- gr(B, i, 0, c) + gr(B, i, 1, c) + gr(B, i, 2, c)
  if KF < 1 {{ -> g }} -> g + (fl(c, B[6 * i], B[6 * i + 1], B[6 * i + 2]) - B[6 * i + 3 + c]) / TAU }}
def der(I B, I D, I k) {{ if k >= 18 {{ -> D }} I i <- (k - k % 6) / 6  I r <- k % 6
  if r < 3 {{ D[k] <- B[k + 3] -> der(B, D, k + 1) }} D[k] <- acc(B, i, r - 3) -> der(B, D, k + 1) }}
def axp(I B, I D, I h, I O, I k) {{ if k >= 18 {{ -> O }} O[k] <- B[k] + h * D[k] -> axp(B, D, h, O, k + 1) }}
def dist(I B, I i, I j) {{ I dx <- B[6 * j] - B[6 * i]  I dy <- B[6 * j + 1] - B[6 * i + 1]  I dz <- B[6 * j + 2] - B[6 * i + 2] -> sqrtz(dx * dx + dy * dy + dz * dz) }}
def diag(I W, I BM, I D1, I i, I zn) {{ I q <- 18 + 8 * i  I x <- BM[6 * i]  I y <- BM[6 * i + 1]
  I vx <- BM[6 * i + 3]  I vy <- BM[6 * i + 4]  I vz <- BM[6 * i + 5]
  I ph <- W[q + 3] + TD * (x * vy - y * vx) / (x * x + y * y)  W[q + 3] <- ph
  I ax <- D1[6 * i + 3]  I ay <- D1[6 * i + 4]  I az <- D1[6 * i + 5]
  I wx <- W[6 * i + 4] * az - W[6 * i + 5] * ay  I wy <- W[6 * i + 5] * ax - W[6 * i + 3] * az  I wz <- W[6 * i + 3] * ay - W[6 * i + 4] * ax
  I v2 <- W[6 * i + 3] * W[6 * i + 3] + W[6 * i + 4] * W[6 * i + 4] + W[6 * i + 5] * W[6 * i + 5]
  W[q + 4] <- W[q + 4] + sqrtz(wx * wx + wy * wy + wz * wz) / (v2 * sqrtz(v2))  W[q + 5] <- W[q + 5] + 1
  I s <- sqrtz(W[6 * i] * W[6 * i] + W[6 * i + 1] * W[6 * i + 1])  I d0 <- W[6 * i + 2] - ZC  I d1 <- zn - ZC
  I cr <- 0  if d0 < 0 {{ if d1 >= 0 {{ cr <- 1 }} }} if d0 >= 0 {{ if d1 < 0 {{ cr <- 1 }} }}
  if s > SC {{ if cr > 0 {{ if W[q] < 1 {{ W[q + 1] <- ph }} W[q] <- W[q] + 1  W[q + 2] <- ph }} }} -> W }}
def stp(I W) {{ I D1 <- der(W, {Z18}, 0)  I BM <- axp(W, D1, 0.5 * TD, {Z18}, 0)  I D2 <- der(BM, {Z18}, 0)  I BN <- axp(W, D2, TD, {Z18}, 0)
  W <- diag(W, BM, D1, 0, BN[2])  W <- diag(W, BM, D1, 1, BN[8])  W <- diag(W, BM, D1, 2, BN[14])
  I k <- 0
  W <- cpy(W, BN, 0)
  I m <- dist(W, 0, 1)  I m2 <- dist(W, 0, 2)  I m3 <- dist(W, 1, 2)  if m2 > m {{ m <- m2 }} if m3 > m {{ m <- m3 }}
  if m > W[42] {{ W[42] <- m }} W[43] <- m -> W }}
def cpy(I W, I B, I k) {{ if k >= 18 {{ -> W }} W[k] <- B[k] -> cpy(W, B, k + 1) }}
def inner(I W, I n) {{ if n >= 10 {{ -> W }} -> inner(stp(W), n + 1) }}
def snap(I W, I m, I i) {{ if i >= 3 {{ -> W }} W[50 + 9 * m + 3 * i] <- W[6 * i]  W[51 + 9 * m + 3 * i] <- W[6 * i + 1]  W[52 + 9 * m + 3 * i] <- W[6 * i + 2] -> snap(W, m, i + 1) }}
def outer(I W, I m, I me) {{ if m >= me {{ -> W }} -> outer(snap(inner(W, 0), m, 0), m + 1, me) }}
'''
INIT=f'''I W0 <- {wide.arr([0]*NW)}
I D0 <- 0.05
I XS <- 0.6
W0[0] <- XS
W0[1] <- D0 * 0.57735
W0[2] <- ZC
W0[6] <- XS
W0[7] <- 0 - D0 * 0.288675
W0[8] <- ZC + D0 * 0.5
W0[12] <- XS
W0[13] <- 0 - D0 * 0.288675
W0[14] <- ZC - D0 * 0.5
def iv(I W, I i) {{ if i >= 3 {{ -> W }} W[6 * i + 3] <- fl(0, W[6 * i], W[6 * i + 1], W[6 * i + 2])  W[6 * i + 4] <- fl(1, W[6 * i], W[6 * i + 1], W[6 * i + 2])  W[6 * i + 5] <- fl(2, W[6 * i], W[6 * i + 1], W[6 * i + 2]) -> iv(W, i + 1) }}
W0 <- iv(W0, 0)
I SEP0 <- dist(W0, 0, 1)
'''
OUTW=''.join(f'I w{q} <- W[{q}]\n' for q in range(NW))
v,n=wide.run(base+prog+INIT+'I W <- W0\n'+OUTW); S.vm+=n
w=[float(v[f'w{q}']) for q in range(NW)]; SEP0=float(v['SEP0']); SCv=float(v['SC']); ZCv=float(v['ZC'])
CH=int(sys.argv[4]) if len(sys.argv)>4 else 20
for m0 in range(0,300,CH):
    v,n=wide.run(base+prog+f'I W <- outer({wide.arr(w)}, {m0}, {m0+CH})\n'+OUTW); S.vm+=n
    w=[float(v[f'w{q}']) for q in range(NW)]
bodies=[]
for i in range(3):
    q=18+8*i; nc=int(w[q]); pol=nc-1; tor=(w[q+2]-w[q+1])/(2*math.pi)
    bodies.append(dict(poloidal=pol,toroidal=tor,q=(tor/pol if pol>0 else None),phi_total=w[q+3]/(2*math.pi),kappa_mean=w[q+4]/max(w[q+5],1)))
out=dict(tag=tag,GM=GM,KF=KF,SC=SCv,ZC=ZCv,sep0=SEP0,maxsep=w[42],endsep=w[43],bodies=bodies,path=w[50:],vm=S.vm)
json.dump(out,open(f'q_3b_{tag}.json','w'))
print(tag,'sep0 %.4f max %.4f end %.4f'%(out['sep0'],out['maxsep'],out['endsep']),[{k:(round(b[k],4) if b[k] is not None else None) for k in b} for b in bodies],'vm',S.vm,flush=True)

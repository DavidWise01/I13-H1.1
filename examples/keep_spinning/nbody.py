r"""v0+18: nine bodies (three trios, one per toroidal sector 0-119.5, 119.5-239.5, 239.5-360 deg) through the held toroid.
Each body: flow drag (u - v)/TAU, softened Newtonian gravity from the other eight (GM), and the 'singlet': a pull toward
the ring's core circle, -KS rhat / r. Start: local flow + cardinal kick 0.1 cycling up, down, in(left), out(right).
Args: tag KS [steps-per-chunk]. RK2 midpoint, dt 0.01, t = 15. All arithmetic in the house language."""
import sys,json,math
sys.path.insert(0,'/home/claude/i13-inference/examples/ring_wide'); import wide
M,NZ=7,16; MN=M*NZ
tag=sys.argv[1]; KS=float(sys.argv[2]); CH=int(sys.argv[3]) if len(sys.argv)>3 else 5
X=json.load(open('q_zero_4.json'))['X']
base=(wide.lib(M,NZ,0.01,0.04)+wide.SQ).replace('I H <- 0.0625','I H <- 0.125')
S=wide.Sim(M,NZ,0.01,0.04); S.L=base
P=S.psi(X)
def num(v): return f'0 - {-v}' if v<0 else f'{v}'
NB=9; NS=6*NB; Z='['+', '.join(['0']*NS)+']'; NSNAP=150; NW=101
prog=f'''I MM <- {M}
I NN <- {NZ}
I HH <- 0.125
I ZL <- 2
I P <- {wide.arr(P)}
I X <- {wide.arr(X)}
I GG <- 0.01
I KS <- {num(KS)}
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
def gsum(I B, I i, I j, I c, I acc) {{ if j >= 9 {{ -> acc }} -> gsum(B, i, j + 1, c, acc + gr(B, i, j, c)) }}
def sing(I B, I i, I c) {{ I x <- B[6 * i]  I y <- B[6 * i + 1]  I s <- sqrtz(x * x + y * y)  I ds <- s - SC  I dz <- B[6 * i + 2] - ZC
  I q <- ds * ds + dz * dz + EP2  if c > 1.5 {{ -> 0 - KS * dz / q }} I fs <- 0 - KS * ds / q  if c < 0.5 {{ -> fs * x / s }} -> fs * y / s }}
def acc(I B, I i, I c) {{ -> gsum(B, i, 0, c, 0) + sing(B, i, c) + (fl(c, B[6 * i], B[6 * i + 1], B[6 * i + 2]) - B[6 * i + 3 + c]) / TAU }}
def der(I B, I D, I k) {{ if k >= {NS} {{ -> D }} I i <- (k - k % 6) / 6  I r <- k % 6
  if r < 3 {{ D[k] <- B[k + 3] -> der(B, D, k + 1) }} D[k] <- acc(B, i, r - 3) -> der(B, D, k + 1) }}
def axp(I B, I D, I h, I O, I k) {{ if k >= {NS} {{ -> O }} O[k] <- B[k] + h * D[k] -> axp(B, D, h, O, k + 1) }}
def cpy(I W, I B, I k) {{ if k >= {NS} {{ -> W }} W[k] <- B[k] -> cpy(W, B, k + 1) }}
def phis(I W, I BM, I i) {{ if i >= 9 {{ -> W }} I x <- BM[6 * i]  I y <- BM[6 * i + 1]
  W[60 + i] <- W[60 + i] + TD * (x * BM[6 * i + 4] - y * BM[6 * i + 3]) / (x * x + y * y) -> phis(W, BM, i + 1) }}
def stp(I W) {{ I D1 <- der(W, {Z}, 0)  I BM <- axp(W, D1, 0.5 * TD, {Z}, 0)  I D2 <- der(BM, {Z}, 0)  I BN <- axp(W, D2, TD, {Z}, 0)
  W <- phis(W, BM, 0) -> cpy(W, BN, 0) }}
def inner(I W, I n) {{ if n >= 10 {{ -> W }} -> inner(stp(W), n + 1) }}
def dist(I B, I i, I j) {{ I dx <- B[6 * j] - B[6 * i]  I dy <- B[6 * j + 1] - B[6 * i + 1]  I dz <- B[6 * j + 2] - B[6 * i + 2] -> sqrtz(dx * dx + dy * dy + dz * dz) }}
def tsz(I W, I t) {{ I a <- dist(W, 3 * t, 3 * t + 1)  I b <- dist(W, 3 * t, 3 * t + 2)  I c <- dist(W, 3 * t + 1, 3 * t + 2)  if b > a {{ a <- b }} if c > a {{ a <- c }} -> a }}
def xmin(I W, I i, I j, I mn) {{ if i >= 9 {{ -> mn }} if j >= 9 {{ -> xmin(W, i + 1, 0, mn) }}
  if (i - i % 3) == (j - j % 3) {{ -> xmin(W, i, j + 1, mn) }} I d <- dist(W, i, j)  if d < mn {{ -> xmin(W, i, j + 1, d) }} -> xmin(W, i, j + 1, mn) }}
def snap(I W, I m, I i) {{ if i >= 9 {{ -> W }} W[74 + 3 * i] <- W[6 * i]  W[75 + 3 * i] <- W[6 * i + 1]  W[76 + 3 * i] <- W[6 * i + 2] -> snap(W, m, i + 1) }}
def meas(I W, I t) {{ if t >= 3 {{ -> W }} I z <- tsz(W, t)  if z > W[70 + t] {{ W[70 + t] <- z }} -> meas(W, t + 1) }}
def obs(I W) {{ W <- meas(W, 0)  I mn <- xmin(W, 0, 0, 99)  if mn < W[73] {{ W[73] <- mn }} -> W }}
def outer(I W, I m, I me) {{ if m >= me {{ -> W }} -> outer(obs(snap(inner(W, 0), m, 0)), m + 1, me) }}
'''
INIT=f'''I W0 <- {wide.arr([0]*NW)}
I D0 <- 0.05
I XS <- 0.6
W0[73] <- 99
def place(I W, I k) {{ if k >= 9 {{ -> W }} I t <- (k - k % 3) / 3  I r <- k % 3
  I pc <- 59.75 * PI / 180  if t > 0.5 {{ pc <- 179.5 * PI / 180 }} if t > 1.5 {{ pc <- 299.75 * PI / 180 }}
  I tg <- D0 * 0.57735  I zo <- 0  if r > 0.5 {{ tg <- 0 - D0 * 0.288675  zo <- D0 * 0.5 }} if r > 1.5 {{ zo <- 0 - D0 * 0.5 }}
  I cp <- cosr(pc)  I sp <- sinr(pc)  I x <- XS * cp - tg * sp  I y <- XS * sp + tg * cp  I z <- ZC + zo
  W[6 * k] <- x  W[6 * k + 1] <- y  W[6 * k + 2] <- z
  I kx <- 0  I ky <- 0  I kz <- 0  I d <- k % 4
  if d < 0.5 {{ kz <- 0.1 }} if d > 0.5 {{ if d < 1.5 {{ kz <- 0 - 0.1 }} }} if d > 1.5 {{ if d < 2.5 {{ kx <- 0 - 0.1 * cp  ky <- 0 - 0.1 * sp }} }} if d > 2.5 {{ kx <- 0.1 * cp  ky <- 0.1 * sp }}
  W[6 * k + 3] <- fl(0, x, y, z) + kx  W[6 * k + 4] <- fl(1, x, y, z) + ky  W[6 * k + 5] <- fl(2, x, y, z) + kz -> place(W, k + 1) }}
W0 <- place(W0, 0)
W0 <- obs(W0)
I TS0 <- W0[70]
'''
OUTW=''.join(f'I w{q} <- W[{q}]\n' for q in range(NW))
v,n=wide.run(base+prog+INIT+'I W <- W0\n'+OUTW); S.vm+=n
w=[float(v[f'w{q}']) for q in range(NW)]; SCv=float(v['SC']); ZCv=float(v['ZC'])
path=[]
for m0 in range(0,NSNAP,CH):
    v,n=wide.run(base+prog+f'I W <- outer({wide.arr(w)}, {m0}, {m0+1})\n'+OUTW); S.vm+=n
    w=[float(v[f'w{q}']) for q in range(NW)]; path+=w[74:101]
    if m0==0: print('chunk vm',n,flush=True)
def rc(m,i):
    x,y,z=path[27*m+3*i:27*m+3*i+3]; return math.hypot(math.hypot(x,y)-SCv,z-ZCv)
out=dict(tag=tag,KS=KS,SC=SCv,ZC=ZCv,laps=[w[60+i]/(2*math.pi) for i in range(9)],trio_max=w[70:73],xmin=w[73],
         rcore_end=[rc(NSNAP-1,i) for i in range(9)],rcore_mid=[rc(NSNAP//2-1,i) for i in range(9)],path=path,vm=S.vm)
json.dump(out,open(f'q_9b_{tag}.json','w'))
print(tag,'trio max',[round(x,4) for x in out['trio_max']],'xmin %.3f'%out['xmin'],'laps',[round(x,3) for x in out['laps']],'rcore_end',[round(x,3) for x in out['rcore_end']],'vm',S.vm,flush=True)

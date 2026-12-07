r"""v0+19: 27 bodies = 3 sectors x 3 trios (0.05/0.10/0.15 out from the core) x (strong, medium, weak: GM 0.01/0.001/0.0001).
Each body: softened gravity from the other 26 (pairs once, Newton's third law), flow drag (u - v)/TAU, singlet -KS rhat/r.
Whole start turned by ROT about the axis (args: tag ROT_arcsec). RK2, dt 0.01, t = 12, 20 steps per program.
All arithmetic in the house language."""
import sys,json,math
sys.path.insert(0,'/home/claude/i13-inference/examples/ring_wide'); import wide
M,NZ=7,16; MN=M*NZ
tag=sys.argv[1]; ROTAS=float(sys.argv[2]); NSTEP=int(sys.argv[3]) if len(sys.argv)>3 else 1200; CH=int(sys.argv[4]) if len(sys.argv)>4 else 20
X=json.load(open('q_zero_4.json'))['X']
base=(wide.lib(M,NZ,0.01,0.04)+wide.SQ).replace('I H <- 0.0625','I H <- 0.125')
S=wide.Sim(M,NZ,0.01,0.04); S.L=base
P=S.psi(X)
NB=27; NS=6*NB; NW=NS+NB
Z=lambda n:'['+', '.join(['0']*n)+']'
prog=f'''I MM <- {M}
I NN <- {NZ}
I HH <- 0.125
I ZL <- 2
I P <- {wide.arr(P)}
I X <- {wide.arr(X)}
I KS <- 0.03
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
def gmof(I k) {{ I t <- k % 3  if t < 0.5 {{ -> 0.01 }} if t < 1.5 {{ -> 0.001 }} -> 0.0001 }}
def pr(I B, I A, I i, I j) {{ if i >= {NB} {{ -> A }} if j >= {NB} {{ -> pr(B, A, i + 1, i + 2) }}
  I dx <- B[6 * j] - B[6 * i]  I dy <- B[6 * j + 1] - B[6 * i + 1]  I dz <- B[6 * j + 2] - B[6 * i + 2]
  I q <- dx * dx + dy * dy + dz * dz + EP2  I f <- 1 / (q * sqrtz(q))  I fi <- gmof(j) * f  I fj <- gmof(i) * f
  A[3 * i] <- A[3 * i] + fi * dx  A[3 * i + 1] <- A[3 * i + 1] + fi * dy  A[3 * i + 2] <- A[3 * i + 2] + fi * dz
  A[3 * j] <- A[3 * j] - fj * dx  A[3 * j + 1] <- A[3 * j + 1] - fj * dy  A[3 * j + 2] <- A[3 * j + 2] - fj * dz -> pr(B, A, i, j + 1) }}
def fb(I B, I A, I D, I i) {{ if i >= {NB} {{ -> D }} I x <- B[6 * i]  I y <- B[6 * i + 1]  I z <- B[6 * i + 2]
  I s <- sqrtz(x * x + y * y)  I us <- itp(0, s, z)  I uz <- itp(1, s, z)  I up <- itp(2, s, z)
  I ux <- (us * x - up * y) / s  I uy <- (us * y + up * x) / s
  I ds <- s - SC  I dz <- z - ZC  I q <- ds * ds + dz * dz + EP2  I fs <- 0 - KS * ds / q  I fz <- 0 - KS * dz / q
  D[6 * i] <- B[6 * i + 3]  D[6 * i + 1] <- B[6 * i + 4]  D[6 * i + 2] <- B[6 * i + 5]
  D[6 * i + 3] <- A[3 * i] + fs * x / s + (ux - B[6 * i + 3]) / TAU
  D[6 * i + 4] <- A[3 * i + 1] + fs * y / s + (uy - B[6 * i + 4]) / TAU
  D[6 * i + 5] <- A[3 * i + 2] + fz + (uz - B[6 * i + 5]) / TAU -> fb(B, A, D, i + 1) }}
def der(I B) {{ I A <- pr(B, {Z(3*NB)}, 0, 1) -> fb(B, A, {Z(NS)}, 0) }}
def axp(I B, I D, I h, I O, I k) {{ if k >= {NS} {{ -> O }} O[k] <- B[k] + h * D[k] -> axp(B, D, h, O, k + 1) }}
def cpy(I W, I B, I k) {{ if k >= {NS} {{ -> W }} W[k] <- B[k] -> cpy(W, B, k + 1) }}
def phis(I W, I BM, I i) {{ if i >= {NB} {{ -> W }} I x <- BM[6 * i]  I y <- BM[6 * i + 1]
  W[{NS} + i] <- W[{NS} + i] + TD * (x * BM[6 * i + 4] - y * BM[6 * i + 3]) / (x * x + y * y) -> phis(W, BM, i + 1) }}
def stp(I W) {{ I D1 <- der(W)  I BM <- axp(W, D1, 0.5 * TD, {Z(NS)}, 0)  I D2 <- der(BM)  I BN <- axp(W, D2, TD, {Z(NS)}, 0)
  W <- phis(W, BM, 0) -> cpy(W, BN, 0) }}
def run(I W, I n) {{ if n >= {CH} {{ -> W }} -> run(stp(W), n + 1) }}
'''
INIT=f'''I W0 <- {wide.arr([0]*NW)}
I ROT <- {ROTAS} * PI / 648000
def place(I W, I k) {{ if k >= {NB} {{ -> W }} I sc <- (k - k % 9) / 9  I tr <- ((k - k % 3) / 3) % 3  I r <- k % 3
  I pc <- 59.75 * PI / 180  if sc > 0.5 {{ pc <- 179.5 * PI / 180 }} if sc > 1.5 {{ pc <- 299.75 * PI / 180 }}
  pc <- pc + ROT
  I xs <- SC + 0.05 * (tr + 1)  I d0 <- 0.03
  I tg <- d0 * 0.57735  I zo <- 0  if r > 0.5 {{ tg <- 0 - d0 * 0.288675  zo <- d0 * 0.5 }} if r > 1.5 {{ zo <- 0 - d0 * 0.5 }}
  I cp <- cosr(pc)  I sp <- sinr(pc)  I x <- xs * cp - tg * sp  I y <- xs * sp + tg * cp  I z <- ZC + zo
  W[6 * k] <- x  W[6 * k + 1] <- y  W[6 * k + 2] <- z
  I s <- sqrtz(x * x + y * y)  I us <- itp(0, s, z)  I up <- itp(2, s, z)
  W[6 * k + 3] <- (us * x - up * y) / s  W[6 * k + 4] <- (us * y + up * x) / s  W[6 * k + 5] <- itp(1, s, z) -> place(W, k + 1) }}
I W <- place(W0, 0)
'''
OUTW=''.join(f'I w{q} <- W[{q}]\n' for q in range(NW))
v,n=wide.run(base+prog+INIT+OUTW); S.vm+=n
w=[float(v[f'w{q}']) for q in range(NW)]; SCv=float(v['SC']); ZCv=float(v['ZC'])
snaps=[w[:NS:1]]
for c in range(NSTEP//CH):
    v,n=wide.run(base+prog+f'I W <- run({wide.arr(w)}, 0)\n'+OUTW); S.vm+=n
    w=[float(v[f'w{q}']) for q in range(NW)]; snaps.append(w[:NS])
    if c==0: print('chunk vm',n,flush=True)
json.dump(dict(tag=tag,rot_arcsec=ROTAS,SC=SCv,ZC=ZCv,snaps=snaps,laps=[x/(2*math.pi) for x in w[NS:]],vm=S.vm),open(f'q_27_{tag}.json','w'))
print(tag,'laps',min(w[NS:])/(2*math.pi),max(w[NS:])/(2*math.pi),'vm',S.vm,flush=True)

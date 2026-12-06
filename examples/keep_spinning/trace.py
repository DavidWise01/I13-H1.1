r"""v0+16: the held state (v0+15, from rest) made into a space. psi -> nodal (u_s, u_z, u_phi) -> RK2 particle traces.
Args: r0 (start distance out from the core) [noswirl]. All arithmetic runs in the house language; Python only moves numbers."""
import sys,json,math
sys.path.insert(0,'/home/claude/i13-inference/examples/ring_wide'); import wide
M,NZ=7,16; MN=M*NZ; H=0.125
r0=float(sys.argv[1]); noswirl=len(sys.argv)>2
X=json.load(open('q_zero_4.json'))['X']
if noswirl: X=X[:MN]+[0.0]*MN
base=(wide.lib(M,NZ,0.01,0.04)+wide.SQ).replace('I H <- 0.0625','I H <- 0.125')
S=wide.Sim(M,NZ,0.01,0.04); S.L=base
P=S.psi(X)
prog=f'''I MM <- {M}
I NN <- {NZ}
I HH <- 0.125
I ZL <- 2
I P <- {wide.arr(P)}
I X <- {wide.arr(X)}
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
I TD <- 0.01
def step(I T) {{ I s <- T[0]  I z <- T[1]
  I s1 <- s + 0.5 * TD * itp(0, s, z)  I z1 <- z + 0.5 * TD * itp(1, s, z)
  I sn <- s + TD * itp(0, s1, z1)  I zn <- z + TD * itp(1, s1, z1)
  I ph <- T[2] + TD * itp(2, s1, z1) / s1
  I d0 <- z - ZC  I d1 <- zn - ZC
  I cr <- 0  if d0 < 0 {{ if d1 >= 0 {{ cr <- 1 }} }} if d0 >= 0 {{ if d1 < 0 {{ cr <- 1 }} }}
  if s > SC {{ if cr > 0 {{ if 1 > 0 {{ I sx <- s + (sn - s) * (0 - d0) / (d1 - d0)
      if T[3] > 0 {{ I dv <- sx - T[8]  if dv < 0 {{ dv <- 0 - dv }} if dv > T[9] {{ T[9] <- dv }} }}
      if T[3] < 1 {{ T[4] <- ph  T[6] <- T[7] }}
      T[3] <- T[3] + 1  T[5] <- ph  T[8] <- sx }} }} }}
  T[0] <- sn  T[1] <- zn  T[2] <- ph  T[7] <- T[7] + TD -> T }}
def inner(I T, I n) {{ if n >= 10 {{ -> T }} -> inner(step(T), n + 1) }}
def outer(I T, I m) {{ if m >= 300 {{ -> T }} I T2 <- inner(T, 0)  T2[10 + 3 * m] <- T2[0]  T2[11 + 3 * m] <- T2[1]  T2[12 + 3 * m] <- T2[2] -> outer(T2, m + 1) }}
I T0 <- {wide.arr([0]*910)}
T0[0] <- SC + {r0}
T0[1] <- ZC
I T <- outer(T0, 0)
I NCROSS <- T[3]
I PHFIRST <- T[4]
I PHLAST <- T[5]
I MAXDEV <- T[9]
I SEND <- T[0]
I ZEND <- T[1]
I PHEND <- T[2]
'''+''.join(f'I pa{q} <- T[{10+q}]\n' for q in range(900))
v,n=wide.run(base+prog); S.vm+=n
g=lambda k: float(v[k])
nc=int(g('NCROSS')); pol=nc-1; tor=(g('PHLAST')-g('PHFIRST'))/(2*math.pi)
out=dict(r0=r0,noswirl=noswirl,SC=g('SC'),ZC=g('ZC'),ncross=nc,poloidal=pol,toroidal=tor,q=(tor/pol if pol>0 else None),
         phend=g('PHEND'),maxdev=g('MAXDEV'),path=[g(f'pa{q}') for q in range(900)],P=P,vm=S.vm)
json.dump(out,open(f'q_trace_{r0}{"_noswirl" if noswirl else ""}.json','w'))
print({k:out[k] for k in ('r0','noswirl','SC','ZC','ncross','poloidal','toroidal','q','phend','maxdev','vm')})

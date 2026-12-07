r"""v0+2: (1) tilt test - the v0+1 pinned machine turned so its axis lies on the diagonal (1,1,1): every conductance of
every codon must be unchanged. (2) the diagonal chain: 5 Peltier sites pinned at t*(1,1,1), all pairs linked by 1/distance,
Kelvin's Pi = S*T, 32 push/pull patterns; lean = T_e - T_a. Pins 0,1,3,6,9 and the even control 0,1,2,3,4.
All arithmetic in the house language; Python only writes the program and reads the printout."""
import subprocess,re,json
I13='/home/claude/i13-h1.1/target/release/i13'
src=r'''
I RR <- 1
I RT <- 0.4
I SANG <- [59.75, 179.5, 299.75]
I QS <- [1, 0 - 1, 1, 0 - 1]
I QZ <- [1, 1, 0 - 1, 0 - 1]
I P3 <- [1, 3, 9, 27]
I PIV <- 3.141592653589793
def sec(I c, I q) { I d <- P3[q]  I u <- (c - c % d) / d -> 4 + u % 3 }
def ser(I x, I k, I acc, I t, I sgn, I p) { if k >= 30 { -> acc } -> ser(x, k + 2, acc + sgn * t, t * x * x / ((k + 1 + p) * (k + 2 + p)), 0 - sgn, p) }
def cs(I d) { I x <- d * PIV / 180  if x > PIV { x <- x - 2 * PIV } -> ser(x, 0, 0, 1, 1, 0) }
def sn(I d) { I x <- d * PIV / 180  if x > PIV { x <- x - 2 * PIV } -> ser(x, 0, 0, x, 1, 1) }
def nw(I x, I y, I i) { if i >= 40 { -> y } -> nw(x, (y + x / y) / 2, i + 1) }
def sqz(I x) { if x <= 0 { -> 0 } -> nw(x, x + 1, 0) }
I CA <- [cs(SANG[0]), cs(SANG[1]), cs(SANG[2])]
I SA <- [sn(SANG[0]), sn(SANG[1]), sn(SANG[2])]
def posq(I c, I n, I k) { if n >= 4 { if k < 0.5 { -> RR * CA[n - 4] } if k < 1.5 { -> RR * SA[n - 4] } -> 0 }
  I a <- sec(c, n) - 4  I rr <- RR + RT * QS[n]  if k < 0.5 { -> rr * CA[a] } if k < 1.5 { -> rr * SA[a] } -> RT * QZ[n] }
// rotation taking z to (1,1,1)/sqrt3 about axis (-1,1,0)/sqrt2 (Rodrigues), built here
I CT <- 1 / sqz(3)
I ST <- sqz(1 - CT * CT)
I KX <- 0 - 1 / sqz(2)
I KY <- 1 / sqz(2)
def rot(I i, I j) { I kk <- 0  I ki <- KX  if i == 1 { ki <- KY } if i == 2 { ki <- 0 } I kj <- KX  if j == 1 { kj <- KY } if j == 2 { kj <- 0 }
  I id <- 0  if i == j { id <- 1 }
  I cr <- 0  if i == 0 { if j == 2 { cr <- KY } } if i == 1 { if j == 2 { cr <- 0 - KX } } if i == 2 { if j == 0 { cr <- 0 - KY } if j == 1 { cr <- KX } }
  -> CT * id + ST * cr + (1 - CT) * ki * kj }
I RM <- [rot(0, 0), rot(0, 1), rot(0, 2), rot(1, 0), rot(1, 1), rot(1, 2), rot(2, 0), rot(2, 1), rot(2, 2)]
def mkpos(I c, I P, I k, I r) { if k >= 21 { -> P } I n <- (k - k % 3) / 3  I m <- k % 3
  if r < 0.5 { P[k] <- posq(c, n, m) -> mkpos(c, P, k + 1, r) }
  P[k] <- RM[3 * m] * posq(c, n, 0) + RM[3 * m + 1] * posq(c, n, 1) + RM[3 * m + 2] * posq(c, n, 2) -> mkpos(c, P, k + 1, r) }
def dist(I P, I i, I j) { I dx <- P[3 * i] - P[3 * j]  I dy <- P[3 * i + 1] - P[3 * j + 1]  I dz <- P[3 * i + 2] - P[3 * j + 2] -> sqz(dx * dx + dy * dy + dz * dz) }
def cmp(I A, I B, I k, I m) { if k >= 49 { -> m } I i <- (k - k % 7) / 7  I j <- k % 7  if i == j { -> cmp(A, B, k + 1, m) }
  I d <- 1 / dist(A, i, j) - 1 / dist(B, i, j)  if d < 0 { d <- 0 - d } if d > m { -> cmp(A, B, k + 1, d) } -> cmp(A, B, k + 1, m) }
def tilt(I c, I m) { if c >= 81 { -> m } I Z <- [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0]
  I A <- mkpos(c, Z, 0, 0)  I Z2 <- [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0]  I B <- mkpos(c, Z2, 0, 1)  I d <- cmp(A, B, 0, 0)  if d > m { -> tilt(c + 1, d) } -> tilt(c + 1, m) }
I TILTMAX <- tilt(0, 0)
I ZTILT <- rot(2, 0) * 0 + rot(2, 1) * 0 + rot(2, 2) * 1
I XTILT <- rot(0, 2)
I YTILT <- rot(1, 2)
// ---- the diagonal chain ----
I K0 <- 0.1
I T0 <- 1
I SI <- 0.1
I JJ <- 0.005
def kc(I PN, I i, I j) { if i == j { -> 0 } I d <- PN[i] - PN[j]  if d < 0 { d <- 0 - d } -> 1 / (d * S3) }
I S3 <- sqz(3)
def sg(I p, I i) { I b <- (p - p % P2[i]) / P2[i]  if b % 2 == 1 { -> 1 } -> 0 - 1 }
I P2 <- [1, 2, 4, 8]
def mkc(I PN, I M, I k) { if k >= 25 { -> M } M[k] <- kc(PN, (k - k % 5) / 5, k % 5) -> mkc(PN, M, k + 1) }
def ks(I PN, I T, I i, I j, I nm, I dn, I w) { if j >= 5 { if w > 0.5 { -> dn } -> nm } I k <- PN[i * 5 + j] -> ks(PN, T, i, j + 1, nm + k * T[j], dn + k, w) }
def pj(I p, I i) { I a <- 0  if i < 4 { I g <- sg(p, i)  if g > 0 { a <- a + SI } if g < 0 { a <- a - SI } }
  if i > 0 { I h <- sg(p, i - 1)  if h > 0 { a <- a - SI } if h < 0 { a <- a + SI } } -> a }
def nd(I PN, I T, I p, I i) { if i >= 5 { -> T } I nm <- ks(PN, T, i, 0, K0 * T0 + JJ, 0, 0)  I dn <- ks(PN, T, i, 0, 0, K0, 1) + pj(p, i)  T[i] <- nm / dn -> nd(PN, T, p, i + 1) }
def sw(I PN, I T, I p, I n) { if n >= 250 { -> T } -> sw(PN, nd(PN, T, p, 0), p, n + 1) }
def chain(I PN, I O, I p) { if p >= PE { -> O } I T <- sw(PN, [1, 1, 1, 1, 1], p, 0)  O[p] <- T[4] - T[0] -> chain(PN, O, p + 1) }
I U <- chain([0, 1, 3, 6, 9], [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0], 0)
I EV <- chain([0, 1, 2, 3, 4], [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0], 0)
'''+''.join(f'I u{p} <- U[{p}]\nI v{p} <- EV[{p}]\n' for p in range(32))
def runp(text,tag):
    open(f'/home/claude/work/diag_{tag}.i13','w').write(text)
    r=subprocess.run([I13,'run',f'/home/claude/work/diag_{tag}.i13'],capture_output=True,text=True)
    if 'RUN OK' not in r.stdout: raise SystemExit(r.stdout[-800:]+r.stderr[-800:])
    return dict(re.findall(r'^(\w+) = (\S+)$',r.stdout,re.M)),int(re.search(r'(\d+) step',r.stdout).group(1))
head,chainpart=src.split('// ---- the diagonal chain ----')
tiltpart=head
defs_only=head[:head.index('def tilt(')]
chaindefs=chainpart[:chainpart.index('I U <- chain(')]
v1,n1=runp(tiltpart,'tilt')
Z25=str([0]*25); Z32=str([0]*16)
def chainrun(pins,tag,letter):
    vals={};tot=0
    for lo,hi in ((0,8),(8,16)):
        t=defs_only.split('// rotation')[0]+chaindefs+f'I PE <- {hi}\nI KM <- mkc({pins}, {Z25}, 0)\nI U <- chain(KM, {Z32}, {lo})\n'+''.join(f'I {letter}{p} <- U[{p}]\n' for p in range(lo,hi))
        vv,nn=runp(t,f'{tag}{lo}'); vals.update(vv); tot+=nn
    return vals,tot
v2,n2=chainrun('[0, 1, 3, 6, 9]','uneven','u')
v3,n3=chainrun('[0, 1, 2, 3, 4]','even','v')
v={**v1,**v2,**v3}; n=n1+n2+n3; print('vm per program',n1,n2,n3)
U=[float(v[f'u{p}']) for p in range(16)]; EV=[float(v[f'v{p}']) for p in range(16)]
out=dict(tiltmax=float(v['TILTMAX']),axis=[float(v['XTILT']),float(v['YTILT']),float(v['ZTILT'])],uneven=U,even=EV,vm=n)
json.dump(out,open('q_diag.json','w'))
cnt=lambda L:(sum(1 for x in L if x>1e-6),sum(1 for x in L if x<-1e-6))
print('tilt max conductance change',out['tiltmax'],'axis->',out['axis'])
print('uneven: mean %.6f light/dark'%(sum(U)/16),cnt(U),'his pattern a+b-c+d- (5) %.6f'%U[5],'all',[round(x,5) for x in U])
print('even:   mean %.3e light/dark'%(sum(EV)/16),cnt(EV),'his pattern (5) %.6f'%EV[5],'all',[round(x,5) for x in EV])
print('vm',n)

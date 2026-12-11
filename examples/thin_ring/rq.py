"""thin_ring v0+4: the exact free-space psi of v0's Gaussian ring at a node, by quadrature of the filament kernel.
psi_f = (1/2pi) sqrt(s s') [(2/k - k) K(k) - (2/k) E(k)], k^2 = 4 s s' / ((s+s')^2 + (z-z')^2); K, E by sc_shift's AGM with a
convergence stop. omega = exp(-rho^2/a^2)/(pi a^2), cut at 3a, tr.py's 7-term exponential; NS x NS sub-points per cell.
Usage: rq.py leg | legkb | T1 | T2 | T2s2   (T2s2 = T2 with 2 x 2 sub-points)."""
import sys
sys.path.insert(0,'../ring_wide'); sys.path.insert(0,'../machina')
import wide; from launch import Ledger
LG=Ledger('tr3_ledger.json',10.0e6,0.5e6)
job=sys.argv[1]
BASE='I PI <- 3.141592653589793\nI H <- 0.0625\nI RR <- 0.45\nI AA <- 0.11\nI Z0 <- 1.0\n'+wide.SQ+'''
def ab(I x) { if x < 0 { -> 0 - x } -> x }
def ex(I x) { if x < 0 - 0.5 { I h <- ex(x / 2) -> h * h } -> 1 + x * (1 + x / 2 * (1 + x / 3 * (1 + x / 4 * (1 + x / 5 * (1 + x / 6 * (1 + x / 7)))))) }
def agm(I a, I b, I c, I p2, I acc, I n) { if n >= 20 { -> [a, acc] } if ab(a - b) < 0.000000000000001 { -> [a, acc] } -> agm((a + b) / 2, sqrtz(a * b), (a - b) / 2, p2 * 2, acc + p2 * ((a - b) / 2) * ((a - b) / 2), n + 1) }
def agmbad(I a, I b, I c, I p2, I acc, I n) { if n >= 20 { -> [a, acc] } if ab(a - b) < 0.000000000000001 { -> [a, acc] } -> agmbad((a + b) / 2, sqrtz(a * b), (a - b) / 2, 1, acc + ((a - b) / 2) * ((a - b) / 2), n + 1) }
def kf(I s, I z, I sp, I zp) { I k2 <- 4 * s * sp / ((s + sp) * (s + sp) + (z - zp) * (z - zp))  I k <- sqrtz(k2)
  I R <- agm(1, sqrtz(1 - k2), k, 1, 0.5 * k2, 0)  I KK <- PI / (2 * R[0])  I EE <- KK * (1 - R[1])
  -> sqrtz(s * sp) / (2 * PI) * ((2 / k - k) * KK - (2 / k) * EE) }
def om(I sp, I zp) { I r2 <- (sp - RR) * (sp - RR) + (zp - Z0) * (zp - Z0)  if r2 < 9 * AA * AA { -> ex(0 - r2 / (AA * AA)) / (PI * AA * AA) } -> 0 }
def sub(I s, I z, I ci, I cj, I a, I b, I ns, I acc) { if a >= ns { -> acc } if b >= ns { -> sub(s, z, ci, cj, a + 1, 0, ns, acc) }
  I sp <- (ci + 1) * H + ((a + 0.5) / ns - 0.5) * H  I zp <- cj * H + ((b + 0.5) / ns - 0.5) * H  I w <- om(sp, zp)
  if w > 0 { -> sub(s, z, ci, cj, a, b + 1, ns, acc + w * kf(s, z, sp, zp) * (H / ns) * (H / ns)) } -> sub(s, z, ci, cj, a, b + 1, ns, acc) }
def cells(I s, I z, I ci, I cj, I ns, I acc) { if ci >= 15 { -> acc } if cj >= 64 { -> cells(s, z, ci + 1, 0, ns, acc) }
  I sc <- (ci + 1) * H  I zc <- cj * H  I d2 <- (sc - RR) * (sc - RR) + (zc - Z0) * (zc - Z0)  I lim <- 3 * AA + H
  if d2 < lim * lim { -> cells(s, z, ci, cj + 1, ns, sub(s, z, ci, cj, 0, 0, ns, acc)) } -> cells(s, z, ci, cj + 1, ns, acc) }
'''
if job in ('leg','legkb'):
    f='agm' if job=='leg' else 'agmbad'
    src=BASE+f'''I K2 <- 0.5
I R <- {f}(1, sqrtz(1 - K2), sqrtz(K2), 1, 0.5 * K2, 0)
I KK <- PI / (2 * R[0])
I EE <- KK * (1 - R[1])
I LEG <- 2 * EE * KK - KK * KK - PI / 2
I LEGA <- ab(LEG)
I LEG_E18 <- LEGA * 1000000000000000000
I LEG_OK <- 0
if LEGA < 0.000000000001 {{ LEG_OK <- 1 }}
'''
    v,_=LG.launch('rq_'+job,src,60000); print({k:v[k] for k in ('KK','EE','LEG','LEG_E18','LEG_OK')})
else:
    s,ns={'T1':(0.4375,4),'T2':(0.0625,4),'T2s2':(0.0625,2),'T1s2':(0.4375,2)}[job],None
    s,ns=s
    src=BASE+f'I PSI <- cells({s}, 1.0, 0, 0, {ns}, 0)\n'
    v,_=LG.launch('rq_'+job,src,{4:4.0e6,2:1.0e6}[ns]); print(job,v['PSI'])

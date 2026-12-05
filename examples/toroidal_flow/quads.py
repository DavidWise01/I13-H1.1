r"""Part 2. (a) Known-bad: a doughnut-shaped flow that is NOT a steady Euler flow, psi = s^2 (1 - r^2)^2 inside; it is still
 divergence-free (any psi is), but its swirl per radius varies, so the steady-Euler check must fail loudly.
 (b) Quadrants of the cut through the axis, inside the vortex: mean flow (u_x, u_z) over each quarter disk (midpoint sums,
 60 x 60), right half x = s, left half x = -s (where u_x = -u_s). Labels as stated: a upper-right, b upper-left,
 c lower-left, d lower-right; upper = 'light', lower = 'dark'.
 (c) The ten numbers at one point per quadrant and at the core: T00 = u^2/2, T0i = u_i, Tij = u_i u_j + p delta_ij,
 p = 1 - (15/2) psi - u^2/2 (Bernoulli inside; the constant 1 keeps p positive), Cartesian (x, y, z) in the cut y = 0;
 rows 4, 3, 2, 1; then Jacobi sweeps (cyclic, 12) to the principal values."""
import subprocess,re,sys,json,math
sys.path.insert(0,'/home/claude/ring'); import hill as H
from gen import lit
BAD=H.LIB.replace("if r2 < 1 { -> 0.75 * s * s * (1 - r2) }","if r2 < 1 { -> s * s * (1 - r2) * (1 - r2) }")
v,s=H.run(BAD+'I R <- scan(0, 0, 40, 0, 0, 0, 0, 0)\nI MAX_DIV <- R[1]\nI SWIRL_SPREAD <- R[2]\n')
print('known-bad doughnut flow: max divergence',v['MAX_DIV'],'| swirl-per-radius departure from a constant',v['SWIRL_SPREAD'])
QL=H.LIB+'''
def qsum(I sx, I sz, I i, I j, I n, I ax, I az, I c) {
  if i >= n { -> [ax / c, az / c] }
  if j >= n { -> qsum(sx, sz, i + 1, 0, n, ax, az, c) }
  I s <- (i + 0.5) / n  I z <- sz * (j + 0.5) / n
  if s * s + z * z < 1 { -> qsum(sx, sz, i, j + 1, n, ax + sx * 1.5 * s * z, az + 1.5 * (1 - z * z - 2 * s * s), c + 1) }
  -> qsum(sx, sz, i, j + 1, n, ax, az, c)
}
def tens(I x, I z) {
  I s <- ab(x)  I sg <- 1
  if x < 0 { sg <- 0 - 1 }
  I ux <- sg * 1.5 * s * z  I uy <- 0  I uz <- 1.5 * (1 - z * z - 2 * s * s)  I u2 <- ux * ux + uz * uz
  I p <- 1 - 7.5 * 0.75 * s * s * (1 - s * s - z * z) - u2 / 2
  -> [u2 / 2, ux, uy, uz, ux, ux * ux + p, ux * uy, ux * uz, uy, uy * ux, uy * uy + p, uy * uz, uz, uz * ux, uz * uy, uz * uz + p]
}
def tt(I M, I p, I q) { I apq <- M[p * 4 + q]  I tau <- (M[q * 4 + q] - M[p * 4 + p]) / (2 * apq)  if tau >= 0 { -> 1 / (tau + sqrtz(1 + tau * tau)) } -> 0 - 1 / ((0 - tau) + sqrtz(1 + tau * tau)) }
def rk(I M, I p, I q, I c, I s, I k) {
  if k >= 4 { -> M }
  if k == p { -> rk(M, p, q, c, s, k + 1) }
  if k == q { -> rk(M, p, q, c, s, k + 1) }
  I akp <- M[k * 4 + p]  I akq <- M[k * 4 + q]
  M[k * 4 + p] <- c * akp - s * akq
  M[p * 4 + k] <- c * akp - s * akq
  M[k * 4 + q] <- s * akp + c * akq
  M[q * 4 + k] <- s * akp + c * akq
  -> rk(M, p, q, c, s, k + 1)
}
def rot(I M, I p, I q) {
  I apq <- M[p * 4 + q]  I app <- M[p * 4 + p]  I aqq <- M[q * 4 + q]
  if ab(apq) <= 0.000000000000000001 * (ab(app) + ab(aqq)) { -> M }
  I t <- tt(M, p, q)  I c <- 1 / sqrtz(1 + t * t)  I s <- t * c
  I M2 <- rk(M, p, q, c, s, 0)
  M2[p * 4 + p] <- app - t * apq
  M2[q * 4 + q] <- aqq + t * apq
  M2[p * 4 + q] <- 0
  M2[q * 4 + p] <- 0
  -> M2
}
def swq(I M, I p, I q) { if q >= 4 { -> M } -> swq(rot(M, p, q), p, q + 1) }
def sw(I M, I p) { if p >= 3 { -> M } -> sw(swq(M, p, p + 1), p + 1) }
def sweeps(I M, I n) { if n <= 0 { -> M } -> sweeps(sw(M, 0), n - 1) }
'''
src=QL
for lab,sx,sz in (('a',1,1),('b',-1,1),('c',-1,-1),('d',1,-1)): src+=f'I Q{lab} <- qsum({sx}, {sz}, 0, 0, 60, 0, 0, 0)\nI Q{lab}X <- Q{lab}[0]\nI Q{lab}Z <- Q{lab}[1]\n'
pts=dict(a=(0.5,0.5),b=(-0.5,0.5),c=(-0.5,-0.5),d=(0.5,-0.5),core=(0.0,0.0))
for lab,(x,z) in pts.items():
    src+=f'I T{lab} <- tens({lit(x)}, {lit(z)})\nI E{lab} <- sweeps(T{lab}, 12)\n'+''.join(f'I T{lab}_{k} <- T{lab}[{k}]\n' for k in range(16))+''.join(f'I E{lab}_{k} <- E{lab}[{k*5}]\n' for k in range(4))
v,s=H.run(src); out={}
print('quadrant mean flow inside the vortex (u_x, u_z) and compass bearing (0 = north/up, 90 = east/right):')
for lab in 'abcd':
    ux,uz=float(v[f'Q{lab}X']),float(v[f'Q{lab}Z']); b=(math.degrees(math.atan2(ux,uz))+360)%360; out[lab]=dict(ux=ux,uz=uz,bearing=b)
    print(f'  quad {lab}: u_x {ux:+.5f} u_z {uz:+.5f}  bearing {b:6.1f} deg')
import numpy as np
for lab in pts:
    T=np.array([float(v[f'T{lab}_{k}']) for k in range(16)]).reshape(4,4); E=sorted(float(v[f'E{lab}_{k}']) for k in range(4))
    rows=[T[0,0:4],T[1,1:4],T[2,2:4],T[3,3:4]]
    out['T_'+lab]=dict(rows=[r.tolist() for r in rows],principal=E,numpy=sorted(np.linalg.eigvalsh(T).tolist()))
    print(f'  {lab:4s} rows 4/3/2/1:',' | '.join(' '.join(f'{x:+.4f}' for x in r) for r in rows),'\n        principal (I-13):',[f'{e:+.6f}' for e in E],' numpy max miss',f'{max(abs(a-b) for a,b in zip(E,sorted(np.linalg.eigvalsh(T)))):.1e}')
json.dump(dict(known_bad=dict(div=float(v.get('MAX_DIV',0)) if False else None),quads=out,steps=s),open('quads.json','w'),indent=1)
print('steps',s)

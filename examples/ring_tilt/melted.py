r"""Tilt a melted (lopsided) ring and read its quads; plus the energy-books control on a two-ring start.
 The melted ring is issue 200's narrow-tube swirling ring at t = 0.8 (15 x 32 grid, h = 1/16). Its stream function comes
 from the same I-13 solver; velocities on the grid by central differences (u_s = -psi_z/s, u_z = psi_s/s, u_phi = G/s),
 then bilinear interpolation in (s, z), with u_s, u_phi -> 0 linearly at the axis and u_z held at its first-row value.
 Quads: a disc of radius 0.6 centred on the ring's vorticity centroid, 16 x 16 midpoints per quad, tilt theta about y
 as in tilt.py. Each quad reports its poloidal part (u_x, u_y, u_z) and its swirl part separately."""
import sys,json,math
sys.path.insert(0,'/home/claude/i13-inference/examples/ring_wide'); import wide
from gen import lit
QL=r'''
def gv(I A, I i, I j) { if i < 0 { -> 0 } if i >= M { -> 0 } -> A[i * NZ + (j + NZ) % NZ] }
def ufld(I P, I G, I O, I k) { if k >= MN { -> O } I i <- (k - k % NZ) / NZ  I j <- k % NZ  I s <- sv(i)
  O[k] <- 0 - (gv(P, i, j + 1) - gv(P, i, j - 1)) / (2 * H) / s
  O[MN + k] <- (gv(P, i + 1, j) - gv(P, i - 1, j)) / (2 * H) / s
  O[2 * MN + k] <- G[k] / s -> ufld(P, G, O, k + 1) }
'''
QQ=r'''
def fl(I x) { -> x - x % 1 }
def bil(I U, I o, I s, I z, I lin) {
  I zz <- z / H  I j0 <- fl(zz)  I fz <- zz - j0
  I ss <- s / H - 1
  if ss < 0 { I v <- U[o + j0 % NZ] * (1 - fz) + U[o + (j0 + 1) % NZ] * fz  if lin > 0 { -> v * s / H } -> v }
  I i0 <- fl(ss)  I fs <- ss - i0
  -> (1 - fs) * ((1 - fz) * gv2(U, o, i0, j0) + fz * gv2(U, o, i0, j0 + 1)) + fs * ((1 - fz) * gv2(U, o, i0 + 1, j0) + fz * gv2(U, o, i0 + 1, j0 + 1))
}
def gv2(I U, I o, I i, I j) { if i >= M { -> 0 } -> U[o + i * NZ + (j + NZ) % NZ] }
def mq(I U, I sx, I sz, I i, I j, I n, I A, I c) {
  if i >= n { A[6] <- c -> A }
  if j >= n { -> mq(U, sx, sz, i + 1, 0, n, A, c) }
  I xr <- RQ * sx * (i + 0.5) / n  I zr <- RQ * sz * (j + 0.5) / n
  I x <- xr + XO
  if xr * xr + zr * zr >= RQ * RQ { -> mq(U, sx, sz, i, j + 1, n, A, c) }
  I xp <- CS * x - SN * zr  I zp <- ZC + SN * x + CS * zr
  I sg <- 1  if xp < 0 { sg <- 0 - 1 }
  I s <- xp * sg
  I zw <- zp % (NZ * H)
  I ux1 <- sg * bil(U, 0, s, zw, 1)  I uz1 <- bil(U, MN, s, zw, 0)  I up <- sg * bil(U, 2 * MN, s, zw, 1)
  A[0] <- A[0] + CS * ux1 + SN * uz1  A[2] <- A[2] - SN * ux1 + CS * uz1  A[4] <- A[4] + up
  -> mq(U, sx, sz, i, j + 1, n, A, c + 1)
}
'''
POS={'a':(1,1),'b':(-1,1),'c':(-1,-1),'d':(1,-1)}
def quads(U,zc,deg,xo=0):
    S=wide.Sim(15,32,0.01,0.02); out={}
    for lab,(sx,sz) in POS.items():
        v=S.go(QL+f'I U <- {wide.arr(U)}\nI RQ <- 0.6\nI XO <- {lit(xo)}\nI ZC <- {lit(zc)}\nI TH <- {lit(deg)} * PI / 180\nI CS <- cosr(TH)\nI SN <- sinr(TH)\n'+QQ+f'I A <- mq(U, {sx}, {sz}, 0, 0, 16, [0, 0, 0, 0, 0, 0, 0], 0)\n'
               +''.join(f'I A{q} <- A[{q}] / A[6]\n' for q in range(6)))
        out[lab]=[float(v[f'A{q}']) for q in range(6)]
    return out,S.vm
if __name__=='__main__':
    ns=json.load(open('/home/claude/i13-inference/examples/ring_wide/ns.json')); X=ns['X']; zc=ns['h'][-1][4]
    S=wide.Sim(15,32,0.01,0.02); P=S.psi(X); MN=480
    v=S.go(QL+f'I P <- {wide.arr(P)}\nI G <- {wide.arr(X[MN:])}\nI U <- ufld(P, G, [{",".join(["0"]*(3*MN))}], 0)\n'+''.join(f'I u{q} <- U[{q}]\n' for q in range(3*MN)))
    U=[float(v[f'u{q}']) for q in range(3*MN)]; res={'zc':zc,'vm':S.vm}
    for deg,xo in [(0,0),(30,0),(60,0)]+[(d,o) for d in (40,45,50) for o in (-0.15,0.15)]:
        q,vm=quads(U,zc,deg,xo); res[f'{deg}_{xo}']=q; res['vm']+=vm; print(deg,xo,{k:round(w[4],4) for k,w in q.items()},{k:[round(x,4) for x in w] for k,w in q.items()},flush=True)
    # control: two rings, lopsided from the start: the J++ known-bad must fire at t = 0
    two=r'''
def j1(I x) { if x < 0.3 { I x2 <- x * x  -> x / 3 - x * x2 / 30 + x * x2 * x2 / 840 - x * x2 * x2 * x2 / 45360 } -> sinr(x) / (x * x) - cosr(x) / x }
I KK <- 3
I C3 <- 0.75 * KK * KK / (KK / (3 * j1(KK)) - 1)
def gs(I r) { -> (C3 / (KK * KK)) * ((j1(KK * r) / (KK * r)) / (j1(KK) / KK) - 1) }
def gp(I r) { -> 0.75 * (1 - r * r) }
def one(I X, I k, I ra, I z0, I sw) { if k >= MN { -> X } I i <- (k - k % NZ) / NZ  I sp <- sv(i) / ra  I zp <- ((k % NZ) * H - z0) / ra  I r <- sqrtz(sp * sp + zp * zp)
  if r >= 1 { -> one(X, k + 1, ra, z0, sw) }
  if sw > 0 { I p <- sp * sp * gs(r)  X[k] <- X[k] + (KK * KK * p + C3 * sp * sp) / sp / ra / sv(i)  X[MN + k] <- X[MN + k] + ra * KK * p -> one(X, k + 1, ra, z0, sw) }
  I p2 <- sp * sp * gp(r)  X[k] <- X[k] + (7.5 * sp * sp) / sp / ra / sv(i) -> one(X, k + 1, ra, z0, sw) }
I X <- one(one(Y, 0, 0.45, 0.55, 0), 0, 0.4, 1.45, 1)
'''
    S=wide.Sim(15,32,0.01,0.02); X2=wide.rd(S.go(two+wide.outs('x','X',960)),'x',960)
    res['two_good']=wide.power_at(15,32,0.01,X2,False); res['two_bad']=wide.power_at(15,32,0.01,X2,True)
    print(res['two_good'],res['two_bad'])
    json.dump(res,open('melted.json','w'),indent=1)

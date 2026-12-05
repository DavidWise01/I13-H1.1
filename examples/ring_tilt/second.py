r"""Two more numbers per quad on the tilted, off-centre melted ring: pressure, and the poloidal flux out of each quad.
 Pressure: axisymmetric Poisson  (1/s) d/ds(s p_s) + p_zz = -tr((grad u)^2)
   = -[(d_s u_s)^2 + (u_s/s)^2 + (d_z u_z)^2 + 2 (d_s u_z)(d_z u_s) - 2 (u_phi/s) d_s u_phi],
   solved in I-13 like psi (real DFT in z, Thomas in s, finite-volume form), with zero flux at the wall face and at the
   first face off the axis (regularity, first order), mode 0 projected to compatibility and pinned. Quad readings are
   pressure minus the disc mean.
 Flux: net poloidal (in-cut) outflow from each quad, computed two ways which must agree (Gauss in the plane):
   area integral of the in-plane divergence, which is -u_s/s for an axisymmetric flow in any cut through its axis;
   and the boundary integral of u.n along the quad's two straight edges and its arc.
 Known-bads: the pressure solved with E^2 (the stream-function operator) in place of the Laplacian must fail the
 Laplacian residual; the boundary flux with the arc left out must disagree with the area integral."""
import sys,json,math
sys.path.insert(0,'/home/claude/i13-inference/examples/ring_wide'); import wide
sys.path.insert(0,'.'); import melted
from gen import lit
PL=r'''
def gv3(I A, I o, I i, I j) { if i < 0 { -> 0 } if i >= M { -> 0 } -> A[o + i * NZ + (j + NZ) % NZ] }
def psrc(I U, I O, I k) { if k >= MN { -> O } I i <- (k - k % NZ) / NZ  I j <- k % NZ  I s <- sv(i)
  I usp <- gv3(U, 0, i + 1, j)  I usm <- gv3(U, 0, i - 1, j)
  I uzp <- gv3(U, MN, i + 1, j)  I uzm <- gv3(U, MN, i - 1, j)
  I upp <- gv3(U, 2 * MN, i + 1, j)  I upm <- gv3(U, 2 * MN, i - 1, j)
  if i == 0 { uzm <- U[MN + k] }
  I dsus <- (usp - usm) / (2 * H)  I dzuz <- (gv3(U, MN, i, j + 1) - gv3(U, MN, i, j - 1)) / (2 * H)
  I dsuz <- (uzp - uzm) / (2 * H)  I dzus <- (gv3(U, 0, i, j + 1) - gv3(U, 0, i, j - 1)) / (2 * H)
  I dsup <- (upp - upm) / (2 * H)  I us <- U[k]  I up <- U[2 * MN + k]
  O[k] <- 0 - (dsus * dsus + us * us / (s * s) + dzuz * dzuz + 2 * dsuz * dzus - 2 * up / s * dsup) -> psrc(U, O, k + 1) }
def pa(I i) { if i == 0 { -> 0 } -> (i + 0.5) / ((i + 1) * H * H) }
def pc(I i) { if i >= M - 1 { -> 0 } -> (i + 1.5) / ((i + 1) * H * H) }
def pthf(I D, I Q, I KT, I m, I i, I cp, I dr, I di) {
  if i >= M { -> Q }
  I a <- pa(i)  I c <- pc(i)  I kk <- KT[m]  if m == 0 { kk <- 0.0000000001 }
  I den <- 0 - a - c - kk - a * cp
  I c2 <- c / den  I r2 <- (D[i * NH + m] - a * dr) / den  I i2 <- (D[MN + i * NH + m] - a * di) / den
  Q[i] <- c2  Q[M + i] <- r2  Q[2 * M + i] <- i2
  -> pthf(D, Q, KT, m, i + 1, c2, r2, i2)
}
def ptri(I D, I P, I Q, I KT, I m) { if m >= NH { -> P } I Q2 <- pthf(D, Q, KT, m, 0, 0, 0, 0) -> ptri(D, thb(Q2, P, m, M - 1, 0, 0), Q, KT, m + 1) }
def wsum(I D, I i, I a, I b) { if i >= M { -> a / b } -> wsum(D, i + 1, a + sv(i) * D[i * NH], b + sv(i)) }
def proj(I D, I mu, I i) { if i >= M { -> D } D[i * NH] <- D[i * NH] - mu -> proj(D, mu, i + 1) }
def lapp(I P, I i, I j) { I x <- gv3(P, 0, i, j)  I r <- 0  if i < M - 1 { r <- pc(i) * (gv3(P, 0, i + 1, j) - x) }  I l <- 0  if i > 0 { l <- pa(i) * (gv3(P, 0, i - 1, j) - x) }
  -> r + l + (gv3(P, 0, i, j + 1) - 2 * x + gv3(P, 0, i, j - 1)) / (H * H) }
def pres(I P, I F, I k, I mu, I acc) { if k >= MN { -> acc } I d <- lapp(P, (k - k % NZ) / NZ, k % NZ) - (F[k] - mu)  if d < 0 { d <- 0 - d } if d > acc { -> pres(P, F, k + 1, mu, d) } -> pres(P, F, k + 1, mu, acc) }
'''
QP=r'''
def vel(I U, I x, I zr) {
  I xp <- CS * x - SN * zr  I zp <- ZC + SN * x + CS * zr
  I sg <- 1  if xp < 0 { sg <- 0 - 1 }
  I s <- xp * sg  I zw <- zp % (NZ * H)
  I ux1 <- sg * bil(U, 0, s, zw, 1)  I uz1 <- bil(U, MN, s, zw, 0)
  I dv <- 0 - bil(U, 0, s, zw, 0) / H  if s >= H { dv <- 0 - bil(U, 0, s, zw, 0) / s }
  -> [CS * ux1 + SN * uz1, 0 - SN * ux1 + CS * uz1, bil(U, 3 * MN, s, zw, 0), dv]
}
def area(I U, I sx, I sz, I i, I j, I n, I ap, I av, I c) {
  if i >= n { -> [ap, av, c] }
  if j >= n { -> area(U, sx, sz, i + 1, 0, n, ap, av, c) }
  I xr <- RQ * sx * (i + 0.5) / n  I zr <- RQ * sz * (j + 0.5) / n
  if xr * xr + zr * zr >= RQ * RQ { -> area(U, sx, sz, i, j + 1, n, ap, av, c) }
  I V <- vel(U, xr + XO, zr)
  -> area(U, sx, sz, i, j + 1, n, ap + V[2], av + V[3], c + 1)
}
def edge(I U, I sx, I sz, I k, I n, I acc, I arc) {
  if k >= n { -> acc }
  I t <- (k + 0.5) / n  I dl <- RQ / n
  I V1 <- vel(U, XO + RQ * sx * t, 0)  I V2 <- vel(U, XO, RQ * sz * t)
  I f <- (0 - sz) * V1[1] * dl + (0 - sx) * V2[0] * dl
  I ph <- (PI / 2) * t  I cx <- sx * cosr(ph)  I cz <- sz * sinr(ph)
  I V3 <- vel(U, XO + RQ * cx, RQ * cz)
  I fa <- (V3[0] * cx + V3[1] * cz) * RQ * (PI / 2) / n
  -> edge(U, sx, sz, k + 1, n, acc + f + arc * fa, arc)
}
'''
def build_U(X,bad_p=False):
    S=wide.Sim(15,32,0.01,0.02); MN=480; P=S.psi(X)
    v=S.go(melted.QL+f'I P <- {wide.arr(P)}\nI G <- {wide.arr(X[MN:])}\nI U <- ufld(P, G, [{",".join(["0"]*(3*MN))}], 0)\n'+''.join(f'I u{q} <- U[{q}]\n' for q in range(3*MN)))
    U=[float(v[f'u{q}']) for q in range(3*MN)]
    L=PL
    if bad_p: L=L.replace('def pa(I i) { if i == 0 { -> 0 } -> (i + 0.5) / ((i + 1) * H * H) }','def pa(I i) { -> ca(i) }').replace('def pc(I i) { if i >= M - 1 { -> 0 } -> (i + 1.5) / ((i + 1) * H * H) }','def pc(I i) { -> cc(i) }')
    v=S.go(L+f'''I U <- {wide.arr(U)}
I F <- psrc(U, Z1, 0)
I D0 <- fwd(F, Z2, CT, ST, 0, M * NH)
I MU <- wsum(D0, 0, 0, 0)
I D <- proj(D0, MU, 0)
I PP <- inv(ptri(D, Z2, Q, KT, 0), Z1, CT, ST, 0, MN)
I RES <- pres(PP, F, 0, MU / NZ, 0)
I FM <- pres(Z1, F, 0, MU / NZ, 0)
'''+''.join(f'I p{q} <- PP[{q}]\n' for q in range(MN)))
    return U+[float(v[f'p{q}']) for q in range(MN)],float(v['RES']),float(v['FM']),S.vm
def read(U4,zc,deg,xo,n=40,arc=1):
    S=wide.Sim(15,32,0.01,0.02); out={}
    for lab,(sx,sz) in melted.POS.items():
        v=S.go(melted.QL+f'I U <- {wide.arr(U4)}\nI RQ <- 0.6\nI XO <- {lit(xo)}\nI ZC <- {lit(zc)}\nI TH <- {lit(deg)} * PI / 180\nI CS <- cosr(TH)\nI SN <- sinr(TH)\n'+melted.QQ+QP
               +f'I A <- area(U, {sx}, {sz}, 0, 0, {n}, 0, 0, 0)\nI PM <- A[0] / A[2]\nI FD <- A[1] * (PI * RQ * RQ / 4) / A[2]\nI FE <- edge(U, {sx}, {sz}, 0, {4*n}, 0, {arc})\n')
        out[lab]=[float(v['PM']),float(v['FD']),float(v['FE'])]
    return out,S.vm
if __name__=='__main__':
    ns=json.load(open('/home/claude/i13-inference/examples/ring_wide/ns.json')); X=ns['X']; zc=ns['h'][-1][4]
    U4,res,fm,vm=build_U(X); _,resb,_,vmb=build_U(X,True); R=dict(p_resid=res,p_src_max=fm,p_resid_bad=resb,vm=vm+vmb)
    print('pressure residual',res,'source max',fm,'known-bad',resb,flush=True)
    for deg,xo in [(0,0),(40,0.15),(45,0.15),(50,0.15),(45,-0.15)]:
        q,v=read(U4,zc,deg,xo); R[f'{deg}_{xo}']=q; R['vm']+=v; print(deg,xo,{k:[round(x,4) for x in w] for k,w in q.items()},flush=True)
    q,v=read(U4,zc,45,0.15,arc=0); R['noarc']=q; R['vm']+=v; print('no arc',{k:[round(x,4) for x in w] for k,w in q.items()})
    json.dump(R,open('second.json','w'),indent=1)

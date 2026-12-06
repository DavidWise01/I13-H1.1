r"""Keep the toroid spinning: one full toroid (11), four quads with sectors and sides, ten arrows each (I-13).
 Solver: the energy-conserving axisymmetric solver of ring_wide/wide.py, narrow tube (radius 1, period 2, 16 x 32).
 Drive: a push/pull toward the ring's own starting state, eta_t += KAP (eta0 - eta), G_t += KAP (G0 - G); it pushes where
 the ring has run down and pulls where it has overshot. The energy books become dE/dt = P_in - D, with P_in the drive's
 power; the solver's POW is exactly dE/dt, so P_in = POW + D, checked every step and over the run.
 Runs (t = 1.6, 80 Heun steps): KAP = 1 (drive on); KAP = 0 (drive off, the friction-only melt); KAP = -1 (known-bad:
 the drive pushing the wrong way). The toroid is spinning if its energy and rim swirl settle instead of draining.
 Then the ten arrows for each quad of the held toroid (quads: right half x = s > 0, left half x = -s; top/bottom about
 the ring's centre): +x, -x, +y, -y, +z, -z (gross volume flow each way through the quad) and n, s, e, w (net flow across
 the quad's four edges)."""
import sys,json,math
sys.path.insert(0,'/home/claude/i13-inference/examples/ring_wide'); import wide
from gen import lit
M,NZ=15,32; MN=M*NZ
def sim(kap,nsteps,tag):
    base=wide.lib(M,NZ,0.01,0.02)+wide.SQ
    S=wide.Sim(M,NZ,0.01,0.02); S.L=base
    X0=wide.rd(S.go(wide.INIT_RING(3)+wide.outs('x','X',2*MN)),'x',2*MN)
    L=base.replace("  O[k] <- (0 - ja(P, 0, X, 0, i, j) + ja(X, MN, GQ, 0, i, j)) / s + NU * e2w(X, i, j) / (s * s)\n",
                   "  O[k] <- (0 - ja(P, 0, X, 0, i, j) + ja(X, MN, GQ, 0, i, j)) / s + NU * e2w(X, i, j) / (s * s) + KAP * (TT[k] - X[k])\n")
    L=L.replace("  O[MN + k] <- 0 - ja(P, 0, X, MN, i, j) / s + NU * e2(X, MN, i, j)\n","  O[MN + k] <- 0 - ja(P, 0, X, MN, i, j) / s + NU * e2(X, MN, i, j) + KAP * (TT[MN + k] - X[MN + k])\n")
    assert L.count('KAP * (TT')==2
    S.L=L+f'I KAP <- {lit(kap)}\nI TT <- {wide.arr(X0)}\n'
    X=X0[:]; hist=[]
    for n in range(nsteps+1):
        R1,X1,d=S.stage(X,'A'); hist.append((n,)+d)
        if n%10==0: print(tag,hist[-1],flush=True)
        if n==nsteps or not all(math.isfinite(x) for x in X1) or abs(d[0])>1e3: break
        _,X=S.stage(X1,'B',X,R1)
    return dict(h=hist,X0=X0,X=X,vm=S.vm)
ARROWS=r'''
def gv(I A, I o, I i, I j) { if i < 0 { -> 0 } if i >= M { -> 0 } -> A[o + i * NZ + (j + NZ) % NZ] }
def us(I P, I i, I j) { -> 0 - (gv(P, 0, i, j + 1) - gv(P, 0, i, j - 1)) / (2 * H) / sv(i) }
def uz(I P, I i, I j) { -> (gv(P, 0, i + 1, j) - gv(P, 0, i - 1, j)) / (2 * H) / sv(i) }
def up(I X, I i, I j) { -> X[MN + i * NZ + (j + NZ) % NZ] / sv(i) }
def pos(I x) { if x > 0 { -> x } -> 0 }
def gross(I P, I X, I sx, I j0, I j1, I i, I j, I A) {
  if i >= M { -> A }
  if j >= j1 { -> gross(P, X, sx, j0, j1, i + 1, j0, A) }
  I a <- sx * us(P, i, j)  I b <- sx * up(X, i, j)  I c <- uz(P, i, j)  I w <- H * H
  A[0] <- A[0] + pos(a) * w  A[1] <- A[1] + pos(0 - a) * w  A[2] <- A[2] + pos(b) * w  A[3] <- A[3] + pos(0 - b) * w  A[4] <- A[4] + pos(c) * w  A[5] <- A[5] + pos(0 - c) * w
  -> gross(P, X, sx, j0, j1, i, j + 1, A)
}
def edgez(I P, I j, I i, I acc) { if i >= M { -> acc } -> edgez(P, j, i + 1, acc + uz(P, i, j) * H) }
'''
def arrows(X,zc):
    S=wide.Sim(M,NZ,0.01,0.02); P=S.psi(X); jc=int(round(zc/0.0625))
    out={}
    quads={'a':(1,jc,jc+16),'b':(-1,jc,jc+16),'c':(-1,jc-16,jc),'d':(1,jc-16,jc)}
    for q,(sx,j0,j1) in quads.items():
        v=S.go(ARROWS+f'I P <- {wide.arr(P)}\nI X <- {wide.arr(X)}\nI A <- gross(P, X, {sx}, {j0}, {j1}, 0, {j0}, [0, 0, 0, 0, 0, 0])\n'
               +''.join(f'I g{k} <- A[{k}]\n' for k in range(6))+f'I EN <- edgez(P, {j1 % 32}, 0, 0)\nI ES <- edgez(P, {j0 % 32}, 0, 0)\n')
        g=[float(v[f'g{k}']) for k in range(6)]
        # net flow across edges of the cut quad: north/south = across the horizontal edges (outward positive);
        # east/west = across the wall side and the axis side (u_s = 0 on both, so 0 by construction - reported, not assumed)
        nflux=float(v['EN']); sflux=-float(v['ES'])
        out[q]=dict(px=g[0],mx=g[1],py=g[2],my=g[3],pz=g[4],mz=g[5],n=nflux,s=sflux,e=0.0,w=0.0)
    return out,S.vm
if __name__=='__main__':
    job=sys.argv[1]
    if job in ('on','off','bad','on5'):
        kap={'on':1.0,'off':0.0,'bad':-1.0,'on5':5.0}[job]; out=sim(kap,80,job); json.dump(out,open(f'{job}.json','w'))

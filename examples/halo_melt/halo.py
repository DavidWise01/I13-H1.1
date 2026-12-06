r"""The toroid with its sea-of-spin halo, through the energy-conserving solver (I-13; solver from ring_wide/wide.py).
 Wide tube (radius 2, period 4, 32 x 64, h = 1/16), nu = 0.01, dt = 0.02, 40 Heun steps (t = 0.8).
 Start: the swirling ring of issue 197 (K = 3, a = 0.6, centred at z = 1), plus outside its sphere a halo swirl holding
 the ring's rim speed u_h = 0.148: G_halo = u_h s f_axis(s) f_wall(s), f_axis = q/(1+q), q = (s/0.3)^2 (regular on the
 axis), f_wall = cos^2 taper from s = 1.5 to the wall at 2 (G = 0 there).
 Reference: issue 200's run of the same ring with no halo (ring_wide/ws.json).
 Readings: rotation u_phi = G/s along the midplane far from the ring (z = 3) and through the ring (row nearest its
 centroid), start and end; energy books per step (power + dissipation) and over the run.
 Level-0 expectation for the halo alone: friction acts on a swirl through E^2 G; a flat swirl G = u s has E^2 G = -u/s,
 so it slows at the rate nu / s^2; a free vortex (G constant) has E^2 G = 0 and does not slow at all."""
import sys,json,math
sys.path.insert(0,'/home/claude/i13-inference/examples/ring_wide'); import wide
from gen import lit
HALO=r'''
I UH <- 0.148
def fax(I s) { I q <- (s / 0.3) * (s / 0.3) -> q / (1 + q) }
def fwl(I s) { if s < 1.5 { -> 1 } I c <- cosr(3.141592653589793 / 2 * (s - 1.5) / 0.5) -> c * c }
def hl(I X, I k) { if k >= MN { -> X } I i <- (k - k % NZ) / NZ  I s <- sv(i)  I sp <- s / RA  I zp <- ((k % NZ) * H - Z0) / RA  I r <- sqrtz(sp * sp + zp * zp)
  if r >= 1 { X[MN + k] <- X[MN + k] + UH * s * fax(s) * fwl(s) } -> hl(X, k + 1) }
I X <- hl(X, 0)
'''
def init(): return wide.INIT_RING(3)+HALO.replace('def ','def ',1)
READ=r'''
def ro(I X, I j, I i) { -> X[MN + i * NZ + j] / sv(i) }
'''
def rotation(X,M=31,NZ=64,zrow=None):
    S=wide.Sim(M,NZ,0.01,0.02); MN=M*NZ
    src=f'I X <- {wide.arr(X)}\n'+READ+''.join(f'I f{i} <- ro(X, 48, {i})\nI m{i} <- ro(X, {zrow}, {i})\n' for i in range(M))
    v=S.go(src); return [float(v[f'f{i}']) for i in range(M)],[float(v[f'm{i}']) for i in range(M)],S.vm
if __name__=='__main__':
    job=sys.argv[1]
    if job=='run':
        out=wide.simulate(31,64,0.01,0.02,40,init(),False,'halo',5); json.dump(out,open('halo.json','w'))

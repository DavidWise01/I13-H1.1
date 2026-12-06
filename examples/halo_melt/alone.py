r"""v0+1: the halo alone (no ring). With no ring the halo is the same at every z, so the tilting term d(G^2)/dz and the
 stream function stay exactly zero, and the solver reduces to G_t = nu E^2 G down one column. Checked two ways in I-13:
 (a) the full wide-tube solver for 2 steps with the halo alone: eta must stay 0 and G must match (b);
 (b) the same conservative E^2 (s d/ds (1/s d/ds), half-point s, wall G = 0, axis G = 0) on one column, 40 Heun steps.
 Variants: axis taper width 0.3 (as run) and 0.15; a free vortex (G constant, tapered the same way) as the control that
 friction should leave alone; known-bad: the ordinary Laplacian in place of E^2 (wrong sign on the 1/s term)."""
import sys,json
sys.path.insert(0,'/home/claude/i13-inference/examples/ring_wide'); import wide
import halo
from gen import lit
M=31
COL=r'''
I M <- 31
I H <- 0.0625
I NU <- 0.01
I DT <- 0.02
I PI <- 3.141592653589793
def sv(I i) { -> (i + 1) * H }
def ca(I i) { -> sv(i) / ((i + 0.5) * H * H * H) }
def cc(I i) { -> sv(i) / ((i + 1.5) * H * H * H) }
def g(I A, I i) { if i < 0 { -> 0 } if i >= M { -> 0 } -> A[i] }
def e2(I A, I i) { -> ca(i) * g(A, i - 1) + cc(i) * g(A, i + 1) - (ca(i) + cc(i)) * g(A, i) }
def lap(I A, I i) { -> (g(A, i + 1) - 2 * g(A, i) + g(A, i - 1)) / (H * H) + (g(A, i + 1) - g(A, i - 1)) / (2 * H * sv(i)) }
def op(I A, I i) { if BAD > 0 { -> lap(A, i) } -> e2(A, i) }
def rhs(I A, I O, I i) { if i >= M { -> O } O[i] <- NU * op(A, i) -> rhs(A, O, i + 1) }
def ax(I A, I B, I c, I O, I i) { if i >= M { -> O } O[i] <- A[i] + c * B[i] -> ax(A, B, c, O, i + 1) }
def heun(I A, I Z) { I R1 <- rhs(A, Z, 0)  I A1 <- ax(A, R1, DT, Z, 0)  I R2 <- rhs(A1, Z, 0) -> ax(ax(A, R1, DT / 2, Z, 0), R2, DT / 2, Z, 0) }
def steps(I A, I Z, I n) { if n <= 0 { -> A } -> steps(heun(A, Z), Z, n - 1) }
def cosh_(I x2, I k, I n) { if k >= n { -> 1 } -> 1 - x2 / ((2 * k - 1) * (2 * k)) * cosh_(x2, k + 1, n) }
def cosr(I t) { -> cosh_(t * t, 1, 16) }
def fax(I s) { I q <- (s / W0) * (s / W0) -> q / (1 + q) }
def fwl(I s) { if s < 1.5 { -> 1 } I c <- cosr(PI / 2 * (s - 1.5) / 0.5) -> c * c }
def init(I A, I i) { if i >= M { -> A } I s <- sv(i)  I base <- 0.148 * s  if FREE > 0 { base <- 0.148 } A[i] <- base * fax(s) * fwl(s) -> init(A, i + 1) }
I Z <- [''' + ','.join(['0']*M) + r''']
I G0 <- init(Z, 0)
I G1 <- steps(G0, Z, 40)
'''
def run_col(w0,free,bad):
    src=COL.replace('W0',lit(w0)).replace('FREE',str(free)).replace('BAD',str(bad))
    src+=''.join(f'I a{i} <- G0[{i}] / sv({i})\nI b{i} <- G1[{i}] / sv({i})\n' for i in range(M))
    v,n=wide.run(src); return [float(v[f'a{i}']) for i in range(M)],[float(v[f'b{i}']) for i in range(M)],n
if __name__=='__main__':
    out={}; vm=0
    for tag,w0,free,bad in (('flat_w03',0.3,0,0),('flat_w015',0.15,0,0),('free_w03',0.3,1,0),('bad_laplacian',0.3,0,1)):
        a,b,n=run_col(w0,free,bad); vm+=n; out[tag]=dict(u0=a,u1=b); print(tag,'kept at s=1:',b[15]/a[15],' s=1.25:',b[19]/a[19],flush=True)
    # (a) the full solver, halo alone, 2 steps
    init=wide.SQ.replace('','')  # placeholder to keep imports explicit
    src_init='I KK <- 3\nI RA <- 0.6\nI Z0 <- 1.0\nI X <- Y\n'+halo.HALO.replace('if r >= 1 { X[MN + k]','if r >= 0 - 1 { X[MN + k]')
    _orig=wide.run; wide.run=lambda src: _orig(src.replace('I ZC <- SZA / SZB','I ZC <- 0'))  # no ring: no centroid
    full=wide.simulate(31,64,0.01,0.02,2,src_init,False,'alone2',5); vm+=full['vm']
    X=full['X']; MN=31*64
    eta_max=max(abs(x) for x in X[:MN]); 
    # compare column j=0 after 2 steps with the column model after 2 steps
    src=COL.replace('W0','0.3').replace('FREE','0').replace('BAD','0').replace('I G1 <- steps(G0, Z, 40)','I G1 <- steps(G0, Z, 2)')+''.join(f'I b{i} <- G1[{i}]\n' for i in range(M))
    wide.run=_orig
    v,n=wide.run(src); vm+=n
    col=[float(v[f'b{i}']) for i in range(M)]
    zdev=max(abs(X[MN+i*64+j]-X[MN+i*64]) for i in range(M) for j in range(64))
    out['full_check']=dict(eta_max=eta_max,z_spread=zdev,col_diff=max(abs(X[MN+i*64]-col[i]) for i in range(M)))
    print(out['full_check'],flush=True)
    out['vm']=vm; json.dump(out,open('alone.json','w'),indent=1)

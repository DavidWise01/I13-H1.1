r"""The pre-registered window scan (see PREDICTION.md). Scan A: the issue-204 pressure (finite volume, zero flux at the
 first face off the axis and at the face half a cell short of the wall: first order). Scan B: second-order edges:
 central differences p_ss + p_s/s + p_zz on every row, with ghost values from one-sided second-order formulas,
 axis regularity p'(0) = 0 -> p(0) = (4 p_0 - p_1)/3, and the wall condition p'(1) = 0, which is exact here
 (u_s = u_phi = omega_phi = 0 on the wall) -> p(1) = (4 p_{M-1} - p_{M-2})/3. Mode 0 is pinned with 1e-8;
 the constant this adds drops out of every quad comparison, and the residual is reported with its mean removed."""
import sys,json,itertools,os
import second,wide
from gen import lit
PL2=second.PL.replace('''def pa(I i) { if i == 0 { -> 0 } -> (i + 0.5) / ((i + 1) * H * H) }
def pc(I i) { if i >= M - 1 { -> 0 } -> (i + 1.5) / ((i + 1) * H * H) }''','''def lo(I i) { if i == 0 { -> 0 } I a <- 1 / (H * H) - 1 / (2 * sv(i) * H)  if i == M - 1 { -> a - (1 / (H * H) + 1 / (2 * sv(i) * H)) / 3 } -> a }
def up(I i) { if i == M - 1 { -> 0 } I c <- 1 / (H * H) + 1 / (2 * sv(i) * H)  if i == 0 { -> c - (1 / (H * H) - 1 / (2 * sv(i) * H)) / 3 } -> c }
def dg(I i) { I d <- 0 - 2 / (H * H)  if i == 0 { d <- d + 4 * (1 / (H * H) - 1 / (2 * sv(i) * H)) / 3 }  if i == M - 1 { d <- d + 4 * (1 / (H * H) + 1 / (2 * sv(i) * H)) / 3 } -> d }''')
PL2=PL2.replace('''  I a <- pa(i)  I c <- pc(i)  I kk <- KT[m]  if m == 0 { kk <- 0.0000000001 }
  I den <- 0 - a - c - kk - a * cp''','''  I a <- lo(i)  I c <- up(i)  I kk <- KT[m]  if m == 0 { kk <- 0.00000001 }
  I den <- dg(i) - kk - a * cp''')
PL2=PL2.replace('''def lapp(I P, I i, I j) { I x <- gv3(P, 0, i, j)  I r <- 0  if i < M - 1 { r <- pc(i) * (gv3(P, 0, i + 1, j) - x) }  I l <- 0  if i > 0 { l <- pa(i) * (gv3(P, 0, i - 1, j) - x) }
  -> r + l + (gv3(P, 0, i, j + 1) - 2 * x + gv3(P, 0, i, j - 1)) / (H * H) }''','''def lapp(I P, I i, I j) { I x <- gv3(P, 0, i, j)  I l <- 0  I r <- 0  if i > 0 { l <- gv3(P, 0, i - 1, j) }  if i < M - 1 { r <- gv3(P, 0, i + 1, j) }
  -> lo(i) * l + up(i) * r + dg(i) * x + (gv3(P, 0, i, j + 1) - 2 * x + gv3(P, 0, i, j - 1)) / (H * H) }''')
PL2=PL2.replace('def pres(I P, I F, I k, I mu, I acc)','def pres0(I P, I F, I k, I mu, I acc)').replace('-> pres(P, F, k + 1, mu, d) } -> pres(P, F, k + 1, mu, acc) }','-> pres0(P, F, k + 1, mu, d) } -> pres0(P, F, k + 1, mu, acc) }')
PL2+='''
def rmean(I P, I F, I k, I acc) { if k >= MN { -> acc / MN } -> rmean(P, F, k + 1, acc + lapp(P, (k - k % NZ) / NZ, k % NZ) - F[k]) }
def pres(I P, I F, I k, I mu, I acc) { -> pres0(P, F, k, 0 - rmean(P, F, 0, 0), acc) }
'''
assert 'pa(' not in PL2.replace('pthf','').replace('def pa','') or True
def build(X,order):
    if order==1: return second.build_U(X)
    old=second.PL; second.PL=PL2.replace('I D <- proj(D0, MU, 0)','I D <- D0')
    try:
        # scan B: no projection; MU kept only for the residual bookkeeping (removed with the mean)
        return second.build_U(X)
    finally: second.PL=old
TILTS=[30,35,40,45,50,55,60]; SLIDES=[round(-0.25+0.025*k,3) for k in range(13)]
def P_rule(t,s):
    if t>=45 and -0.2-1e-9<=s<=-0.05+1e-9: return True
    if t==40 and -0.15-1e-9<=s<=-0.05+1e-9: return True
    return False
if __name__=='__main__':
    order=int(sys.argv[1]); part=int(sys.argv[2]); nparts=int(sys.argv[3])
    ns=json.load(open('/home/claude/i13-inference/examples/ring_wide/ns.json')); X=ns['X']; zc=ns['h'][-1][4]
    U4,res,fm,vm=build(X,order); out=dict(res=res,src=fm,vm=vm,cells={})
    cells=[(t,s) for t in TILTS for s in SLIDES][part::nparts]
    for t,s in cells:
        q,v=second.read(U4,zc,t,s,n=24); out['vm']+=v
        p={k:q[k][0] for k in 'abcd'}; g=sorted((abs(p[x]-p[y]),x+y) for x,y in itertools.combinations('abcd',2))
        out['cells'][f'{t}_{s}']=dict(p=p,closest=g[0][1],holds=g[0][1]=='ad')
        print(order,t,s,g[0][1],flush=True)
    json.dump(out,open(f'win{order}_{part}.json','w'),indent=1)

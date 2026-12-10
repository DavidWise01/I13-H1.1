"""upwind_order v0+8: one full Heun step of the swirl solver (ring_wide/wide.py's psi solve and stage, copied) from q_pair_L snapshot 0,
central (control) or minmod for G's advection. Each I-13 program goes through launch.py v0+2. Stage programs also compute, in I-13,
the negatives and min G of the stage output and the minmod margin at the stage input's worst node."""
import sys,json
sys.path.insert(0,'../ring_wide'); sys.path.insert(0,'../machina'); import wide; from wide import arr,outs,rd,lit; from launch import Ledger
mode=sys.argv[1]  # 'C' central control or 'M' minmod
M,NZ=7,32; MN=M*NZ
T=json.load(open('../keep_spinning/q_pair_L.json'))['snaps']
LG=Ledger('swirl1_ledger.json',7.5e6,0.5e6)
PRICE=json.load(open('swirl1_price.json')) if __import__('os').path.exists('swirl1_price.json') else {'fwd':1.0e6,'inv':1.0e6,'stA':1.5e6,'stB':1.5e6}
L=wide.lib(M,NZ,0.01,0.04)+wide.SQ
L=L.replace('I H <- 0.0625','I H <- 0.125')
EXTRA='''def mx(I a, I b) { if a > b { -> a } -> b }
def mn(I a, I b) { if a < b { -> a } -> b }
def ab(I x) { if x < 0 { -> 0 - x } -> x }
def mm(I a, I b) { if a * b <= 0 { -> 0 } if ab(a) < ab(b) { -> a } -> b }
def g(I A, I i, I j) { -> at(A, MN, i, j) }
def sls(I A, I i, I j) { -> mm((g(A, i, j) - g(A, i - 1, j)) / H, (g(A, i + 1, j) - g(A, i, j)) / H) }
def slz(I A, I i, I j) { -> mm((g(A, i, j) - g(A, i, j - 1)) / H, (g(A, i, j + 1) - g(A, i, j)) / H) }
def gxs(I A, I u, I i, I j) { if u > 0 { -> ((g(A, i, j) + sls(A, i, j) * H / 2) - (g(A, i - 1, j) + sls(A, i - 1, j) * H / 2)) / H }
  -> ((g(A, i + 1, j) - sls(A, i + 1, j) * H / 2) - (g(A, i, j) - sls(A, i, j) * H / 2)) / H }
def gxz(I A, I u, I i, I j) { if u > 0 { -> ((g(A, i, j) + slz(A, i, j) * H / 2) - (g(A, i, j - 1) + slz(A, i, j - 1) * H / 2)) / H }
  -> ((g(A, i, j + 1) - slz(A, i, j + 1) * H / 2) - (g(A, i, j) - slz(A, i, j) * H / 2)) / H }
def madv(I X, I P, I i, I j, I s) {
  I uz <- (at(P, 0, i + 1, j) - at(P, 0, i - 1, j)) / (2 * H) / s  I us <- 0 - (at(P, 0, i, j + 1) - at(P, 0, i, j - 1)) / (2 * H) / s
  -> 0 - (us * gxs(X, us, i, j) + uz * gxz(X, uz, i, j)) }
def marg(I P, I k, I m) { if k >= MN { -> m } I i <- (k - k % NZ) / NZ  I j <- k % NZ  I s <- sv(i)
  I uz <- (at(P, 0, i + 1, j) - at(P, 0, i - 1, j)) / (2 * H) / s  I us <- 0 - (at(P, 0, i, j + 1) - at(P, 0, i, j - 1)) / (2 * H) / s
  -> marg(P, k + 1, mn(m, 1 - 1.5 * (ab(us) + ab(uz)) * DT / H - NU * DT * (ca(i) + cc(i) + 2 / (H * H)))) }
def nneg(I N, I k, I c, I m) { if k >= MN { -> [c, m] } I v <- N[MN + k]  I cc2 <- c  if v < 0 { cc2 <- c + 1 } -> nneg(N, k + 1, cc2, mn(m, v)) }
'''
old='O[MN + k] <- 0 - ja(P, 0, X, MN, i, j) / s + NU * e2(X, MN, i, j)'
assert L.count(old)==1
if mode=='M': L=L.replace(old,'O[MN + k] <- madv(X, P, i, j, s) + NU * e2(X, MN, i, j)')
L=L+EXTRA
spent={}
def go(stem,src,kind):
    v,n=LG.launch(f'sw{mode}_{stem}',L+src,PRICE[kind]); spent[kind]=n; return v
def psi(Xs,tag):
    v=go(f'{tag}_fwd',f'I X <- {arr(Xs)}\nI D <- fwd(src(X, Z1, 0), Z2, CT, ST, 0, M * NH)\n'+outs('d','D',2*MN),'fwd'); D=rd(v,'d',2*MN)
    v=go(f'{tag}_inv',f'I D <- {arr(D)}\nI P <- inv(tri(D, Z2, Q, KT, 0), Z1, CT, ST, 0, MN)\n'+outs('p','P',MN),'inv'); return rd(v,'p',MN)
def stage(Xs,st,X=None,R1=None):
    P=psi(Xs,st)
    src=f'I X <- {arr(Xs)}\nI P <- {arr(P)}\nI R <- rhs(X, P, gq(X, Z1, 0), Y, 0, MN)\n'
    if st=='A': src+='I N <- ax2(X, R, DT, Y, 0, MN)\nI E <- esum(X, P, 0, 0, MN)\n'
    else: src+=f'I X0 <- {arr(X)}\nI R1 <- {arr(R1)}\nI N <- ax2(ax2(X0, R1, DT / 2, Y, 0, MN), R, DT / 2, Y, 0, MN)\n'
    src+='I NG <- nneg(N, 0, 0, 1000000)\nI NNEG <- NG[0]\nI NMIN <- NG[1]\nI MARG <- marg(P, 0, 1000000)\n'
    src+=''.join(f'I r{q} <- R[{q}]\nI n{q} <- N[{q}]\n' for q in range(2*MN))
    v=go(f'st{st}',src,'st'+st)
    R=[float(v[f'r{q}']) for q in range(2*MN)]; N=[float(v[f'n{q}']) for q in range(2*MN)]
    return R,N,{k:v.get(k) for k in ('NNEG','NMIN','MARG','E')}
X=T[0]
R1,X1,dA=stage(X,'A'); print('A',dA,flush=True)
_,XN,dB=stage(X1,'B',X,R1); print('B',dB,flush=True)
json.dump(dict(XN=XN,A=dA,B=dB,spent=spent),open(f'swirl1_{mode}.json','w'))
if mode=='C':
    # F1: compare with the stored snapshot 1, in I-13
    v,n=LG.launch('swC_cmp',f'def ab(I x) {{ if x < 0 {{ -> 0 - x }} -> x }}\ndef dmx(I A, I B, I k, I n, I m) {{ if k >= n {{ -> m }} I d <- ab(A[k] - B[k]) if d > m {{ -> dmx(A, B, k + 1, n, d) }} -> dmx(A, B, k + 1, n, m) }}\nI A <- {arr(XN)}\nI B <- {arr(T[1])}\nI DMAX <- dmx(A, B, 0, {2*MN}, 0)\n',20000)
    print('F1 DMAX',v['DMAX'])

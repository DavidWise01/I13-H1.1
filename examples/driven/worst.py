"""driven v0+3: the worst node of the margin at a stored stage input, and its limiter slope state. One I-13 program per stage.
Usage: worst.py 3B|8B. Prints the argmin node's i, j, velocities, Courant sum C, viscous term V, G at the node and its 4 neighbours, the minmod
slopes at the node and its upwind neighbour on each axis, UPM = 1 - C - V; then over active nodes with negative margin, how many have all four
upwind-relevant slopes nonzero (where the 1.5 factor really applies)."""
import sys,json,re
sys.path.insert(0,'../ring_wide'); sys.path.insert(0,'../machina'); import wide; from wide import arr,rd; from launch import Ledger
LG=Ledger('dv_ledger.json',128.0e6,1.0e6); MN=960
WD='''def act(I X, I i, I j) { I a <- g(X, i, j) + g(X, i - 1, j) + g(X, i + 1, j) + g(X, i - 2, j) + g(X, i + 2, j)
  I b <- g(X, i, j - 1) + g(X, i, j + 1) + g(X, i, j - 2) + g(X, i, j + 2)  if a + b > 0 { -> 1 } -> 0 }
def us_(I P, I i, I j) { -> 0 - (at(P, 0, i, j + 1) - at(P, 0, i, j - 1)) / (2 * H) / sv(i) }
def uz_(I P, I i, I j) { -> (at(P, 0, i + 1, j) - at(P, 0, i - 1, j)) / (2 * H) / sv(i) }
def cs(I P, I i, I j) { -> (ab(us_(P, i, j)) + ab(uz_(P, i, j))) * DT / H }
def vt(I i) { -> NU * DT * (ca(i) + cc(i) + 2 / (H * H)) }
def mg(I P, I i, I j) { -> 1 - 1.5 * cs(P, i, j) - vt(i) }
def am(I P, I k, I m, I kk) { if k >= MN { -> [m, kk] } I v <- mg(P, (k - k % NZ) / NZ, k % NZ)  if v < m { -> am(P, k + 1, v, k) } -> am(P, k + 1, m, kk) }
def up(I u) { if u > 0 { -> 0 - 1 } -> 1 }
def nz(I x) { if x == 0 { -> 0 } -> 1 }
def cnt(I X, I P, I k, I a, I b) { if k >= MN { -> [a, b] } I i <- (k - k % NZ) / NZ  I j <- k % NZ
  if act(X, i, j) == 0 { -> cnt(X, P, k + 1, a, b) } if mg(P, i, j) >= 0 { -> cnt(X, P, k + 1, a, b) }
  I ds <- up(us_(P, i, j))  I dz <- up(uz_(P, i, j))
  I all <- nz(sls(X, i, j)) * nz(sls(X, i + ds, j)) * nz(slz(X, i, j)) * nz(slz(X, i, j + dz)) -> cnt(X, P, k + 1, a + 1, b + all) }
'''
def pre(n):
    if n==2: return rd(dict(re.findall(r'^(\w+) = (\S+)$',open('../fine_step/p2_inv.out').read(),re.M)),'p',MN)
    return json.load(open(f'step{n-1}.json'))['P2']
st=sys.argv[1]; n=int(st[0]); a=json.load(open(f'step{n}A.json')); X,P=(a['X'],pre(n)) if st[1]=='A' else (a['X1'],a['P1'])
src=wide.lib(15,64,0.01,0.0166,lim='minmod')+wide.SQ+WD+f'''I X <- {arr(X)}
I P <- {arr(P)}
I AR <- am(P, 0, 1000000, 0 - 1)
I MW <- AR[0]
I K <- AR[1]
I I0 <- (K - K % NZ) / NZ
I J0 <- K % NZ
I S <- sv(I0)
I US <- us_(P, I0, J0)
I UZ <- uz_(P, I0, J0)
I C <- cs(P, I0, J0)
I V <- vt(I0)
I UPM <- 1 - C - V
I MFULL <- marg(P, 0, 1000000)
I MNB <- mg(P, I0, (J0 + 1) % NZ)
I G0 <- g(X, I0, J0)
I GIM <- g(X, I0 - 1, J0)
I GIP <- g(X, I0 + 1, J0)
I GJM <- g(X, I0, J0 - 1)
I GJP <- g(X, I0, J0 + 1)
I DS <- up(US)
I DZ <- up(UZ)
I SLS0 <- sls(X, I0, J0)
I SLS1 <- sls(X, I0 + DS, J0)
I SLZ0 <- slz(X, I0, J0)
I SLZ1 <- slz(X, I0, J0 + DZ)
I CN <- cnt(X, P, 0, 0, 0)
I NNEGACT <- CN[0]
I NBOTH <- CN[1]
'''
v,_=LG.launch(f'worst_{st}',src,1.2e6 if st=='8B' else 0.7e6); print({k:v[k] for k in ('K','I0','J0','S','US','UZ','C','V','MW','MFULL','MNB','UPM','G0','GIM','GIP','GJM','GJP','SLS0','SLS1','SLZ0','SLZ1','NNEGACT','NBOTH')})

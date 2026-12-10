"""slope_k v0: the exact self-coefficient SC = 1 - c_s k_s - c_z k_z - V of the minmod stage update, per node, from the solver's own slopes.
k = 1 + (phi - psi)/2 (u > 0) or 1 - (phi - psi)/2 (u < 0), phi and psi the limited slopes as fractions of the upwind difference (README v0).
Usage: sk.py kb (synthetic stencils: k must be 1.5 and 0.5); sk.py id (8B input: dt*madv vs the k-reconstruction at every active node);
sk.py 1..7 (two stages each, 2A-2B … 8A-8B: min SC over active nodes, its node, count SC < 0, flatness |dG_up|/G at the min node)."""
import sys,json,re
sys.path.insert(0,'../ring_wide'); sys.path.insert(0,'../machina'); import wide; from wide import arr,rd; from launch import Ledger
LG=Ledger('sk_ledger.json',32.0e6,1.0e6); MN=960; NZ=64
SK='''def act(I X, I i, I j) { I a <- g(X, i, j) + g(X, i - 1, j) + g(X, i + 1, j) + g(X, i - 2, j) + g(X, i + 2, j)
  I b <- g(X, i, j - 1) + g(X, i, j + 1) + g(X, i, j - 2) + g(X, i, j + 2)  if a + b > 0 { -> 1 } -> 0 }
def us_(I P, I i, I j) { -> 0 - (at(P, 0, i, j + 1) - at(P, 0, i, j - 1)) / (2 * H) / sv(i) }
def uz_(I P, I i, I j) { -> (at(P, 0, i + 1, j) - at(P, 0, i - 1, j)) / (2 * H) / sv(i) }
def vt(I i) { -> NU * DT * (ca(i) + cc(i) + 2 / (H * H)) }
def ds(I X, I u, I i, I j) { if u > 0 { -> g(X, i, j) - g(X, i - 1, j) } -> g(X, i + 1, j) - g(X, i, j) }
def dz(I X, I u, I i, I j) { if u > 0 { -> g(X, i, j) - g(X, i, j - 1) } -> g(X, i, j + 1) - g(X, i, j) }
def ks(I X, I u, I i, I j) { I d <- ds(X, u, i, j)  if d == 0 { -> 1 } if u > 0 { -> 1 + (sls(X, i, j) * H - sls(X, i - 1, j) * H) / (2 * d) }
  -> 1 - (sls(X, i + 1, j) * H - sls(X, i, j) * H) / (2 * d) }
def kz(I X, I u, I i, I j) { I d <- dz(X, u, i, j)  if d == 0 { -> 1 } if u > 0 { -> 1 + (slz(X, i, j) * H - slz(X, i, j - 1) * H) / (2 * d) }
  -> 1 - (slz(X, i, j + 1) * H - slz(X, i, j) * H) / (2 * d) }
def sc(I X, I P, I i, I j) { I us <- us_(P, i, j)  I uz <- uz_(P, i, j) -> 1 - ab(us) * DT / H * ks(X, us, i, j) - ab(uz) * DT / H * kz(X, uz, i, j) - vt(i) }
def scan(I X, I P, I k, I m, I kk, I n) { if k >= MN { -> [m, kk, n] } I i <- (k - k % NZ) / NZ  I j <- k % NZ
  if act(X, i, j) == 0 { -> scan(X, P, k + 1, m, kk, n) } I v <- sc(X, P, i, j)  I n2 <- n  if v < 0 { n2 <- n + 1 }
  if v < m { -> scan(X, P, k + 1, v, k, n2) } -> scan(X, P, k + 1, m, kk, n2) }
def idc(I X, I P, I k, I m) { if k >= MN { -> m } I i <- (k - k % NZ) / NZ  I j <- k % NZ  if act(X, i, j) == 0 { -> idc(X, P, k + 1, m) }
  I us <- us_(P, i, j)  I uz <- uz_(P, i, j)  I direct <- DT * madv(X, P, i, j, sv(i))
  I rec <- 0 - us * DT / H * ks(X, us, i, j) * ds(X, us, i, j) - uz * DT / H * kz(X, uz, i, j) * dz(X, uz, i, j)
  -> idc(X, P, k + 1, mx(m, ab(direct - rec))) }
'''
L=wide.lib(15,64,0.01,0.0166,lim='minmod')+wide.SQ+SK
def pre(n):
    if n==2: return rd(dict(re.findall(r'^(\w+) = (\S+)$',open('../fine_step/p2_inv.out').read(),re.M)),'p',MN)
    return json.load(open(f'../driven/step{n-1}.json'))['P2']
def inp(st):
    n=int(st[0]); a=json.load(open(f'../driven/step{n}A.json'))
    return (a['X'],pre(n)) if st[1]=='A' else (a['X1'],a['P1'])
job=sys.argv[1]
if job=='kb':
    X=[0.0]*(2*MN); i0,j0=6,10
    for di,v in zip((-2,-1,0,1),(1,1,2,4)): X[MN+(i0+di)*NZ+j0]=v
    i1,j1=6,40
    for di,v in zip((-2,-1,0,1),(0,1,2,2)): X[MN+(i1+di)*NZ+j1]=v
    src=f'I X <- {arr(X)}\nI KA <- ks(X, 1, {i0}, {j0})\nI KB <- ks(X, 1, {i1}, {j1})\n'
    v,_=LG.launch('sk_kb',L+src,0.15e6); print(v['KA'],v['KB'])
elif job=='id':
    X,P=inp('8B'); v,_=LG.launch('sk_id',L+f'I X <- {arr(X)}\nI P <- {arr(P)}\nI MAXDIFF <- idc(X, P, 0, 0)\n',1.6e6); print('MAXDIFF',v['MAXDIFF'])
else:
    S={'1':['2A','2B'],'2':['3A','3B'],'3':['4A','4B'],'4':['5A','5B'],'5':['6A','6B'],'6':['7A','7B'],'7':['8A','8B']}[job]; src=''
    for st in S:
        X,P=inp(st); src+=f'''I X{st} <- {arr(X)}
I P{st} <- {arr(P)}
I R{st} <- scan(X{st}, P{st}, 0, 1000000, 0 - 1, 0)
I SC_{st} <- R{st}[0]
I K_{st} <- R{st}[1]
I NSC_{st} <- R{st}[2]
I I_{st} <- (K_{st} - K_{st} % NZ) / NZ
I J_{st} <- K_{st} % NZ
I G_{st} <- g(X{st}, I_{st}, J_{st})
I FS_{st} <- ab(ds(X{st}, us_(P{st}, I_{st}, J_{st}), I_{st}, J_{st})) / G_{st}
I FZ_{st} <- ab(dz(X{st}, uz_(P{st}, I_{st}, J_{st}), I_{st}, J_{st})) / G_{st}
I KZ_{st} <- kz(X{st}, uz_(P{st}, I_{st}, J_{st}), I_{st}, J_{st})
'''
    v,_=LG.launch(f'sk_{job}',L+src,2.0e6*len(S))
    for st in S: print(st,{k:v[f'{k}_{st}'] for k in ('SC','I','J','NSC','G','FS','FZ','KZ')})

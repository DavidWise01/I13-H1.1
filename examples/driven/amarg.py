"""driven v0+2: the active-set margin. For each of the 14 driven stages, from its stored input (X, P): the solver's full marg and amarg,
the same formula minimised only over nodes with G > 0 somewhere on their radius-2 cross (the minmod stencil's reach).
Usage: amarg.py 1|2|3|4 (stages 2A-3B | 4A-5B | 6A-7A | 7B-8B), amarg.py kb (8B input with every G raised 1e-9: all nodes active, amarg must equal marg)."""
import sys,json,re
sys.path.insert(0,'../ring_wide'); sys.path.insert(0,'../machina'); import wide; from wide import arr,rd; from launch import Ledger
LG=Ledger('dv_ledger.json',128.0e6,1.0e6); MN=960
AM='''def act(I X, I i, I j) { I a <- g(X, i, j) + g(X, i - 1, j) + g(X, i + 1, j) + g(X, i - 2, j) + g(X, i + 2, j)
  I b <- g(X, i, j - 1) + g(X, i, j + 1) + g(X, i, j - 2) + g(X, i, j + 2)  if a + b > 0 { -> 1 } -> 0 }
def amarg(I X, I P, I k, I m, I n) { if k >= MN { -> [m, n] } I i <- (k - k % NZ) / NZ  I j <- k % NZ
  if act(X, i, j) == 0 { -> amarg(X, P, k + 1, m, n) } I s <- sv(i)
  I uz <- (at(P, 0, i + 1, j) - at(P, 0, i - 1, j)) / (2 * H) / s  I us <- 0 - (at(P, 0, i, j + 1) - at(P, 0, i, j - 1)) / (2 * H) / s
  -> amarg(X, P, k + 1, mn(m, 1 - 1.5 * (ab(us) + ab(uz)) * DT / H - NU * DT * (ca(i) + cc(i) + 2 / (H * H))), n + 1) }
'''
def pre(n):
    if n==2: return rd(dict(re.findall(r'^(\w+) = (\S+)$',open('../fine_step/p2_inv.out').read(),re.M)),'p',MN)
    return json.load(open(f'step{n-1}.json'))['P2']
def inp(st):
    n=int(st[0]); a=json.load(open(f'step{n}A.json'))
    return (a['X'],pre(n)) if st[1]=='A' else (a['X1'],a['P1'])
L=wide.lib(15,64,0.01,0.0166,lim='minmod')+wide.SQ+AM
job=sys.argv[1]
if job=='kb':
    X,P=inp('8B'); X=X[:MN]+[v+1e-9 for v in X[MN:]]
    src=f'I X <- {arr(X)}\nI P <- {arr(P)}\nI MF <- marg(P, 0, 1000000)\nI AR <- amarg(X, P, 0, 1000000, 0)\nI MA <- AR[0]\nI NACT <- AR[1]\nI DIFF <- MA - MF\n'
    v,_=LG.launch('amarg_kb',L+src,0.4e6); print({k:v[k] for k in ('MF','MA','NACT','DIFF')})
else:
    S={'1':['2A','2B','3A','3B'],'2':['4A','4B','5A','5B'],'3':['6A','6B','7A'],'4':['7B','8A','8B']}[job]   # v0+2 reprice: about 0.95M per stage
    src=''
    for st in S:
        X,P=inp(st); src+=f'I X{st} <- {arr(X)}\nI P{st} <- {arr(P)}\nI MF_{st} <- marg(P{st}, 0, 1000000)\nI AR{st} <- amarg(X{st}, P{st}, 0, 1000000, 0)\nI MA_{st} <- AR{st}[0]\nI NACT_{st} <- AR{st}[1]\n'
    v,_=LG.launch(f'amarg_{job}',L+src,0.95e6*len(S))
    for st in S: print(st,v[f'MF_{st}'],v[f'MA_{st}'],v[f'NACT_{st}'])

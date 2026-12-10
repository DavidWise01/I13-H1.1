"""value_margin v0: E/G of each Euler stage of the driven run's minmod Heun step, from the stage input before stepping.
E = G + DT*(madv + NU*e2) (the solver's own rhs for G; the forcing acts on omega only). Stage A: E must equal stored X1;
stage B: E must equal 2*X_next - X (README v0). Usage: vm.py 1..7 (two stages each, 2A-2B ... 8A-8B); vm.py kb (known-bad)."""
import sys,json,re
sys.path.insert(0,'../ring_wide'); sys.path.insert(0,'../machina'); sys.path.insert(0,'../slope_k')
import wide; from wide import arr,rd; from launch import Ledger
LG=Ledger('vm_ledger.json',40.0e6,1.0e6); MN=960; NZ=64
SKSRC=open('../slope_k/sk.py').read(); SK=SKSRC[SKSRC.find("SK='''")+6:SKSRC.find("'''\nL=")]
VM='''def ev(I X, I P, I i, I j) { -> g(X, i, j) + DT * (madv(X, P, i, j, sv(i)) + NU * e2(X, MN, i, j)) }
def upz(I X, I P, I i, I j) { if uz_(P, i, j) > 0 { -> g(X, i, j - 1) } -> g(X, i, j + 1) }
def ups(I X, I P, I i, I j) { if us_(P, i, j) > 0 { -> g(X, i - 1, j) } -> g(X, i + 1, j) }
def vscan(I X, I P, I T1, I T0, I a, I b, I k, I m, I kk, I n, I d) { if k >= MN { -> [m, kk, n, d] }
  I i <- (k - k % NZ) / NZ  I j <- k % NZ
  if act(X, i, j) == 0 { -> vscan(X, P, T1, T0, a, b, k + 1, m, kk, n, d) }
  I e <- ev(X, P, i, j)  I d2 <- mx(d, ab(e - (a * T1[k] - b * T0[k])))  I n2 <- n  if e < 0 { n2 <- n + 1 }
  I gg <- g(X, i, j)  I r <- 1000000  if gg > 0 { r <- e / gg }
  if r < m { -> vscan(X, P, T1, T0, a, b, k + 1, r, k, n2, d2) } -> vscan(X, P, T1, T0, a, b, k + 1, m, kk, n2, d2) }
def dbl(I P, I O, I k) { if k >= MN { -> O } O[k] <- 2 * P[k] -> dbl(P, O, k + 1) }
'''
L=wide.lib(15,64,0.01,0.0166,lim='minmod')+wide.SQ+SK+VM
def pre(n):
    if n==2: return rd(dict(re.findall(r'^(\w+) = (\S+)$',open('../fine_step/p2_inv.out').read(),re.M)),'p',MN)
    return json.load(open(f'../driven/step{n-1}.json'))['P2']
def inp(st):
    """stage input X, P, and the stored value E must reproduce: T = a*T1 - b*T0 (G halves only)."""
    n=int(st[0]); A=json.load(open(f'../driven/step{n}A.json'))
    if st[1]=='A': return A['X'],pre(n),A['X1'][MN:],[0.0]*MN,1,0
    return A['X1'],A['P1'],json.load(open(f'../driven/step{n}.json'))['X2'][MN:],A['X'][MN:],2,1
CN={'2A':17,'2B':17,'3A':17,'3B':17,'4A':17,'4B':17,'5A':17,'5B':17,'6A':17,'6B':18,'7A':18,'7B':18,'8A':18,'8B':18}  # slope_k's coefficient-min node k (i = 0)
job=sys.argv[1]
if job=='kb':
    X,P,_,_,_,_=inp('8B'); src=f'''I X <- {arr(X)}
I P0 <- {arr(P)}
I P <- dbl(P0, {arr([0.0]*MN)}, 0)
I JU <- 17
if uz_(P, 0, 18) < 0 {{ JU <- 19 }}
X[MN + JU] <- 0
I R <- vscan(X, P, X, X, 0, 0, 0, 1000000, 0 - 1, 0, 0)
I VM_KB <- R[0]
I K_KB <- R[1]
I NNE_KB <- R[2]
I E_KB <- ev(X, P, 0, 18)
I EG_KB <- E_KB / g(X, 0, 18)
'''
    v,_=LG.launch('vm_kb',L+src,2.5e6); print({k:v[k] for k in ('JU','VM_KB','K_KB','NNE_KB','E_KB','EG_KB')})
else:
    S={'1':['2A','2B'],'2':['3A','3B'],'3':['4A','4B'],'4':['5A','5B'],'5':['6A','6B'],'6':['7A','7B'],'7':['8A','8B']}[job]
    src=''
    for st in S:
        X,P,T1,T0,a,b=inp(st); c=CN[st]; src+=f'''I X{st} <- {arr(X)}
I P{st} <- {arr(P)}
I R{st} <- vscan(X{st}, P{st}, {arr(T1)}, {arr(T0)}, {a}, {b}, 0, 1000000, 0 - 1, 0, 0)
I VM_{st} <- R{st}[0]
I K_{st} <- R{st}[1]
I NNE_{st} <- R{st}[2]
I D_{st} <- R{st}[3]
I DE15_{st} <- D_{st} * 1000000000000000
I DOK_{st} <- 0
if D_{st} < 0.000000000001 {{ DOK_{st} <- 1 }}
I I_{st} <- (K_{st} - K_{st} % NZ) / NZ
I J_{st} <- K_{st} % NZ
I G_{st} <- g(X{st}, I_{st}, J_{st})
I UZ_{st} <- upz(X{st}, P{st}, I_{st}, J_{st}) / G_{st}
I US_{st} <- ups(X{st}, P{st}, I_{st}, J_{st}) / G_{st}
I EDGE_{st} <- 0
if mn(UZ_{st}, US_{st}) < 0.1 {{ EDGE_{st} <- 1 }}
I GC_{st} <- g(X{st}, 0, {c})
I EC_{st} <- ev(X{st}, P{st}, 0, {c}) / GC_{st}
I SCC_{st} <- sc(X{st}, P{st}, 0, {c})
I FC_{st} <- EC_{st} - SCC_{st}
'''
    v,_=LG.launch(f'vm_{job}',L+src,2.5e6*len(S))
    for st in S: print(st,{k:v[f'{k}_{st}'] for k in ('VM','I','J','NNE','DE15','DOK','UZ','US','EDGE','EC','SCC','FC')})

"""headroom v0: exact speed multiple lambda* to the first negative of the swirl's Euler stage, per stored driven stage input.
E(lambda) = (G + DT*NU*e2) + lambda*DT*madv per node (README v0). Usage: hr.py 1..7 (two stages each); hr.py kb (8B bracket)."""
import sys,re
sys.path.insert(0,'../value_margin'); sys.path.insert(0,'../ring_wide'); sys.path.insert(0,'../machina')
from wide import arr; from launch import Ledger
VMSRC=open('../value_margin/vm.py').read(); ns={}
exec(VMSRC[:VMSRC.find("job=sys.argv[1]")],ns)   # vm.py's library text (L), stage inputs (inp); nothing is launched
L,inp=ns['L'],ns['inp']; MN=960; NZ=64
LG=Ledger('hr_ledger.json',30.0e6,1.0e6)
HR='''def hscan(I X, I P, I k, I ls, I kk, I v1, I nn) { if k >= MN { -> [ls, kk, v1, nn] }
  I i <- (k - k % NZ) / NZ  I j <- k % NZ
  if act(X, i, j) == 0 { -> hscan(X, P, k + 1, ls, kk, v1, nn) }
  I gg <- g(X, i, j)  I num <- gg + DT * NU * e2(X, MN, i, j)  I m <- DT * madv(X, P, i, j, sv(i))
  I n2 <- nn  if num < 0 { n2 <- nn + 1 }
  I v2 <- v1  if gg > 0 { v2 <- mn(v1, (num + m) / gg) }
  I l <- 1000000  if m < 0 { l <- num / (0 - m) }
  if l < ls { -> hscan(X, P, k + 1, l, k, v2, n2) } -> hscan(X, P, k + 1, ls, kk, v2, n2) }
def lcs(I P, I k, I m) { if k >= MN { -> m } I i <- (k - k % NZ) / NZ  I j <- k % NZ
  I c <- 1.5 * (ab(us_(P, i, j)) + ab(uz_(P, i, j))) * DT / H  I l <- 1000000  if c > 0 { l <- (1 - vt(i)) / c } -> lcs(P, k + 1, mn(m, l)) }
def scl(I P, I c, I O, I k) { if k >= MN { -> O } O[k] <- c * P[k] -> scl(P, c, O, k + 1) }
'''
LH=L+HR
def block(st,X,P):
    return f'''I X{st} <- {arr(X)}
I P{st} <- {arr(P)}
I R{st} <- hscan(X{st}, P{st}, 0, 1000000, 0 - 1, 1000000, 0)
I LS_{st} <- R{st}[0]
I K_{st} <- R{st}[1]
I VL_{st} <- R{st}[2]
I NNUM_{st} <- R{st}[3]
I I_{st} <- (K_{st} - K_{st} % NZ) / NZ
I J_{st} <- K_{st} % NZ
I LC_{st} <- lcs(P{st}, 0, 1000000)
I RATIO_{st} <- LS_{st} / LC_{st}
'''
job=sys.argv[1]
if job=='kb':
    X,P,_,_,_,_=inp('8B'); Z=arr([0.0]*MN)
    src=block('8B',X,P)+f'''I PHI <- scl(P8B, 1.01 * LS_8B, {Z}, 0)
I PLO <- scl(P8B, 0.99 * LS_8B, {Z}, 0)
I RHI <- vscan(X8B, PHI, X8B, X8B, 0, 0, 0, 1000000, 0 - 1, 0, 0)
I RLO <- vscan(X8B, PLO, X8B, X8B, 0, 0, 0, 1000000, 0 - 1, 0, 0)
I NNEG_HI <- RHI[2]
I NNEG_LO <- RLO[2]
I KHI <- RHI[1]
'''
    v,_=LG.launch('hr_kb',LH+src,4.5e6); print({k:v[k] for k in ('LS_8B','K_8B','LC_8B','NNEG_HI','NNEG_LO')})
else:
    S={'1':['2A','2B'],'2':['3A','3B'],'3':['4A','4B'],'4':['5A','5B'],'5':['6A','6B'],'6':['7A','7B'],'7':['8A','8B']}[job]
    src=''
    for st in S: X,P,_,_,_,_=inp(st); src+=block(st,X,P)
    v,_=LG.launch(f'hr_{job}',LH+src,1.5e6*len(S))
    for st in S: print(st,{k:v[f'{k}_{st}'] for k in ('LS','I','J','VL','NNUM','LC','RATIO')})

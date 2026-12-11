"""reobserve v0+2: search for cancelling digit pairs. Python lists the record's digit positions and values (moving text);
every search runs in I-13. Old checksum: dC = (i+1)a + (j+1)b, exact (far below p). Polynomial hash (B=131, p=1e9+7):
dH = 0 iff a*B^k = -b mod p, k = j-i. Writes fg_old.out (first hit, total hits) and fg_poly.out (total hits).
Usage: python3 forge.py   (from reobserve/)"""
import sys,os
sys.path.insert(0,'../machina'); from launch import Ledger
s=open('today/c6_record.json','rb').read()
P=[i for i,c in enumerate(s) if 48<=c<=57]; V=[s[i]-48 for i in P]; N=len(P)
head=f"I N <- {N}\nI P <- [{', '.join(map(str,P))}]\nI V <- [{', '.join(map(str,V))}]\nI PR <- 1000000007\n"
old=head+'''def fgTryA(I wi, I wj, I vi, I vj, I a) { if a > 9 { -> 0 } I m <- wi * a
 if m % wj == 0 { I b <- m / wj
  if b <= 9 { if vi + a <= 9 { if vj - b >= 0 { -> 100 + a * 10 + b } } if vi - a >= 0 { if vj + b <= 9 { -> 200 + a * 10 + b } } } }
 -> fgTryA(wi, wj, vi, vj, a + 1) }
def fgPair(I i, I j) { -> i * N - (i * (i + 1)) / 2 + j - i }
def fgScanJ(I P, I V, I i, I j) { if j >= N { -> 0 } I c <- fgTryA(P[i] + 1, P[j] + 1, V[i], V[j], 1) if c > 0 { -> fgPair(i, j) * 1000 + c } -> fgScanJ(P, V, i, j + 1) }
def fgScanI(I P, I V, I i) { if i >= N - 1 { -> 0 } I r <- fgScanJ(P, V, i, i + 1) if r > 0 { -> r } -> fgScanI(P, V, i + 1) }
def fgCntJ(I P, I V, I i, I j, I acc) { if j >= N { -> acc } I c <- fgTryA(P[i] + 1, P[j] + 1, V[i], V[j], 1) I h <- 0 if c > 0 { h <- 1 } -> fgCntJ(P, V, i, j + 1, acc + h) }
def fgCntI(I P, I V, I i, I acc) { if i >= N - 1 { -> acc } -> fgCntI(P, V, i + 1, fgCntJ(P, V, i, i + 1, acc)) }
I FIRST <- fgScanI(P, V, 0)
I HITS <- fgCntI(P, V, 0, 0)
I PAIRS <- (N * (N - 1)) / 2
'''
poly=head+'''I BASE <- 131
def fgPow(I b, I e) { if e == 0 { -> 1 } I h <- fgPow(b, (e - e % 2) / 2) I hh <- (h * h) % PR if e % 2 == 1 { -> (hh * b) % PR } -> hh }
def fgHitA(I r, I a, I acc) { if a > 9 { -> acc } I x <- (r * a) % PR I h <- 0 if x <= 9 { h <- 1 } if x >= PR - 9 { h <- 1 } -> fgHitA(r, a + 1, acc + h) }
def fgPJ(I P, I i, I j, I acc) { if j >= N { -> acc } -> fgPJ(P, i, j + 1, fgHitA(fgPow(BASE, P[j] - P[i]), 1, acc)) }
def fgPI(I P, I i, I acc) { if i >= N - 1 { -> acc } -> fgPI(P, i + 1, fgPJ(P, i, i + 1, acc)) }
I PHITS <- fgPI(P, 0, 0)
I PTRIES <- ((N * (N - 1)) / 2) * 9
'''
LG=Ledger('fg_ledger.json',1.0e6,0.05e6)  # stop raised after fg_old's 4.96x overrun, reprice note in the ledger
#o,n=LG.launch('fg_old',old,60000)  # ran once: 297,806 steps (fg_old.out); print(o.get('FIRST'),o.get('HITS'),o.get('PAIRS'),n)
o,n=LG.launch('fg_poly',poly,500000); print(o.get('PHITS'),o.get('PTRIES'),n)

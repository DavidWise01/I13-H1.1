"""reobserve v0+4: find the first digit pair in a sealed file whose edits cancel under the old seal sum (same I-13 search as
forge.py, stopped at the first hit), then write the planted copy. Python lists digit positions and writes bytes; the search is I-13.
Usage: python3 plant.py PATH OUTPATH STEM PROJECTED"""
import sys,re
sys.path.insert(0,'../machina'); from launch import Ledger
path,outp,stem,proj=sys.argv[1],sys.argv[2],sys.argv[3],float(sys.argv[4])
s=bytearray(open(path,'rb').read()); P=[i for i,c in enumerate(s) if 48<=c<=57]; V=[s[i]-48 for i in P]; N=len(P)
src=f"I N <- {N}\nI P <- [{', '.join(map(str,P))}]\nI V <- [{', '.join(map(str,V))}]\n"+'''def plTryA(I wi, I wj, I vi, I vj, I a) { if a > 9 { -> 0 } I m <- wi * a
 if m % wj == 0 { I b <- m / wj
  if b <= 9 { if vi + a <= 9 { if vj - b >= 0 { -> 100 + a * 10 + b } } if vi - a >= 0 { if vj + b <= 9 { -> 200 + a * 10 + b } } } }
 -> plTryA(wi, wj, vi, vj, a + 1) }
def plPair(I i, I j) { -> i * N - (i * (i + 1)) / 2 + j - i }
def plScanJ(I P, I V, I i, I j) { if j >= N { -> 0 } I c <- plTryA(P[i] + 1, P[j] + 1, V[i], V[j], 1) if c > 0 { -> plPair(i, j) * 1000 + c } -> plScanJ(P, V, i, j + 1) }
def plScanI(I P, I V, I i) { if i >= N - 1 { -> 0 } I r <- plScanJ(P, V, i, i + 1) if r > 0 { -> r } -> plScanI(P, V, i + 1) }
I FIRST <- plScanI(P, V, 0)
I PAIRS <- (N * (N - 1)) / 2
'''
LG=Ledger('sd_ledger.json',2.0e6,0.1e6)
o,n=LG.launch(stem,src,proj); first=int(o['FIRST']); print('FIRST',first,'PAIRS',o['PAIRS'],'steps',n)
if first:
    t,c=divmod(first,1000); typ,a,b=c//100,(c//10)%10,c%10
    I,J=next((i,j) for i in range(N) for j in range(i+1,N) if i*N-i*(i+1)//2+j-i==t)
    da,db=(a,-b) if typ==1 else (-a,b); s[P[I]]+=da; s[P[J]]+=db
    open(outp,'wb').write(s); print('edits: byte',P[I],'weight',P[I]+1,'delta',da,'| byte',P[J],'weight',P[J]+1,'delta',db,'| pair index',t)

"""thin_ring v0+6: one full minmod Heun step of v0's ring at M = 20 (wall 1.3125), then stage A at the new state, through
ring_wide's Sim (psi in two programs), every program launched through a Ledger. Then one I-13 program: impulse centroids,
Gamma, and Kelvin-Saffman at a(t)^2 = a0^2 + 4 nu t.  Usage: ts.py run | ts.py cmp"""
import sys,re,json,os
sys.path.insert(0,'../ring_wide'); sys.path.insert(0,'../machina')
import wide; from wide import arr,rd,outs; from launch import Ledger
LG=Ledger('tr5_ledger.json',40.0e6,1.0e6); M=20; NZ=64; MN=M*NZ
class LSim(wide.Sim):
    k=0
    def go(s,src):
        LSim.k+=1; kind='fwd' if 'fwd(src(' in src else 'inv' if 'inv(tri(' in src else 'stage' if 'rhs(X, P' in src else 'red'
        price={'fwd':2.2e6,'inv':3.2e6,'stage':6.5e6,'red':5e4}[kind]
        v,n=LG.launch(f'ts_{LSim.k:02d}_{kind}',s.L+src,price); s.vm+=n; s.peak=max(s.peak,n); return v
def save(name,X): json.dump(X,open(name,'w'))
job=sys.argv[1]
if job=='run':
    v=dict(re.findall(r'^(\w+) = (\S+)$',open('tr_psi_M20.out').read(),re.M)); X0=rd(v,'x',MN)+[0.0]*MN
    S=LSim(M,NZ,0.01,0.0166,lim='minmod')
    R1,X1,d0=S.stage(X0,'A'); save('ts_X1.json',X1)
    R,X2=S.stage(X1,'B',X0,R1); save('ts_X2.json',X2)
    R1b,X3,d2=S.stage(X2,'A'); save('ts_X3.json',X3)
    print('ZC0',d0[3],'ZC2',d2[3])
else:
    X0=rd(dict(re.findall(r'^(\w+) = (\S+)$',open('tr_psi_M20.out').read(),re.M)),'x',MN)+[0.0]*MN
    X1,X2,X3=(json.load(open(f)) for f in ('ts_X1.json','ts_X2.json','ts_X3.json'))
    L=wide.lib(M,NZ,0.01,0.0166,lim='minmod')+wide.SQ+'''def gam(I X, I k, I acc) { if k >= MN { -> acc } I s <- sv((k - k % NZ) / NZ) -> gam(X, k + 1, acc + s * X[k] * H * H) }
def ath(I y, I y2, I t, I k, I acc) { if k > 60 { -> acc } -> ath(y, y2, t * y2, k + 2, acc + t / k) }
def lnm(I m) { I y <- (m - 1) / (m + 1) -> 2 * ath(y, y * y, y, 1, 0) }
def lnx(I x, I k) { if x >= 2 { -> lnx(x / 2, k + 1) } -> k * lnm(2) + lnm(x) }
def kg(I t) { I a <- sqrtz(0.0121 + 4 * NU * t) -> (lnx(8 * 0.45 / a, 0) - 0.558) / (4 * PI * 0.45) }
def zb(I X) { I C <- zc(X, 0, 0, 0, MN) -> C[0] / C[1] }
'''
    src=L+f'''I X0 <- {arr(X0)}
I X1 <- {arr(X1)}
I X2 <- {arr(X2)}
I X3 <- {arr(X3)}
I G0 <- gam(X0, 0, 0)
I G2 <- gam(X2, 0, 0)
I Z0 <- zb(X0)
I Z1b <- zb(X1)
I Z2 <- zb(X2)
I Z3 <- zb(X3)
I UA0 <- (Z1b - Z0) / DT
I UST <- (Z2 - Z0) / DT
I UA1 <- (Z3 - Z2) / DT
I K0 <- kg(0)
I KM <- kg(DT / 2)
I K1 <- kg(DT)
I RA0 <- UA0 / G0 / K0
I RST <- UST / G0 / KM
I RA1 <- UA1 / G2 / K1
I DR <- RA1 - RA0
I DRA <- DR
if DR < 0 {{ DRA <- 0 - DR }}
I S2OK <- 0
if DRA < 0.01 {{ S2OK <- 1 }}
I LO <- RA0
if RA1 < RA0 {{ LO <- RA1 }}
I HI <- RA0
if RA1 > RA0 {{ HI <- RA1 }}
I S3OK <- 0
if RST > LO - 0.005 {{ if RST < HI + 0.005 {{ S3OK <- 1 }} }}
'''
    open('ts_cmp.i13','w').write(src)
    v,_=LG.launch('ts_cmp',src,9.0e5); print({k:v[k] for k in ('G0','G2','UA0','UST','UA1','K0','KM','K1','RA0','RST','RA1','DR','S2OK','S3OK')})

"""reobserve v0+6: v0+2's polynomial sweep again, with exact powers. Every product goes through exMul (one factor split at
2^15, all intermediates under 7e13), the same split seal_dual uses. A pair (i<j) at distance k with digit deltas a, b
(1..9 each, either sign) cancels iff a*131^k mod p lands in [1,9] or [p-9,p-1]. Python lists digit positions; I-13 counts.
Usage: python3 forge_exact.py   (from reobserve/)"""
import sys
sys.path.insert(0,'../machina'); from launch import Ledger
s=open('today/c6_record.json','rb').read(); P=[i for i,c in enumerate(s) if 48<=c<=57]; N=len(P)
src=f"I N <- {N}\nI P <- [{', '.join(map(str,P))}]\nI PR <- 1000000007\nI BASE <- 131\n"+'''def exMul(I ea, I eb) { I eb0 <- eb % 32768 I eb1 <- (eb - eb0) / 32768 -> (((ea * eb1) % PR) * 32768 + ea * eb0) % PR }
def exPow(I b, I e) { if e == 0 { -> 1 } I eh <- exPow(b, (e - e % 2) / 2) I ehh <- exMul(eh, eh) if e % 2 == 1 { -> exMul(ehh, b) } -> ehh }
def exHitA(I r, I a, I acc) { if a > 9 { -> acc } I x <- (r * a) % PR I h <- 0 if x <= 9 { h <- 1 } if x >= PR - 9 { h <- 1 } -> exHitA(r, a + 1, acc + h) }
def exPJ(I P, I i, I j, I acc) { if j >= N { -> acc } -> exPJ(P, i, j + 1, exHitA(exPow(BASE, P[j] - P[i]), 1, acc)) }
def exPI(I P, I i, I acc) { if i >= N - 1 { -> acc } -> exPI(P, i + 1, exPJ(P, i, i + 1, acc)) }
I XHITS <- exPI(P, 0, 0)
I XTRIES <- ((N * (N - 1)) / 2) * 9
I CHK60 <- exPow(BASE, 60)
'''
LG=Ledger('ex_ledger.json',1.4e6,0.1e6)
o,n=LG.launch('ex_sweep',src,850000); print('hits',o['XHITS'],'tries',o['XTRIES'],'131^60 mod p',o['CHK60'],'steps',n)

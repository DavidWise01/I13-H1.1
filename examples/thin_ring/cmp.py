"""thin_ring v0: the formula constants and the comparisons, in I-13. UG is copied by script from tr_stage.out (listed in DERIVED.md)."""
import re,sys
sys.path.insert(0,'../machina'); from launch import Ledger
UG=dict(re.findall(r'^(\w+) = (\S+)$',open('tr_stage.out').read(),re.M))['UG']
src=f'''I PI <- 3.141592653589793
I RR <- 0.45
I AA <- 0.11
I UG <- {UG}
def ath(I y, I y2, I t, I k, I acc) {{ if k > 60 {{ -> acc }} -> ath(y, y2, t * y2, k + 2, acc + t / k) }}
def lnm(I m) {{ I y <- (m - 1) / (m + 1) -> 2 * ath(y, y * y, y, 1, 0) }}
def lnx(I x, I k) {{ if x >= 2 {{ -> lnx(x / 2, k + 1) }} -> k * lnm(2) + lnm(x) }}
I LN8 <- lnx(8 * RR / AA, 0)
I KG <- (LN8 - 0.558) / (4 * PI * RR)
I KU <- (LN8 - 0.25) / (4 * PI * RR)
I KP <- 1 / (4 * PI * RR)
I RG <- UG / KG
I RU <- UG / KU
I RP <- UG / KP
I K2 <- 0
if RG > 0.75 {{ if RG < 1.25 {{ K2 <- 1 }} }}
I K3 <- 0
if UG < KG {{ K3 <- 1 }}
I K4 <- 0
if RP > 1.25 {{ K4 <- 1 }}
if RP < 0.75 {{ K4 <- 1 }}
'''
open('tr_cmp.i13','w').write(src)
v,_=Ledger('tr_ledger.json',9.0e6,0.5e6).launch('tr_cmp',src,20000); print({k:v[k] for k in ('LN8','KG','KU','KP','RG','RU','RP','K2','K3','K4')})

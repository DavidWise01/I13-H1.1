"""bkm v0+4: per-component peaks of the analytic ring INIT_RING(3) on the 7 x 32 (H 0.125) and 15 x 64 (H 0.0625) grids.
One sweep per grid returns [max|w_s|, max|w_phi|, max|w_z|]; the coarse program also sweeps with w_z dropped (known-bad).
Each program asserts its printed H. A small comparison program takes the six maxima (copied by script; DERIVED.md) and the
known-bad's, and computes each relative gap. Usage: python3 comps.py   (from bkm/)"""
import sys,re,os
sys.path.insert(0,'../ring_wide'); sys.path.insert(0,'../machina'); import wide; from launch import Ledger
CW='''def cAb(I x) { if x < 0 { -> 0 - x } -> x }
def cMx(I a, I b) { if a > b { -> a } -> b }
def cSweep(I X, I k, I ms, I mp, I mz, I wzon) { if k >= MN { -> [ms, mp, mz] } I i <- (k - k % NZ) / NZ  I j <- k % NZ  I s <- sv(i)
  I wp <- s * X[k]  I ws <- 0 - (at(X, MN, i, j + 1) - at(X, MN, i, j - 1)) / (2 * H) / s  I wz <- wzon * (at(X, MN, i + 1, j) - at(X, MN, i - 1, j)) / (2 * H) / s
  -> cSweep(X, k + 1, cMx(ms, cAb(ws)), cMx(mp, cAb(wp)), cMx(mz, cAb(wz)), wzon) }
'''
LG=Ledger('bk3_ledger.json',1.6e6,0.1e6)
def grid(M,NZ,stem,proj,kb):
    if os.path.exists(stem+'.out') and 'RUN OK' in open(stem+'.out').read():
        return dict(re.findall(r'^(\w+) = (\S+)$',open(stem+'.out').read(),re.M))
    base=wide.lib(M,NZ,0.01,0.0166)
    if M==7: assert base.count('I H <- 0.0625')==1; base=base.replace('I H <- 0.0625','I H <- 0.125')
    src=base+wide.SQ+CW+wide.INIT_RING(3)+'I C <- cSweep(X, 0, 0, 0, 0, 1)\nI MS <- C[0]\nI MP <- C[1]\nI MZ <- C[2]\n'
    if kb: src+='I CK <- cSweep(X, 0, 0, 0, 0, 0)\nI KMZ <- CK[2]\n'
    o,_=LG.launch(stem,src,proj); return o
oc=grid(7,32,'bk3_coarse',260000,True); of=grid(15,64,'bk3_fine',820000,False)
assert oc['H']=='0.125' and of['H']=='0.0625',(oc['H'],of['H'])
cmp='def cAb(I x) { if x < 0 { -> 0 - x } -> x }\n'
for c in ('MS','MP','MZ'): cmp+=f"I F{c} <- {of[c]}\nI C{c} <- {oc[c]}\nI G{c} <- cAb(F{c} - C{c}) / F{c}\nI OK{c} <- 0\nif G{c} <= 0.05 {{ OK{c} <- 1 }}\n"
cmp+=f"I KMZ <- {oc['KMZ']}\nI KGAP <- cAb(FMZ - KMZ) / FMZ\nI KBNOISE <- 0\nif KGAP > 0.05 {{ KBNOISE <- 1 }}\n"
o,_=LG.launch('bk3_cmp',cmp,300)
for k in ('FMS','CMS','GMS','FMP','CMP','GMP','FMZ','CMZ','GMZ','KMZ','KGAP','OKMS','OKMP','OKMZ','KBNOISE'): print(k,o[k])

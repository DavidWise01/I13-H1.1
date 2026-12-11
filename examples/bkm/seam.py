"""bkm v0+6: where each component's peak sits, and a smoothed ring. One I-13 program per grid: build INIT_RING(3) once,
make the smoothed copy (each G entry times (1 - r^2) at its node, 0 outside; eta untouched), sweep both with argmax, and
report r at each argmax. A comparison program takes the maxima (copied by script; DERIVED.md) and computes gaps.
Usage: python3 seam.py   (from bkm/)"""
import sys,re,os
sys.path.insert(0,'../ring_wide'); sys.path.insert(0,'../machina'); import wide; from launch import Ledger
SW='''def sAb(I x) { if x < 0 { -> 0 - x } -> x }
def sR2(I k) { I i <- (k - k % NZ) / NZ  I sp <- sv(i) / RA  I zp <- ((k % NZ) * H - Z0) / RA -> sp * sp + zp * zp }
def sSm(I X, I k) { if k >= MN { -> X } I r2 <- sR2(k)  I f <- 1 - r2  if r2 >= 1 { f <- 0 } X[MN + k] <- X[MN + k] * f -> sSm(X, k + 1) }
def sSweep(I X, I k, I A) { if k >= MN { -> A } I i <- (k - k % NZ) / NZ  I j <- k % NZ  I s <- sv(i)
  I wp <- sAb(s * X[k])  I ws <- sAb((at(X, MN, i, j + 1) - at(X, MN, i, j - 1)) / (2 * H) / s)  I wz <- sAb((at(X, MN, i + 1, j) - at(X, MN, i - 1, j)) / (2 * H) / s)
  if ws > A[0] { A[0] <- ws  A[1] <- k } if wp > A[2] { A[2] <- wp  A[3] <- k } if wz > A[4] { A[4] <- wz  A[5] <- k }
  -> sSweep(X, k + 1, A) }
'''
OUT='''I {p}MS <- {v}[0]
I {p}RS <- sqrtz(sR2({v}[1]))
I {p}MP <- {v}[2]
I {p}RP <- sqrtz(sR2({v}[3]))
I {p}MZ <- {v}[4]
I {p}RZ <- sqrtz(sR2({v}[5]))
'''
LG=Ledger('bk4_ledger.json',2.2e6,0.1e6)
def grid(M,NZ,stem,proj):
    if os.path.exists(stem+'.out') and 'RUN OK' in open(stem+'.out').read():
        return dict(re.findall(r'^(\w+) = (\S+)$',open(stem+'.out').read(),re.M))
    base=wide.lib(M,NZ,0.01,0.0166)
    if M==7: assert base.count('I H <- 0.0625')==1; base=base.replace('I H <- 0.0625','I H <- 0.125')
    src=base+wide.SQ+SW+wide.INIT_RING(3)+'I XS <- sSm(X, 0)\nI AO <- sSweep(X, 0, [0, 0, 0, 0, 0, 0])\nI AS <- sSweep(XS, 0, [0, 0, 0, 0, 0, 0])\n'+OUT.format(p='O',v='AO')+OUT.format(p='S',v='AS')
    o,_=LG.launch(stem,src,proj); return o
oc=grid(7,32,'bk4_coarse',350000); of=grid(15,64,'bk4_fine',1100000)
assert oc['H']=='0.125' and of['H']=='0.0625',(oc['H'],of['H'])
cmp='def sAb(I x) { if x < 0 { -> 0 - x } -> x }\n'
for p in ('O','S'):
    for c in ('MS','MP','MZ'):
        cmp+=f"I F{p}{c} <- {of[p+c]}\nI C{p}{c} <- {oc[p+c]}\nI G{p}{c} <- sAb(F{p}{c} - C{p}{c}) / F{p}{c}\nI OK{p}{c} <- 0\nif G{p}{c} <= 0.05 {{ OK{p}{c} <- 1 }}\n"
for g_,o in (('C',oc),('F',of)):
    for c in ('RS','RZ'): cmp+=f"I {g_}O{c} <- {o['O'+c]}\nI EDGE{g_}{c} <- 0\nif {g_}O{c} >= 0.85 {{ if {g_}O{c} <= 1 {{ EDGE{g_}{c} <- 1 }} }}\n"
cmp+='I S1 <- EDGECRS * EDGECRZ * EDGEFRS * EDGEFRZ\nI S2 <- (1 - OKOMS) * (1 - OKOMZ)\nI S345 <- OKSMS * OKSMZ * OKSMP\n'
o,_=LG.launch('bk4_cmp',cmp,500)
for k in sorted(o):
    if k[:1] in 'GOSE' or k in ('S1','S2','S345') or k.startswith(('CO','FO')): print(k,o[k])
print('r at argmax coarse/fine:',{c:(oc['O'+c],of['O'+c],oc['S'+c],of['S'+c]) for c in ('RS','RP','RZ')})

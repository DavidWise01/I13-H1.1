"""bkm v0+2: the monitor on two grids from the analytic ring wide.INIT_RING(3). One I-13 program per grid (the solver library
fixes M, NZ, H per program). Each builds the ring and computes W = ||w||_inf with bkm v0's formula; the coarse program also
computes the known-bad W without w_z. A third small I-13 program takes the printed values (copied by script, listed in
DERIVED.md) and computes the gaps. Usage: python3 grids.py   (from bkm/)"""
import sys,re,os
sys.path.insert(0,'../ring_wide'); sys.path.insert(0,'../machina'); import wide; from launch import Ledger
W2='''def bkMx(I a, I b) { if a > b { -> a } -> b }
def bkW2(I X, I k, I m, I wzon) { if k >= MN { -> m } I i <- (k - k % NZ) / NZ  I j <- k % NZ  I s <- sv(i)
  I wp <- s * X[k]  I ws <- 0 - (at(X, MN, i, j + 1) - at(X, MN, i, j - 1)) / (2 * H) / s  I wz <- wzon * (at(X, MN, i + 1, j) - at(X, MN, i - 1, j)) / (2 * H) / s
  -> bkW2(X, k + 1, bkMx(m, wp * wp + ws * ws + wz * wz), wzon) }
'''
LG=Ledger('bk2_ledger.json',2.2e6,0.1e6)  # stop raised after bk2_coarse's 2.03x, before the fine run
def grid(M,NZ,stem,proj,kb):
    if os.path.exists(stem+'.out') and 'RUN OK' in open(stem+'.out').read():
        t=open(stem+'.out').read(); return dict(re.findall(r'^(\w+) = (\S+)$',t,re.M)),int(re.search(r'RUN OK · (\d+)',t).group(1))
    base=wide.lib(M,NZ,0.01,0.0166)
    if M==7: assert base.count('I H <- 0.0625')==1; base=base.replace('I H <- 0.0625','I H <- 0.125')   # the library fixes H; coarse grids replace it (as keep_spinning does)
    src=base+wide.SQ+W2+wide.INIT_RING(3)+'I W <- sqrtz(bkW2(X, 0, 0, 1))\n'
    if kb: src+='I WNOZ <- sqrtz(bkW2(X, 0, 0, 0))\n'
    o,n=LG.launch(stem,src,proj); return o,n
oc,nc=grid(7,32,'bk2_coarse2',420000,True)  # bk2_coarse (H left at 0.0625: a smaller box, not a coarser grid) is kept as bk2_coarse_wrongbox.out
of,nf=grid(15,64,'bk2_fine',1300000,False)
assert oc['H']=='0.125' and of['H']=='0.0625', (oc['H'],of['H'])
print('coarse H',oc['H'],'W',oc['W'],'WNOZ',oc['WNOZ'],'steps',nc,'| fine H',of['H'],'W',of['W'],'steps',nf)
cmp=f"I WC <- {oc['W']}\nI WF <- {of['W']}\nI WN <- {oc['WNOZ']}\ndef ab(I x) {{ if x < 0 {{ -> 0 - x }} -> x }}\nI GAP <- ab(WF - WC) / WF\nI KBGAP <- ab(WF - WN) / WF\nI T2 <- 0\nif GAP <= 0.05 {{ T2 <- 1 }}\nI T3 <- 0\nif WF >= WC {{ T3 <- 1 }}\nI KB <- 0\nif KBGAP > 0.05 {{ KB <- 1 }}\n"
o,n=LG.launch('bk2_cmp',cmp,200); print({k:o[k] for k in ('GAP','KBGAP','T2','T3','KB')})

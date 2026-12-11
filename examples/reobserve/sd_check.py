"""reobserve v0+4 D4/D5: one I-13 program, seal_dual's route. Four real dual-sealed files and the planted copy of S322
(as row X322, carrying S322's stored old sum and polynomial value). Expected: DUALOK 4, REFUSED 1, OKC_X322 1, OKP_X322 0."""
import sys,os,re;sys.path.insert(0,'../machina');from launch import Ledger;import seal_dual
os.chdir('../machina')
ck={r[0]:r[3] for pg in ('SEAL.md','SEAL_META.md') for r in seal_dual.rows(pg)}
ph={r[0]:(r[1],r[3]) for r in seal_dual.rows('SEAL_POLY.md')}
items=[(r,open(p,'rb').read(),ck[r],h) for r,(p,h) in ph.items()]
items.append(('X322',open('../reobserve/planted/chain_v1_planted.out','rb').read(),ck['S322'],ph['S322'][1]))
LG=Ledger('../reobserve/sd_ledger.json',2.5e6,0.1e6)
n=sum(len(b) for _,b,_,_ in items); o,st=LG.launch('../reobserve/sd_check',seal_dual.prog(items),60*n)
print({k:o[k] for k in o if k.startswith(('DUAL','REFUSED','ROWS','OKC_X','OKP_X'))},'steps',st,'per byte',st/n)

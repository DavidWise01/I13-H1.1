"""reobserve v0+4: write SEAL_POLY.md: the exact polynomial hash (seal_dual's route, I-13) of the dual-sealed set."""
import sys,os;sys.path.insert(0,'../machina');from launch import Ledger;import seal_dual
os.chdir('../machina')
SET=[('S322','../close_audit/chain_v1.out'),('M04','seal_check.py'),('M16','bound_guard4.py'),('M45','seal_dual.py')]
LG=Ledger('../reobserve/sd_ledger.json',2.5e6,0.1e6)
LG.reprice('stop raised 2.0M -> 2.5M before sd_emit: the dual set (4 files, ~16 KB) costs ~28 steps/byte to emit and ~56 to dual-check; recorded before the run.')
items=[(r,open(p,'rb').read(),None,None) for r,p in SET]; n=sum(len(b) for _,b,_,_ in items)
o,st=LG.launch('../reobserve/sd_emit',seal_dual.prog(items,old=False),30*n)
t="# SEAL_POLY: exact polynomial hashes of the dual-sealed set (reobserve v0+4, 2026-12-11)\nH = sum b_i * 131^(n-1-i) mod 1000000007, by seal_dual.py's exact route. A row here makes its id DUAL in seal_dual.py: old sum AND H must match.\nLike SEAL_META, this page is covered only by the git commit hash.\n<!-- SEAL -->\n"
t+=''.join(f"{r} | {p} | ph | {o['PH_'+r]} | reobserve v0+4\n" for r,p in SET)+"<!-- /SEAL -->\n"
open('SEAL_POLY.md','w').write(t); print(t); print('bytes',n,'steps',st,'per byte',st/n)

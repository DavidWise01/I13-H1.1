"""thin_ring v0+11 known-bad: tr.py at M = 20 must regenerate tr_psi_M20.i13 and tr_stage_M20.i13 byte for byte. Ledger.launch is
replaced by a comparison, so nothing runs (0 steps). Usage: tr_regen.py psi|stage"""
import sys,runpy; sys.path.insert(0,'../machina'); import launch
def cmp(self,stem,src,projected):
    same=open(stem+'.i13').read()==src; print(stem,'IDENTICAL' if same else 'DIFFERENT',len(src)); sys.exit(0 if same else 1)
launch.Ledger.launch=cmp
sys.argv=['tr.py',sys.argv[1],'0.45','0.11','M20','20']; runpy.run_path('tr.py',run_name='__main__')

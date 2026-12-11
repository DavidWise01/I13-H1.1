"""reobserve v0+6 E5: precision scan (precision/scan_src.py's residue analysis) of this turn's new I-13 programs; I-13 compares."""
import sys;sys.path.insert(0,'../machina');sys.path.insert(0,'../precision')
from launch import Ledger;import scan_src
F=['ex_sweep.i13','ro_classify_v3exact_hash.i13','ro_classify_v3exact.i13']
kk=[];ru=0;cnt={}
for f in F:
    for sc,cls,a,b,ra,rb in scan_src.analyse(open(f).read()):
        cnt[cls]=cnt.get(cls,0)+1
        if cls=='KK' and (ra or rb): kk.append((f,sc,a,b))
        if cls=='RU': ru+=1
src='I CEIL <- 9007199254740992\n'+''.join(f'I K{i} <- 0\nif {int(a)} * {int(b)} >= CEIL {{ K{i} <- 1 }}\n' for i,(f,sc,a,b) in enumerate(kk))
src+=f'I SITES <- {len(kk)}\nI FLAGGED <- '+(' + '.join(f'K{i}' for i in range(len(kk))) or '0')+f'\nI RU <- {ru}\n'
o,n=Ledger('ex_ledger.json',1.4e6,0.1e6).launch('ex_scan',src,2000); print(cnt,'residue sites',o['SITES'],'flagged',o['FLAGGED'],'RU',o['RU'])

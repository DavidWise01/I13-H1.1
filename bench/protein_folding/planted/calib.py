import json,subprocess,sys
from concurrent.futures import ThreadPoolExecutor
from planted import energy
d=json.load(open('chain300.json')); P=json.load(open('planted.json'))
inst=[('real',d['seq'],None)]+[(f"planted{p['parity']}",p['seq'],p['E']) for p in P if p['n']==300]
steps=sys.argv[1]; seeds=range(1,int(sys.argv[2])+1)
jobs=[(nm,seq,opt,s) for nm,seq,opt in inst for s in seeds]
def run(j):
    nm,seq,opt,s=j; o=json.loads(subprocess.run(['./runner',seq,steps,'1.0','0.15',str(s)],capture_output=True,text=True).stdout)
    assert energy(seq,o['C'])==o['contacts']; return nm,opt,s,o['contacts'],o['C']
res=list(ThreadPoolExecutor(2).map(run,jobs))
out={}
for nm,opt,s,c,C in res: out.setdefault(nm,{'opt':opt,'runs':[]})['runs'].append(dict(seed=s,contacts=c,C=C))
for nm,v in out.items(): cs=[r['contacts'] for r in v['runs']]; print(nm,'opt',v['opt'],'found',cs,'best',max(cs),'short' ,(v['opt']-max(cs)) if v['opt'] else '')
json.dump(out,open(f'calib_{steps}.json','w'))

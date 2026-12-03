import json,subprocess,sys
from concurrent.futures import ThreadPoolExecutor
from planted import energy
from gen_referee import judge
lad=json.load(open('ladder.json')); steps=sys.argv[1]; seeds=range(1,int(sys.argv[2])+1)
jobs=[(k,s) for k in range(len(lad)) for s in seeds]
def run(j):
    k,s=j; seq=lad[k]['seq']
    o=json.loads(subprocess.run(['./runner',seq,steps,'1.0','0.15',str(s)],capture_output=True,text=True).stdout)
    r=judge(seq,o['C'],o['contacts'],path=f'/tmp/ref_{k}_{s}.i13')
    return k,s,o['contacts'],r['VALID'],r['CLAIM_OK'],r['OPTIMAL'],r['CEILING']
res=list(ThreadPoolExecutor(2).map(run,jobs))
for k,l in enumerate(lad):
    rs=[r for r in res if r[0]==k]; best=max(r[2] for r in rs)
    l['found']=[r[2] for r in rs]; l['short']=l['opt']-best
    assert all(r[3]==1 and r[4]==1 and r[6]==l['opt'] for r in rs)
    print(f"balance {l['stats']['balance']:.3f} opt {l['opt']} found {l['found']} short {l['short']} optimal {[r[5] for r in rs]}")
json.dump(lad,open(f'ladder_{steps}.json','w'))

import numpy as np, json, sys
sys.path.insert(0,'/home/claude/thirds'); import rangetest as RT
from fibsteps import measure
out=json.load(open('fibsteps.json')); r0=out['5/8'][0]; c=(r0['L']+r0['R'])/2; w=r0['w']; rows=[r0]
d35=[(x['L']+x['R'])/2 for x in out['3/5']]          # 3/5 centre drift per halving, to aim the 5/8 search
for k,b in enumerate([0.0375,0.01875]):
    RT.S.B[0]=b; guess=c+(d35[k+1]-d35[k])
    xs=np.linspace(guess-4e-3,guess+4e-3,321); hit=[x for x in xs if RT.inside(x,5,8)]
    if not hit: print('5/8 b',b,'still not found'); break
    c0=hit[len(hit)//2]; r=measure(5,8,b,c0,max(w/2,3e-5)); rows.append(r); c=(r['L']+r['R'])/2; w=r['w']
    print(f'5/8 b {b} [{r["L"]:.10f}, {r["R"]:.10f}] width {r["w"]:.5e} edges ok {r["edge_check"]}',flush=True)
for k in range(len(rows)-1): rows[k]['ratio']=rows[k]['w']/rows[k+1]['w']
out['5/8']=rows; json.dump(out,open('fibsteps.json','w'),indent=1)
for i,b in enumerate([0.075,0.0375,0.01875]):
    ws=[out[k][i]['w'] for k in ('1/2','2/3','3/5','5/8') if len(out[k])>i]
    print('b',b,'Fibonacci width ratios',[round(ws[j]/ws[j+1],3) for j in range(len(ws)-1)])
print('per-step halving ratios',{k:[round(x['ratio'],4) for x in v[:-1]] for k,v in out.items()})

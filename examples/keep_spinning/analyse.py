import json,drive,wide
out={}; vm=0
for j in ('off','on','on5','bad'):
    d=json.load(open(j+'.json')); h=d['h']; E=[r[1] for r in h]; D=[r[2] for r in h]; P=[r[3] for r in h]
    intpow=sum((P[i]+P[i+1])/2*0.02 for i in range(len(h)-1)); gap=(E[-1]-E[0]-intpow)
    out[j]=dict(E0=E[0],E1=E[-1],kept=E[-1]/E[0],dEdt_end=P[-1],D_end=D[-1],Pin_end=P[-1]+D[-1],books_gap=gap,books_rel=gap/abs(E[-1]-E[0]),zc=h[-1][4],vm=d['vm'],
                E_t=[E[i] for i in range(0,len(E),10)])
    vm+=d['vm']
# rim swirl held: G/s at the ring's centre row, s index 8 (s = 0.5625), start vs end, for on5 and off
for j in ('on5','off'):
    d=json.load(open(j+'.json')); zc=d['h'][-1][4]
    S=wide.Sim(15,32,0.01,0.02); jr=int(round(zc/0.0625)); j0=16
    v=S.go(f'I X <- {wide.arr(d["X"])}\nI X0 <- {wide.arr(d["X0"])}\n'+''.join(f'I u{i} <- X[MN + {i} * NZ + {jr}] / sv({i})\nI v{i} <- X0[MN + {i} * NZ + {j0}] / sv({i})\n' for i in range(15)))
    vm+=S.vm; out[j]['swirl_end']=[float(v[f'u{i}']) for i in range(15)]; out[j]['swirl_start']=[float(v[f'v{i}']) for i in range(15)]
d=json.load(open('on5.json')); A,n=drive.arrows(d['X'],d['h'][-1][4]); vm+=n; out['arrows_held']=A
d=json.load(open('off.json')); A2,n=drive.arrows(d['X0'],1.0); vm+=n; out['arrows_start']=A2
out['vm']=vm; json.dump(out,open('analysis.json','w'),indent=1)
for j in ('off','on','on5','bad'): print(j,{k:(round(v,6) if isinstance(v,float) else v) for k,v in out[j].items() if k not in ('swirl_end','swirl_start','E_t')})
for j in ('on5','off'): print(j,'peak swirl start',max(out[j]['swirl_start']),'end',max(out[j]['swirl_end']))
for q,a in out['arrows_held'].items(): print('held',q,{k:round(v,4) for k,v in a.items()})
for q,a in out['arrows_start'].items(): print('start',q,{k:round(v,4) for k,v in a.items()})
print('vm',vm)

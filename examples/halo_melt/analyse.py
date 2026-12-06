import json,halo,wide
H=json.load(open('halo.json')); W=json.load(open('/home/claude/i13-inference/examples/ring_wide/ws.json'))
out={}; vm=0
for tag,R in (('halo',H),('nohalo',W)):
    f0,m0,a=halo.rotation(R['X0'],zrow=16); f1,m1,b=halo.rotation(R['X'],zrow=23); vm+=a+b
    h=R['h']; E=[r[1] for r in h]; D=[r[2] for r in h]; P=[r[3] for r in h]
    diss=sum((D[i]+D[i+1])/2*0.02 for i in range(len(h)-1))
    out[tag]=dict(far0=f0,far1=f1,mid0=m0,mid1=m1,E0=E[0],E1=E[-1],dE=E[0]-E[-1],diss=diss,gap=(E[0]-E[-1]-diss)/(E[0]-E[-1]),maxpow=max(abs(p+d) for p,d in zip(P,D)),zc=[h[0][4],h[-1][4]])
# level-0 prediction for the flat halo, in I-13
S=wide.Sim(31,64,0.01,0.02)
v=S.go(''.join(f'I p{i} <- expz(0 - NU * 0.8 / (sv({i}) * sv({i})))\n' for i in range(31)).replace('expz','EXPZ').replace('EXPZ','ex')+'' if False else
 'def eh(I x, I k, I t, I s) { if k > 30 { -> s } I t2 <- t * x / k -> eh(x, k + 1, t2, s + t2) }\ndef ex(I x) { if x < 0 { -> 1 / ex(0 - x) } if x > 1 { I q <- ex(x / 2) -> q * q } -> eh(x, 1, 1, 1) }\n'+''.join(f'I p{i} <- ex(0 - NU * 0.8 / (sv({i}) * sv({i})))\n' for i in range(31)))
vm+=S.vm; out['pred_flat']=[float(v[f'p{i}']) for i in range(31)]
fp=wide.power_at(31,64,0.01,H['X'],False); bp=wide.power_at(31,64,0.01,H['X'],True); vm+=fp['vm']+bp['vm']
out['pow_good']=fp; out['pow_bad']=bp; out['vm']=vm+H['vm']
json.dump(out,open('analysis.json','w'),indent=1)
s=[(i+1)/16 for i in range(31)]
for i in (9,11,15,19,23,27):
    a=out['halo']; print(f"s={s[i]:.3f} far u0={a['far0'][i]:.4f} u1={a['far1'][i]:.4f} ratio={a['far1'][i]/a['far0'][i]:.4f} pred={out['pred_flat'][i]:.4f} | mid halo {a['mid0'][i]:.4f}->{a['mid1'][i]:.4f} | mid nohalo {out['nohalo']['mid0'][i]:.4f}->{out['nohalo']['mid1'][i]:.4f}")
for t in ('halo','nohalo'): print(t,{k:out[t][k] for k in ('E0','E1','dE','diss','gap','maxpow','zc')})
print('pow good',fp['gap'],'bad',bp['gap'],'vm',out['vm'])

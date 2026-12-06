import json,orbit
def path(halo):
    src=orbit.GAL.replace('HALOFLAG',str(halo))+'I S0 <- [8.2, 0, 11 * KV, 242 * KV]\n'
    src+='def chain(I S, I c, I P) { if c >= 73 { -> P } I T <- kdk(S, 0.5, 12)  P[2 * c] <- T[0]  P[2 * c + 1] <- T[1] -> chain(T, c + 1, P) }\n'
    src+='I P <- chain(S0, 0, ['+','.join(['0']*146)+'])\n'+''.join(f'I p{k} <- P[{k}]\n' for k in range(146))
    v,n=orbit.run(src); return [[v[f'p{2*k}'],v[f'p{2*k+1}']] for k in range(73)],n
o=json.load(open('orbit.json')); vm=0
for tag,h in (('path_halo',1),('path_nohalo',0)):
    p,n=path(h); o[tag]=p; vm+=n
o['vm']+=vm; json.dump(o,open('orbit.json','w'),indent=1); print(vm, o['path_halo'][-1], o['path_nohalo'][-1])

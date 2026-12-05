import json, sys
from flint import arb, arb_mat, ctx
ctx.prec=288
out={}
for d in ('10','12'):
  for K in (3,4,5):
    W=json.load(open(f'w{d}_K{K}.json')); bs=sorted(W,key=float)
    b=[arb(x) for x in bs]; r=[arb(W[x]['width'])/arb(x) for x in bs]; n=len(b)
    A=arb_mat([[bb**j for j in range(n)] for bb in b]); y=arb_mat([[v] for v in r]); co=A.solve(y)
    c=[co[j,0]/co[0,0] for j in range(n)]
    out[f'{d}|{K}']=[x.mid().str(12,radius=False) for x in c]
    print(f'drive {d[0]}.{d[1]} K={K}: W1/b={co[0,0].mid().str(10,radius=False)}  b1 {c[1].mid().str(3,radius=False)}  c(b2) {c[2].mid().str(10,radius=False)}  b3 {c[3].mid().str(5,radius=False)}  c4(b4) {c[4].mid().str(8,radius=False)}  b5 {c[5].mid().str(5,radius=False)}  b6 {c[6].mid().str(5,radius=False)}')
json.dump(out,open('fitc4.json','w'),indent=1)

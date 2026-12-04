import numpy as np, json
from nf_frame import cNF
fib=[34,55,89,144,233,377,610,987,1597,2584,4181,6765,10946,17711,28657,46368]
LIM=-0.60447+6.35640    # lim Im phi2 = Im s2 + K_inf
g=(5**.5-1)/2; rows=[]
for i in range(1,len(fib)):
    p,q=fib[i-1],fib[i]
    vals=[cNF(p,q,m*q)[0] for m in (4,8,16)]
    side='above' if p/q>g else 'below'
    rows.append(dict(q=q,side=side,c4=vals[0],c8=vals[1],c16=vals[2],gap=LIM-vals[2]))
    print(f'q={q:6d} {side}: c_NF/q (cutoff 4q, 8q, 16q) = {vals[0]:.5f} {vals[1]:.5f} {vals[2]:.5f}   gap to {LIM:.4f}: {LIM-vals[2]:.5f}   gap*ln q = {(LIM-vals[2])*np.log(q):.4f}',flush=True)
json.dump(dict(LIM=LIM,rows=rows),open('gap.json','w'),indent=1)

import numpy as np, json, time
from nf_frame import cNF
fib=[987,1597,2584,4181,6765,10946,17711,28657,46368,75025,121393,196418,317811]
LIM=-0.60447+6.35640; g=(5**.5-1)/2; rows=[]
for i in range(1,len(fib)):
    p,q=fib[i-1],fib[i]; t=time.time()
    c=cNF(p,q,4*q)[0]; side='above' if p/q>g else 'below'; gap=LIM-c
    rows.append(dict(q=q,side=side,c=c,gap=gap)); print(f'q={q:7d} {side}: c_NF/q={c:.6f}  gap={gap:.6f}  gap*q/ln^2 q={gap*q/np.log(q)**2:.4f}  ({time.time()-t:.1f}s)',flush=True)
json.dump(dict(LIM=LIM,rows=rows),open('gap2.json','w'),indent=1)

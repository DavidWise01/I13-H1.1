import numpy as np, json
exec(open('modes.py').read().split("fib=[")[0])
fib=[2584,4181,6765,10946,17711,28657,46368,75025,121393,196418,317811]; g=(5**.5-1)/2; out=[]
for i in range(1,len(fib)):
    p,q=fib[i-1],fib[i]; q1=fib[i-1]; q2=q-q1; side='above' if p/q>g else 'below'; L2=np.log(q)**2/q
    c0=cNF(p,q,4*q)[0]
    d1=cNF(p,q,4*q,kill=lambda n,p,q: np.abs(n)==q1)[0]-c0; d2=cNF(p,q,4*q,kill=lambda n,p,q: np.abs(n)==q2)[0]-c0
    # contribution to c/q = -(change when removed); per-mode constants in gap-coefficient units (gap = LIM - c) => contribution to gap = +d
    C1=d1/L2*-1*-1; C2=d2/L2   # removing the mode changes gap by -d; contribution to gap coefficient = -(gap_off-gap_on)/L2 = d/L2 ... sign kept as in Issue 143
    C1=-((LIM-(c0+d1))-(LIM-c0))/L2*-1; C1=d1/L2*1
    sg1=1 if (q1*p)%q==1 else -1; sg2=1 if (q2*p)%q==1 else -1
    k1=-C1*q1/q; k2=-C2*q2/q        # Issue-143 convention: contribution = -(coefficient change on removal)
    cp=k1 if sg1==1 else k2; cm=k1 if sg1==-1 else k2
    raw_p=cp*np.log(q)**2; raw_m=cm*np.log(q)**2
    out.append(dict(q=q,side=side,cplus=cp,cminus=cm,ratio=-cp/cm,raw_p=raw_p,raw_m=raw_m))
    print(f'q={q:6d} {side}: c+ = {cp:+.3f}  c- = {cm:+.3f}  -c+/c- = {-cp/cm:.4f}   raw (x ln^2 q): {raw_p:+.1f} {raw_m:+.1f}',flush=True)
json.dump(out,open('cpm.json','w'),indent=1)

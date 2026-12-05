import numpy as np, json
exec(open('modes.py').read().split("fib=[")[0])
fib=[6765,10946,17711,28657,46368,75025,121393]; g=(5**.5-1)/2; out=[]
for i in (1,2,5,6):
    p,q=fib[i-1],fib[i]; q1=fib[i-1]; q2=q-q1; side='above' if p/q>g else 'below'; L2=np.log(q)**2/q
    base=(LIM-cNF(p,q,4*q)[0])/L2; row=dict(q=q,side=side,q1=q1,q2=q2,res_q1=int((q1*p)%q),res_q2=int((q2*p)%q))
    for nm,S_ in (('q_(k-1) pair',[q1]),('q_(k-2) pair',[q2])):
        for kind in ('off','flip'):
            kw={'kill':(lambda n,p,q,S_=S_: np.isin(np.abs(n),S_))} if kind=='off' else {'flip':(lambda n,p,q,S_=S_: np.isin(np.abs(n),S_))}
            row[f'{nm} {kind}']=(LIM-cNF(p,q,4*q,**kw)[0])/L2-base
    r1='+1' if row['res_q1']==1 else '-1'; r2='+1' if row['res_q2']==1 else '-1'
    C1=-row['q_(k-1) pair off']; C2=-row['q_(k-2) pair off']; F1=row['q_(k-1) pair flip']+C1; F2=row['q_(k-2) pair flip']+C2
    print(f"q={q:6d} {side}: q_(k-1)={q1} (n·p ≡ {r1}): contribution {C1:+.2f}, if flipped {F1:+.2f} | q_(k-2)={q2} (n·p ≡ {r2}): contribution {C2:+.2f}, if flipped {F2:+.2f}",flush=True)
    row.update(C1=C1,C2=C2,F1=F1,F2=F2); out.append(row)
json.dump(out,open('modes2.json','w'),indent=1)

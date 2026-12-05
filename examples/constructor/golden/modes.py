"""Take the near-resonant modes apart. Delta = change in gap*q/ln^2 q when a set of modes is switched off (or flipped)."""
import numpy as np, json
src=open('nf_frame.py').read().split("if __name__")[0]
src=src.replace("def cNF(p,q,NMAX):","def cNF(p,q,NMAX,kill=None,flip=None):")
src=src.replace("res=(n%q==0); den=np.exp(1j*n*beta)-1",
 "res=(n%q==0); den=np.exp(1j*n*beta)-1\n    if flip is not None: fm=flip(n,p,q); den=np.where(fm,np.exp(-1j*n*beta)-1,den)")
src=src.replace("R1=S(-M,np.where(res,a,0)); u=S(-M,np.where(res,0,a/np.where(res,1,den)))",
 "R1=S(-M,np.where(res,a,0)); km=kill(n,p,q) if kill else np.zeros(len(n),bool); u=S(-M,np.where(res|km,0,a/np.where(res,1,den)))")
src=src.replace("resN=(nn%q==0); denN=np.exp(1j*nn*beta)-1",
 "resN=(nn%q==0); denN=np.exp(1j*nn*beta)-1\n    if flip is not None: fN=flip(nn,p,q); denN=np.where(fN,np.exp(-1j*nn*beta)-1,denN)")
src=src.replace("R2=S(-2*M,np.where(resN,N2,0)); v=S(-2*M,np.where(resN,0,N2/np.where(resN,1,denN)))",
 "R2=S(-2*M,np.where(resN,N2,0)); kN=kill(nn,p,q) if kill else np.zeros(len(nn),bool); v=S(-2*M,np.where(resN|kN,0,N2/np.where(resN,1,denN)))")
exec(src)
LIM=-0.60447+6.35640
dist=lambda n,p,q: np.minimum((n*p)%q,q-(n*p)%q)
fib=[6765,10946,17711,28657,46368,75025,121393]
tests={
 'class d=1 (all periods)':     dict(kill=lambda n,p,q: dist(n,p,q)==1),
 'd=1, first period only':      dict(kill=lambda n,p,q: (dist(n,p,q)==1)&(abs(n)<q)),
 'd=1, later periods only':     dict(kill=lambda n,p,q: (dist(n,p,q)==1)&(abs(n)>=q)),
 'class d=2':                   dict(kill=lambda n,p,q: dist(n,p,q)==2),
 'class d=3':                   dict(kill=lambda n,p,q: dist(n,p,q)==3),
 'classes d=4..10':             dict(kill=lambda n,p,q: (dist(n,p,q)>=4)&(dist(n,p,q)<=10)),
 'flip class d=1':              dict(flip=lambda n,p,q: dist(n,p,q)==1),
}
g=(5**.5-1)/2; out=[]
for i in (1,2,5,6):
    p,q=fib[i-1],fib[i]; side='above' if p/q>g else 'below'; L2=np.log(q)**2/q
    base=(LIM-cNF(p,q,4*q)[0])/L2; row=dict(q=q,side=side,base=base)
    line=f'q={q:6d} {side}: coefficient {base:6.2f} | '
    for nm,kw in tests.items():
        c=(LIM-cNF(p,q,4*q,**kw)[0])/L2; row[nm]=c-base; line+=f'{nm}: {c-base:+6.2f}  '
    out.append(row); print(line,flush=True)
json.dump(out,open('modes.json','w'),indent=1)

import numpy as np, json
exec(open('vside.py').read().split("out=[]")[0])
s1=complex(-0.477930,-0.776232); s2=complex(-5.92399,-0.60447); rows=[]
def imphi2(r): phi1=s1-r['u']; return (s2-r['v']-r['up']*phi1).imag
for (p,q) in ((17711,28657),(28657,46368),(46368,75025),(75025,121393)):
    for n0 in (q-p,p):
        KEEP=n0; on=cNF(p,q,4*q); off=cNF(p,q,4*q,kill=[n0])
        dc=on['c']-off['c']; dphi2=imphi2(on)-imphi2(off)
        phi1=s1-off['u']; dK=-(on['v']-off['v']).imag-phi1.real*(on['up']-off['up']).imag
        R=dc-dphi2; un=on['un'].real; D=(on['up']-off['up']).imag; dX=(on['X']-off['X']).imag
        rows.append(dict(q=q,n=n0,dc=dc,dK=dK,dphi2=dphi2,R=R,un=un,D=D,dX=dX))
        print(f'q={q:6d} n={n0:6d}: d(c/q) {dc:+.6f} | d(combination) {dK:+.6f} | d(Im phi2, full) {dphi2:+.6f} | remainder {R:+.6f}  (remainder/d(c/q) {R/dc:+.3f};  remainder*q/dX {R*q/dX:+.4f})')
json.dump(rows,open('pref.json','w'),indent=1)

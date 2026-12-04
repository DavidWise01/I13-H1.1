"""Anatomy of c_W: lock edges of the truncated map with pieces switched off.
 fold : push b*g1 only, folded q times (all orders of the fold, first-order push)
 +g2  : add the second-order push
 all  : add the third-order push (= last issues' c_W)"""
import os, sys, json
sys.argv=['edges3.py']
exec(open('edges3.py').read().split("if __name__=='__main__':")[0])
from multiprocessing import Pool
V=os.environ['VAR']
def step_poly(b):
    k2=1 if V in ('g12','all') else 0; k3=1 if V=='all' else 0
    coef=[G1[n]*b+k2*G2[n]*b*b+k3*G3[n]*b**3 for n in range(NMAX+1)]
    return [coef[0].real]+[2*c for c in coef[1:]]
if __name__=='__main__':
    bsl=('1e-3','-1e-3','5e-4','-5e-4')
    with Pool(2) as P: E=P.map(edge,[(bs,k) for bs in bsl for k in ('max','min')])
    A={}
    for bs,kind,a,f,ac in E: A.setdefault(bs,{})[kind]=arb(a)
    cw={bs:(abs(A[bs]['min']-A[bs]['max'])*q/(4*abs(arb(bs))*abs(A1))-1)/(arb(bs)**2) for bs in bsl}
    s=(cw['1e-3']+cw['-1e-3'])/2; h=(cw['5e-4']+cw['-5e-4'])/2; R=(4*h-s)/3
    print(f'q={q} VAR={V}: c_W = {R.mid().str(10,radius=False)}   (b=1e-3: {s.mid().str(8,radius=False)}, 5e-4: {h.mid().str(8,radius=False)})',flush=True)
    json.dump(dict(q=q,var=V,cW=R.mid().str(15,radius=False)),open(f'anat_{q}_{V}.json','w'))

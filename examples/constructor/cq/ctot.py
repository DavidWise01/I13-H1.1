"""Full c from the closed form:  c = c_NF - (d m2/d idc)/(q alpha') + c_shift + c_slope2   (the d/dalpha pieces cancel)."""
import os, sys, json
sys.argv=['third.py']
exec(open('third.py').read().split('# ---- third order')[0])
nf=json.load(open(f'nf_{q}.json'))
cNF=arb(nf['all']['c']); c_shift=-dlnA1*m2c/(q*ap); c_slope2=app*m2c/(q*ap*ap); c_drift=-dm2/(q*ap)
kap_a=arb(nf['dm2a_over_q'])   # Jacobian of the theta-average: <u'^2> = d(qR2_0)/dalpha / q
c=cNF+c_drift+kap_a+c_shift+c_slope2
print(f'q={q}: jacobian {kap_a.mid().str(6,radius=False)}  c_NF {cNF.mid().str(10,radius=False)}  drift-slope {c_drift.mid().str(8,radius=False)}  shift {c_shift.mid().str(8,radius=False)}  curvature {c_slope2.mid().str(6,radius=False)}  ->  c = {c.mid().str(10,radius=False)}',flush=True)
json.dump(dict(q=q,c=c.mid().str(15,radius=False),cNF=cNF.mid().str(15,radius=False),drift=c_drift.mid().str(12,radius=False),shift=c_shift.mid().str(12,radius=False),curv=c_slope2.mid().str(12,radius=False),jac=kap_a.mid().str(12,radius=False),X=nf['all']['ximag'],terms=nf['terms']),open(f'ctot_{q}.json','w'),indent=1)

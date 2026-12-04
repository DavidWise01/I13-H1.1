import os, sys, json
sys.argv=['third.py']
exec(open('third.py').read().split('# ---- third order')[0])
c=arb(json.load(open('ctot_233.json'))['c']); b=arb('0.002')
W1=4*b*abs(A1)/(q*ap); W2=W1*(1+c*b*b)
shift=-b*b*m2c/(q*ap); ic=arb('0.836623300209826')-(D['0']['al']-beta)/ap
out=dict(p=144,q=233,b='0.002',W1=W1.mid().str(12,radius=False),W2=W2.mid().str(12,radius=False),c=c.mid().str(10,radius=False),centre_pred=(ic+shift).mid().str(25,radius=False),written_before_measurement=True)
print(out); json.dump(out,open('pred_233.json','w'),indent=1)

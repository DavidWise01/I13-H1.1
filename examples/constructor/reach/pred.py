import os, sys, json
sys.argv=['edges3.py']
src=open('edges3.py').read().split("if __name__=='__main__':")[0]
exec(src)
b=arb(os.environ['B']); c=json.load(open(os.environ['OUT']))['c']; c=arb(c)
W1=4*b*abs(A1)/(q*ap); W2=W1*(1+c*b*b)
from multiprocessing import Pool
with Pool(2) as P: E=P.map(edge,[(os.environ['B'],'max'),(os.environ['B'],'min'),('-'+os.environ['B'],'max'),('-'+os.environ['B'],'min')])
A={}
for bs,kind,a,f,ac in E: A.setdefault(bs,{})[kind]=arb(a)
cw=[(abs(A[k]['min']-A[k]['max'])*q/(4*b*abs(A1))-1)/(b*b) for k in A]; cWb=(cw[0]+cw[1])/2
def m2al(al): return q*G2[0].real+sum((I*m*gc(G1,m)*gc(G1,-m)*C0(m,al) for m in range(-150,151) if m!=0),acb(0)).real
dl=arb('1e-9'); dm2a=(m2al(beta+dl)-m2al(beta-dl))/(2*dl)
c_rest=dm2a/q-dm2/(q*ap)-dlnA1*m2c/(q*ap)+app*m2c/(q*ap*ap)
W3=W1*(1+(cWb+c_rest)*b*b)
out=dict(p=p,q=q,b=os.environ['B'],W1=W1.mid().str(12,radius=False),W2=W2.mid().str(12,radius=False),W3=W3.mid().str(12,radius=False),c=c.mid().str(10,radius=False),c_eff=(cWb+c_rest).mid().str(10,radius=False),written_before_measurement=True)
print(out); json.dump(out,open(f'pred_{q}.json','w'),indent=1)

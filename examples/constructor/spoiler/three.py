# float check of gap*n -> 3 on the rim c=-3/4, from z=0, out to 16M steps; and the predicted correction
import math, json
c=-0.75; z=0.0; out=[]; marks={4**k*1000 for k in range(0,8)}; n=0
while n<max(marks):
    z=z*z+c; n+=1
    if n in marks:
        z1=z*z+c; m=(2*z)*(2*z1); g=1-abs(m); out.append(dict(n=n,gap=g,gn=g*n,pred=3+1/math.sqrt(2*n)))
        print(n, '%.6f'%(g*n), 'gap*n - 3 = %.3e'%(g*n-3), ' (gap*n-3)*sqrt(2n) = %.4f'%((g*n-3)*math.sqrt(2*n)))
json.dump(out,open('three.json','w'),indent=1)

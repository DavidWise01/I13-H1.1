"""Freeze the attention at its measured 50/50 split and fold the whole model into the two-input engine of the last issue:
   z = W1 (xL + Wo Wv (0.5 x0 + 0.5 xL)) + b1  =  A[t0] + B[tL] + c."""
import json, numpy as np, sys
src,out=sys.argv[1],sys.argv[2]; M=json.load(open(src)); p={k:np.array(v) for k,v in M.items() if isinstance(v,list)}
P,H=M['P'],M['H']; OV=p['Wo']@p['Wv']
A=(0.5*p['W1']@OV@p['E'].T).T; B=(p['W1']@(np.eye(M['D'])+0.5*OV)@p['E'].T).T
c=p['W1']@(p['Pos'][-1]+0.5*OV@(p['Pos'][0]+p['Pos'][-1]))+p['b1']
y=[(a+b)%P for a in range(P) for b in range(P)]; allp=list(range(P*P))
json.dump(dict(P=P,H=H,A=A.tolist(),B=B.tolist(),c=c.tolist(),W=p['U'].tolist(),d=p['bu'].tolist(),y=y,train=allp,test=allp),open(out,'w'))

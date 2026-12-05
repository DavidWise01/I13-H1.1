"""Fold the flag model with ideal attention (1/2, 1/2 on the flagged pair i<j) into the two-input engine:
   z = A[v_i] + A[v_j] + c_ij,  A = 1/2 W1 Wo Wv E[flagged values],  c_ij = W1 (x_query + 1/2 Wo Wv (Pos_i + Pos_j)) + b1."""
import json, numpy as np, sys, itertools
M=json.load(open(sys.argv[1])); p={k:np.array(v) for k,v in M.items() if isinstance(v,list)}; P,H=M['P'],M['H']
OV=p['Wo']@p['Wv']; A=(0.5*p['W1']@OV@p['E'][P:2*P].T).T; xq=p['E'][2*P]+p['Pos'][-1]
y=[(a+b)%P for a in range(P) for b in range(P)]; allp=list(range(P*P))
for i,j in itertools.combinations(range(M['L']-1),2):
    c=p['W1']@(xq+0.5*OV@(p['Pos'][i]+p['Pos'][j]))+p['b1']
    json.dump(dict(P=P,H=H,A=A.tolist(),B=A.tolist(),c=c.tolist(),W=p['U'].tolist(),d=p['bu'].tolist(),y=y,train=allp,test=allp),open(f'{sys.argv[2]}_{i}{j}.json','w'))

"""Tiny network for (a + b) mod P, trained in numpy (I-13 cannot train: no gradients, 8M-step ceiling).
 h_k = relu(A[a,k] + B[b,k] + c_k);  logit_j = sum_k W[j,k] h_k + d_j.   Full-batch AdamW on a random half of all pairs."""
import numpy as np, json, sys
P=int(sys.argv[1]); H=int(sys.argv[2]); FRAC=float(sys.argv[3]); WD=float(sys.argv[4]); STEPS=int(sys.argv[5]); SEED=int(sys.argv[6]); SHUF=int(sys.argv[7]) if len(sys.argv)>7 else 0
rng=np.random.default_rng(SEED)
pairs=np.array([(a,b) for a in range(P) for b in range(P)]); y=(pairs[:,0]+pairs[:,1])%P
if SHUF: y=rng.permutation(P)[y] if SHUF==2 else rng.integers(0,P,len(y))      # known-bad: a random table
perm=rng.permutation(len(pairs)); ntr=int(FRAC*len(pairs)); tr,te=perm[:ntr],perm[ntr:]
s=1/np.sqrt(H); A=rng.normal(0,1,(P,H)); B=rng.normal(0,1,(P,H)); c=np.zeros(H); W=rng.normal(0,s,(P,H)); d=np.zeros(P)
params=[A,B,c,W,d]; m=[np.zeros_like(p) for p in params]; v=[np.zeros_like(p) for p in params]
import os; lr,b1,b2=float(os.environ.get("LR","3e-3")),0.9,0.98
def fwd(idx):
    a,b=pairs[idx,0],pairs[idx,1]; pre=A[a]+B[b]+c; h=np.maximum(pre,0); lo=h@W.T+d; return a,b,pre,h,lo
for t in range(1,STEPS+1):
    a,b,pre,h,lo=fwd(tr); lo=lo-lo.max(1,keepdims=True); p=np.exp(lo); p/=p.sum(1,keepdims=True)
    g=p.copy(); g[np.arange(len(tr)),y[tr]]-=1; g/=len(tr)
    gW=g.T@h; gd=g.sum(0); gh=g@W; gp=gh*(pre>0)
    gA=np.zeros_like(A); np.add.at(gA,a,gp); gB=np.zeros_like(B); np.add.at(gB,b,gp); gc=gp.sum(0)
    for i,(P_,G) in enumerate(zip(params,[gA,gB,gc,gW,gd])):
        m[i]=b1*m[i]+(1-b1)*G; v[i]=b2*v[i]+(1-b2)*G*G
        P_-=lr*(m[i]/(1-b1**t)/(np.sqrt(v[i]/(1-b2**t))+1e-8)+WD*P_)
    if t%(STEPS//10)==0:
        acc=lambda idx: (fwd(idx)[4].argmax(1)==y[idx]).mean()
        print(t,'train',round(acc(tr),4),'test',round(acc(te),4),flush=True)
json.dump(dict(P=P,H=H,A=A.tolist(),B=B.tolist(),c=c.tolist(),W=W.tolist(),d=d.tolist(),train=tr.tolist(),test=te.tolist(),y=y.tolist(),shuffled=SHUF),open(sys.argv[8] if len(sys.argv)>8 else f'model_P{P}_H{H}.json','w'))

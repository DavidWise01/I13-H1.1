"""Post-hoc audit, after the law's decision was recorded (walk3.json): which networks on the walk were exact on all 529,
 the FLAY count at the stop, and whether the chosen 43 is one of the 43s met before."""
import json,numpy as np
R=json.load(open('walk3.json')); B=json.load(open('/home/claude/soa/fe_01.json')); A=np.array(B['A']);c=np.array(B['c']);W=np.array(B['W']);d=np.array(B['d'])
X=np.array([(a,b) for a in range(23) for b in range(23)]); Hm=np.maximum(A[X[:,0]]+A[X[:,1]]+c,0); Y=X.sum(1)%23
ex=lambda k: int(((Hm[:,k]@W[:,k].T+d).argmax(1)==Y).sum())
stop=R['log'][-1]['tried']; print('stop generation: FLAY',sum(t['verdict']==0 for t in stop),'HOLD',sum(t['verdict']==-1 for t in stop),'of',len(stop))
import sys; sys.argv=['x']; exec(open('walk3_base.py').read().split("def repair")[0].replace("POOL=Pool(2)","POOL=None"))
inc=json.load(open('/home/claude/soa/anton_neurons.json'))['MARGIN']['kept']; keep=list(inc); rows=[(51,ex(inc))]
while True:
    m,kind,cand=moves(keep)[0]
    if m<=0: break
    keep=cand; rows.append((len(keep),ex(keep)))
print('numpy, all 529 along the walk (post hoc):',rows)
f170=json.load(open('/home/claude/soa/neuron_audit.json'))['floor']; f174=json.load(open('/home/claude/flay/finish.json'))['walk43']; ch=R['chosen_net']
print('chosen 43 shares with issue-170 43:',len(set(ch)&set(f170)),'| with issue-174 43:',len(set(ch)&set(f174)),'| identical to 174:',sorted(ch)==sorted(f174))
json.dump(dict(all529_along=rows,stop_flay=sum(t['verdict']==0 for t in stop)),open('audit3.json','w'))

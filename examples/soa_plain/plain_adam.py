"""The owed head-to-head: plain Adam (lr 1e-3, no governance) on EXACTLY the batches the governed run drew
 (generation g: rng(1000+g), 25 batches of 2, g = 1..4), from the same damaged start, scored by I-13 inference on the same
 200 training-distribution and 200 held-out sequences. Every step is logged (batch, p(correct), SHA of params + both moments)
 for a bit-for-bit replay by adam_replay.py's pure-Python mirror."""
import sys,json,re,hashlib,numpy as np,time
sys.argv=['x','4','25','200']; exec(open('soa_adam.py').read().split("\nst={'th'")[0])
st={'th':{k:list(np.ravel(BASE[k]).astype(float)) for k in KEYS},'m':{k:[0.0]*int(np.size(BASE[k])) for k in KEYS},'v':{k:[0.0]*int(np.size(BASE[k])) for k in KEYS},'t':0,'lr':1e-3}
log=[]; vm=0; t0=time.time(); LR=1e-3; scores=[]
for g in range(1,5):
    rb=np.random.default_rng(1000+g)
    for _ in range(K):
        T=ta.sample(rb,2); y=ta.target(T); batch=[(a.tolist(),int(b)) for a,b in zip(T,y)]
        st['t']+=1; out,s=run(gen_train2.program(model(st),batch,LR,emit='grad'),'pl'); vm+=s
        pc=[float(x) for x in re.findall(r'^pc\d = (\S+)$',out,re.M)]
        gd=dict(((a,int(b)),float(c)) for a,b,c in re.findall(r'^g_(\w+?)_(\d+) = (\S+)$',out,re.M)); G={k:[gd[(k,i)] for i in range(len(st['th'][k]))] for k in KEYS}
        d={}
        for grp in (('E','Pos','Wq','Wk','Wv','Wo'),('W1','b1'),('U','bu')):
            out,s=run(gen_adam.program(st['th'],G,st['m'],st['v'],st['t'],LR,keys=grp),'pl'); vm+=s
            d.update(dict(((a,b,int(c)),float(x)) for a,b,c,x in re.findall(r'^([pmv])_(\w+?)_(\d+) = (\S+)$',out,re.M)))
        for x,key in (('th','p'),('m','m'),('v','v')): st[x]={k:[d[(key,k,i)] for i in range(len(st['th'][k]))] for k in KEYS}
        log.append(dict(step=st['t'],batch=batch,pc=pc,sha=hashlib.sha256(','.join(float(x).hex() for k in KEYS for x in st['th'][k]+st['m'][k]+st['v'][k]).encode()).hexdigest()[:16]))
    ct,_=correct(st,TRAIN_SET,'pe'); ch,_=correct(st,HOLD_SET,'pe'); scores.append((g*K,ct,ch))
    print(f'plain Adam after {g*K} steps: train {ct}  holdout {ch}  VM {vm:,}  [{time.time()-t0:.0f}s]',flush=True)
json.dump(dict(lr=LR,log=log,scores=scores,vm_steps=vm),open('plain_adam.json','w'))

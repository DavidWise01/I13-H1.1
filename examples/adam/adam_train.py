"""Full-network repair with Adam, everything in I-13. Each step = two programs:
   (1) forward + full backward over 2 sequences -> gradient (13,015 numbers)
   (2) Adam: moments and parameters for all 13,015 weights.
 The host carries printed numbers between programs and draws the batches (seed 11). No host arithmetic."""
import json, sys, subprocess, re, numpy as np, os, hashlib, time
sys.path.insert(0,'.'); import gen_train2, gen_adam; from gen_train import KEYS
sys.argv_=sys.argv; sys.argv=['x','0','5','x']; os.environ['TASK']='flag'; os.environ['L']='7'; import train_attn as ta
STEPS=int(sys.argv_[1]); LR=1e-3; M=json.load(open('damaged_all.json'))
shape={k:np.shape(M[k]) for k in KEYS}; th={k:list(np.ravel(M[k]).astype(float)) for k in KEYS}
m={k:[0.0]*len(th[k]) for k in KEYS}; v={k:[0.0]*len(th[k]) for k in KEYS}
rb=np.random.default_rng(11); log=[]; vm=0; t0=time.time()
def run(src):
    open('/tmp/claude-0/a.i13','w').write(src); r=subprocess.run(['/home/claude/i13-h1.1/target/release/i13','run','/tmp/claude-0/a.i13'],capture_output=True,text=True)
    if 'RUN OK' not in r.stdout: print('FAIL',r.stdout[:300],r.stderr[:500]); sys.exit(1)
    return r.stdout, int(re.search(r'(\d+) step',r.stdout).group(1))
for t in range(1,STEPS+1):
    T=ta.sample(rb,2); y=ta.target(T); batch=[(a.tolist(),int(b)) for a,b in zip(T,y)]
    Mcur=dict(M); Mcur.update({k:np.array(th[k]).reshape(shape[k]).tolist() for k in KEYS})
    out,s1=run(gen_train2.program(Mcur,batch,LR,emit='grad'))
    gd=dict(((a,int(b)),float(c)) for a,b,c in re.findall(r'^g_(\w+?)_(\d+) = (\S+)$',out,re.M)); G={k:[gd[(k,i)] for i in range(len(th[k]))] for k in KEYS}
    pc=[float(x) for x in re.findall(r'^pc\d = (\S+)$',out,re.M)]
    d={}; vm+=s1
    for grp in (('E','Pos','Wq','Wk','Wv','Wo'),('W1','b1'),('U','bu')):
        out,s2=run(gen_adam.program(th,G,m,v,t,LR,keys=grp)); vm+=s2
        d.update(dict(((a,b,int(c)),float(x)) for a,b,c,x in re.findall(r'^([pmv])_(\w+?)_(\d+) = (\S+)$',out,re.M)))
    th={k:[d[('p',k,i)] for i in range(len(th[k]))] for k in KEYS}; m={k:[d[('m',k,i)] for i in range(len(th[k]))] for k in KEYS}; v={k:[d[('v',k,i)] for i in range(len(th[k]))] for k in KEYS}
    log.append(dict(step=t,batch=batch,pc=pc,sha=hashlib.sha256(','.join(float(x).hex() for k in KEYS for x in th[k]+m[k]+v[k]).encode()).hexdigest()[:16]))
    if t%25==0:
        C=dict(M); C.update({k:np.array(th[k]).reshape(shape[k]).tolist() for k in KEYS}); json.dump(C,open(f'adam_ckpt_{t}.json','w'))
        print(t,'mean p(correct) last 25',round(float(np.mean([x for l in log[-25:] for x in l['pc']])),4),'VM steps',vm,f'{time.time()-t0:.0f}s',flush=True)
json.dump(dict(log=log,lr=LR,vm_steps=vm),open('adam_log.json','w'))

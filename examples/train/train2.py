"""Training run inside I-13 (per-tensor programs). Repair a damaged unembedding: U <- U + N(0,1).
 Every step: one I-13 program = forward + full backward over 2 sequences + SGD on U and bu.
 The host only carries printed numbers between programs and draws the batches (seed 11)."""
import json, sys, subprocess, re, numpy as np, os, hashlib
sys.path.insert(0,'.'); from gen_train2 import program, KEYS
sys.argv_=sys.argv; sys.argv=['x','0','5','x']; os.environ['TASK']='flag'; os.environ['L']='7'; import train_attn as ta
STEPS=int(sys.argv_[1]); START=int(sys.argv_[2]) if len(sys.argv_)>2 else 0; LR=0.03; M=json.load(open(f'ckpt_{START}.json' if START else 'damaged.json'))
rb=np.random.default_rng(11); log=[]; batches=[]; vm=0
for _ in range(START): ta.sample(rb,2)
for t in range(START,STEPS):
    T=ta.sample(rb,2); y=ta.target(T); batch=[(a.tolist(),int(b)) for a,b in zip(T,y)]; batches.append(batch)
    fn=f'/tmp/claude-0/tr.i13'; open(fn,'w').write(program(M,batch,LR))
    r=subprocess.run(['/home/claude/i13-h1.1/target/release/i13','run',fn],capture_output=True,text=True)
    if 'RUN OK' not in r.stdout: print('FAIL',r.stdout[:300],r.stderr[:300]); sys.exit(1)
    vm+=int(re.search(r'(\d+) step',r.stdout).group(1))
    v=dict(re.findall(r'^(t_\w+|pc\d) = (\S+)$',r.stdout,re.M))
    for k in ('U','bu'):
        M[k]=np.array([float(v[f't_{k}_{i}']) for i in range(int(np.size(M[k])))]).reshape(np.shape(M[k])).tolist()
    log.append(dict(step=t+1,pc=[float(v['pc0']),float(v['pc1'])],sha=hashlib.sha256(','.join(float(x).hex() for x in np.ravel(M['U'])).encode()).hexdigest()[:16]))
    if (t+1)%25==0:
        json.dump(M,open(f'ckpt_{t+1}.json','w')); print(t+1,'mean p(correct) on the last 25 batches',round(float(np.mean([x for l in log[-25:] for x in l['pc']])),4),'VM steps so far',vm,flush=True)
json.dump(dict(log=log,batches=batches,lr=LR,vm_steps=vm,start=START),open(f'train2_log_{START}_{STEPS}.json','w'))

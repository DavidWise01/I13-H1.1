import json, sys, subprocess, re, numpy as np, os, time
sys.path.insert(0,'.'); from gen_train2 import program, KEYS, mirror, pack, layout
sys.argv_=sys.argv; sys.argv=['x','0','5','x']; os.environ['TASK']='flag'; os.environ['L']='7'; import train_attn as ta
NB=int(sys.argv_[1]); MODEL=sys.argv_[2]; M=json.load(open(MODEL)); off,N=layout(M)
rng=np.random.default_rng(77); T=ta.sample(rng,NB); y=ta.target(T); batch=[(t.tolist(),int(v)) for t,v in zip(T,y)]
open('/tmp/claude-0/g.i13','w').write(program(M,batch,0.03,emit='grad'))
t0=time.time(); r=subprocess.run(['/home/claude/i13-h1.1/target/release/i13','run','/tmp/claude-0/g.i13'],capture_output=True,text=True); dt=time.time()-t0
import resource; rss=resource.getrusage(resource.RUSAGE_CHILDREN).ru_maxrss//1024
head=r.stdout.splitlines()[0] if r.stdout else r.stderr[:400]
print(head,f'{dt:.1f}s','peak RSS',rss,'MB')
v=dict(re.findall(r'^g_(\w+?)_(\d+) = (\S+)$',r.stdout,re.M) and [(f'{a}_{b}',c) for a,b,c in re.findall(r'^g_(\w+?)_(\d+) = (\S+)$',r.stdout,re.M)])
gi=[float(v[f'{k}_{i}']) for k in KEYS for i in range(int(np.size(M[k])))]
gm,_=mirror(M,pack(M),batch,0.03,emit='grad')
exact=sum(1 for a,b in zip(gi,gm) if float(a).hex()==float(b).hex()); print('I-13 vs mirror bit-identical:',exact,'of',N)
p={k:np.array(M[k]) for k in KEYS}; _,Gn=ta.loss_grad(p,T,y)
rel={k:float(np.max(np.abs(np.array(gi[off[k]:off[k]+Gn[k].size])-np.ravel(Gn[k])))/(np.max(np.abs(Gn[k]))+1e-300)) for k in KEYS}
print('vs numpy:',{k:f'{x:.1e}' for k,x in rel.items()})
json.dump(dict(model=MODEL,batch=NB,N=N,exact=exact,rel_numpy=rel,head=head,seconds=dt,rss_mb=rss),open(f'gradcheck2_{os.path.basename(MODEL)}_{NB}.json','w'),indent=1)

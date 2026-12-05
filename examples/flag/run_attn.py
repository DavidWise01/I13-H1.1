import json, sys, subprocess, re, os
sys.path.insert(0,'.'); from gen_attn import program, reference
from multiprocessing import Pool
MODEL,OUT,N=sys.argv[1],sys.argv[2],int(sys.argv[3]); FORCE=json.loads(os.environ['FORCE']) if os.environ.get('FORCE','')[:1]=='[' else None; BATCH=int(os.environ.get('BATCH','11'))
import numpy as np
M=json.load(open(MODEL)); P,L=M['P'],M['L']
FLAG=M.get('TASK')=='flag'
def sample(rng,B):
    if not FLAG: return rng.integers(0,P,(B,L))
    T=rng.integers(0,P,(B,L)); T[:,-1]=2*P
    for b in range(B):
        i,j=rng.choice(L-1,2,replace=False); T[b,i]+=P; T[b,j]+=P
    return T
def want(T): return sum(t%P for t in T[:-1] if P<=t<2*P)%P if FLAG else (T[0]+T[-1])%P
seqs=sample(np.random.default_rng(int(os.environ.get('SEED','2026'))),N).tolist()
NAMED={'flagged':lambda T:[0.5 if P<=t<2*P else 0.0 for t in T],
 'unflagged':lambda T:[0.25 if t<P else 0.0 for t in T],
 'query':lambda T:[0.0]*(L-1)+[1.0],
 'first_flag':lambda T:(lambda i:[1.0 if k==i else 0.0 for k in range(L)])(next(k for k,t in enumerate(T) if P<=t<2*P)),
 'flagged_swapvals':None}
if os.environ.get('FORCE') in NAMED: FORCE=NAMED[os.environ['FORCE']]

def job(i):
    chunk=seqs[i:i+BATCH]; fn=f'/tmp/claude-0/attn_{os.getpid()}_{i}.i13'; open(fn,'w').write(program(M,chunk,FORCE))
    r=subprocess.run(['/home/claude/i13-h1.1/target/release/i13','run',fn],capture_output=True,text=True); os.remove(fn)
    v=dict(re.findall(r'^(\w+) = (\S+)$',r.stdout,re.M)); steps=int(re.search(r'(\d+) step',r.stdout).group(1)) if 'RUN OK' in r.stdout else -1
    rows=[]
    for n,T in enumerate(chunk):
        bj,bv,a=reference(M,T,FORCE)
        rows.append(dict(T=T,p=int(v[f'p{n}']),t=v[f't{n}'],a=[float(v[f'a{k}_{n}']) for k in range(L)],
            exact=int(v[f'p{n}'])==bj and float(v[f't{n}']).hex()==float(bv).hex() and all(float(v[f'a{k}_{n}']).hex()==float(a[k]).hex() for k in range(L))))
    return rows,steps
os.makedirs('/tmp/claude-0',exist_ok=True)
with Pool(2) as pool: R=pool.map(job,range(0,N,BATCH))
rows=[x for r,_ in R for x in r]; steps=sum(s for _,s in R)
acc=sum(1 for x in rows if x['p']==want(x['T']))/N
res=dict(model=MODEL,force=os.environ.get('FORCE'),n=N,programs=len(R),steps=steps,bitexact=sum(x['exact'] for x in rows),acc=acc,mean_attention=np.mean([x['a'] for x in rows],0).tolist(),rows=rows)
print({k:v for k,v in res.items() if k!='rows'})
json.dump(res,open(OUT,'w'))

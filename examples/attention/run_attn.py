import json, sys, subprocess, re, os
sys.path.insert(0,'.'); from gen_attn import program, reference
from multiprocessing import Pool
MODEL,OUT,N=sys.argv[1],sys.argv[2],int(sys.argv[3]); FORCE=json.loads(os.environ['FORCE']) if os.environ.get('FORCE') else None; BATCH=int(os.environ.get('BATCH','11'))
import numpy as np
M=json.load(open(MODEL)); P,L=M['P'],M['L']
seqs=np.random.default_rng(int(os.environ.get('SEED','2026'))).integers(0,P,(N,L)).tolist()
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
acc=sum(1 for x in rows if x['p']==(x['T'][0]+x['T'][-1])%P)/N
res=dict(model=MODEL,force=FORCE,n=N,programs=len(R),steps=steps,bitexact=sum(x['exact'] for x in rows),acc=acc,mean_attention=np.mean([x['a'] for x in rows],0).tolist(),rows=rows)
print({k:v for k,v in res.items() if k!='rows'})
json.dump(res,open(OUT,'w'))

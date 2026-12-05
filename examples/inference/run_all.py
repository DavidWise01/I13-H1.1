"""Run the whole input space through I-13 in batches; compare every prediction and every top logit with the pure-Python reference, bit for bit."""
import json, sys, subprocess, re, os
sys.path.insert(0,'.'); from gen import infer_program, reference
from multiprocessing import Pool
MODEL=sys.argv[1]; OUT=sys.argv[2]; BATCH=int(os.environ.get('BATCH','17')); TOP=os.environ.get('TOP','1')=='1'
M=json.load(open(MODEL)); P=M['P']
pairs=[(a,b) for a in range(P) for b in range(P)]
os.makedirs('runs',exist_ok=True)
def job(i):
    chunk=pairs[i:i+BATCH]; fn=f'runs/{os.path.basename(MODEL)}_{i}.i13'
    open(fn,'w').write(infer_program(M,chunk,TOP))
    r=subprocess.run(['/home/claude/i13-h1.1/target/release/i13','run',fn],capture_output=True,text=True)
    head=r.stdout.splitlines()[0] if r.stdout else r.stderr[:200]
    vals=dict(re.findall(r'^([pt]_\d+_\d+) = (\S+)$',r.stdout,re.M)); os.remove(fn)
    steps=int(re.search(r'(\d+) step',head).group(1)) if 'step' in head else -1
    return [(a,b,int(vals[f'p_{a}_{b}']),vals.get(f't_{a}_{b}','nan'),*(reference(M,a,b) if TOP else (int(vals[f'p_{a}_{b}']),float('nan')))) for a,b in chunk], steps
with Pool(2) as pool: R=pool.map(job,range(0,len(pairs),BATCH))
rows=[x for r,_ in R for x in r]; steps=sum(s for _,s in R)
exact=sum(1 for a,b,p,t,rp,rt in rows if p==rp and float(t)==rt and t==repr(rt).rstrip('0').rstrip('.') or (p==rp and float(t)==rt))
bitexact=sum(1 for a,b,p,t,rp,rt in rows if p==rp and float(t).hex()==float(rt).hex())
y=M['y']; tr=set(M['train']); te=set(M['test'])
acc=lambda S: sum(1 for a,b,p,*_ in rows if (a*P+b) in S and p==y[a*P+b])/len(S)
res=dict(model=MODEL,inputs=len(rows),programs=len(R),steps=steps,bitexact=bitexact,train_acc=acc(tr),test_acc=acc(te),
  errors=[(a,b,p,y[a*P+b]) for a,b,p,*_ in rows if p!=y[a*P+b]])
print({k:v for k,v in res.items() if k!='errors'}, 'errors:',len(res['errors']))
json.dump(res,open(OUT,'w'),indent=1)

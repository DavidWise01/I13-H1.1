"""Real candidates through all 11 gates (no early exit: only MEET may stop early), then the three verdict trees in I-13.
 Candidates: 40 random moves (drop or swap) from the admitted 51; the 20 best-ranked moves at the swap walk's end (37);
 the known-bad swap. Gate n = 24 training pairs, hardest first under the candidate's parent, as in anton_swap.py."""
import os,sys,json,re,subprocess,numpy as np
os.chdir('/home/claude/soa'); sys.argv=['x']
exec(open('anton_swap.py').read().split("inc=json.load")[0])
sys.path.insert(0,'/home/claude/brackets'); os.chdir('/home/claude/brackets'); import brackets as BR
def all_gates(parent,cand):
    order=np.argsort(mg(C[:,parent,:].sum(1)+d),kind='stable'); M=sub(cand); g=[]
    for n in range(11):
        chunk=[TRAIN[i] for i in order[24*n:24*(n+1)]]
        R=POOL.map(job,[(M,chunk[:12],0),(M,chunk[12:],1)]); VM[0]+=sum(s for _,s in R); NS[0]+=1
        g.append(1 if sum(c for c,_ in R)==24 else -1)
    return g
os.chdir('/home/claude/soa'); inc=json.load(open('anton_neurons.json'))['MARGIN']['kept']; end=json.load(open('anton_swap.json'))['walk_end']; os.chdir('/home/claude/brackets')
rng=np.random.default_rng(171); out=[x for x in range(H) if x not in inc]; cands=[]
for i in range(40):
    if i%4==0: k=int(rng.choice(inc)); c=[x for x in inc if x!=k]; kind='drop'
    else: a,b=rng.choice(inc,2,replace=False); o=int(rng.choice(out)); c=sorted([x for x in inc if x not in (a,b)]+[o]); kind='swap'
    cands.append(('random from 51',kind,inc,c))
for m,kind,c in moves(end)[:20]: cands.append(('best at 37',kind,end,c))
kc=sorted(inc,key=lambda k:-contrib[k]); cands.append(('known-bad','swap',inc,sorted(kc[2:]+[min(out,key=lambda k:contrib[k])])))
rows=[]
for src,kind,par,c in cands:
    g=all_gates(par,c); rows.append(dict(source=src,kind=kind,gates=g,pattern=''.join('.' if x>0 else 'x' for x in g)))
print('gate programs',NS[0],'VM',f'{VM[0]:,}',flush=True)
LAWS={'MEET':{'(':'meet','[':'meet','{':'med'},'WRAP':{'(':'tor','[':'meet','{':'med'},'CONSENSUS':{'(':'con','[':'meet','{':'med'}}
for law,ops in LAWS.items():
    E=BR.expr(BR.root,ops).replace('meet(','meet2(')
    lib=BR.LIB.split('def nfail')[0]%E
    src=BR.SOA+lib+''.join(f'I V{i} <- arch({r["gates"]})\n'.replace(',',', ') for i,r in enumerate(rows))
    open('/tmp/claude-0/real.i13','w').write(src); r=subprocess.run([I13,'run','/tmp/claude-0/real.i13'],capture_output=True,text=True)
    v=dict(re.findall(r'^(V\d+) = (\S+)$',r.stdout,re.M))
    for i,row in enumerate(rows): row[law]=int(v[f'V{i}'])
for r in rows: print(f"{r['source']:15s} {r['kind']:4s} {r['pattern']}  MEET {r['MEET']:+d}  WRAP {r['WRAP']:+d}  CONSENSUS {r['CONSENSUS']:+d}")
json.dump(dict(rows=rows,gate_programs=NS[0],vm=VM[0]),open('real_gates.json','w'),indent=1)

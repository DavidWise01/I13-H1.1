"""Sun of Anton governs Adam. Adam proposes; Anton admits.
 Each generation: from the incumbent state, three candidates (learning rate /3, x1, x3) take the same K Adam steps in I-13.
 Scores are counted by I-13 inference on a training-distribution set and a separate held-out set.
 GA-107: the winner on training only; ties keep the parent. GA-108: a change of configuration is admitted only if the
 frozen winner is strictly better than the parent on BOTH sets. The decision itself runs in I-13 with geometria's
 sun_of_anton.i13 retained verbatim as prefix: embassy(train, holdout, ancestry) -> P1 PROCEED / P0 FLAY / N1 HOLD.
 Host: batches, evidence acquisition, SHA-256 receipts. No host arithmetic on weights."""
import json, sys, subprocess, re, numpy as np, os, hashlib, time
sys.path.insert(0,'.'); import gen_train2, gen_adam; from gen_train import KEYS; from gen_attn import program as infer_program
sys.argv_=sys.argv; sys.argv=['x','0','5','x']; os.environ['TASK']='flag'; os.environ['L']='7'; import train_attn as ta
G_N=int(sys.argv_[1]); K=int(sys.argv_[2]); NEVAL=int(sys.argv_[3])
SOA=open('/home/claude/davidwise01/geometria/i13/sun_of_anton.i13').read()
BASE=json.load(open('damaged_all.json')); shape={k:np.shape(BASE[k]) for k in KEYS}
I13='/home/claude/i13-h1.1/target/release/i13'
def run(src,tag='x'):
    fn=f'/tmp/claude-0/soa_{tag}.i13'; open(fn,'w').write(src); r=subprocess.run([I13,'run',fn],capture_output=True,text=True)
    if 'RUN OK' not in r.stdout: raise RuntimeError(r.stdout[:300]+r.stderr[:500])
    return r.stdout,int(re.search(r'(\d+) step',r.stdout).group(1))
def model(st): M=dict(BASE); M.update({k:np.array(st['th'][k]).reshape(shape[k]).tolist() for k in KEYS}); return M
def digest(st): return hashlib.sha256(json.dumps([st['t'],st['lr']]).encode()+b''.join(np.array(st[x][k],float).tobytes() for x in ('th','m','v') for k in KEYS)).hexdigest()
def segment(st,batches,lr,tag):
    st={'th':{k:list(v) for k,v in st['th'].items()},'m':{k:list(v) for k,v in st['m'].items()},'v':{k:list(v) for k,v in st['v'].items()},'t':st['t'],'lr':lr}; vm=0
    for batch in batches:
        st['t']+=1; out,s=run(gen_train2.program(model(st),batch,lr,emit='grad'),tag); vm+=s
        gd=dict(((a,int(b)),float(c)) for a,b,c in re.findall(r'^g_(\w+?)_(\d+) = (\S+)$',out,re.M)); G={k:[gd[(k,i)] for i in range(len(st['th'][k]))] for k in KEYS}
        d={}
        for grp in (('E','Pos','Wq','Wk','Wv','Wo'),('W1','b1'),('U','bu')):
            out,s=run(gen_adam.program(st['th'],G,st['m'],st['v'],st['t'],lr,keys=grp),tag); vm+=s
            d.update(dict(((a,b,int(c)),float(x)) for a,b,c,x in re.findall(r'^([pmv])_(\w+?)_(\d+) = (\S+)$',out,re.M)))
        for x,key in (('th','p'),('m','m'),('v','v')): st[x]={k:[d[(key,k,i)] for i in range(len(st['th'][k]))] for k in KEYS}
    return st,vm
FLAG=True
def evalset(seed,n): return ta.sample(np.random.default_rng(seed),n).tolist()
TRAIN_SET,HOLD_SET=evalset(2026,NEVAL),evalset(4242,NEVAL)
def correct(st,seqs,tag):
    M=model(st); n=0; vm=0
    for i in range(0,len(seqs),9):
        out,s=run(infer_program(M,seqs[i:i+9]),tag); vm+=s
        v=dict(re.findall(r'^(p\d+) = (\S+)$',out,re.M))
        for j,T in enumerate(seqs[i:i+9]): n+=int(int(v[f'p{j}'])==sum(t%23 for t in T[:-1] if 23<=t<46)%23)
    return n,vm
DECIDE='''
// ---- appended: admission of a configuration change, decided by the retained law above
def cmp3(I a, I b) {{ if a > b {{ -> P1 }} if a == b {{ -> P0 }} -> N1 }}
I TRAIN_TRIT <- cmp3({ct}, {pt})
I HOLD_TRIT <- cmp3({ch}, {ph})
I ANCESTRY <- {an}
I DECISION <- embassy(TRAIN_TRIT, HOLD_TRIT, ANCESTRY)
'''
def decide(ct,pt,ch,ph,an):
    out,_=run(SOA+DECIDE.format(ct=ct,pt=pt,ch=ch,ph=ph,an=an),'dec'); v=dict(re.findall(r'^(\w+) = (\S+)$',out,re.M))
    assert v['SOA_OK']=='1'; return int(v['DECISION']),int(v['TRAIN_TRIT']),int(v['HOLD_TRIT'])
st={'th':{k:list(np.ravel(BASE[k]).astype(float)) for k in KEYS},'m':{k:[0.0]*int(np.size(BASE[k])) for k in KEYS},'v':{k:[0.0]*int(np.size(BASE[k])) for k in KEYS},'t':0,'lr':1e-3}
receipts=[]; prev='0'*64; vm_total=0; t0=time.time()
c0,_=correct(st,TRAIN_SET,'e'); h0,_=correct(st,HOLD_SET,'e'); print('generation 0: train',c0,'holdout',h0,'of',NEVAL,flush=True)
for g in range(1,G_N+1):
    rb=np.random.default_rng(1000+g); batches=[]
    for _ in range(K):
        T=ta.sample(rb,2); y=ta.target(T); batches.append([(a.tolist(),int(b)) for a,b in zip(T,y)])
    lrs=[st['lr']/3,st['lr'],st['lr']*3]+([0.1] if g==1 else [])          # generation 1 also carries a destructive known-bad
    cands=[]
    for lr in lrs:
        s2,vm=segment(st,batches,lr,f'g{g}'); vm_total+=vm
        ct,v1=correct(s2,TRAIN_SET,'e'); ch,v2=correct(s2,HOLD_SET,'e'); vm_total+=v1+v2
        cands.append(dict(lr=lr,state=s2,train=ct,hold=ch,digest=digest(s2),predecessor=digest(st)))
        print(f'  gen {g} candidate lr={lr:.2e}: train {ct}  holdout {ch}',flush=True)
    parent=cands[1]; win=parent
    for c in cands:
        if c['train']>win['train']: win=c                                    # GA-107: train only, ties keep the parent
    rows=[]
    for c in cands:
        if c is parent: continue
        an=1 if c['predecessor']==digest(st) else -1
        dec,tt,ht=decide(c['train'],parent['train'],c['hold'],parent['hold'],an)
        rows.append(dict(lr=c['lr'],train=c['train'],hold=c['hold'],train_trit=tt,hold_trit=ht,decision=dec,winner=c is win))
        print(f'  Anton on lr={c["lr"]:.2e}: train trit {tt:+d}, holdout trit {ht:+d}, ancestry {an:+d} -> decision {dec:+d}',flush=True)
    admitted = win is not parent and [r for r in rows if r['winner']][0]['decision']==1
    nxt = win if admitted else parent
    rec=dict(generation=g,K=K,candidates=[dict(lr=c['lr'],train=c['train'],hold=c['hold'],digest=c['digest']) for c in cands],
             decisions=rows,admitted=admitted,incumbent_lr=nxt['lr'],incumbent_digest=nxt['digest'],train=nxt['train'],hold=nxt['hold'],previous=prev)
    rec['receipt']=hashlib.sha256(json.dumps(rec,sort_keys=True).encode()).hexdigest(); prev=rec['receipt']; receipts.append(rec)
    st=nxt['state']; print(f'gen {g}: {"ADMITTED" if admitted else "parent retained"} lr={st["lr"]:.2e}  train {nxt["train"]} holdout {nxt["hold"]}  [{time.time()-t0:.0f}s]',flush=True)
    json.dump(model(st),open(f'soa_incumbent_g{g}.json','w'))
json.dump(dict(start=dict(train=c0,hold=h0),neval=NEVAL,receipts=receipts,vm_steps=vm_total),open('soa_adam.json','w'),indent=1)

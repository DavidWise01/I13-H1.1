"""Anton selects structure. Candidates are sets of kept frequencies for the folded flag network (h = relu(A[x]+A[y]+c), logits = U h).
 Payload = number of kept frequencies. A candidate is VALID on a population only if I-13 inference answers every pair exactly
 (GA-107's exact-reconstruction requirement). GA-107: each generation evaluates the parent and every one-frequency removal,
 admits a strictly smaller valid payload, ties keep the parent, stop at a local optimum. Training = a random half of the 529
 value pairs. GA-108: the frozen winner must also be exact on the other half. An adverse shift (the other 14 flagged-position
 pairs) is reported, not used. Every decision runs in I-13 through geometria's sun_of_anton.i13, retained verbatim."""
import json, sys, subprocess, re, numpy as np, hashlib, os, time
sys.path.insert(0,'/home/claude/infer'); from gen import infer_program
from multiprocessing import Pool
I13='/home/claude/i13-h1.1/target/release/i13'; SOA=open('/home/claude/davidwise01/geometria/i13/sun_of_anton.i13').read()
BASE=json.load(open('fe_01.json')); P,H=BASE['P'],BASE['H']; FA=np.fft.fft(np.array(BASE['A']),axis=0); FW=np.fft.fft(np.array(BASE['W']),axis=0)
pairs=[(a,b) for a in range(P) for b in range(P)]; perm=np.random.default_rng(108).permutation(len(pairs))
TRAIN=[pairs[i] for i in sorted(perm[:264])]; HOLD=[pairs[i] for i in sorted(perm[264:])]
assert hashlib.sha256(str(TRAIN).encode()).digest()!=hashlib.sha256(str(HOLD).encode()).digest()
def project(F,S):
    keep=[0]+[f for f in S]+[P-f for f in S]; G=np.zeros_like(F); G[keep]=F[keep]; return np.real(np.fft.ifft(G,axis=0)).tolist()
def model(S,base=BASE):
    FA_=np.fft.fft(np.array(base['A']),axis=0); FW_=np.fft.fft(np.array(base['W']),axis=0); M=dict(base); M['A']=project(FA_,S); M['B']=M['A']; M['W']=project(FW_,S); return M
def job(args):
    M,chunk,i=args; fn=f'/tmp/claude-0/as_{os.getpid()}_{i}.i13'; open(fn,'w').write(infer_program(M,chunk,False))
    r=subprocess.run([I13,'run',fn],capture_output=True,text=True); os.remove(fn); v=dict(re.findall(r'^p_(\d+_\d+) = (\S+)$',r.stdout,re.M))
    return sum(int(v[f'{a}_{b}'])==(a+b)%P for a,b in chunk), int(re.search(r'(\d+) step',r.stdout).group(1))
POOL=Pool(2); VM=[0]
def correct(S,pop,base=BASE):
    M=model(S,base); R=POOL.map(job,[(M,pop[i:i+34],i) for i in range(0,len(pop),34)]); VM[0]+=sum(s for _,s in R); return sum(c for c,_ in R)
LAW='''
// ---- appended: structure admission under the retained law
def valid3(I correct, I total, I payload, I parent) {{ if correct < total {{ -> N1 }} if payload < parent {{ -> P1 }} -> P0 }}
I TRAIN_TRIT <- valid3({ct}, {nt}, {pc}, {pp})
I HOLD_TRIT <- valid3({ch}, {nh}, {pc}, {pp})
I ANCESTRY <- {an}
I STEP <- meet(TRAIN_TRIT, ANCESTRY)
I FINAL <- embassy(TRAIN_TRIT, HOLD_TRIT, ANCESTRY)
'''
def law(ct,pc,pp,an,ch=None):
    src=SOA+LAW.format(ct=ct,nt=len(TRAIN),pc=pc,pp=pp,an=an,ch=ct if ch is None else ch,nh=len(TRAIN) if ch is None else len(HOLD))
    open('/tmp/claude-0/law.i13','w').write(src); r=subprocess.run([I13,'run','/tmp/claude-0/law.i13'],capture_output=True,text=True)
    v=dict(re.findall(r'^(\w+) = (\S+)$',r.stdout,re.M)); assert v['SOA_OK']=='1'; return {k:int(v[k]) for k in ('TRAIN_TRIT','HOLD_TRIT','STEP','FINAL')}
log=[]; prev='0'*64; t0=time.time()
parent=list(range(1,12)); pc=correct(parent,TRAIN); print('parent: all 11 frequencies, training',pc,'of',len(TRAIN),flush=True)
assert pc==len(TRAIN)
for gen in range(1,12):
    best=None; cands=[]
    for f in parent:
        S=[x for x in parent if x!=f]; c=correct(S,TRAIN); d=law(c,len(S),len(parent),1)
        cands.append(dict(drop=f,kept=S,train=c,trit=d['TRAIN_TRIT'],step=d['STEP']))
        if d['STEP']==1 and (best is None or c>best['train'] or (c==best['train'] and f>best['drop'])): best=cands[-1]
    print(f'gen {gen}: parent {parent} | removals valid on training: {[c["drop"] for c in cands if c["step"]==1]}  [{time.time()-t0:.0f}s]',flush=True)
    rec=dict(gen=gen,parent=parent,candidates=cands,admitted=best['kept'] if best else None,previous=prev)
    rec['receipt']=hashlib.sha256(json.dumps(rec,sort_keys=True).encode()).hexdigest(); prev=rec['receipt']; log.append(rec)
    if best is None: print('local optimum: no one-frequency removal stays exact on training',flush=True); break
    parent=best['kept']
FULL=list(range(1,12))
ch=correct(parent,HOLD); chf=correct(FULL,HOLD)
fin=law(len(TRAIN),len(parent),11,1,ch=ch)
print('frozen winner',parent,'| holdout',ch,'of',len(HOLD),'| full set holdout',chf,'| Anton FINAL',fin['FINAL'],'(train',fin['TRAIN_TRIT'],'holdout',fin['HOLD_TRIT'],')',flush=True)
adv={}
for f in sorted(os.listdir('.')):
    if f.startswith('fe_') and f!='fe_01.json':
        B=json.load(open(f)); adv[f[3:5]]=[correct(parent,pairs,B),correct(FULL,pairs,B)]
print('adverse shift (other position pairs, all 529 value pairs): winner / full =',adv,flush=True)
json.dump(dict(train=len(TRAIN),hold=len(HOLD),log=log,winner=parent,hold_correct=ch,hold_full=chf,final=fin,adverse=adv,vm_steps=VM[0]),open('anton_struct.json','w'),indent=1)

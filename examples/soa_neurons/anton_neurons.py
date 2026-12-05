"""Anton prunes neurons. Same law as anton_struct.py, new candidates: which of the 128 hidden neurons of the folded flag
 network (fe_01, h = relu(A[x]+A[y]+c), logits = W h + d) can go. Payload = kept neurons. VALID = I-13 inference exact on
 every pair of the population (GA-107). A proposer ranks one-neuron removals in numpy; I-13 scores the proposal; Anton,
 sun_of_anton.i13 retained verbatim, decides every step (STEP = meet(TRAIN, ANCESTRY)) and the final (FINAL = embassy(
 TRAIN, HOLD, ANCESTRY), GA-108). Two proposers are governed: MARGIN (drop the neuron whose removal leaves the widest
 worst-case logit margin on training) and CONTRIB (drop the smallest |W|.mean(h) first). At MARGIN's stop, I-13 scores
 every remaining removal to certify the local optimum. Known-bad: drop the 64 largest contributors."""
import json,sys,subprocess,re,os,hashlib,numpy as np
sys.path.insert(0,'/home/claude/infer'); from gen import infer_program
from multiprocessing import Pool
I13='/home/claude/i13-h1.1/target/release/i13'; SOA=open('/home/claude/davidwise01/geometria/i13/sun_of_anton.i13').read()
BASE=json.load(open('fe_01.json')); P,H=BASE['P'],BASE['H']
A=np.array(BASE['A']);c=np.array(BASE['c']);W=np.array(BASE['W']);d=np.array(BASE['d'])
pairs=[(a,b) for a in range(P) for b in range(P)]; perm=np.random.default_rng(108).permutation(len(pairs))
TRAIN=[pairs[i] for i in sorted(perm[:264])]; HOLD=[pairs[i] for i in sorted(perm[264:])]
def sub(keep,base=BASE):
    M=dict(base); k=list(keep)
    for key in ('A','B','W'): M[key]=np.array(base[key])[:,k].tolist()
    M['c']=np.array(base['c'])[k].tolist(); M['H']=len(k); return M
def job(args):
    M,chunk,i=args; fn=f'/tmp/claude-0/an_{os.getpid()}_{i}.i13'; open(fn,'w').write(infer_program(M,chunk,False))
    r=subprocess.run([I13,'run',fn],capture_output=True,text=True); os.remove(fn); v=dict(re.findall(r'^p_(\d+_\d+) = (\S+)$',r.stdout,re.M))
    return sum(int(v[f'{a}_{b}'])==(a+b)%P for a,b in chunk), int(re.search(r'(\d+) step',r.stdout).group(1))
POOL=Pool(2); VM=[0]; NS=[0]
def correct(keep,pop,base=BASE):
    M=sub(keep,base); R=POOL.map(job,[(M,pop[i:i+34],i) for i in range(0,len(pop),34)]); VM[0]+=sum(s for _,s in R); NS[0]+=1; return sum(c for c,_ in R)
LAW='''
// ---- appended: neuron admission under the retained law
def valid3(I correct, I total, I payload, I parent) {{ if correct < total {{ -> N1 }} if payload < parent {{ -> P1 }} -> P0 }}
I TRAIN_TRIT <- valid3({ct}, {nt}, {pc}, {pp})
I HOLD_TRIT <- valid3({ch}, {nh}, {pc}, {pp})
I ANCESTRY <- {an}
I STEP <- meet(TRAIN_TRIT, ANCESTRY)
I FINAL <- embassy(TRAIN_TRIT, HOLD_TRIT, ANCESTRY)
'''
def law(ct,pc,pp,an=1,ch=None):
    src=SOA+LAW.format(ct=ct,nt=len(TRAIN),pc=pc,pp=pp,an=an,ch=ct if ch is None else ch,nh=len(TRAIN) if ch is None else len(HOLD))
    open('/tmp/claude-0/lawn.i13','w').write(src); r=subprocess.run([I13,'run','/tmp/claude-0/lawn.i13'],capture_output=True,text=True)
    v=dict(re.findall(r'^(\w+) = (\S+)$',r.stdout,re.M)); assert v['SOA_OK']=='1'; return {k:int(v[k]) for k in ('TRAIN_TRIT','HOLD_TRIT','STEP','FINAL')}
TR=np.array(TRAIN); HT=np.maximum(A[TR[:,0]]+A[TR[:,1]]+c,0); YT=(TR[:,0]+TR[:,1])%P
def margin(keep):
    L=HT[:,keep]@W[:,keep].T+d; t=L[np.arange(len(YT)),YT].copy(); L[np.arange(len(YT)),YT]=-1e9; return (t-L.max(1)).min()
contrib=np.abs(W).mean(0)*HT.mean(0)
def rank(keep,how):
    if how=='CONTRIB': return sorted(keep,key=lambda k:contrib[k])
    return sorted(keep,key=lambda k:-margin([x for x in keep if x!=k]))
def govern(how):
    keep=list(range(H)); log=[]; prev='0'*64
    while True:
        adm=None; tried=[]
        for k in rank(keep,how):
            t=[x for x in keep if x!=k]
            if how=='MARGIN' and margin(t)<=0: break          # proposer predicts invalid; stop proposing
            if how=='CONTRIB' and margin(t)<=0: continue
            ct=correct(t,TRAIN); s=law(ct,len(t),len(keep)); tried.append(dict(drop=k,train=ct,step=s['STEP']))
            if s['STEP']==1: adm=t; break
        rec=dict(parent_size=len(keep),tried=tried,admitted_size=len(adm) if adm else None,previous=prev)
        rec['receipt']=hashlib.sha256(json.dumps(rec,sort_keys=True).encode()).hexdigest(); prev=rec['receipt']; log.append(rec)
        if adm is None: return keep,log
        keep=adm
        if len(keep)%10==0: print(f'  {how}: {len(keep)} kept, I-13 scorings so far {NS[0]}, VM {VM[0]:,}',flush=True)
out={}
for how in ('MARGIN','CONTRIB'):
    keep,log=govern(how)
    # certify the stop: I-13 scores every remaining one-neuron removal on training
    cert=[correct([x for x in keep if x!=k],TRAIN) for k in keep] if how=='MARGIN' else None
    ch=correct(keep,HOLD); fin=law(len(TRAIN),len(keep),H,1,ch=ch); al=correct(keep,pairs)
    print(f'{how}: stopped at {len(keep)} neurons | stop certified: {None if cert is None else max(cert)} best of {len(TRAIN)} over {len(keep)} removals | holdout {ch}/{len(HOLD)} | all {al}/529 | FINAL {fin["FINAL"]} (train {fin["TRAIN_TRIT"]}, hold {fin["HOLD_TRIT"]})',flush=True)
    out[how]=dict(kept=[int(x) for x in keep],log=log,cert=cert,hold=ch,all=al,final=fin)
# known-bad: drop the 64 largest contributors
bad=sorted(range(H),key=lambda k:contrib[k])[:64]; cb=correct(bad,TRAIN); kb=law(cb,64,H)
print('known-bad (64 largest contributors removed): training',cb,'of',len(TRAIN),'STEP',kb['STEP'],flush=True)
# adverse shift for MARGIN's winner
adv={}
for f in sorted(os.listdir('.')):
    if f.startswith('fe_') and f.endswith('.json') and f!='fe_01.json' and len(f)==10:
        adv[f[3:5]]=correct(out['MARGIN']['kept'],pairs,json.load(open(f)))
print('adverse shift, MARGIN winner on the other position pairs (of 529):',adv,flush=True)
out.update(known_bad=dict(train=cb,step=kb['STEP']),adverse=adv,vm_steps=VM[0],scorings=NS[0])
json.dump(out,open('anton_neurons.json','w'),indent=1); print('VM steps',f'{VM[0]:,}','scorings',NS[0])

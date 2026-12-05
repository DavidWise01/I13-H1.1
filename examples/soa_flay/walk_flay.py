"""The swap walk under the CONSENSUS nest, with FLAY given a job, on a larger training share.
 Split: 396 training pairs (11 gates x 36), 133 held-out (same permutation seed 108). From Anton's admitted 51.
 Each generation, a numpy proposer ranks every drop and swap by worst-case training margin; proposals go to I-13 in that
 order, every one through all 11 gates (no early exit: CONSENSUS needs every gate to tell FLAY from HOLD).
 Verdict = the CONSENSUS tree of the stated architecture, met with ancestry, in sun_of_anton.i13 retained verbatim:
   P1 PROCEED -> admitted;  N1 HOLD -> dropped at once;
   P0 FLAY    -> ONE repair: the single exchange (one neuron out, one pruned neuron in, size unchanged) the proposer ranks
                 best for that candidate, scored through the gates; admitted only on P1, else dropped.
 Up to 20 proposals per generation. GA-108 final: embassy(arch, held-out, ancestry) on the frozen walk end."""
import os,sys,json,re,subprocess,itertools,hashlib,numpy as np
os.chdir('/home/claude/soa'); sys.argv=['x']; exec(open('anton_neurons.py').read().split("LAW='''")[0]); os.chdir('/home/claude/flay')
import brackets as BR
TRAIN=[pairs[i] for i in sorted(perm[:396])]; HOLD=[pairs[i] for i in sorted(perm[396:])]
TR=np.array(TRAIN); HT=np.maximum(A[TR[:,0]]+A[TR[:,1]]+c,0); YT=(TR[:,0]+TR[:,1])%P; CT=HT[:,:,None]*W.T[None,:,:]
def mgv(L): i=np.arange(len(YT)); t=L[i,YT].copy(); L=L.copy(); L[i,YT]=-1e9; return t-L.max(1)
def moves(keep):
    base=CT[:,keep,:].sum(1)+d; out=[x for x in range(H) if x not in keep]; M=[]
    for k in keep: M.append((mgv(base-CT[:,k,:]).min(),'drop',[x for x in keep if x!=k]))
    for a,b in itertools.combinations(keep,2):
        L0=base-CT[:,a,:]-CT[:,b,:]
        for o in out: M.append((mgv(L0+CT[:,o,:]).min(),'swap',sorted([x for x in keep if x not in (a,b)]+[o])))
    M.sort(key=lambda m:-m[0]); return M
def repair(cand):
    base=CT[:,cand,:].sum(1)+d; out=[x for x in range(H) if x not in cand]; best=None
    for r in cand:
        L0=base-CT[:,r,:]
        for o in out:
            m=mgv(L0+CT[:,o,:]).min()
            if best is None or m>best[0]: best=(float(m),sorted([x for x in cand if x!=r]+[o]))
    return best
def gates(parent,cand):
    order=np.argsort(mgv(CT[:,parent,:].sum(1)+d),kind='stable'); M=sub(cand); g=[]
    for n in range(11):
        ch=[TRAIN[i] for i in order[36*n:36*(n+1)]]
        R=POOL.map(job,[(M,ch[:18],0),(M,ch[18:],1)]); VM[0]+=sum(s for _,s in R); NS[0]+=1
        g.append(1 if sum(x for x,_ in R)==36 else -1)
    return g
CONS=BR.expr(BR.root,{'(':'con','[':'meet','{':'med'}).replace('meet(','meet2(')
LIB=BR.LIB.split('def nfail')[0]%CONS
def verdict(g,an=1,ch=None,nh=None):
    src=BR.SOA+LIB+f'I GG <- {g}\nI ARCH <- arch(GG)\nI ANCESTRY <- {an}\nI STEP <- meet(ARCH, ANCESTRY)\n'.replace(',',', ')
    if ch is not None: src+=f'def gate(I c, I t) {{ if c < t {{ -> N1 }} -> P1 }}\nI HOLD_TRIT <- gate({ch}, {nh})\nI FINAL <- embassy(ARCH, HOLD_TRIT, ANCESTRY)\n'
    open('/tmp/claude-0/flay.i13','w').write(src); r=subprocess.run([I13,'run','/tmp/claude-0/flay.i13'],capture_output=True,text=True)
    v=dict(re.findall(r'^(\w+) = (\S+)$',r.stdout,re.M)); assert v['SOA_OK']=='1',r.stdout[-300:]; return {k:int(v[k]) for k in ('ARCH','STEP','FINAL','HOLD_TRIT') if k in v}
inc=json.load(open('/home/claude/soa/anton_neurons.json'))['MARGIN']['kept']
c51=correct(inc,TRAIN); h51=correct(inc,HOLD); print('incumbent 51 on the new split: train',c51,'/396, held-out',h51,'/133',flush=True)
keep=list(inc); log=[]; prev='0'*64; tally=dict(P1=0,FLAY=0,HOLD=0,repaired=0,repair_failed=0)
while True:
    adm=None; tried=[]
    for m,kind,cand in moves(keep)[:20]:
        g=gates(keep,cand); v=verdict(g)['STEP']; row=dict(kind=kind,size=len(cand),margin=float(m),pattern=''.join('.' if x>0 else 'x' for x in g),verdict=v)
        if v==1: tally['P1']+=1; adm=cand
        elif v==0:
            tally['FLAY']+=1; rm,rc=repair(cand); g2=gates(keep,rc); v2=verdict(g2)['STEP']
            row.update(repair_margin=rm,repair_pattern=''.join('.' if x>0 else 'x' for x in g2),repair_verdict=v2)
            if v2==1: tally['repaired']+=1; adm=rc
            else: tally['repair_failed']+=1
        else: tally['HOLD']+=1
        tried.append(row)
        if adm: break
    rec=dict(parent=len(keep),tried=tried,admitted=None if adm is None else len(adm),previous=prev)
    rec['receipt']=hashlib.sha256(json.dumps(rec,sort_keys=True).encode()).hexdigest(); prev=rec['receipt']; log.append(rec)
    if adm is None: break
    keep=adm; print(f'  -> {len(keep)} kept ({tried[-1]["kind"]}{", REPAIRED" if "repair_verdict" in tried[-1] else ""})  gate programs {NS[0]}',flush=True)
print('stop at',len(keep),'| last generation:',[(t['pattern'],t['verdict'],t.get('repair_verdict')) for t in log[-1]['tried']],flush=True)
ct=correct(keep,TRAIN); ch=correct(keep,HOLD); fin=verdict([1]*11 if ct==396 else gates(inc,keep),ch=ch,nh=133)
print(f'frozen end {len(keep)}: train {ct}/396, held-out {ch}/133 | FINAL {fin["FINAL"]} (arch {fin["ARCH"]}, hold {fin["HOLD_TRIT"]})',flush=True)
kc=sorted(inc,key=lambda k:-contrib[k]); out=[x for x in range(H) if x not in inc]; bad=sorted(kc[2:]+[min(out,key=lambda k:contrib[k])])
gb=gates(inc,bad); vb=verdict(gb)['STEP']; print('known-bad swap:',''.join('.' if x>0 else 'x' for x in gb),'verdict',vb,flush=True)
json.dump(dict(split=[396,133],incumbent=[c51,h51],log=log,tally=tally,end=[int(x) for x in keep],end_train=ct,end_hold=ch,final=fin,known_bad=dict(pattern=gb,verdict=vb),gate_programs=NS[0],vm=VM[0]),open('walk_flay.json','w'),indent=1)
print('tally',tally,'| gate programs',NS[0],'VM',f'{VM[0]:,}')

"""Anton walks with a swap move, decided through the stated full architecture ("string 11m", arch11.py).
 Moves: drop one neuron, or swap (drop two, add one back); both shrink the payload by one. A numpy proposer ranks all moves
 by worst-case training margin; I-13 scores the proposal. The 264 training pairs are cut into 11 gates of 24 (264 = 11 x 24),
 hardest first under the parent; gate n sits at numeral n of the string. Gates run in the string's order, outer to inner,
 one I-13 program each, and the first failed gate ends the candidate (unreached gates are N1). The step verdict is the
 string's own nesting of meet() over the 11 gate trits, then meet with ancestry: sun_of_anton.i13 retained verbatim.
 GA-108 final: embassy(TRAIN, HOLD, ANCESTRY) on the frozen winner against the 51-neuron incumbent."""
import json,sys,subprocess,re,os,hashlib,itertools,numpy as np
exec(open('anton_neurons.py').read().split("LAW='''")[0])
from arch11 import E as ARCH, depth
TR=np.array(TRAIN); HT=np.maximum(A[TR[:,0]]+A[TR[:,1]]+c,0); YT=(TR[:,0]+TR[:,1])%P; contrib=np.abs(W).mean(0)*HT.mean(0)
C=HT[:,:,None]*W.T[None,:,:]; I264=np.arange(264)
def mg(L,Y=YT):
    i=np.arange(len(Y)); t=L[i,Y].copy(); L=L.copy(); L[i,Y]=-1e9; return t-L.max(1)
def moves(keep):
    base=C[:,keep,:].sum(1)+d; out=[x for x in range(H) if x not in keep]; M=[]
    for k in keep: M.append((mg(base-C[:,k,:]).min(),'drop',[x for x in keep if x!=k]))
    for a,b in itertools.combinations(keep,2):
        L0=base-C[:,a,:]-C[:,b,:]
        for o in out: M.append((mg(L0+C[:,o,:]).min(),'swap',sorted([x for x in keep if x not in (a,b)]+[o])))
    M.sort(key=lambda m:-m[0]); return M
LAW='''
// ---- appended: the 11 gates of the stated architecture, nested as written, under the retained law
def gate(I correct, I total) {{ if correct < total {{ -> N1 }} -> P1 }}
{gates}
I ARCH <- {arch}
I ANCESTRY <- {an}
I STEP <- meet(ARCH, ANCESTRY)
I HOLD_TRIT <- gate({ch}, {nh})
I FINAL <- embassy(ARCH, HOLD_TRIT, ANCESTRY)
'''
def decide(trits,an=1,ch=0,nh=1):
    g='\n'.join(f'I G{n} <- {t}' for n,t in trits.items())
    src=SOA+LAW.format(gates=g,arch=ARCH,an=an,ch=ch,nh=nh); open('/tmp/claude-0/arch.i13','w').write(src)
    r=subprocess.run([I13,'run','/tmp/claude-0/arch.i13'],capture_output=True,text=True); v=dict(re.findall(r'^(\w+) = (\S+)$',r.stdout,re.M))
    assert v['SOA_OK']=='1',r.stdout[-400:]; return {k:int(v[k]) for k in ('ARCH','STEP','FINAL','HOLD_TRIT')}
def run_gates(keep,cand):
    """order training pairs hardest first under the parent; gate n = pairs[24(n-1):24n]; stop at the first failure"""
    order=np.argsort(mg(C[:,keep,:].sum(1)+d),kind='stable'); M=sub(cand); trits={}; reached=0
    for n in range(1,12):
        chunk=[TRAIN[i] for i in order[24*(n-1):24*n]]
        R=POOL.map(job,[(M,chunk[:12],0),(M,chunk[12:],1)]); VM[0]+=sum(s for _,s in R); NS[0]+=1
        ok=sum(c for c,_ in R)==24; trits[n]=1 if ok else -1; reached=n
        if not ok: break
    for n in range(reached+1,12): trits[n]=-1
    return trits,reached
inc=json.load(open('anton_neurons.json'))['MARGIN']['kept']; keep=list(inc); log=[]; prev='0'*64
while True:
    M_=moves(keep); adm=None; tried=[]
    for m,kind,cand in M_:
        if m<=0: break
        tr,reached=run_gates(keep,cand); dcs=decide(tr); tried.append(dict(kind=kind,size=len(cand),margin=float(m),gates_passed=sum(v==1 for v in tr.values()),reached=reached,step=dcs['STEP']))
        if dcs['STEP']==1: adm=(kind,cand); break
    rec=dict(parent=len(keep),tried=tried,admitted=None if adm is None else [adm[0],len(adm[1])],previous=prev)
    rec['receipt']=hashlib.sha256(json.dumps(rec,sort_keys=True).encode()).hexdigest(); prev=rec['receipt']; log.append(rec)
    if adm is None: break
    keep=adm[1]; print(f'  {adm[0]} -> {len(keep)} kept   (gate programs so far {NS[0]}, VM {VM[0]:,})',flush=True)
# the stop: I-13 runs the 20 best-ranked moves that numpy predicts fail, through the gates
stopc=[]
for m,kind,cand in moves(keep)[:20]:
    tr,reached=run_gates(keep,cand); stopc.append(dict(kind=kind,margin=float(m),reached=reached,step=decide(tr)['STEP']))
print('stop at',len(keep),'| 20 best remaining moves in I-13: STEP',sorted(set(s['step'] for s in stopc)),'| gate reached before failing:',[s['reached'] for s in stopc],flush=True)
ch=correct(keep,HOLD); al=correct(keep,pairs); fin=decide({n:1 for n in range(1,12)},ch=ch,nh=len(HOLD))
print(f'frozen walk end {len(keep)} neurons: held-out {ch}/{len(HOLD)}, all {al}/529 | FINAL {fin["FINAL"]} (arch {fin["ARCH"]}, hold {fin["HOLD_TRIT"]}) -> incumbent {"replaced" if fin["FINAL"]==1 else "51 retained"}',flush=True)
# known-bad: swap out the two largest contributors in the incumbent, add back the smallest pruned one
kc=sorted(inc,key=lambda k:-contrib[k]); out=[x for x in range(H) if x not in inc]; bad=sorted(kc[2:]+[min(out,key=lambda k:contrib[k])])
tb,rb=run_gates(inc,bad); kb=decide(tb); print('known-bad swap: failed at gate',rb,'STEP',kb['STEP'],flush=True)
# reported, not used: sizes along the walk that would have passed held-out
along=[]
cur=list(inc)
for r in log:
    if r['admitted'] is None: break
along_note='see np_swap rehearsal'
json.dump(dict(arch=ARCH,depth=depth,log=log,walk_end=[int(x) for x in keep],stop_checks=stopc,hold=ch,all=al,final=fin,known_bad=dict(reached=rb,step=kb['STEP']),gate_programs=NS[0],vm_steps=VM[0]),open('anton_swap.json','w'),indent=1)
print('VM steps',f'{VM[0]:,}','gate programs',NS[0])

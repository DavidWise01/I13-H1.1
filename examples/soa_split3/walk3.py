"""Three-way split: TRAIN 352 pairs (11 gates x 32, hardest first), STOP 88, FINAL 89, from the same permutation (seed 108).
 The walk proposes on TRAIN only (numpy margin ranking, I-13 gates, CONSENSUS nest + ancestry, sun_of_anton.i13 verbatim).
 Every network the walk admits is scored in I-13 on STOP. The stopping rule (declared before the run): take the walk
 network with the most STOP pairs right; ties go to the smallest. FINAL is touched once, for the chosen network only:
 FINAL = embassy(ARCH, FINAL-set trit, ANCESTRY) against the 51-neuron incumbent."""
exec(open('/home/claude/split3/walk3_base.py').read())
inc=json.load(open('/home/claude/soa/anton_neurons.json'))['MARGIN']['kept']
assert len(set(map(tuple,TRAIN))|set(map(tuple,STOPSET))|set(map(tuple,FINALSET)))==529
s51=correct(inc,STOPSET); t51=correct(inc,TRAIN); print('incumbent 51: train',t51,'/352 stop',s51,'/88',flush=True)
keep=list(inc); walk=[dict(size=51,stop=s51)]; nets={51:list(inc)}; log=[]; prev='0'*64
while True:
    adm=None; tried=[]
    for m,kind,cand in moves(keep)[:20]:
        g=gates(keep,cand); v=verdict(g)['STEP']; tried.append(dict(kind=kind,margin=float(m),pattern=''.join('.' if x>0 else 'x' for x in g),verdict=v))
        if v==1: adm=cand; break
    rec=dict(parent=len(keep),tried=tried,admitted=None if adm is None else len(adm),previous=prev)
    rec['receipt']=hashlib.sha256(json.dumps(rec,sort_keys=True).encode()).hexdigest(); prev=rec['receipt']; log.append(rec)
    if adm is None: break
    keep=adm; st=correct(keep,STOPSET); walk.append(dict(size=len(keep),stop=st)); nets[len(keep)]=list(keep)
    print(f'  -> {len(keep)} kept ({kind}) | STOP {st}/88 | gate programs {NS[0]}',flush=True)
print('walk end',len(keep),'| stop generation verdicts',sorted(set(t['verdict'] for t in log[-1]['tried'])),flush=True)
best=max(w['stop'] for w in walk); chosen=min(w['size'] for w in walk if w['stop']==best); net=nets[chosen]
print('stopping rule: best STOP',best,'/88 -> chosen size',chosen,flush=True)
cf=correct(net,FINALSET); ca=correct(net,pairs); fin=verdict([1]*11,ch=cf,nh=89)
print(f'FINAL set (touched once): {cf}/89 | all 529: {ca} | FINAL {fin["FINAL"]} (arch {fin["ARCH"]}, final-set {fin["HOLD_TRIT"]}) -> {"ADMITTED, incumbent replaced" if fin["FINAL"]==1 else "51 retained"}',flush=True)
contrib=np.abs(W).mean(0)*HT.mean(0); kc=sorted(inc,key=lambda k:-contrib[k]); out=[x for x in range(H) if x not in inc]
bad=sorted(kc[2:]+[min(out,key=lambda k:contrib[k])]); gb=gates(inc,bad); vb=verdict(gb)['STEP']
print('known-bad swap:',''.join('.' if x>0 else 'x' for x in gb),'verdict',vb,flush=True)
json.dump(dict(split=[352,88,89],walk=walk,chosen=chosen,chosen_net=[int(x) for x in net],final_set=cf,all529=ca,final=fin,known_bad=dict(pattern=gb,verdict=vb),log=log,gate_programs=NS[0],vm=VM[0]),open('walk3.json','w'),indent=1)
print('gate programs',NS[0],'VM',f'{VM[0]:,}')

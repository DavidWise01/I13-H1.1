"""Finish of walk_flay (its known-bad line crashed on a missing name; the walk, stop and GA-108 result are in walk_flay.log):
 (1) known-bad swap through the 11 gates; (2) counterfactual: the one-exchange repair of each of the 20 stop proposals,
 scored in I-13 through the gates (FLAY never fired, so this is what repair would have done); (3) the 43-neuron network
 the walk passed through, scored in I-13 on all 529 (reported, never used to choose)."""
import sys,json
exec(open('walk_flay.py').read().split("inc=json.load")[0])
inc=json.load(open('/home/claude/soa/anton_neurons.json'))['MARGIN']['kept']
contrib=np.abs(W).mean(0)*HT.mean(0)
kc=sorted(inc,key=lambda k:-contrib[k]); out=[x for x in range(H) if x not in inc]; bad=sorted(kc[2:]+[min(out,key=lambda k:contrib[k])])
gb=gates(inc,bad); vb=verdict(gb)['STEP']; print('known-bad swap:',''.join('.' if x>0 else 'x' for x in gb),'verdict',vb,flush=True)
keep=list(inc); path=[]
while True:
    m,kind,cand=moves(keep)[0]
    if m<=0: break
    keep=cand; path.append(cand)
print('replayed walk sizes',[len(p) for p in path],flush=True)
p43=[p for p in path if len(p)==43][0]; a43=correct(p43,pairs); print('the walk\'s 43: I-13 on all 529 =',a43,flush=True)
reps=[]
for m,kind,cand in moves(keep)[:20]:
    rm,rc=repair(cand); g=gates(keep,rc); v=verdict(g)['STEP']; reps.append(dict(repair_margin=rm,pattern=''.join('.' if x>0 else 'x' for x in g),verdict=v))
print('repairs of the 20 stop proposals: verdicts',[r['verdict'] for r in reps],'best repair margin',max(r['repair_margin'] for r in reps),flush=True)
json.dump(dict(known_bad=dict(pattern=gb,verdict=vb),walk_sizes=[len(p) for p in path],walk43=[int(x) for x in p43],walk43_all529=a43,repairs=reps,gate_programs=NS[0],vm=VM[0]),open('finish.json','w'),indent=1)
print('gate programs',NS[0],'VM',f'{VM[0]:,}')

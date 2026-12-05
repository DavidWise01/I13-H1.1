import json,itertools,numpy as np,sys
B=json.load(open('/home/claude/soa/fe_01.json'));P,H=23,128;A=np.array(B['A']);c=np.array(B['c']);W=np.array(B['W']);d=np.array(B['d'])
pairs=[(a,b) for a in range(P) for b in range(P)];NT=int(sys.argv[1]);perm=np.random.default_rng(108).permutation(529)
def pop(ix): X=np.array([pairs[i] for i in ix]); return np.maximum(A[X[:,0]]+A[X[:,1]]+c,0),(X[:,0]+X[:,1])%P
(HT,YT),(HH,YH)=pop(sorted(perm[:NT])),pop(sorted(perm[NT:]))
CT=HT[:,:,None]*W.T[None,:,:]
def mgv(L,Y): i=np.arange(len(Y)); t=L[i,Y].copy(); L=L.copy(); L[i,Y]=-1e9; return t-L.max(1)
def ex(k,Hm,Y): return int(((Hm[:,k]@W[:,k].T+d).argmax(1)==Y).sum())
def moves(keep):
    base=CT[:,keep,:].sum(1)+d; out=[x for x in range(H) if x not in keep]; M=[]
    for k in keep: M.append((mgv(base-CT[:,k,:],YT).min(),[x for x in keep if x!=k]))
    for a,b in itertools.combinations(keep,2):
        L0=base-CT[:,a,:]-CT[:,b,:]
        for o in out: M.append((mgv(L0+CT[:,o,:],YT).min(),sorted([x for x in keep if x not in (a,b)]+[o])))
    M.sort(key=lambda m:-m[0]); return M
def repair(cand):
    base=CT[:,cand,:].sum(1)+d; out=[x for x in range(H) if x not in cand]; best=None
    for r in cand:
        L0=base-CT[:,r,:]
        for o in out:
            m=mgv(L0+CT[:,o,:],YT).min()
            if best is None or m>best[0]: best=(m,sorted([x for x in cand if x!=r]+[o]))
    return best
keep=json.load(open('/home/claude/soa/anton_neurons.json'))['MARGIN']['kept']
print('start 51: train',ex(keep,HT,YT),'/',NT,'hold',ex(keep,HH,YH),'/',529-NT)
while True:
    M=moves(keep)
    if M[0][0]>0: keep=M[0][1]; print(' move ->',len(keep),'hold',ex(keep,HH,YH),flush=True); continue
    print('stop at',len(keep),'; top-20 failing proposals: repair results',flush=True); fixed=None
    for m,cand in M[:20]:
        rm,rc=repair(cand); print(f'   cand margin {m:.3f} -> repair margin {rm:.3f}',flush=True)
        if rm>0: fixed=rc; break
    if fixed is None: break
    keep=fixed; print(' REPAIRED ->',len(keep),'hold',ex(keep,HH,YH),flush=True)
print('end',len(keep),'train',ex(keep,HT,YT),'hold',ex(keep,HH,YH))

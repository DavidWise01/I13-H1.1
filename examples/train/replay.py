import json, sys, hashlib, numpy as np
sys.path.insert(0,'.'); from gen_train import mirror, pack, unpack, layout
L=json.load(open(sys.argv[1])); M=json.load(open(sys.argv[2])); off,N=layout(M); th=pack(M); match=0
for t,batch in enumerate(L['batches']):
    th,pcs=mirror(M,th,[(T,y) for T,y in batch],L['lr'],train_from=off['U'])
    U=th[off['U']:off['U']+np.size(M['U'])]; sha=hashlib.sha256(','.join(float(x).hex() for x in U).encode()).hexdigest()[:16]
    match+=int(sha==L['log'][t]['sha'] and all(float(a).hex()==float(b).hex() for a,b in zip(pcs,L['log'][t]['pc'])))
print('steps whose updated U and p(correct) match I-13 bit for bit:',match,'of',len(L['batches']))
json.dump(dict(match=match,steps=len(L['batches'])),open(sys.argv[3],'w'))

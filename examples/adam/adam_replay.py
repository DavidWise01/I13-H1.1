import json, sys, hashlib, numpy as np
sys.path.insert(0,'.'); from gen_train import mirror, pack, layout, KEYS; from gen_adam import adam_mirror
L=json.load(open(sys.argv[1])); M=json.load(open('damaged_all.json')); off,N=layout(M)
th={k:list(np.ravel(M[k]).astype(float)) for k in KEYS}; m={k:[0.0]*len(th[k]) for k in KEYS}; v={k:[0.0]*len(th[k]) for k in KEYS}; match=0
for e in L['log']:
    Mc=dict(M); Mc.update({k:np.array(th[k]).reshape(np.shape(M[k])).tolist() for k in KEYS})
    g,pcs=mirror(Mc,pack(Mc),[(T,y) for T,y in e['batch']],L['lr'],emit='grad')
    G={k:g[off[k]:off[k]+len(th[k])] for k in KEYS}
    o=adam_mirror(th,G,m,v,e['step'],L['lr']); th={k:o[k][0] for k in KEYS}; m={k:o[k][1] for k in KEYS}; v={k:o[k][2] for k in KEYS}
    sha=hashlib.sha256(','.join(float(x).hex() for k in KEYS for x in th[k]+m[k]+v[k]).encode()).hexdigest()[:16]
    ok=sha==e['sha'] and all(float(a).hex()==float(b).hex() for a,b in zip(pcs,e['pc'])); match+=ok
    if not ok: print('MISMATCH at step',e['step']); break
print('Adam steps whose parameters, both moments and p(correct) match I-13 bit for bit:',match,'of',len(L['log']))
json.dump(dict(match=match,steps=len(L['log'])),open(sys.argv[2],'w'))

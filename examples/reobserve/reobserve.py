"""reobserve v0: drift for records. Python moves text; the I-13 parts are the hashes (seal_batch) and the classifier.
Inputs: baseline.json (blob SHA and/or I-13 hash per source, or null) and observations.json (fetched flag, today's blob SHA,
saved text). For each source: BLOBEQ = 1/0 when both blobs exist (a string compare of the store's own content address, a
text check), else -1; I13EQ from the I-13 hashes when the baseline has one, else -1. One I-13 program classifies:
GONE 0 if not fetched; CHANGED 1 if any available fingerprint differs; SAME 2 if all available match; NEW 3 if nothing to compare.
Usage: python3 reobserve.py [OBS BASELINE MODE STEM]   (run from reobserve/; defaults: observations.json baseline.json old ro_classify)
v0+2: MODE poly takes the I-13 fingerprint from the polynomial hash (poly_batch) instead of the seal checksum; with POLYOUT=<file.out>
it reads PH<k> lines from an earlier I-13 run of poly_batch over the same texts in the same order, instead of hashing again.
v0+6: MODE poly is DEAD (poly_batch rounds past 2^53, see graveyard/poly_batch_inexact.md). It now refuses to hash and only
replays a recorded POLYOUT. MODE exact hashes through machina/seal_dual.py's exact route (products split at 2^15)."""
import json,sys,os,re
sys.path.insert(0,'../machina'); from launch import Ledger
here=os.path.dirname(os.path.abspath(__file__)); a=sys.argv[1:]+[None]*4
OF,BF,MODE,STEM=a[0] or 'observations.json',a[1] or 'baseline.json',a[2] or 'old',a[3] or 'ro_classify'
B=json.load(open(BF)); O=json.load(open(OF))
ids=list(O)
paths=['../reobserve/'+O[i]['text'] for i in ids if O[i]['text']]
if MODE=='old':
    os.chdir('../machina'); import seal_batch
    ck,_=seal_batch.checksums(paths); os.chdir(here)
elif MODE=='poly':
    PO=os.environ.get('POLYOUT')
    if not PO: sys.exit('MODE poly is dead (rounds past 2^53); replay a recorded POLYOUT or use MODE exact')
    vals=dict(re.findall(r'^PH(\d+) = (\d+)$',open(PO).read(),re.M)); ck={p:vals[str(k)] for k,p in enumerate(paths)}
else:
    import seal_dual
    texts=[open(p.replace('../reobserve/',''),'rb').read() for p in paths]
    EL=Ledger('ex_ledger.json',1.4e6,0.1e6)
    eo,_=EL.launch(STEM+'_hash',seal_dual.prog([(f'x{k}',b,None,None) for k,b in enumerate(texts)],old=False),int(30*sum(len(b) for b in texts)))
    ck={p:eo[f'PH_x{k}'] for k,p in enumerate(paths)}
rows=[]
for i in ids:
    f=O[i]['fetched']; h=ck.get('../reobserve/'+O[i]['text']) if O[i]['text'] else None
    be=-1 if (not f or not B[i]['blob'] or not O[i]['blob']) else (1 if B[i]['blob']==O[i]['blob'] else 0)
    rows.append((i,f,be,h,B[i]['i13']))
LG=Ledger('ro_ledger.json',0.1e6,0.02e6)  # classifier only, ~150 steps a run
src='''def cls(I f, I be, I he) { if f == 0 { -> 0 } if be == 0 { -> 1 } if he == 0 { -> 1 } if be == 1 { -> 2 } if he == 1 { -> 2 } -> 3 }
'''
for k,(i,f,be,h,b) in enumerate(rows):
    he='-1' if (h is None or b is None) else f'H{k}'
    if h is not None: src+=f'I H{k}NOW <- {h}\n'
    if h is not None and b is not None: src+=f'I H{k}BASE <- {b}\nI H{k} <- 0\nif H{k}NOW == H{k}BASE {{ H{k} <- 1 }}\n'
    src+=f'I S{k} <- cls({f}, {be}, {he})\n'
o,n=LG.launch(STEM,src,20000)
names={'0':'GONE','1':'CHANGED','2':'SAME','3':'NEW'}
out=[]
for k,(i,f,be,h,b) in enumerate(rows):
    out.append(f"{i}: {names[o[f'S{k}']]} · fetched {f} · blob {'=' if be==1 else ('≠' if be==0 else 'n/a')} · i13 now {h} base {b}")
open(STEM.replace('ro_classify','report')+'.txt','w').write('\n'.join(out)+'\n'); print('\n'.join(out)); print('steps',n)

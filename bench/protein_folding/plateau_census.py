# PLATEAU CENSUS (v0, 2026-12-05): distinct folds at a given score among cool-walk snapshots, by contact set
# (contact sets, not coordinates: a fold slid around the torus is the same fold). usage: python3 plateau_census.py SCORE DIR_GLOB...
import sys,glob,json;sys.path.insert(0,'.')
from well_tools import contacts,load
sc=int(sys.argv[1]);seen={};walks={}
for pat in sys.argv[2:]:
  for d in sorted(glob.glob(pat)):
    fs=sorted(glob.glob(d+'/snap*.json'));walks[d]=[]
    for f in fs:
      c=frozenset(map(tuple,contacts(load(f))))
      if len(c)==sc: seen.setdefault(c,[]).append(f); walks[d].append(c)
      else: walks[d].append(len(c))
ids={c:k for k,c in enumerate(seen)}
for d,w in walks.items(): print(d.split('/')[-1],' '.join(('F%d'%ids[x]) if isinstance(x,frozenset) else str(x) for x in w))
print('DISTINCT',len(seen),'SNAPS_AT_SCORE',sum(len(v) for v in seen.values()))
ref={n:frozenset(map(tuple,contacts(load('archive/torus/'+n)))) for n in ['best_256.json','best_256b.json']}
for n,r in ref.items(): print(n,'is',['F%d'%ids[c] for c in seen if c==r])
fin=[w[-1] for w in walks.values() if isinstance(w[-1],frozenset)]
print('FINALS_AT_SCORE',len(fin),'REPEATED_PAIRS',sum(fin[i]==fin[j] for i in range(len(fin)) for j in range(i)))

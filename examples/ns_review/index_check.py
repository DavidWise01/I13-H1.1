"""index_check: compare THE INDEX's World V entries with World V's own registry (world5/i13.json), its pages and its seals.
Usage: index_check.py THE_INDEX.html i13.json pages.txt seals.txt OUT"""
import sys,json,re
ix,reg,pages,seals,out=sys.argv[1:6]
listed=set(re.findall(r'world5/([a-z0-9-]+)\.html',open(ix).read()))-{'index'}
d=json.load(open(reg)); R=[s['slug'] for s in d['spheres']]; Rs=set(R)
P=set(open(pages).read().split()); S=set(open(seals).read().split())
stokes=['the-time-change','the-carried-speed','the-pressure-slope','the-thick-smear','the-outside-shove','the-quiet-room','the-water-ring','the-smooth-sheets','the-one-vortex','the-parting','the-return','the-still-bowl','the-open-edge','outside-stokes']
res={'INDEX_LISTED':len(listed),'REGISTRY_N':len(R),'REGISTRY_UNIQUE':len(Rs),'REGISTRY_COUNTS_SPHERES':d['counts']['spheres'],'PAGES_N':len(P),'SEALS_N':len(S),
 'REG_UNLISTED':len(Rs-listed),'LISTED_NOT_IN_REG':len(listed-Rs),'PAGES_NOT_IN_REG':len(P-Rs),'REG_WITHOUT_PAGE':len(Rs-P),
 'STOKES_IN_REG':sum(s in Rs for s in stokes),'STOKES_IN_INDEX':sum(s in listed for s in stokes),'STOKES_PAGES':sum(s in P for s in stokes)}
res['LISTED_SHARE_PCT']=round(100*len(listed&Rs)/len(Rs),2)
open(out,'w').write('// index_check: THE INDEX vs world5/i13.json vs world5 pages vs seals (Python tooling)\n'+''.join(f'{k} = {v}\n' for k,v in res.items()))
print(res)

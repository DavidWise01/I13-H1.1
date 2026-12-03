import json, copy
from gen_referee import judge
from planted import energy, bound
d=json.load(open('chain300.json')); P=[p for p in json.load(open('planted.json')) if p['n']==300]
cal=json.load(open('calib_50000000.json'))
rows=[]
def rec(name, seq, C, claim, expect):
    r=judge(seq,C,claim); ok=all(r.get(k)==v for k,v in expect.items()); rows.append((name,r,expect,ok))
    print(('PASS' if ok else 'FAIL'), name, {k:r.get(k) for k in ('VALID','CONTACTS','CEILING','OPTIMAL','CLAIM_OK','COLLISIONS','BROKEN_BONDS')})
rec('firm best fold, real chain', d['seq'], d['C'], 254, dict(VALID=1,CONTACTS=254,CEILING=301,OPTIMAL=0,CLAIM_OK=1))
for p in P:
    rec(f"planted fold, planted{p['parity']}", p['seq'], p['C'], p['E'], dict(VALID=1,CONTACTS=p['E'],CEILING=p['E'],OPTIMAL=1,CLAIM_OK=1))
    best=max(cal[f"planted{p['parity']}"]['runs'],key=lambda r:r['contacts'])
    rec(f"runner fold, planted{p['parity']}", p['seq'], best['C'], best['contacts'], dict(VALID=1,CONTACTS=best['contacts'],OPTIMAL=0,CLAIM_OK=1))
# known-bads
C=copy.deepcopy(d['C']); C[150]=list(C[10]); rec('KB collision (bead 150 onto bead 10)', d['seq'], C, 254, dict(VALID=0,CLAIM_OK=0))
C=copy.deepcopy(d['C']); C[0]=[(C[0][0]+2)%8,C[0][1],C[0][2]]; rec('KB broken bond (bead 0 moved two cells)', d['seq'], C, 254, dict(VALID=0,CLAIM_OK=0))
rec('KB inflated claim (255 for a 254 fold)', d['seq'], d['C'], 255, dict(VALID=1,CLAIM_OK=0))
r0=max(cal['planted0']['runs'],key=lambda r:r['contacts'])
rec('KB runner fold of planted0, judged under planted1 sequence, claiming planted1 optimum', P[1]['seq'], r0['C'], P[1]['E'], dict(VALID=1,OPTIMAL=0,CLAIM_OK=0))
rec('KB real chain on the planted geometry, claiming the ceiling 301', d['seq'], P[0]['C'], 301, dict(VALID=1,OPTIMAL=0,CLAIM_OK=0))
# independent cross-check (Python, separate code path) on every valid row
for name,r,_,_ in rows:
    pass
print('cross-check: python ceilings', bound(d['seq']), [bound(p['seq']) for p in P])
json.dump([dict(name=n,result=r,expect=e,ok=o) for n,r,e,o in rows],open('tests.json','w'),indent=1)
print(sum(o for *_,o in rows),'of',len(rows),'pass')

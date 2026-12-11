r"""map_check (ns_map v0, 2026-12-10): verify MAP.md's citations against the bound pages. Text check only, no machine steps.
A row is 'untouched' iff it cites nothing; every cite ID:STAMP must exist on a bound page with that stamp; items 1..11 must all appear.
Usage: python3 map_check.py [MAP.md]. Prints '// ' lines for faults, then counts. Exit 1 on any fault."""
import re,sys,glob,os
here=os.path.dirname(os.path.abspath(__file__)); mp=sys.argv[1] if len(sys.argv)>1 else os.path.join(here,'MAP.md')
stamp={}
for pg in glob.glob(os.path.join(here,'..','machina','BOUND*.md')):
    for blk in re.findall(r'<!-- ROWS -->(.*?)<!-- /ROWS -->',open(pg).read(),re.S):
        for l in blk.strip().splitlines():
            p=[x.strip() for x in l.split('|')]
            if len(p)>=7: stamp.setdefault(p[0],set()).add(p[6])
t=open(mp).read(); blocks=t.split('<!-- MAP -->')[1:]; body=blocks[-1].split('<!-- /MAP -->')[0]   # v0+1 (ns_map): the LAST table governs
rows=[[c.strip() for c in l.strip().strip('|').split('|')] for l in body.strip().splitlines()[2:]]
fault=[]; items=set(); n={'settled':0,'settled with a failure':0,'untouched':0}
for r in rows:
    rid,item,_,_,cites,status=r[:6]; cl=[c.strip() for c in cites.split(',') if c.strip()]
    if item.isdigit(): items.add(int(item))
    if status not in n: fault.append(f'{rid}: unknown status "{status}"'); continue
    n[status]+=1
    if (status=='untouched')!=(not cl): fault.append(f'{rid}: status "{status}" with {len(cl)} citation(s)')
    st=[]
    for c in cl:
        m=re.fullmatch(r'([A-Z]+\d+):(LIT|AMBER|DEAD)',c)
        if not m: fault.append(f'{rid}: bad citation "{c}"'); continue
        i,s=m.groups(); st.append(s)
        if i not in stamp: fault.append(f'{rid}: {i} is on no bound page')
        elif s not in stamp[i]: fault.append(f'{rid}: {i} is {"/".join(sorted(stamp[i]))}, cited as {s}')
    if cl and status=='settled' and 'DEAD' in st: fault.append(f'{rid}: cites a DEAD row but says "settled"')
    if cl and status=='settled with a failure' and 'DEAD' not in st: fault.append(f'{rid}: "settled with a failure" but no DEAD cited')
miss=sorted(set(range(1,12))-items)
if miss: fault.append(f'inventory items without a row: {miss}')
for f in fault: print('// '+f)
print(f"BLOCK = {len(blocks)} of {len(blocks)}\nROWS = {len(rows)}\nCITES = {sum(len([c for c in r[4].split(',') if c.strip()]) for r in rows)}\nITEMS_COVERED = {len(items & set(range(1,12)))}\nSETTLED = {n['settled']}\nSETTLED_FAIL = {n['settled with a failure']}\nUNTOUCHED = {n['untouched']}\nFAULTS = {len(fault)}")
sys.exit(1 if fault else 0)

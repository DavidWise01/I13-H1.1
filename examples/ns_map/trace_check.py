r"""trace_check (ns_map v0+1, 2026-12-11): every figure on a page must trace to the record. Text check only, no machine steps.
- each <span class="v ..." data-row="ID">text</span> must equal bound row ID's value, as written on its bound page;
- each data-out="file:KEY" span must equal KEY in that evidence file;
- the JSON data block's values must equal their bound rows;
- inside every figures block (<div class="fig"> ... <!--/fig-->), no digit may appear outside a traced span.
Usage: python3 trace_check.py [page.html]. Prints '// ' faults, then TRACED, DATA, FIGS, FAULTS. Exit 1 on any fault."""
import re,glob,os,sys,json
here=os.path.dirname(os.path.abspath(__file__)); pg=sys.argv[1] if len(sys.argv)>1 else os.path.join(here,'closeout.html')
B={}
for f in glob.glob(os.path.join(here,'..','machina','BOUND*.md')):
    for blk in re.findall(r'<!-- ROWS -->(.*?)<!-- /ROWS -->',open(f).read(),re.S):
        for l in blk.strip().splitlines():
            p=[x.strip() for x in l.split('|')]
            if len(p)==8: B[p[0]]=p[5]
t=open(pg).read(); fault=[]; n=0
for m in re.finditer(r'<span class="v[^"]*" data-row="([A-Z]+\d+)"[^>]*>([^<]*)</span>',t):
    n+=1; i,txt=m.groups()
    if i not in B: fault.append(f'{i}: not on any bound page')
    elif txt!=B[i]: fault.append(f'{i}: page shows {txt}, bound row says {B[i]}')
for m in re.finditer(r'<span class="v[^"]*" data-out="([^":]+):(\w+)"[^>]*>([^<]*)</span>',t):
    n+=1; f,k,txt=m.groups()
    d=dict(re.findall(r'^(\w+) = (\S+)$',open(os.path.join(here,f)).read(),re.M))
    if d.get(k)!=txt: fault.append(f'{f}:{k}: page shows {txt}, file says {d.get(k)}')
dm=re.search(r'<script id="data" type="application/json">(.*?)</script>',t,re.S); nd=0
if dm:
    for i,val in json.loads(dm.group(1)).items():
        nd+=1
        if B.get(i)!=val: fault.append(f'data {i}: {val} vs bound {B.get(i)}')
figs=re.findall(r'<div class="fig">(.*?)<!--/fig-->',t,re.S)
for k,fg in enumerate(figs):
    bare=re.sub(r'<span class="v[^"]*" data-(?:row|out)="[^"]*"[^>]*>[^<]*</span>','',fg); bare=re.sub(r'<[^>]+>','',bare)
    for d in re.findall(r'[^\s]*\d[^\s]*',bare): fault.append(f'fig {k+1}: untraced number "{d}"')
for f in fault: print('// '+f)
print(f'TRACED = {n}\nDATA = {nd}\nFIGS = {len(figs)}\nFAULTS = {len(fault)}'); sys.exit(1 if fault else 0)

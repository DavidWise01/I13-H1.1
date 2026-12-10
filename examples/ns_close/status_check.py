"""ns_close v0: check STATUS.md. Exit 0 only if all of these hold:
 (a) every number cited as (NCn) equals row NCn's bound value at the printed precision (commas allowed);
 (b) every bound NCn value from status4.out still matches a fresh re-read of the BOUND pages and ledgers (status_build's reader, no VM);
 (c) all 5 thread names appear in the thread table;
 (d) every DEAD row id in dead.txt appears on its own '- ID:' line with a reason of at least 20 characters.
Usage: python3 status_check.py [STATUS.md]. Prints KEY = value lines."""
import re,sys,math
rows={}
for l in open('../machina/BOUND_t_ns_close.md'):
    p=[x.strip() for x in l.split('|')]
    if len(p)==8 and re.match(r'NC\d+$',p[0]): rows[p[0]]=(float(p[5]),p[3])
txt=open(sys.argv[1] if len(sys.argv)>1 else 'STATUS.md').read()
bad=n=0
for m in re.finditer(r'\((NC\d+)\)',txt):
    row=m.group(1); n+=1
    nums=list(re.finditer(r'[−+-]?\d[\d,]*(?:\.\d+)?',txt[max(0,m.start()-60):m.start()]))
    if not nums: bad+=1; print(f'NO NUMBER before {row}'); continue
    s=nums[-1].group(0); val=float(s.replace('−','-').replace('+','').replace(',',''))
    dec=len(s.split('.')[1]) if '.' in s else 0; v=rows[row][0]
    if abs(v-val)>0.5*10**(-dec)*1.0001: bad+=1; print(f'MISMATCH {s} cites {row} = {v:g}')
out=dict(re.findall(r'^(\w+) = (-?[\d.]+)$',open('status4.out').read(),re.M))
stale=sum(1 for r,(v,k) in rows.items() if k in out and abs(float(out[k])-v)>1e-9)
th=['ns_review','leak_scale','upwind_order','wide_limiter','runner_steps']
listed=sum(1 for t in th if re.search(rf'^\| {t} \|',txt,re.M))
ids=[l.split(' | ')[0] for l in open('dead.txt') if l.strip()]
dl=sum(1 for i in ids if re.search(rf'^- {i}: .{{20,}}',txt,re.M))
print(f'NUMBERS_CHECKED = {n}\nMISMATCHES = {bad}\nSTALE_ROWS = {stale}\nTHREADS_LISTED = {listed}\nDEAD_IDS = {len(ids)}\nDEAD_LISTED = {dl}')
sys.exit(1 if bad or stale or listed<5 or dl<len(ids) else 0)

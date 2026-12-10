"""upwind_order closing: every number printed in SUMMARY.md must equal the bound value of the row it cites, at the printed precision,
under one of: the value itself, its negation (a printed minus sign aside), 100x (percent), log2 (order from a ratio), log2 of sqrt (RMS order from a mean-square ratio).
Usage: python3 summary_check.py [SUMMARY.md]. Exit 0 = every cited number checks; exit 1 = prints each that doesn't."""
import re,sys,math
rows={}
for l in open('../machina/BOUND_t_upwind_order.md'):
    p=[x.strip() for x in l.split('|')]
    if len(p)>=6 and re.match(r'UO\d+$',p[0]): rows[p[0]]=float(p[5])
txt=open(sys.argv[1] if len(sys.argv)>1 else 'SUMMARY.md').read()
bad=0;n=0
cites=list(re.finditer(r'\((UO\d+)\)',txt))
for m in cites:
    row=m.group(1); n+=1
    before=txt[max(0,m.start()-70):m.start()]
    nums=list(re.finditer(r'[−+-]?\d[\d.]*(?:e-?\d+)?',before))
    if not nums: bad+=1; print(f'NO NUMBER before {row}'); continue
    s=nums[-1].group(0); suf=''
    val=float(s.replace('−','-').replace('+','')); dec=len(s.split('.')[1].split('e')[0]) if '.' in s else 0
    v=rows[row]; cands=[v,-v,100*v,-100*v]+([math.log2(v),math.log2(math.sqrt(v))] if v>0 else [])
    tol=0.5*10**(-dec) if 'e' not in s else abs(val)*0.05
    ok=any(abs(c-val)<=tol*1.0001 for c in cands)
    if not ok: bad+=1; print(f'MISMATCH {s} cites {row} = {v}')
print(f'numbers checked: {n}; mismatches: {bad}'); sys.exit(1 if bad else 0)

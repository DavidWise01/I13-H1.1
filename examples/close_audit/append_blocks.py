"""close_audit v0+1: build reasons.json from the v0 scans' own matches (full lines, not the 140-char previews), then append one standard
closing block to each of six READMEs. Cleaning: table cells joined with ' — ', '**' removed; nothing else changes. Append-only."""
import re,json,sys
T=['ns_review','leak_scale','upwind_order','ns_close','wide_limiter','runner_steps']
def dead_rows(th):
    rows=[[x.strip() for x in l.split('|')] for l in open(f'../machina/BOUND_t_{th}.md')]
    return [p for p in rows if len(p)==8 and re.match(r'[A-Z]+\d+$',p[0])]
def block(txt,ver):
    hd=re.compile(rf'^## {re.escape(ver)} ·'); out=[];on=False
    for l in txt:
        if l.startswith('## v'): on=bool(hd.match(l))
        elif on: out.append(l)
    return out
def clean(l): return ' — '.join(c.strip() for c in l.strip().strip('|').split('|') if c.strip()).replace('**','')
reasons={}
for th in T:
    txt=open(f'../{th}/README.md').read().splitlines()
    for p in dead_rows(th):
        if p[6]!='DEAD': continue
        ver=p[7].split()[-1]; m=re.match(rf'{th} (?:v0(?:\+\d+)? )?([A-Z]+\d+[a-z]?)\b',p[1]); lab=m.group(1) if m else '?'
        hit=[l for l in block(txt,ver) if re.search(rf'(?<![\w+]){re.escape(lab)}(?![\w])',l) and 'DEAD' in l]
        if not hit: hit=[l for l in txt if re.search(rf'\({p[0]}\)',l) and 'DEAD' in l]   # the id scan (UO4, UO5)
        reasons[p[0]]=dict(thread=th,label=lab,source=hit[0],reason=clean(hit[0]))
json.dump(reasons,open('reasons.json','w'),indent=1,ensure_ascii=False); print('reasons',len(reasons))
if '--append' in sys.argv:
    for th in T:
        rs=dead_rows(th); c={s:sum(p[6]==s for p in rs) for s in ('LIT','AMBER','DEAD')}
        b=[f'\n## Closing table (standard form) · {th} · 2026-12-10','',
           '*Appended by close_audit v0+1. The original closing text above is unchanged; this block restates it in the form `machina/closing_check.py` reads. Each reason is the thread\'s own line, with table cells joined by " — " and bold marks removed.*','',
           f'**Stamps:** {len(rs)} rows, {c["LIT"]} LIT, {c["AMBER"]} AMBER, {c["DEAD"]} DEAD','']
        b+=[f'- {k}: {v["reason"]}' for k,v in reasons.items() if v['thread']==th]
        open(f'../{th}/README.md','a').write('\n'.join(b)+'\n')
    print('appended')
